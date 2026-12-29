# Änderungen gegenüber RTR aia-rag

OpenStatera Legal Lab, eigene Ableitung vom 29. Dezember 2026.
Ausgangsversion: 97a24ea9bac7ae4492c921280dad85fca6da634a.
Die ursprüngliche Apache-2.0-Lizenz und Herkunft bleiben erhalten.

## Bereinigung der Veröffentlichungshistorie

GitHub Push Protection erkannte Zugangstoken in historischen Notebook-
Versionen. Die ursprüngliche lokale Arbeitskopie bleibt unverändert erhalten.
Diese getrennte Veröffentlichungskopie wurde per Git-Export/-Import bereinigt:
acht Treffer bekannter GitHub-Tokenmuster in exportierten Daten wurden
redigiert, ohne Tokenwerte auszugeben oder zu verwenden. Die Topologie und
Autoren-/Zeit-/Nachrichtenangaben bleiben im Rahmen des Git-Exports erhalten;
Commit-IDs ändern sich, originale Signaturen attestieren diese Objekte nicht.
861 Commitzuordnungen einschließlich des unveränderten GitHub-Initial-Commits
sind unter docs/security dokumentiert. Der bereits veröffentlichte Initial-
Commit bleibt ein Vorfahr, deshalb ist kein Force-Push notwendig.

## Backend

- Eigene Ollama-/Qwen9b-Bindung, feste lokale Endpunktnamen, keine Modell-Pulls.
- Telemetrieversand und externe CAPTCHA-Aufrufe entfernt.
- Fehlende Chunk-Referenzen erhalten und sichtbar ausgeben; neue Indexversion.
- Eindeutige IDs/Embedding-Anzahl prüfen; Quellantworten mit ID/Datensatzhash.
- Kontextpacker lässt spätere kleinere Kandidaten zu; fehlende direkte
  Abhängigkeiten ausgewählter Quellen stoppen die Generierung.
- UTF-8-Byte-Schätzung ohne Kodierungsdownload, Prompt-/Ausgabereserve prüfen.
- Explizite Daten-/Index-/Log-/Metrikpfade; pfadsegmentbasierte Projektwurzel.
- Lokale Clients ignorieren Proxyvariablen; Health-Endpunkt ohne externe Docs-UI.

## Eigenständiges Projekt

- Vollständige verfügbare Upstream-Historie durch lokalen Git-Bundle-Transfer
  übernommen, ohne Quellklon zu verändern oder einen Netz-Fetch auszuführen.
- Änderungen der Vorgänger-Arbeitsversion an die ursprünglichen Modulpfade
  übertragen. Keine privaten Daten, Umgebungen oder Rechtsquellenhistorien kopiert.
- Windows-Starter und Offline-Konfiguration relativ zur eigenen Projektwurzel.
- Eigene Oberfläche mit Textinterpolation, lokalem Export, ohne eingebauten
  Matomo-Tracker, CAPTCHA-Widget oder Feedback-Mail mit Fragen/Antworten.
- Originale Deploy-/Build-Workflows und Compose-Dateien als Beispiele archiviert;
  keine aktive automatische Deployment-Pipeline.
- Projektname und Lizenzhinweise unabhängig von RTR-Produktdarstellung.

Dateiänderungen sind über git diff rtr-upstream-97a24ea9bac7 nachvollziehbar.
Einzelne modifizierte Quelldateien tragen zusätzliche Änderungshinweise.
Ursprüngliche Dokumente und Datensatzprüfung: docs/upstream.

Nicht umgesetzt: rechtliche Zitat-/Kontrollvalidierung, OSCAL-Integration,
exakte Qwen-Tokenisierung, unabhängiger Rechtsbenchmark und nachgewiesener
End-to-End-Betrieb. Die Ableitung wird als Entwicklungsversion vorbereitet.
