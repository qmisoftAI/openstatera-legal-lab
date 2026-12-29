# Legal Reasoning Lab: added 2026-12-29; offline derivative. See FORK-CHANGES.md.
"""Allow only explicit local inference service names; not a network firewall."""
from urllib.parse import urlparse

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "host.docker.internal",
               "ollama", "ollama-embedding"}


def local_endpoint(url):
    parsed = urlparse(url)
    if (parsed.scheme != "http" or parsed.hostname not in LOCAL_HOSTS
            or parsed.username or parsed.password or parsed.query or parsed.fragment
            or parsed.path not in ("", "/")):
        raise ValueError("Offline-Betrieb: nur lokaler Ollama-Endpunkt erlaubt")
    return url


def local_embedding_host(host):
    if host not in LOCAL_HOSTS - {"::1"}:
        raise ValueError("Offline-Betrieb: nur lokaler Embedding-Host erlaubt")
    return host
