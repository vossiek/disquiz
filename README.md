# DisQuiz – das Handelsmarken-Quiz

Parkside, Milsani, BioBio: Welche Eigenmarke gehört zu welcher Kette? Ein Partyspiel für mehrere Spieler oder Teams, die reihum Fragen zu den Handelsmarken deutscher Supermärkte, Discounter und Drogerien beantworten.

## Spielen

`index.html` im Browser öffnen. Das Spiel braucht keinen Server und keine Installation.

## Fragetypen

- **Wo gibt's das?** Zu einer Marke die Kette nennen
- **Was steckt drin?** Zu einer Marke die Produktgruppe nennen
- **Eigenmarke gesucht:** Welche Marke aus Kategorie X gibt es bei Kette Y?
- **Kuckucksei:** Drei Marken sind von derselben Kette, eine nicht
- **Nenne 3:** Drei Marken einer Kategorie nennen, mit Zusatzpunkten für die richtige Kette

**Master-Frage:** Wer beim Start „Master-Runde am Ende“ angehakt lässt, bekommt nach der letzten Runde eine Master-Runde, egal wie viele Runden gespielt werden. Jeder Spieler bekommt eine eigene Unterkategorie (21 Stück, z. B. Toilettenpapier, Zahnpflege, Bier, Windeln, Sonnenschutz, Tierfutter) und ordnet vier Marken vier Ketten zu. Pro richtiger Zuordnung gibt es 1 Punkt, für alle vier richtig 2 Bonuspunkte. Joker gelten hier nicht. Bleiben mit den gewählten Ketten weniger als vier Unterkategorien (oder weniger als Spieler), wird die Master-Frage für alle auf drei Marken und drei Ketten verkürzt, wenn das mehr Auswahl bringt. Reicht es auch dann nicht für alle Spieler, entfällt die Master-Runde. Die Seite merkt sich die zuletzt gespielten Unterkategorien und nimmt beim nächsten Spiel zuerst andere.

Jeder Spieler hat pro Spiel zwei Joker:

- **50:50:** streicht bei einer Frage mit vier Antworten zwei falsche. Bei Nenne 3 gibt es ihn nicht.
- **Frage tauschen:** zieht eine neue Frage. Eine Nenne-3-Frage wird gegen eine andere Nenne-3-Frage getauscht.

Jeder Joker, der bis zum Spielende nicht eingesetzt wurde, bringt einen Bonuspunkt.

**K.-o.-Modus:** Ab 5 Teams lässt sich beim Start der K.-o.-Modus anhaken. Jede Etappe ist ein kleines Spiel mit frischen Punkten und frischen Jokern; vor jeder Etappe legen die Teams die Rundenzahl neu fest. Danach fliegt das letzte Team raus. Liegen hinten mehrere gleichauf, gibt es ein Stechen: Die Punktgleichen bekommen reihum je eine Frage, bis einer allein hinten liegt (nach fünf Durchgängen entscheidet das Los). Die letzten zwei spielen das Finale: eine Etappe und am Ende je eine Master-Frage; bei Gleichstand wieder ein Stechen.

Keine Frage kommt in einem Spiel doppelt vor. Nenne 3 gibt es nur für Kategorien mit mindestens 8 Marken von mindestens 3 Ketten. Marken mit Kettennamen (Rewe Bio, K-Bio Organic, dmBio) sind bei den Auswahlfragen ausgeschlossen. Bei Nenne 3 zählen sie als Antwort, bringen aber nur den Markenpunkt, keinen Kettenpunkt. Ist eine Runde eine Nenne-3-Runde, bekommt jeder Spieler eine eigene Nenne-3-Frage.

## Datenbank

