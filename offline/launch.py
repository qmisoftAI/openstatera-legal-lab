"""Local-only RTR launcher and readiness report; standard library preflight."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import urllib.request
from urllib.parse import urlparse
import uuid
import venv
import zipfile
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
INTEGRATION = HERE.parent
PROJECT = INTEGRATION
WORK = INTEGRATION
SERVICE = WORK / "llm-service"
RUNTIME = PROJECT / ".runtime"
VENV = RUNTIME / "venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
MODULES = ("fastapi", "uvicorn", "pydantic", "httpx", "ollama", "numpy", "psutil", "pynvml")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def immutable(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f"Vorhandene Datei stimmt nicht überein: {path}")
    else:
        with path.open("xb") as stream:
            stream.write(raw)
    return path


def receipt(kind, data):
    path = RUNTIME / "reports" / (kind + "-" + uuid.uuid4().hex + ".json")
    immutable(path, json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
    return path


def settings():
    value = json.loads((HERE / "settings.json").read_text(encoding="utf-8-sig"))
    if value["generation_model"] != "qwen3.5:9b" or value["ollama_url"] not in ("http://127.0.0.1:11434", "http://localhost:11434"):
        raise ValueError("Nur vorhandenes qwen3.5:9b am lokalen Ollama-Endpunkt vorgesehen")
    if value["bind_host"] != "127.0.0.1" or type(value["port"]) is not int or not 1024 <= value["port"] <= 65535:
        raise ValueError("Loopback-Bindung und gültiger Port erforderlich")
    if value["port"] in (8765, 11434):
        raise ValueError("Port der bestehenden Anwendung oder von Ollama nicht verwenden")
    for key in ("context_window", "max_output_tokens", "prompt_buffer", "top_n_chunks"):
        if type(value[key]) is not int or value[key] <= 0:
            raise ValueError("Ungültiger positiver Parameter: " + key)
    if value["max_output_tokens"] + 512 > value["prompt_buffer"] or value["prompt_buffer"] >= value["context_window"]:
        raise ValueError("Ausgabereserve muss in den Kontextpuffer passen")
    if not value["datasets"]:
        raise ValueError("Mindestens ein lokaler Datensatz erforderlich")
    return value


def prepare_data(config):
    prompts = json.loads((WORK / "data/system_prompts.json").read_text(encoding="utf-8-sig"))
    prepared = {}
    manifest = []
    for key, relative in config["datasets"].items():
        if key not in prompts:
            raise ValueError("Kein Prompt für Datensatz: " + key)
        source = (WORK / relative).resolve()
        if not source.is_relative_to(WORK.resolve()) or source.suffix != ".json":
            raise ValueError("Datensatz muss innerhalb des RTR-Snapshots liegen")
        raw = source.read_bytes()
        json.loads(raw.decode("utf-8-sig"))
        name = sha(raw) + ".json"
        immutable(RUNTIME / "datasets" / name, raw)
        prepared[key] = name
        manifest.append({"dataset_id": key, "source": relative, "sha256": sha(raw),
                         "review_status": "unreviewed_rtr_annotation_dataset"})
    raw = json.dumps({k: prompts[k] for k in prepared}, ensure_ascii=False).encode("utf-8")
    prompt_name = "prompts-" + sha(raw) + ".json"
    immutable(RUNTIME / "datasets" / prompt_name, raw)
    return prepared, prompt_name, manifest


def dependency_check():
    if not PYTHON.is_file():
        return {"ready": False, "missing": list(MODULES), "reason": "isolierte Umgebung fehlt"}
    code = ("import importlib.util,json,importlib.metadata; names=" + repr(MODULES) + ";"
            "missing=[n for n in names if importlib.util.find_spec(n) is None];"
            "versions={n:importlib.metadata.version(n) for n in names if n not in missing};"
            "print(json.dumps({'missing':missing,'versions':versions}))")
    result = subprocess.run([str(PYTHON), "-I", "-c", code], capture_output=True, text=True, timeout=20)
    if result.returncode:
        return {"ready": False, "reason": "Paketprüfung fehlgeschlagen", "detail": result.stderr[-1000:]}
    value = json.loads(result.stdout)
    value["ready"] = not value["missing"] and int(value["versions"].get("pydantic", "0").split(".")[0]) >= 2
    return value


def local_json(base, route, payload=None):
    raw = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(base + route, data=raw, headers={"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(request, timeout=4) as response:
        if response.status != 200:
            raise ValueError("Lokaler Ollama-Aufruf nicht erfolgreich")
        data = response.read(4_000_001)
        if len(data) > 4_000_000:
            raise ValueError("Ollama-Antwort zu groß")
        return json.loads(data)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Weiterleitung vom lokalen Modell-Endpunkt abgelehnt")


def inventory(config):
    tags = local_json(config["ollama_url"], "/api/tags")
    installed = {}
    for model in tags.get("models", []):
        name = model.get("name") or model.get("model")
        if name:
            installed[name] = {"name": name, "digest": model.get("digest"), "size": model.get("size")}
    generation = installed.get(config["generation_model"])
    candidates = []
    errors = []
    for name in sorted(installed):
        if name == config["generation_model"]:
            continue
        if config.get("embedding_model") and name != config["embedding_model"]:
            continue
        try:
            shown = local_json(config["ollama_url"], "/api/show", {"model": name})
            if "embedding" in shown.get("capabilities", []):
                candidates.append(installed[name])
        except (OSError, ValueError) as exc:
            errors.append({"name": name, "error": str(exc)})
    # Exact configured model, or a deterministic choice among capability-confirmed models.
    candidates.sort(key=lambda m: (not m["name"].startswith("snowflake-arctic-embed2"), m["name"]))
    embedding = candidates[0] if candidates else None
    return {"generation": generation, "embedding": embedding,
            "embedding_candidates": candidates, "installed": list(installed.values()), "show_errors": errors}


def code_hash():
    entries = [(p.relative_to(SERVICE).as_posix(), sha(p.read_bytes())) for p in sorted((SERVICE / "src").rglob("*.py"))]
    return sha(json.dumps(entries).encode("utf-8"))


def preflight(config):
    prepared, prompt_name, manifests = prepare_data(config)
    report = {"checked_at": datetime.now(timezone.utc).isoformat(), "offline_configuration": True,
              "bind": f"127.0.0.1:{config['port']}", "datasets": manifests,
              "runtime_root": str(RUNTIME), "code_sha256": code_hash(),
              "settings_sha256": sha((HERE / "settings.json").read_bytes()),
              "dependencies": dependency_check(), "blockers": [],
              "limits": "Vorprüfung; kein Modellaufruf, keine GPU-Zuteilung, keine Rechtsprüfung und kein Nachweis vollständiger Netzisolation."}
    if not report["dependencies"]["ready"]:
        report["blockers"].append("Python-Abhängigkeiten in eigener Umgebung fehlen")
    try:
        report["models"] = inventory(config)
        for role in ("generation", "embedding"):
            model = report["models"][role]
            if not model or not model.get("digest"):
                report["blockers"].append("Lokal bestätigtes Modell mit Digest fehlt: " + role)
            elif config.get(role + "_digest") and model["digest"] != config[role + "_digest"]:
                report["blockers"].append("Modelldigest weicht von angehefteter Konfiguration ab: " + role)
    except (OSError, ValueError) as exc:
        report["models"] = {"status": "unreachable", "error": str(exc)}
        report["blockers"].append("Lokaler Ollama-Dienst aus diesem Prozess nicht erreichbar")
    try:
        with socket.socket() as sock:
            sock.bind((config["bind_host"], config["port"]))
    except OSError:
        report["blockers"].append("Lokaler RTR-Port nicht verfügbar")
    report["ready"] = not report["blockers"]
    path = receipt("preflight", report)
    print(json.dumps({"ready": report["ready"], "blockers": report["blockers"], "report": str(path)}, ensure_ascii=False, indent=2))
    return report, prepared, prompt_name


def install_offline():
    wheelhouse = RUNTIME / "wheelhouse"
    wheels = sorted(wheelhouse.glob("*.whl"))
    if not wheels:
        raise ValueError("Keine lokalen Wheels vorhanden: " + str(wheelhouse))
    for path in wheels:
        with zipfile.ZipFile(path) as wheel:
            for name in wheel.namelist():
                if name.endswith(".dist-info/METADATA"):
                    for line in wheel.read(name).decode("utf-8").splitlines():
                        if line.startswith("Requires-Dist:") and ("@" in line or "http:" in line or "https:" in line):
                            raise ValueError("Wheel enthält externe Paketabhängigkeit: " + path.name)
    if not PYTHON.is_file():
        venv.EnvBuilder(with_pip=True).create(VENV)
    command = [str(PYTHON), "-m", "pip", "--isolated", "install", "--no-index", "--disable-pip-version-check",
               "--only-binary=:all:", "--find-links", str(wheelhouse), "-r", str(HERE / "requirements.txt")]
    pip_env = os.environ.copy()
    pip_env["PIP_CONFIG_FILE"] = os.devnull
    result = subprocess.run(command, env=pip_env)
    record = {"installed_at": datetime.now(timezone.utc).isoformat(), "returncode": result.returncode,
              "wheels": {p.name: sha(p.read_bytes()) for p in wheels}, "dependencies": dependency_check()}
    print(receipt("offline-install", record))
    return result.returncode


def download_wheels():
    """Explicit one-time online provisioning, never called during normal startup."""
    if not PYTHON.is_file():
        venv.EnvBuilder(with_pip=True).create(VENV)
    destination = RUNTIME / "package-downloads" / uuid.uuid4().hex
    destination.mkdir(parents=True)
    env = os.environ.copy()
    env["PIP_CONFIG_FILE"] = os.devnull
    command = [str(PYTHON), "-m", "pip", "--isolated", "download",
               "--index-url", "https://pypi.org/simple", "--only-binary=:all:",
               "--disable-pip-version-check", "--no-cache-dir", "--retries", "0", "--timeout", "20",
               "--dest", str(destination), "-r", str(HERE / "requirements.txt")]
    print("Einmalige Online-Einrichtung: Python-Pakete von PyPI herunterladen.", flush=True)
    result = subprocess.run(command, env=env)
    wheels = sorted(destination.glob("*.whl"))
    record = {"created_at": datetime.now(timezone.utc).isoformat(),
              "source": "https://pypi.org/simple", "returncode": result.returncode,
              "directory": str(destination), "wheels": {p.name: sha(p.read_bytes()) for p in wheels}}
    if result.returncode == 0:
        if not wheels:
            raise ValueError("Download meldet Erfolg, aber keine Wheels vorhanden")
        for path in wheels:
            immutable(RUNTIME / "wheelhouse" / path.name, path.read_bytes())
    print(receipt("package-download", record), flush=True)
    return result.returncode


def launch(config, report, datasets, prompt_name):
    model = report["models"]["embedding"]
    namespace = sha(json.dumps({"code": report["code_sha256"], "embedding": model["digest"], "datasets": report["datasets"]}, sort_keys=True).encode("utf-8"))[:24]
    env = os.environ.copy()
    for key in list(env):
        if key.upper().endswith("_PROXY") or key.startswith(("MATOMO_", "CAPTCHA_", "FRIENDLY_CAPTCHA", "LLM_", "OLLAMA_", "RTR_")):
            env.pop(key, None)
    env.update({"PYTHONPATH": str(SERVICE / "src"), "LLM_PROVIDER": "ollama",
                "LLM_BASE_URL": config["ollama_url"], "LLM_MODELS": config["generation_model"],
                "OLLAMA_EMBEDDING_HOST": urlparse(config["ollama_url"]).hostname, "EMBEDDING_MODELS": model["name"],
                "EMBEDDING_MODEL_DIGEST": model["digest"], "OLLAMA_NO_CLOUD": "1",
                "CONTEXT_WINDOW": str(config["context_window"]), "LLM_MAX_TOKENS": str(config["max_output_tokens"]),
                "PROMPT_BUFFER": str(config["prompt_buffer"]), "TOP_N_CHUNKS": str(config["top_n_chunks"]),
                "DATASETS": json.dumps(datasets), "SYSTEM_PROMPTS_FILE": prompt_name,
                "RTR_DATA_DIR": str(RUNTIME / "datasets"), "RTR_INDEX_DIR": str(RUNTIME / "indices" / namespace),
                "RTR_LOG_DIR": str(RUNTIME / "logs"), "RTR_POWER_DIR": str(RUNTIME / "power" / namespace),
                "ROOT_PATH": "", "REINDEX_ON_STARTUP": "false", "ORDER_CHUNKS_FROM_SOURCE": "true",
                "ALLOWED_ORIGINS": f"http://127.0.0.1:{config['port']}", "STARTUP_WAIT_TIMEOUT": "15"})
    receipt("launch", {"created_at": datetime.now(timezone.utc).isoformat(), "models": report["models"],
                       "code_sha256": report["code_sha256"], "datasets": report["datasets"],
                       "index_directory": env["RTR_INDEX_DIR"], "python": str(PYTHON)})
    print(f"RTR lokal: http://127.0.0.1:{config['port']}/health — Strg+C beendet den Dienst.")
    return subprocess.run([str(PYTHON), "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", str(config["port"])], cwd=SERVICE, env=env).returncode


def main():
    parser = argparse.ArgumentParser(description="RTR Offline-Start ohne Downloads")
    parser.add_argument("--check", action="store_true", help="Nur Vorprüfung mit gespeichertem Bericht")
    parser.add_argument("--prepare", action="store_true", help="Lokale Daten und leere isolierte Python-Umgebung vorbereiten")
    parser.add_argument("--install-offline", action="store_true", help="Nur vorhandene lokale Wheels installieren")
    parser.add_argument("--setup", action="store_true", help="Einmalig Pakete online beschaffen, lokal installieren, prüfen und starten")
    args = parser.parse_args()
    config = settings()
    if args.setup:
        if args.check or args.prepare or args.install_offline:
            raise ValueError("--setup nicht mit anderen Betriebsarten kombinieren")
        result = download_wheels()
        if result:
            return result
        result = install_offline()
        if result:
            return result
    if args.install_offline:
        return install_offline()
    if args.prepare and not PYTHON.is_file():
        venv.EnvBuilder(with_pip=True).create(VENV)
    report, datasets, prompt_name = preflight(config)
    if args.check or args.prepare or not report["ready"]:
        return 0 if report["ready"] else 2
    return launch(config, report, datasets, prompt_name)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print("RTR-Start angehalten: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
