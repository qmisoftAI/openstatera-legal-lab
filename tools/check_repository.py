"""Local publication-readiness checks, not a runtime or legal validation suite."""
import ast
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = "rtr-upstream-97a24ea9bac7"


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def scan_history(pattern):
    """Scan every reachable Git object, including notebooks and old revisions.

    Never print matching contents. This is a limited pattern scan, not proof
    that arbitrary or unknown credentials cannot be present.
    """
    import io
    ids = sorted({line.split(b" ", 1)[0] for line in git("rev-list", "--objects", "--all").splitlines()})
    result = subprocess.run(["git", "-C", str(ROOT), "cat-file", "--batch"],
                            input=b"\n".join(ids) + b"\n", capture_output=True, check=True)
    stream = io.BytesIO(result.stdout)
    findings = []
    for expected in ids:
        header = stream.readline().split()
        if len(header) != 3 or header[0] != expected:
            raise ValueError("Invalid Git object batch response")
        content = stream.read(int(header[2]))
        if stream.read(1) != b"\n":
            raise ValueError("Truncated Git object batch response")
        if pattern.search(content):
            findings.append({"object": expected.decode(), "type": header[1].decode()})
    return len(ids), findings


def check():
    errors = []
    required = ("README.md", "LICENSE", "NOTICE", "UPSTREAM.json", "FORK-CHANGES.md",
                "CONTRIBUTING.md", "SECURITY.md", "offline/launch.py", "offline/settings.json",
                "start-rtr-offline.cmd", "docs/ARCHITECTURE.md", "docs/VALIDATION.md")
    for name in required:
        if not (ROOT / name).is_file():
            errors.append("Missing: " + name)
    if (ROOT / "LICENSE").read_bytes().replace(b"\r\n", b"\n") != git("show", BASE + ":LICENSE").replace(b"\r\n", b"\n"):
        errors.append("Original Apache-2.0 LICENSE was changed")
    if int(git("rev-list", "--count", BASE)) != 858:
        errors.append("Unexpected upstream history count")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", BASE, "HEAD"]).returncode:
        errors.append("Upstream is not an ancestor of HEAD")
    tracked = git("ls-files", "-z").decode("utf-8").split("\0")
    forbidden = {".runtime", ".legal_history", ".legal_lab", ".legal_documents", ".legal_updates",
                 ".legal_sources", "node_modules", ".venv", "venv"}
    root_private = {"private", "cases", "models"}
    for name in filter(None, tracked):
        parts = Path(name).parts
        if forbidden.intersection(parts) or parts[0] in root_private:
            errors.append("Runtime/private path tracked: " + name)
    for name in (".runtime/venv/example", ".legal_history/example", ".env", "private/example.json"):
        if subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--no-index", "-q", name]).returncode:
            errors.append("Sensitive path is not ignored: " + name)
    if list((ROOT / ".github/workflows").glob("*.y*ml")):
        errors.append("Active workflows require explicit review before publication")
    python_count = 0
    for folder in ("llm-service/src", "offline", "tools"):
        for path in (ROOT / folder).rglob("*.py"):
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                python_count += 1
            except SyntaxError:
                errors.append("Invalid Python syntax: " + str(path.relative_to(ROOT)))
    for name in ("offline/settings.json", "UPSTREAM.json", "user-interface/package.json",
                 "user-interface/package-lock.json", "user-interface/proxy.conf.json"):
        try:
            json.loads((ROOT / name).read_text(encoding="utf-8"))
        except ValueError:
            errors.append("Invalid JSON: " + name)
    angular = (ROOT / "user-interface/angular.json").read_text(encoding="utf-8")
    if angular.startswith("//"):
        angular = angular.split("\n", 1)[1]
    json.loads(angular)
    index = (ROOT / "user-interface/src/index.html").read_text(encoding="utf-8")
    if re.search(r"(?:src|href)\s*=\s*['\"](?:https?:)?//", index, re.I) or "matomo" in index.lower():
        errors.append("External resource or tracker in active frontend index")
    component = (ROOT / "user-interface/src/app/aiabot/aiabot.component.ts").read_text(encoding="utf-8")
    if "WidgetInstance" in component or "mailto:ki@rtr.at" in component:
        errors.append("External CAPTCHA/feedback path in active component")
    # Report only filenames for credential-shaped content; never print values.
    secret = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}")
    text_suffixes = {".py", ".ts", ".js", ".html", ".json", ".ipynb", ".md", ".yml", ".yaml", ".cmd"}
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if not path.is_file() or relative.parts[0] in root_private or any(p in forbidden | {".git", "__pycache__"} for p in relative.parts):
            continue
        if path.suffix not in text_suffixes:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if any(ord(c) < 32 and c not in "\r\n\t" for c in text):
            errors.append("Unexpected control character: " + str(relative))
        if secret.search(text):
            errors.append("Credential-shaped text needs review: " + str(relative))
    object_count, findings = scan_history(re.compile(secret.pattern.encode()))
    for finding in findings:
        errors.append("Credential-shaped history object needs review: " + finding["object"])
    return {"passed": not errors, "python_files_parsed": python_count,
            "upstream_commits": 858, "history_objects_scanned": object_count,
            "history_pattern_findings": len(findings), "errors": errors,
            "limits": "Pattern-based current-tree and reachable-history checks; not exhaustive credential detection, dependency audit, Angular build, runtime or legal validation."}


if __name__ == "__main__":
    result = check()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["passed"] else 1)