`marken.json` enthält 691 Marken: 344 von 14 deutschen Ketten, dazu Länderdaten für Österreich, die Schweiz, Spanien, Benelux, Frankreich, Dänemark, Norwegen, Schweden, Finnland, Portugal, Polen, Tschechien, Italien, Großbritannien, Irland, das Baltikum, Ungarn, die Slowakei, Slowenien, Kroatien, Griechenland, Bulgarien, Rumänien, Serbien und die Türkei (Felder `at`, `ch`, `es`, `nl`, `be`, `lu`, `fr`, `dk`, `no`, `se`, `fi`, `pt`, `pl`, `cz`, `it`, `uk`, `ie`, `balt`, `hu`, `sk`, `si`, `hr`, `gr`, `bg`, `ro`, `rs`, `tr` = dort erhältlich, `w` = noch prüfen; `nur` = gibt es nur in diesem Land; Ketten, die es nur dort gibt, in `laender.<land>.ketten`). Die deutschen Marken stammen von 14 Ketten (Aldi, Lidl, Netto, Penny, Rewe, Edeka, Kaufland, dm, Rossmann, Müller, Norma, Netto Scottie, famila Nordost, Combi / famila Nordwest), Stand Dezember 2026. „Netto“ ist Netto Marken-Discount (Edeka), „Netto Scottie“ der Netto mit dem Hund (Salling Group). famila Nordost gehört zu Bartels-Langness, famila Nordwest und Combi zu Bünting und teilen sich deren Marken. Norma, Netto Scottie, famila Nordost und Combi / famila Nordwest sind nur regional verbreitet und deshalb beim Spielstart nicht vorausgewählt.

| Feld | Bedeutung |
|---|---|
| `name` | Markenname |
| `kette` | Handelskette |
| `kat` | Oberkategorie |
| `seg` | Segment (optional): Preiseinstieg, Premium |
| `sub` | Unterkategorie für die Master-Frage (optional), z. B. Toilettenpapier |
| `notiz` | Zusatzinfo oder Fun-Fact (optional) |
| `quelle` | `o` = offizielle Seite der Kette, `p` = Fachpresse oder Preisportal, `k` = kaufDA-Liste von 2022 |

Die Daten sind in `index.html` eingebettet. Nach einer Änderung an `marken.json` müssen sie dort ersetzt werden, in der Zeile `const DB=…`.

Markennamen sind Eigentum der jeweiligen Handelsunternehmen.

## Frühere Ausgaben /solo und /sanse

Die Solo-Ausgabe und die Spanien-Ausgabe gibt es nicht mehr. Allein spielt man auf der Hauptseite ohne Konto, Mitspieler aus Spanien wählen dort die 🇪🇸-Flagge. Die Ordner sind entfernt: Suchmaschinen bekommen unter /solo/ und /sanse/ einen echten 404. Besucher mit alten oder geteilten Links leitet `404.html` per Skript auf die Hauptseite weiter. Der Branch `spanien` bleibt als Archiv stehen.

## Login für die Party-Version

Die Party-Version kann hinter eine Anmeldung per E-Mail-Link gelegt werden (Supabase Auth, kein Passwort). Allein und zu zweit spielt man immer ohne Konto. Solange `AUTH.url` und `AUTH.key` in `index.html` leer sind, ist der Login aus.

Einrichten:

1. Supabase-Projekt in einer EU-Region anlegen (z. B. Frankfurt).
2. Authentication → URL Configuration: Site URL `https://disquiz.com`, unter Redirect URLs `https://disquiz.com/**` eintragen (deckt auch /beta und /stats ab).
3. Authentication → Emails → SMTP Settings: eigenen Mailversand hinterlegen (z. B. Resend oder Brevo). Der eingebaute Versand von Supabase ist nur zum Testen gedacht und stark begrenzt.
4. Die Vorlage „Magic Link“ auf Deutsch anpassen.
5. Project URL und den öffentlichen Schlüssel (anon bzw. publishable, **nie** `service_role`) sowie die Adresse der Datenschutzerklärung in `AUTH` eintragen, danach `python3 build.py`.

