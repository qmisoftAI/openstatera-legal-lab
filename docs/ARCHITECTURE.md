# Architektur

## Datenfluss

Vorbereitete lokale Annotationsdatei → unveränderliche Laufzeitkopie →
Embedding-Index → semantische Suche mit direkten Referenzen → Kontextauswahl →
lokales Qwen → ungeprüftes Rechercheergebnis.

Die originale RTR-Modulstruktur bleibt erkennbar: llm-service mit FastAPI,
Angular-Oberfläche, Annotationstool und Beispieldaten. Die unterstützte eigene
Startkonfiguration ist offline/launch.py. Alte Containerkonfigurationen sind
unter docs/upstream archiviert. Das Annotationstool ist weiterhin mitgeliefert,
aber noch kein geprüfter Bestandteil unseres Offline-Startpfads.

## Trennung

Git enthält Quellcode, Dokumentation und ursprüngliche öffentliche Beispieldaten.
.runtime enthält ausschließlich lokal erzeugte Daten. Kein Zugriff auf die
Datenbank oder private Fallbestände des übergeordneten Legal-Lab-Projekts.

Startvorprüfung bestätigt Paketverfügbarkeit, Loopback-Port sowie installierte
Modellnamen/Digests und Embedding-Fähigkeit. Sie erzeugt keine Embeddings und
bestätigt keine juristische Eignung. Indexnamensräume binden Backend-Code,
Datensatz und Embedding-Digest. Alte Namensräume werden nicht gelöscht.

Fehlende direkte Verweisziele ausgewählter Quellen stoppen die Generierung.
Vorhandene Referenzgraphen können trotzdem rechtlich unvollständig sein.
Byte-Schätzung und Ausgabereserve ersetzen noch keinen passenden Qwen-Tokenizer.

## Weiterentwicklung

Exakte Quellen-/Versions-/Rollenbindung, maschinelle Zitatprüfung und
Kontrollanforderungsprüfung sind zusätzliche Schichten. Sie dürfen nicht
allein durch Ähnlichkeitswerte oder Modellantworten ersetzt werden. Die
OpenStatera-/OSCAL-Anbindung ist geplant und derzeit nicht implementiert.
