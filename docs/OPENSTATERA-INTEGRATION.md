# OpenStatera: Machbarkeit rechtlicher Kontrollprüfungen

Stand: 29. Dezember 2026. Architektur-/Machbarkeitseinschätzung, keine
abgeschlossene rechtliche Prüfung von OpenStatera-Kontrollen.

## Prüfgrundlage und Grenze

Die [Website](https://openstatera.org/) bezeichnet den EU-AI-Act-Pack und den
China-Kennzeichnungs-Pack als noch zu prüfen und beschreibt eine OSCAL-basierte
Architektur mit lokalen Modellen. Die verlinkten GitHub-Seiten von
qmisoftAI/OpenStatera einschließlich Issues waren über den Recherchezugang
nicht erreichbar. Einzelne Kontrolltexte, Issues, Schemas und die tatsächliche
Importimplementierung wurden deshalb nicht geprüft. Die nachfolgenden Schritte
sind Vorschläge, keine behaupteten bestehenden Funktionen.

## Ergebnis

Ja: Legal Reasoning Lab kann zu einem lokalen Prüfwerkzeug für die Übersetzung
von Rechtstexten in Kontrollanforderungen ausgebaut werden. OpenStatera führt
anschließend die unabhängig geprüften Kontrollen und ihre technischen
Nachweise. Die Verbindung soll über versionierte Prüfartefakte erfolgen;
kein automatischer Wechsel vom Modellvorschlag zur wirksamen Agentenfreigabe.

## Unterstützte und notwendige Prüfarten

| Prüfart | Automatisierbarer Beitrag | Verbleibende Grenze |
| --- | --- | --- |
| Formale Packprüfung | Pflichtfelder, IDs, Referenzen, Schema und Sprachvarianten prüfen | OpenStatera-Profil und Schema müssen zuerst vorliegen |
| Quellenbindung | Kontroll-ID auf amtliche Fundstelle, Fassung, Sprache und exaktes Zitat abbilden | Ein passendes Zitat beweist noch keine richtige Auslegung |
| Adressaten und Geltung | Rollen, territoriale Bedingungen, Stichtag, Ausnahmen und Übergangsregeln getrennt vergleichen | Materielle Anwendbarkeit verlangt Fakten und rechtliche Bewertung |
| Inhaltlicher Vergleich | Zusätzliche, ausgelassene oder abgeschwächte Aussagen als begründete Befunde vorschlagen | Erforderliche Rechtsquellen können in der Sammlung fehlen |
| Recht versus Richtlinie | Gesetzliche Pflicht, freiwillige Maßnahme, Leitlinie und eigene Organisationsregel kennzeichnen | Kein Modell darf eine Organisationsregel selbst zur gesetzlichen Pflicht erklären |
| Änderungsauswirkung | Bei neuer Quellenversion betroffene Kontrollen und Wiederprüfbedarf markieren | Neue Rechtsauffassungen sind nicht bloß Textänderungen |
| Übersetzungsprüfung | Widersprüche zwischen Kontrollfassungen und Originalquelle markieren | Besonders chinesische Fachbegriffe brauchen fachkundige Sprach-/Rechtsprüfung |
| Umsetzungskontrolle | Vorgaben mit vorhandenen technischen Nachweisen vergleichen | Testbestanden und Auditprotokoll bedeuten keine umfassende Rechtmäßigkeit |

Ein gemeinsames organisationsweites Control kann mehrere Rechtsordnungen
bedienen. Seine rechtlichen Begründungen, Anwendungsbedingungen und
Abweichungen müssen dennoch pro Rechtsordnung nachvollziehbar bleiben.

## Zielablauf

1. Einen unveränderlichen OpenStatera-Pack-Snapshot mit Commit, Dateihash,
   OSCAL-Version und Kontroll-IDs übernehmen. Private Fälle sind dafür nicht
   erforderlich; Zugriff auf private Repository-Inhalte wäre separat zu klären.
2. Benötigte amtliche Quellen in der kontrollierten Erwerbsphase bereitstellen
   oder offline importieren. Pack-Rechtsstand, Originalrecht, Änderungen,
   Entwürfe und Anwendungszeitpunkte getrennt abbilden. Offline-Laufzeit
   verwendet nur die daraus entstandene lokale Sammlung.
3. Für jede Kontrolle eine Prüfaufgabe mit Rolle, System, Datum, Behauptungen,
   Quellzuordnungen und erwarteten Nachweisen bilden. Fehlende Voraussetzungen
   sichtbar halten statt Jurisdiktion oder Rolle aus dem Text zu erraten.
4. Lokale Suche und Qwen erzeugen Fundstellen, Gegenargumente und mögliche
   Abweichungen. Deterministische Prüfungen kontrollieren IDs, Versionen,
   Hashes und exakte Zitate. Fachliche Interpretation bleibt gesondert.
5. Bericht erstellen: Gesamtzahl, technisch geprüfte Punkte, Abweichungen,
   fehlende Quellen und offene juristische Freigaben; Details mit Kontroll-ID,
   Rechtsfassung, Zitaten, Begründung und Änderungsentwurf. Unveränderte Details
   dürfen eingeklappt sein, Abweichungen bleiben sichtbar.
6. Nur ausdrücklich geprüfte Änderungen übernehmen. Ein neues Pack oder eine
   relevante Quelländerung macht betroffene Bewertungen wieder prüfbedürftig.
   Keine automatische Issue-Veröffentlichung oder Änderung der Website.

## Austauschformat

Zunächst ein eigenes nachvollziehbares JSON-Prüfartefakt plus lesbarer Bericht.
Danach ein Adapter zum tatsächlich verwendeten OpenStatera-OSCAL-Profil.
Das [NIST Assessment Results Modell](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-results/)
unterstützt Beobachtungen, Belege und Befunde im Kontext eines Assessment Plans.
Ein Export muss dieses Modell und das konkrete Verbraucherprofil erfüllen;
ein beliebiges JSON mit einem Statusfeld ist noch kein gültiger OSCAL-Bericht.
Automatische Prüfungen und menschliche Entscheidungen müssen als unterschiedliche
Herkunft/Methoden erkennbar bleiben. Ob der bestehende OpenStatera-Importer diese
rechtlichen Prüfartefakte annimmt, ist erst am Code zu prüfen.

## Fehlende Bausteine und sinnvoller Pilot

Aktuell fehlen OSCAL-Pack-Import/-Export, Anspruch-zu-Control-Zuordnung,
vollständige versionierte Rechtsverweise und ein unabhängig bewerteter
Prüfkatalog. Auch die RTR-Laufzeit ist noch nicht gestartet: lokale Modelle
sind auf dem Benutzerrechner bestätigt, Python-Pakete fehlen; der autorisierte
Download scheiterte aus der Werkzeugumgebung an DNS. Ein --setup-Aufruf ist
vorbereitet, aber dessen erfolgreiche Ausführung ist nicht nachgewiesen.

Der nächste Pilot sollte fünf konkrete offene EU-AI-Act-Reviewpunkte aus dem
Repository übernehmen. Auswahl: Rollenabgrenzung, Ausnahme, zeitliche Geltung,
Nachweisanforderung und eine unzureichend belegte Kontrolle. Ein fachkundiger
Reviewer legt erwartete Befunde fest. Wir messen gefundene/übersehene
Abweichungen, falsche Fundstellen und unbegründete Entwarnungen. Keine
automatische Freigabe aller 55 Kontrollen und kein Zuverlässigkeitsprozentsatz
ohne diese Prüfung. China und länderübergreifende Gleichsetzungen folgen erst
mit entsprechenden Quellen und unabhängiger Sprach-/Rechtsprüfung.