Die Einwilligung für Werbung ist ein freiwilliges, nicht vorausgewähltes Häkchen. Sie wird mit Zeitpunkt und Textversion (`CONSENT_V`) am Konto gespeichert und lässt sich oben rechts im Kopf der Seite ein- und ausschalten. Wer eingewilligt und seine Adresse bestätigt hat, zeigt diese Abfrage im SQL-Editor von Supabase:

```sql
select email, raw_user_meta_data->>'marketing_at' as eingewilligt_am, raw_user_meta_data->>'marketing_text' as textversion
from auth.users
where email_confirmed_at is not null and (raw_user_meta_data->>'marketing')::boolean;
```

Die Sperre läuft im Browser und hält niemanden auf, der den Quelltext liest. Sie dient dem Sammeln von Anmeldungen, nicht dem Schutz von Inhalten.

## Testseite /beta

`/beta` wird von `build.py` aus `index.html` erzeugt und hat den Login (`AUTH`) eingeschaltet, der auf der Hauptseite noch aus ist.

## Kommentare und erfundene Marken

Nach jeder Antwort steht ein frecher Kommentar (`QUIPS`). Dazu streut das Spiel ausgedachte Markennamen ein (`FAKES`, Schalter `SHOCK`): im Fragetyp „Echt oder erfunden?“ (drei echte Marken, eine ausgedachte), als passende falsche Antwort bei „Eigenmarke gesucht“, als Kuckucksei und bei „Wo gibt’s das?“, wo die vierte Antwort immer „Gibt es gar nicht“ lautet. Spieler mit einer Auslandsflagge bekommen eigene, landestypisch klingende Erfundene (`FAKES_ES` usw.).

## Suchmaschinen: IndexNow, 404, llms.txt

Nach jedem Pages-Build meldet `.github/workflows/indexnow.yml` neue, geänderte und gelöschte Seiten an IndexNow (Bing, Yandex, Seznam, Naver; Google nimmt nicht teil). Verglichen wird mit dem vorigen Pages-Build. Gemeldet werden die Startseite, `neu/`, `hilfe/`, `marken/`, `quellen/`, `impressum/`, `datenschutz/` und `llms.txt`, nicht `beta/`, `stats/` und `404.html`. Der Schlüssel steht in `9bd07e2098d7a5d895bc751c0cf07fb0.txt` im Hauptordner und im Workflow; die Datei muss bleiben. Von Hand gestartet (Actions → IndexNow → Run workflow) meldet der Workflow alle öffentlichen Seiten. Ob es ankommt, zeigen die Bing Webmaster Tools unter IndexNow.

`404.html` liefert GitHub Pages bei jeder fehlenden Adresse mit Status 404 aus. Sie leitet alte Links auf /solo/ und /sanse/ zur Hauptseite und korrigiert Groß-/Kleinschreibung bei den Unterseiten. `llms.txt` beschreibt das Spiel für KI-Suchdienste; die Zahlen darin setzt `build.py`.

`/hilfe/` erklärt Spielablauf und Regeln. Jede öffentliche Seite hat unten den Block „Hilfe & mehr“ mit passenden Links. Welche Links wo stehen, legt die Tabelle `HILFE` in `build.py` fest; eingesetzt wird zwischen `<!-- hilfe -->` und `<!-- /hilfe -->`. Ändern: Tabelle anpassen, `python3 build.py`.

`/neu/` sammelt Neuigkeiten als kurze Artikel, jeweils mit Links auf Hilfe, Eigenmarken-Liste und Spiel (`?ref=neu`) und auf die Beiträge in den sozialen Netzwerken (nur als Link, nicht eingebettet, damit keine Skripte von Meta oder LinkedIn geladen werden). Neuer Artikel: oben als `<article>` einfügen.

## Nutzungszahlen, Impressum und Datenschutz

