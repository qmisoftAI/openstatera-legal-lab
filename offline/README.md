# Lokale Einrichtung

Die Konfiguration ist eigenständig und bezieht keine Laufzeitdaten aus einem
anderen Projekt. Alle erzeugten Dateien liegen in `.runtime` neben diesem
Repository-Code und werden von Git ausgeschlossen.

- Python: 3.12; eigene Umgebung `.runtime/venv`.
- Ollama: http://localhost:11434; qwen3.5:9b und nomic-embed-text:latest.
- Backend: 127.0.0.1:8785. Optionale Entwicklungsoberfläche: 127.0.0.1:8786.
- Daten: `.runtime/datasets`; Indizes: `.runtime/indices/<namespace>`.
- Berichte: `.runtime/reports`; Protokolle: `.runtime/logs`.

`start-rtr-offline.cmd --prepare` erstellt die Umgebung und lokale Datenkopien.
`--check` prüft nur Voraussetzungen. `--install-offline` installiert vorhandene
Wheels aus `.runtime/wheelhouse` ohne Paketindex. Nur `--setup` beschafft Pakete
online, dokumentiert sie, installiert lokal und startet bei erfolgreicher
Vorprüfung. Spätere Starts ohne Zusatzargumente laden nichts herunter.

Alternativ: `python offline/launch.py --prepare`, `--check` oder `--setup`.
Unter Windows nutzt der Starter OPENSTATERA_PYTHON, wenn gesetzt; andernfalls
eine vorhandene pyenv-Python-3.12.10-Installation, den Python-Launcher oder Python.
Es wird keine globale Interpreterauswahl geändert.

Die Modell-Digests stammen aus einer bestätigten lokalen Vorprüfung der
Vorgänger-Arbeitsversion. Auf einem anderen Rechner bewusst gegen vorhandene
Modelle prüfen und nötigenfalls settings.json aktualisieren. Kein automatischer
Ersatz bei einem abweichenden Digest. Nomic-Eignung für deutsche Rechtsfragen
ist nicht nachgewiesen.

Normale Laufzeit bleibt lokal konfiguriert. Ein Startbericht ist kein
Nachweis der vollständigen Netzisolation des Betriebssystems oder Ollama.
Lokales Prompt-/Antwortlogging ist weiterhin vorhanden; keine privaten Fälle
verwenden, bevor Zugriff und Aufbewahrung passend geprüft wurden.
