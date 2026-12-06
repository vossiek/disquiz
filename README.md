# DisQuiz – das Handelsmarken-Quiz

Parkside, Milsani, BioBio: Welche Eigenmarke gehört zu welcher Kette? Ein Partyspiel für mehrere Spieler oder Teams, die reihum Fragen zu den Handelsmarken deutscher Supermärkte, Discounter und Drogerien beantworten.

> **Branch `spanien`:** Ausgabe für gemischte Runden mit Mitspielern aus Deutschland und Spanien. Wer in Spanien lebt, hängt beim Spielstart `#sanse` an seinen Namen (z. B. „Enrico #sanse“; auch `#es` oder `#spanien`). Dieses Team bekommt nur Fragen zu Marken, die es in Spanien gibt (Feld `es` in `marken.json`, derzeit 99 Marken): die 42 Lidl- und Aldi-Marken, die es in beiden Ländern gibt, 6 Lidl- und Aldi-Marken nur aus Spanien (Feld `nurEs`) und 51 Marken der spanischen Ketten Eroski, Mercadona, BM, Carrefour, Dia und Alcampo (Liste `ketten_es`). Bei Nenne 3 bekommt es drei große Gruppen statt Kategorien, in der Master-Runde Bier, Kosmetik oder ein „Spanien-Spezial“. Alle anderen Teams spielen wie auf `main` und bekommen keine spanischen Marken oder Ketten zu sehen.

## Spielen

`index.html` im Browser öffnen. Das Spiel braucht keinen Server und keine Installation.

## Fragetypen

- **Wo gibt's das?** Zu einer Marke die Kette nennen
- **Was steckt drin?** Zu einer Marke die Produktgruppe nennen
- **Eigenmarke gesucht:** Welche Marke aus Kategorie X gibt es bei Kette Y?
- **Kuckucksei:** Drei Marken sind von derselben Kette, eine nicht
- **Nenne 3:** Drei Marken einer Kategorie nennen, mit Zusatzpunkten für die richtige Kette

**Master-Frage:** Wer beim Start „Master-Runde am Ende“ angehakt lässt, bekommt nach der letzten Runde eine Master-Runde, egal wie viele Runden gespielt werden. Jeder Spieler bekommt eine eigene Unterkategorie (z. B. Toilettenpapier, Zahnpflege, Bier) und ordnet vier Marken vier Ketten zu. Pro richtiger Zuordnung gibt es 1 Punkt, für alle vier richtig 2 Bonuspunkte. Joker gelten hier nicht. Gibt es für die gewählten Ketten nicht genug Unterkategorien für alle Spieler, entfällt die Master-Runde.

Jeder Spieler hat pro Spiel zwei Joker:

- **50:50:** streicht bei einer Frage mit vier Antworten zwei falsche. Bei Nenne 3 gibt es ihn nicht.
- **Frage tauschen:** zieht eine neue Frage. Eine Nenne-3-Frage wird gegen eine andere Nenne-3-Frage getauscht.

Jeder Joker, der bis zum Spielende nicht eingesetzt wurde, bringt einen Bonuspunkt.

Keine Frage kommt in einem Spiel doppelt vor. Nenne 3 gibt es nur für Kategorien mit mindestens 8 Marken von mindestens 3 Ketten. Marken mit Kettennamen (Rewe Bio, K-Bio Organic, dmBio) sind bei den Auswahlfragen ausgeschlossen. Bei Nenne 3 zählen sie als Antwort, bringen aber nur den Markenpunkt, keinen Kettenpunkt. Ist eine Runde eine Nenne-3-Runde, bekommt jeder Spieler eine eigene Nenne-3-Frage.

## Datenbank

`marken.json` enthält 325 Marken von 14 Ketten (Aldi, Lidl, Netto, Penny, Rewe, Edeka, Kaufland, dm, Rossmann, Müller, Norma, Netto Scottie, famila Nordost, Combi / famila Nordwest), Stand Dezember 2026. „Netto“ ist Netto Marken-Discount (Edeka), „Netto Scottie“ der Netto mit dem Hund (Salling Group). famila Nordost gehört zu Bartels-Langness, famila Nordwest und Combi zu Bünting und teilen sich deren Marken. Norma, Netto Scottie, famila Nordost und Combi / famila Nordwest sind nur regional verbreitet und deshalb beim Spielstart nicht vorausgewählt.

| Feld | Bedeutung |
|---|---|
| `name` | Markenname |
| `kette` | Handelskette |
| `kat` | Oberkategorie |
| `seg` | Segment (optional): Preiseinstieg, Premium |
| `es` | In Spanien erhältlich: `o` = laut Seite der Kette, `p` = laut Portal |
| `nurEs` | Marke einer deutschen Kette, die es nur in Spanien gibt |
| `sub` | Unterkategorie für die Master-Frage (optional), z. B. Toilettenpapier |
| `notiz` | Zusatzinfo oder Fun-Fact (optional) |
| `quelle` | `o` = offizielle Seite der Kette, `p` = Fachpresse oder Preisportal, `k` = kaufDA-Liste von 2022 |

Die Daten sind in `index.html` eingebettet. Nach einer Änderung an `marken.json` müssen sie dort ersetzt werden, in der Zeile `const DB=…`.

Markennamen sind Eigentum der jeweiligen Handelsunternehmen.