Die Spielseiten zählen anonym Besuche, Spielstarts und beendete Spiele (Funktion `track` in `index.html`). Gespeichert werden nur die Ausgabe, die gewählten Einstellungen, die Sprache der Seite sowie wie viele Spieler oder Teams aus welchem Land und mit welcher Fragesprache spielen (`gameInfo`: `l`, `lg`, `ui`), keine Cookies, keine Kennung, keine Namen. Dazu setzt ein Trigger in der Datenbank das Land der IP-Adresse (`cc`, aus der Cloudflare-Kopfzeile `cf-ipcountry`), die IP selbst wird nicht gespeichert. Ob Supabase das Land durchreicht, zeigt `rpc/dq_ipcountry` (liefert das Land der eigenen Anfrage). /stats zeigt daraus die Herkunft der Spielstarts und die letzten 20 Spiele. Mit „Do Not Track“ im Browser wird nichts gesendet, ebenso außerhalb von disquiz.com.

- Einrichtung: `supabase/metrics.sql` im SQL-Editor von Supabase ausführen und die eigene Adresse in `dq_admins` eintragen. Nach Änderungen an der Datei erneut komplett ausführen, alles ist wiederholbar.
- Das Dashboard zeigt auch die Registrierungen (Funktion `dq_users`, liest `auth.users`, nur für `dq_admins`).
- Dashboard: `/stats/` (Anmeldung per E-Mail-Link, nur für Adressen aus `dq_admins`). `/stats/?demo` zeigt Beispieldaten.
- `/impressum/` und `/datenschutz/` sind im Fuß jeder Spielseite verlinkt.


## Marken in zwei Ketten

Manche Marken stehen bei zwei Ketten desselben Konzerns im Regal (Lidl und Kaufland, Rewe und Penny, Edeka und Netto). Sie tragen in `marken.json` das Feld `auch`, z. B. Booster: `"kette":"Edeka","auch":["Netto"]`. Bei „Wo gibt’s das?“ ist dann das Paar die richtige Antwort („Edeka / Netto“), daneben stehen die anderen Paare. In den übrigen Fragetypen gilt eine solche Marke bei beiden Ketten als vorhanden.

## Eigenmarke oder Herstellermarke?

Ein eigener Fragetyp zeigt drei Eigenmarken und eine Herstellermarke, die man im Regal leicht für eine Eigenmarke hält (JUMA, acao, FOQUS, Wostok, Hülsenreich …). Bewusst nur wenig bekannte Marken. Die Liste `HERST` steht in `index.html`, mit Kategorie und, wo bekannt, dem Hersteller. Je Team kommt der Typ höchstens einmal je sechs Fragen. Für `#sanse`-Teams ist er abgeschaltet, weil die Liste deutsche Marken enthält.

## Länder

Mit `const LAENDER=true;` (Hauptseite und /beta) trägt jeder Spieler und jedes Team im Kopf eine Flagge: 🇩🇪, 🇦🇹, 🇨🇭, 🇪🇸, 🇳🇱, 🇧🇪, 🇱🇺, 🇫🇷, 🇩🇰, 🇳🇴, 🇸🇪, 🇫🇮, 🇵🇹, 🇵🇱, 🇨🇿, 🇮🇹, 🏴󠁧󠁢󠁥󠁮󠁧󠁿, 🏴󠁧󠁢󠁳󠁣󠁴󠁿, 🏴󠁧󠁢󠁷󠁬󠁳󠁿, 🇮🇪, 🇪🇪, 🇱🇻, 🇱🇹, 🇭🇺, 🇸🇰, 🇸🇮, 🇭🇷, 🇬🇷, 🇧🇬, 🇷🇴, 🇷🇸 oder 🇹🇷. Land und Fragensprache stellt man je Spieler in der Karte „Neues Spiel“ ein. Wer eine ausländische Flagge trägt, bekommt Fragen zu Marken, die es dort gibt:

