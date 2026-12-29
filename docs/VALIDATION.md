# Nachgewiesener Stand

## Geprüft

- Angeheftete Upstream-Fassung und bereinigte Commitstruktur; ursprüngliche
  Historie bleibt im lokalen Archiv, Commitzuordnungen sind dokumentiert.
- Übertragene lokale Fehlerkorrekturen mit isolierten CLI-Proben aus der
  Vorgänger-Arbeitsversion; keine echten Modellaufrufe dabei.
- Die Benutzer-Vorprüfung der Vorgänger-Arbeitsversion bestätigte lokale
  Qwen9b- und Nomic-Modellnamen/Digests. Laufzeitdaten wurden nicht kopiert.
- Eigenständige Projektstruktur und statische Prüfung mit tools/check_repository.py.
- 29 Python-Dateien syntaktisch geparst; lokale Asset-JavaScript-Syntax geprüft.
- Eigenständige Launcher-Pfade, wiederholbare inhaltsadressierte Datensatzkopien,
  passende Prompt-Schlüssel und npm-Manifest-/Lock-Konsistenz lokal geprüft.
- Die ursprüngliche Prüfung des aktuellen Baums übersah ein Zugangstoken in
  historischen Notebooks. GitHub blockierte die Veröffentlichung korrekt.
  Die Veröffentlichungskopie redigiert bekannte Tokenmuster in allen
  exportierten Inhalten; die unveränderte Historie bleibt nur lokal.
- Erweiterte Prüfung aller erreichbaren Git-Objekte, einschließlich Notebooks,
  auf bekannte Zugangsdatenmuster. Diese Heuristik ist kein vollständiger
  Geheimnis-/Rechte-Audit und prüft keine Token-Gültigkeit.
- Git-Diff-Formatprüfung ohne das bewusst originalgetreu archivierte
  Upstream-README; dessen Markdown-Zeilenumbrüche bleiben erhalten.

## Offen

- Tatsächliche Installation und Versionsauflösung der Python-Abhängigkeiten.
- Start des neuen Backends, vollständige Indexierung und Modellantwort.
- Angular-Paketbereitstellung, Build und tatsächlicher Browserablauf.
- Messung beider GPUs mit Qwen und Embedding-Arbeit; keine VRAM-Pool-Annahme.
- Netzwerkbeobachtung während Vorbereitung und Offline-Laufzeit.
- Rechtsstand, Quellenabdeckung, Zitatvalidität und Qualität deutscher Embeddings.
- Juristische Bewertung realer OpenStatera-Reviewpunkte und gültiger OSCAL-Export.
- Vollständige Lizenzprüfung der tatsächlich weitergegebenen Drittbestandteile.

Die upstream mitgelieferten Annotationsdatensätze enthalten nach statischer
Untersuchung 2/13/0 fehlende Referenzziele in deutschem AI Act, englischem
AI Act und deutschem Data Act. Es wurden keine Ziele erfunden oder Daten
juristisch freigegeben. Einzelheiten in docs/upstream/dataset-inspection-97a24ea9bac7.json.

Python-/Node-Syntaxprüfungen und statische Repository-Kontrollen sind keine
Bestätigung eines erfolgreichen Dienststarts oder rechtlicher Richtigkeit.
