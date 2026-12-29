# OpenStatera Legal Lab

Experimental offline legal-research workbench derived from
[RTR aia-rag](https://github.com/rtr-ai/aia-rag), upstream commit
`97a24ea9bac7ae4492c921280dad85fca6da634a`.

Eigene Weiterentwicklung für lokale Rechtsquellen-Recherche und die spätere
beleggestützte Prüfung von OpenStatera-Kontrollanforderungen. Anwendungscode
und eigene Beiträge: **Apache-2.0**. Keine offizielle RTR-Anwendung.

**Entwicklungsstand: experimentell.** Backend- und Frontend-Quellcode sind
vorhanden; ein vollständiger Lauf dieser eigenständigen Ableitung und eine
unabhängige juristische Evaluation sind noch nicht nachgewiesen. Keine
behauptete rechtliche Freigabe, Compliance-Zertifizierung oder Produktionsreife.

## Enthalten

- Bereinigte RTR-Historie mit erhaltener Commitstruktur; ursprüngliche IDs und
  neue IDs sind dokumentiert. Zugangstoken wurden aus historischen Inhalten entfernt.
- Lokale Generierung mit `qwen3.5:9b` über Ollama; lokales Embedding-Modell.
- Sichtbare fehlende Referenzen und Stopp bei unvollständiger ausgewählter Quellenbasis.
- Kontextauswahl ohne globale Sperre nach einem zu großen Abschnitt.
- Chunk-IDs, Datensatzhash und ausgewählte/ausgelassene Fundstellen.
- Eigener Windows-Starter, isolierte Python-Umgebung, Modell-Digest-Prüfung.
- Eigene deutsche Angular-Oberfläche ohne eingebautes Matomo oder CAPTCHA.
- Lokaler JSON-Export; kein automatischer Versand von Fragen oder Antworten.

OSCAL-Import/-Export, rechtliche Kontrollvalidierung, exakte Qwen-Tokenzählung
und unabhängig geprüfte Quellenabdeckung sind **noch nicht implementiert**.
Die lokale Größe wird ausdrücklich als UTF-8-Byte-Schätzung behandelt.

## Backend starten

Voraussetzungen: Python 3.12 und laufendes lokales Ollama. In `offline/settings.json`
sind `qwen3.5:9b`, `nomic-embed-text:latest` und die bestätigten Modell-Digests
angeheftet. Vorhandene Modelle werden geprüft, niemals automatisch ersetzt
oder heruntergeladen. Modellaktualisierungen benötigen eine bewusste Änderung
der technischen Konfiguration; ein passender Name genügt nicht.

Windows, aus diesem Repository:

```bat
start-rtr-offline.cmd --prepare
start-rtr-offline.cmd --check
```

Für die einmalige, ausdrücklich online ausgeführte Paketbereitstellung:

```bat
start-rtr-offline.cmd --setup
```

Dieser Modus lädt Python-Wheels von PyPI, dokumentiert ihre Hashes, installiert
sie nur in `.runtime/venv` und startet nach erfolgreicher Vorprüfung das Backend.
Alternativ lokale Wheels in `.runtime/wheelhouse` bereitstellen und
`start-rtr-offline.cmd --install-offline` ausführen.

Spätere Starts ohne Downloads:

```bat
start-rtr-offline.cmd
```

Plattformunabhängig: `python3 offline/launch.py --check` beziehungsweise ohne
`--check` zum Start. Python 3.12 ist die bislang vorbereitete Zielversion.
Backend: `http://127.0.0.1:8785/health`. Strg+C beendet den Dienst.

## Oberfläche

Der Angular-Quellcode liegt in `user-interface`. Nach einer getrennten
Paketbereitstellung mit `npm ci`:

```sh
cd user-interface
npm start
```

Die Entwicklungsoberfläche bindet nur an `127.0.0.1:8786` und leitet lokale
Backend-Anfragen über einen lokalen Proxy an Port 8785. Der Angular-Build
wurde für diese Ableitung noch nicht ausgeführt. Die bisherigen RTR-Docker-
und Deploymentkonfigurationen sind als Referenz archiviert, keine Startanleitung.

## Daten und Herkunft

Alle erzeugten Daten liegen in `.runtime` und sind von Git ausgeschlossen:
Umgebung, Datensatzkopien, Indizes, Protokolle, Paketdateien und Prüfberichte.
Es werden keine bestehenden Fall-/Quellen-/Git-Daten aus Legal Reasoning Lab
übernommen. Die mitgelieferten RTR-Datensätze bleiben ungeprüfte Forschungs-
und Annotationsdaten; ein Hash bestätigt keine rechtliche Geltung.

Die unveränderte RTR-Historie bleibt ausschließlich in der lokalen
Archiv-/Arbeitskopie. Die Veröffentlichung enthält eine bereinigte Historie,
weil historische Notebook-Versionen Zugangstoken enthielten. Dadurch ändern
sich Commit-IDs; alte Signaturen beglaubigen die neuen Objekte nicht.
Der Tag `rtr-upstream-97a24ea9bac7` bezeichnet die **bereinigte Repräsentation**
dieser Ausgangsversion. `UPSTREAM.json`, `FORK-CHANGES.md` und
`docs/security/commit-map.json` dokumentieren die Zuordnung.

## Projektunterlagen

- [Architektur](docs/ARCHITECTURE.md)
- [Offline-Einrichtung](offline/README.md)
- [Prüfstand und bekannte Grenzen](docs/VALIDATION.md)
- [OpenStatera-Anbindung](docs/OPENSTATERA-INTEGRATION.md)
- [Änderungen](FORK-CHANGES.md)
- [Upstream-Dokumentation](docs/upstream/README.rtr.md)
- [Lizenzabgrenzung](THIRD-PARTY-NOTICES.md)
- [Beiträge](CONTRIBUTING.md) und [Sicherheitsmeldungen](SECURITY.md)

Lokale Repository-Prüfung ohne zusätzliche Pakete:

```sh
python tools/check_repository.py
```

Die Prüfung kontrolliert Struktur, Syntax, aktive Workflow-/Frontend-Ressourcen,
Lizenzherkunft, Git-Datenausschlüsse und bekannte Tokenmuster in sämtlichen
erreichbaren Git-Objekten einschließlich Notebooks. Sie ist keine Unit-Testsuite und ersetzt
weder Backend-/Browserprüfungen noch eine juristische Inhaltsprüfung.