- 🇦🇹 Hofer, Billa, Spar, Penny, BIPA, MPreis sowie Lidl und dm Österreich
- 🇨🇭 Migros, Coop, Denner, Spar, Volg sowie Lidl und Aldi Suisse
- 🇪🇸 Eroski, Mercadona, BM, Carrefour, Dia, Alcampo sowie Lidl und Aldi Spanien
- 🇳🇱 Albert Heijn, Jumbo, PLUS, Dirk, Hoogvliet, Kruidvat, Etos sowie Lidl (Lidl-Marken für Benelux noch ungeprüft übernommen)
- 🇧🇪 Colruyt, Delhaize, Carrefour, Albert Heijn, Jumbo, Kruidvat sowie Lidl
- 🇫🇷 E.Leclerc, Carrefour, Auchan, Intermarché, Système U, Monoprix sowie Lidl (Lidl-Marken für Frankreich noch ungeprüft übernommen)
- 🇩🇰 føtex (Salling-Marken, auch Bilka), Netto (als „Netto Scottie“, dieselbe Kette), SuperBrugsen (Coop, auch Kvickly und Coop 365) sowie Lidl
- 🇳🇴 Kiwi, Meny und Joker (NorgesGruppen-Marken, auch bei Spar), REMA 1000, Coop Extra; Lidl gibt es in Norwegen nicht
- 🇸🇪 ICA, Willys und Hemköp (Axfood), Coop sowie Lidl
- 🇫🇮 K-Citymarket und K-Supermarket (Kesko), Prisma und S-market (S-Gruppe) sowie Lidl
- 🇵🇹 Continente, Pingo Doce, Auchan sowie Lidl
- 🇵🇱 Biedronka, Żabka, Kaufland, Carrefour sowie Lidl
- 🇨🇿 Albert, Billa, Penny, Kaufland, Tesco, Globus sowie Lidl
- 🇮🇹 Conad, Coop, Esselunga, Carrefour sowie Lidl
- 🏴󠁧󠁢󠁥󠁮󠁧󠁿 🏴󠁧󠁢󠁳󠁣󠁴󠁿 🏴󠁧󠁢󠁷󠁬󠁳󠁿 England, Schottland und Wales teilen sich das Feld `uk` (Zuordnung in `FELD`): Tesco, Sainsbury's, Asda, Morrisons, Co-op, Waitrose, M&S, Aldi und Lidl
- 🇮🇪 Dunnes Stores, SuperValu, Tesco, Aldi und Lidl
- 🇪🇪 🇱🇻 🇱🇹 Estland, Lettland und Litauen teilen sich das Feld `balt`: Rimi, Maxima, Prisma sowie Lidl
- 🇭🇺 Spar, Tesco, Auchan, Aldi, dm, Rossmann, Müller sowie Lidl
- 🇸🇰 Kaufland, Tesco, Billa, Coop Jednota, dm sowie Lidl
- 🇸🇮 Mercator, Hofer, Spar, Konzum (K Plus), dm, Müller sowie Lidl
- 🇭🇷 Konzum, Kaufland, Spar, dm, Müller sowie Lidl
- 🇬🇷 AB Vassilopoulos, Sklavenitis, Masoutis, My Market sowie Lidl
- 🇧🇬 Kaufland, Billa, dm sowie Lidl
- 🇷🇴 Mega Image, Profi, Kaufland, Carrefour, Auchan, dm sowie Lidl
- 🇷🇸 Idea (K Plus), dm sowie Lidl (nur 3 Ketten)
- 🇹🇷 BİM, ŞOK, Migros (Migros Türkei, nicht die Schweizer Migros), Rossmann; Lidl gibt es in der Türkei nicht
- Jedes neue Land hat seine Landessprache als voreingestellte Fragensprache (Serbisch in lateinischer Schrift). Die Übersetzungen sind maschinell erstellt und noch nicht von Muttersprachlern geprüft.
- 🇱🇺 Cactus, Delhaize sowie Lidl (nur 3 Ketten, deshalb gilt dort „alle vorhandenen“ statt mindestens 4)

