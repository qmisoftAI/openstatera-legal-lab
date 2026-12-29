# Bereinigte Veröffentlichungshistorie

GitHub blockierte den ersten Veröffentlichungsversuch wegen eines GitHub-
Tokens in älteren Versionen von data/data_preprocessing.ipynb. Die Sperre
wurde nicht umgangen. Tokenwerte wurden weder ausgegeben noch verwendet
oder auf Gültigkeit getestet.

Die unveränderte lokale Arbeitskopie openstatera-legal-lab bleibt als Archiv
erhalten und darf mit dieser Historie nicht veröffentlicht werden. Diese
getrennte Kopie openstatera-legal-lab-publish enthält eine redigierte Historie.
Bitte keine ursprünglichen Tags oder Branches aus der Archivkopie in diese
Veröffentlichung importieren und kein git push --mirror ausführen.

history-sanitization.json dokumentiert das Verfahren und Trefferzahlen;
commit-map.json ordnet ursprüngliche zu neuen Commit-IDs zu. Die Daten
enthalten keine Tokenwerte. Ursprüngliche Commit-Signaturen können nicht
auf die umgeschriebenen Objekte übertragen werden. Die Baseline-Referenz und
Apache-Lizenzherkunft sind weiterhin nachvollziehbar.

tools/check_repository.py prüft nun auch alle erreichbaren Git-Objekte auf
bekannte GitHub-Token-/Privatschlüsselmuster. Das ergänzt die GitHub-Sperre,
ersetzt sie aber nicht und garantiert keine Erkennung unbekannter Secrets.
Der jeweilige Tokeninhaber sollte das offengelegte Token widerrufen/ersetzen;
die Historienbereinigung allein macht ein offengelegtes Token nicht ungültig.