Unter „Bei diesen Ketten kaufst du ein“ gibt es eine Auswahl je Land, das jemand am Tisch trägt, mindestens 4 Ketten pro Land. MPreis ist als regionale Kette vorab nicht angehakt. 🇩🇪 spielt wie bisher mit den gewählten deutschen Ketten. Das ersetzt mittelfristig die Spanien-Ausgabe /sanse mit dem Namens-Tag #sanse. Ohne den Schalter filtert die Seite ausländische Ketten und `nur`-Marken heraus und verhält sich wie vorher.

Sprachen: Deutsch, Español, Français, Italiano, Nederlands, Dansk, Norsk, Svenska, Suomi, Português, Polski, Čeština, Eesti, Latviešu, Lietuvių, Magyar, Slovenčina, Slovenščina, Hrvatski, Srpski (lateinisch), Ελληνικά, Български, Română, Türkçe, English. Oben im Kopf wählt man mit 🌐 die Sprache der Bedienung (gemerkt als dq-ui; beim ersten Besuch die erste bekannte Browsersprache, sonst Deutsch). Fragen und Antworten stehen immer auch in dieser Spielsprache auf der Karte, damit die Spielleitung bewerten kann. In der Karte „Neues Spiel“ stellt man je Spieler oder Team die Sprache der Fragen ein, für gemischte Teams auch eine zweite. Alle Übersetzungen stehen in `LANG` in index.html: Deutsch ist die Quelle, `t('Deutscher Text')` holt die Übersetzung, was fehlt, erscheint deutsch. Eine neue Sprache ist ein neuer Eintrag in `LANG` mit `name` (in der eigenen Sprache) und `code`, dazu nach Bedarf `ui` (Bedienung, Schlüssel = deutscher Text), `kat`, `sub`, `land`, `kind`, `card` (Fragekarten mit Platzhaltern) und `quips` (Sprüche). Markendatenbank, Quellen, Impressum, Datenschutz, Notizen zu Marken und die Anmeldemail von Supabase bleiben deutsch.

Sprache der Fragen: Neben der Flagge trägt jeder Chip ein Sprachfeld (DE, ES, DE+ES). Die Fragekarte erscheint in der Sprache des Teams, bei DE+ES zweisprachig untereinander. Übersetzt sind Fragen, Kategorien, Sprüche, Auflösungen und Joker. Marken- und Kettennamen bleiben, Notizen zu Marken gibt es nur auf Deutsch, Spielstart und Kassensturz bleiben deutsch. Die Lückensilbe spielt mit deutschen Wortwitzen.

Quellen Österreich: billa.at (Eigenmarken), spar.at/eigenmarken, penny.at/sortiment/meine-marken, mpreis.at/vielfalt/unsere-marken, dm.at/marken, lidl.at, Tourismusseite und Pressemitteilung zu BIPA, Wikipedia (Hofer), news.at und 5min.at. Schweiz: volg.ch/sortiment/volg-eigenmarken, Horizont (Spar Schweiz), report.coop.ch (Nachhaltigkeitsbericht 2025), Wikipedia (Migros, Coop, Denner, Aldi Suisse), migros.ch, lidl.ch.

## Hinweise von Spielern

Unter jeder aufgelösten Frage steht „Stimmt hier was nicht?“. Spieler wählen einen Grund (Antwort falsch, Frage irreführend, keine Eigenmarke, gibt es dort nicht mehr, etwas anderes) und können einen Text dazuschreiben. Im Fuß und in der Markendatenbank führt „Eigenmarke melden“ zu einem Formular für fehlende, neue oder verschwundene Marken. Beides geht anonym mit der Frage und den Antworten, aber ohne Spielernamen, in die Tabelle `dq_feedback`.

- Einrichtung: `supabase/feedback.sql` einmal im SQL-Editor von Supabase ausführen (nach `metrics.sql`).
- Lesen: `/stats/`, Abschnitt „Hinweise“, offene zuerst, mit „Erledigt“ zum Abhaken. `/stats/?demo` zeigt zwei Beispiele.
- Korrekturen trägt man in `marken.json` ein, danach `python3 build.py`.
