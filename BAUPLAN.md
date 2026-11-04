# Bauplan Demo 1 – Posteingangs-Assistent

Nov 4, 2026 · @FvC

> Wortgetreue Übertragung des PDFs „Bauplan Demo 1 – Posteingangs-Assistent“ (8 Seiten) nach Markdown.
> Später abgestimmte Änderungen stehen gesammelt im Abschnitt [Ergänzungen](#ergänzungen-nach-abstimmung-nicht-im-original-pdf) am Ende.

## Kurzantwort: Claude Code + GitHub reicht fast

Für die Demo reichen Claude Code und ein GitHub-Repo als Kern. Du brauchst nur drei Ergänzungen, alle kostenlos oder im Cent-Bereich. n8n oder Make brauchst du jetzt nicht; die werden erst beim echten Pilot interessant, wenn ein Outlook-Postfach angebunden wird.

| Werkzeug | Wofür | Kosten |
|---|---|---|
| Claude Code | schreibt mit dir den Code | in deinem Claude-Pro/Max-Abo enthalten |
| GitHub-Repo | Code und Versionen | kostenlos |
| **Claude-API-Schlüssel** (Claude Console) | damit deine App selbst die KI aufruft | nach Verbrauch, eigenes Guthaben |
| **Streamlit** (Python) | einfache Weboberfläche für die Demo | kostenlos |
| **Streamlit Community Cloud** | Demo als Link teilen, direkt aus GitHub | kostenlose Stufe |

**Wichtig, damit es keine Überraschungen gibt:** Das Abo und die API sind getrennte Abrechnungen. Dein Abo deckt Claude Code, aber nicht die KI-Aufrufe deiner eigenen App; dafür brauchst du API-Guthaben (Fakt, [Claude Support](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-max-plan)). Und: Ist die Umgebungsvariable `ANTHROPIC_API_KEY` in deinem System gesetzt, nutzt auch Claude Code diesen Schlüssel und rechnet über die API ab statt über dein Abo (Fakt, [Claude Support](https://support.claude.com/en/articles/11145838)). Deshalb legst du den Schlüssel nur in eine `.env`-Datei im Projekt, nicht global in dein Terminal.

**Gerätefrage:** Am einfachsten ist ein Laptop mit Python. Arbeitest du nur am iPad, geht Claude Code im Web mit dem GitHub-Repo; die App testest du dann direkt über Streamlit Community Cloud.

## Zielbild: Was das 60-Sekunden-Video zeigt

Eine Verwaltung soll in einer Minute sehen: Volles Postfach rein, sortierte Liste mit fertigen Antwortentwürfen raus, Notfall sofort rot.

1. **Startbild:** ein fiktives Sammelpostfach „Hausverwaltung Muster GmbH“ mit 20 ungelesenen Mieter-Mails.
2. **Klick auf „Posteingang verarbeiten“:** In wenigen Sekunden füllt sich eine Tabelle mit Kategorie, Dringlichkeit, Objekt und einer Zusammenfassung in einem Satz.
3. **Notfall oben:** Die Mail über den Wasserschaden steht ganz oben, rot markiert, mit dem Hinweis „sofort an Notdienst“.
4. **Detailansicht:** Klick auf eine Lärmbeschwerde → Antwortentwurf in höflichem Sie, mit Verweis auf den passenden Punkt der Hausordnung, und Buttons „Freigeben“ und „Bearbeiten“.
5. **Schlussbild:** eine Kennzahl wie „20 Mails in 40 Sekunden vorsortiert, 14 Antwortentwürfe bereit“, gemessen und nicht geschätzt.

Was die Demo bewusst **nicht** tut: Sie verschickt nichts selbst. Jede Antwort gibt ein Mensch frei. Genau das beruhigt eine Verwaltung, die Angst vor falschen Auskünften hat.

## Aufbau: Datenfluss, Repo, Kategorien

Zwei KI-Aufrufe pro Mail und eine feste Notfall-Regel als Sicherheitsnetz. Mehr braucht die Demo nicht.

**Datenfluss:**

1. **Einlesen:** 20 Mails aus `data/mails.json`. Jede Mail hat zusätzlich die *erwartete* Kategorie und Dringlichkeit, damit du später messen kannst.
2. **Klassifizieren (KI-Aufruf 1):** Die KI liefert ein festes JSON-Format zurück: Kategorie, Dringlichkeit, Objekt, Ein-Satz-Zusammenfassung, Notfall ja/nein, Antwort nötig ja/nein. Dafür nutzt du die Funktion *Structured Outputs* der API, die gültiges JSON nach deinem Schema garantiert (Fakt, [Claude Docs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)).
3. **Notfall-Regel:** Zusätzlich prüft ein einfacher Schlüsselwort-Check (Wasser läuft, Gas, Brand, Lift steckt). Schlägt die Regel **oder** die KI an, gilt die Mail als Notfall. So rutscht kein Notfall durch, weil die KI sich einmal irrt.
4. **Antwortentwurf (KI-Aufruf 2):** nur für Standardanliegen, mit Hausordnung und FAQ als Kontext. Ausgabe: Entwurf plus die Stelle, auf die er sich stützt.
5. **Anzeigen:** Ergebnisse in `results.json`, die Streamlit-App zeigt sie an.
6. **Messen:** `eval.py` vergleicht die Ergebnisse mit den erwarteten Werten.

**Repo-Struktur:**

```
posteingang-demo/
├── app.py              # Streamlit-Oberfläche
├── pipeline/
│   ├── classify.py     # KI-Aufruf 1
│   ├── rules.py        # Notfall-Schlüsselwörter
│   └── draft.py        # KI-Aufruf 2
├── prompts/
│   ├── classify.md
│   └── draft.md
├── data/
│   ├── mails.json      # 20 Testmails + erwartete Labels
│   └── wissen/         # hausordnung.md, faq.md, objekte.md
├── eval.py             # Trefferquote messen
├── requirements.txt
├── .env                # API-Schlüssel – NIE committen
├── .gitignore
└── README.md
```

**Kategorien und Dringlichkeit** [Einschätzung, mit der ersten Verwaltung abgleichen]:

| Kategorie | Beispiel | Dringlichkeit | Entwurf? |
|---|---|---|---|
| Notfall | Wasserrohrbruch, Gasgeruch, Lift steckt | Notfall | nein, sofort an Menschen |
| Schaden / Reparatur | Heizung kalt, Wasserhahn tropft | hoch oder mittel | ja |
| Lärm / Hausordnung | Lärm nachts, Sperrmüll im Hof | niedrig | ja |
| Abrechnung / Zahlung | Frage zur Betriebskosten-Nachzahlung | mittel | ja, nur erklärend |
| Schlüssel / Zugang | Schlüssel verloren, Garagenöffner | mittel | ja |
| Bestätigung / Formular | Unterschrift auf dem Meldezettel | niedrig | ja |
| Vertrag / Kündigung | Kündigung, Untermiete | mittel | nein, an Menschen |
| Unklar / Sonstiges | mehrere Anliegen, unverständlich | mittel | nein, an Menschen |

Dringlichkeit: **Notfall** = sofort, **hoch** = heute, **mittel** = diese Woche, **niedrig** = wenn Zeit ist.

## Bauphasen mit Claude-Code-Prompts

Realistisch sind **10–14 Stunden, also 4–6 Abende** [Einschätzung]. Vorhin hatte ich 1–2 Abende genannt, das war zu knapp, weil Messen, Härtetest und Veröffentlichen fehlten. Eine Minimalversion (Phasen 0–2 plus einfache Oberfläche) schaffst du in zwei Abenden.

Arbeitsweise mit Claude Code: eine Phase pro Sitzung, nach jeder Phase einen Commit, und den Code, den Claude Code schreibt, immer selbst kurz durchlesen und laufen lassen.

### Phase 0 – Setup (30–60 Min.)

- Privates GitHub-Repo `posteingang-demo` anlegen, lokal klonen.
- Claude Code öffnen und mit deinem Abo einloggen.
- In der Claude Console ein Konto anlegen, kleines Guthaben laden, **Ausgabenlimit setzen**, API-Schlüssel erzeugen.

```
Wir bauen eine Demo „Posteingangs-Assistent für eine Wiener Hausverwaltung“.
Lege ein Python-Projekt mit dieser Struktur an: [Repo-Struktur aus dem Bauplan einfügen].
Nutze das offizielle anthropic-Python-SDK, streamlit und python-dotenv.
Der API-Schlüssel steht in .env unter DEMO_CLAUDE_KEY und wird explizit an den Client übergeben
(nicht ANTHROPIC_API_KEY verwenden). Modellname als Konstante in einer config.py.
Lege eine .gitignore an, die .env, .streamlit/secrets.toml und venv ausschließt.
Schreib eine README mit Setup-Schritten. Noch keine Logik.
```

### Phase 1 – Testdaten (1–2 Std.)

```
Erstelle data/mails.json mit 20 frei erfundenen Mieter-Mails an die fiktive
„Hausverwaltung Muster GmbH“ in Wien, zu zwei fiktiven Objekten.
Österreichisches Deutsch, unterschiedliche Längen und Tonlagen (höflich, genervt, knapp,
mit Tippfehlern), eine Mail auf Englisch.
Verteilung: 2 Notfall, 4 Schaden, 3 Lärm/Hausordnung, 3 Abrechnung, 2 Schlüssel,
2 Bestätigung, 2 Vertrag/Kündigung, 2 unklar oder mit mehreren Anliegen.
Felder: id, absender, betreff, text, datum und erwartet {kategorie, dringlichkeit, notfall}.
Keine echten Personen, Adressen oder Telefonnummern.
Erstelle außerdem data/wissen/hausordnung.md (ca. 15 nummerierte Punkte),
faq.md (Bürozeiten, Notdienst als Platzhalter, Schlüsselnachbestellung,
allgemeiner Ablauf der Betriebskostenabrechnung) und objekte.md.
```

Danach **selbst alle 20 Mails lesen und die erwarteten Labels korrigieren.** Du bist hier der Fachmann. Die Labels sind dein Maßstab, und den soll nicht dieselbe KI festlegen, die du später prüfst.

### Phase 2 – Klassifizierer und Messung (2 Std.)

```
Implementiere pipeline/classify.py: classify(mail) ruft die Claude-API mit Structured Outputs
(output_config.format, type json_schema) auf. Schema: kategorie (enum der 8 Kategorien aus
prompts/classify.md), dringlichkeit (enum notfall/hoch/mittel/niedrig), objekt (string oder null),
zusammenfassung (ein Satz), notfall (bool), antwort_noetig (bool), begruendung (kurz).
Schreib den Systemprompt in prompts/classify.md mit Definition und einem Beispiel je Kategorie.
Implementiere pipeline/rules.py mit Notfall-Schlüsselwörtern; Notfall = KI ODER Regel.
Schreib eval.py: verarbeitet alle Mails, gibt Trefferquote für Kategorie, Dringlichkeit
und Notfall aus und listet jede Abweichung mit Begründung der KI.
```

Dann die Schleife: Fehler lesen → Kategorien-Definitionen im Prompt schärfen → neu messen. **Nie die Testmails anpassen, damit die Quote steigt.** Zum Start ein Modell wie `claude-sonnet-5-5` nehmen und vorher in der Doku prüfen, dass es Structured Outputs unterstützt. Später kannst du ein kleineres, günstigeres Modell gegenmessen.

### Phase 3 – Antwortentwürfe (2 Std.)

```
Implementiere pipeline/draft.py: Für Mails mit antwort_noetig = true und einer Kategorie mit
„Entwurf: ja“ erzeugt die KI einen Antwortentwurf. Kontext: die Dateien in data/wissen.
Regeln in prompts/draft.md: höfliches Sie, österreichisches Deutsch, höchstens 120 Wörter,
keine Zusagen zu Kosten, Terminen oder Rechtsfragen, die nicht im Wissen stehen.
Fehlt eine Information, setze [BITTE ERGÄNZEN]. Signatur als Platzhalter.
Rückgabe als JSON: entwurf, quelle (z. B. „Hausordnung Punkt 4“), unsicher (bool).
```

Prüfung: zehn Entwürfe selbst lesen. Erfindet die KI Fakten, etwa einen Handwerkertermin oder eine Telefonnummer? Dann die Regel im Prompt schärfen.

### Phase 4 – Oberfläche (2 Std.)

```
Baue app.py mit Streamlit, Titel „Hausverwaltung Muster GmbH – Demo“.
Startansicht: Liste der ungelesenen Mails, Button „Posteingang verarbeiten“ mit Fortschrittsbalken.
Danach: Kennzahlen oben (Mails, Dauer in Sekunden, Entwürfe bereit, Notfälle),
Tabelle sortiert nach Dringlichkeit, Notfälle rot und oben, Filter nach Kategorie.
Detailansicht: Originalmail, Zusammenfassung, Entwurf im bearbeitbaren Textfeld,
Quelle, Buttons „Freigeben“ und „An Kollegin weiterleiten“ (nur Demo, kein Versand).
Ergebnisse zwischenspeichern, damit nicht jeder Klick die API aufruft.
Schlichtes, seriöses Design.
```

### Phase 5 – Härtetest (1–2 Std.)

Schreib **selbst** zehn neue, schwierige Mails, die nicht im Testset sind: ein Notfall versteckt im Nebensatz, Sarkasmus, zwei Anliegen in einer Mail, eine Drohung mit dem Anwalt, Werbung, eine Mail nur mit Foto-Hinweis.

```
Hier sind 10 neue Testmails mit meinen erwarteten Labels: [einfügen].
Lege sie als data/mails_hart.json an, lass eval.py auf beiden Sets laufen und schlage
Verbesserungen an den Prompts vor. Die Testmails selbst nicht verändern.
```

### Phase 6 – Veröffentlichen und Video (1–2 Std.)

```
Füge einen einfachen Passwortschutz über st.secrets hinzu. Der API-Schlüssel soll lokal
aus .env und in der Streamlit Community Cloud aus st.secrets geladen werden.
Ergänze die README um die Deploy-Schritte.
```

- Repo pushen, in Streamlit Community Cloud verbinden, Schlüssel und Passwort unter *Secrets* eintragen. Die Schlüssel kommen dort hinein und nie ins Repo ([Streamlit](https://blog.streamlit.io/host-your-streamlit-app-for-free/)).
- Ohne Passwort könnte jeder mit dem Link dein API-Guthaben verbrauchen. Das Passwort plus das Ausgabenlimit aus Phase 0 schützen davor.
- Video nach dem Drehbuch aus „Zielbild“ aufnehmen, 60 Sekunden, ohne Ton oder mit kurzer Erklärung. Vorher einen Probelauf machen, damit beim Dreh nichts hängt.

## Qualitätskriterien, Kosten, Fallen

Die Demo ist fertig, wenn sie keinen Notfall übersieht und keine Fakten erfindet. Alles andere ist Feinschliff.

**Fertig, wenn** [Einschätzung, als Ziel setzen]:

- [ ] Notfälle: alle erkannt, in beiden Testsets. Ein Fehlalarm ist okay, ein übersehener Notfall nicht.
- [ ] Kategorie: mindestens 18 von 20 im Haupttest, mindestens 7 von 10 im Härtetest.
- [ ] Entwürfe: in 10 gelesenen Entwürfen kein erfundener Fakt; jeder hat eine Quelle oder [BITTE ERGÄNZEN].
- [ ] Die App läuft über den Link mit Passwort, und das Video ist aufgenommen.

**Kosten** [Einschätzung]: Für die ganze Bauphase mit vielen Testläufen rechne ich mit wenigen Euro API-Guthaben. Das Ausgabenlimit in der Console sorgt dafür, dass es dabei bleibt. Hosting und GitHub kosten nichts.

**Typische Fallen:**

- **API-Schlüssel global gesetzt:** Claude Code rechnet dann über die API statt über dein Abo ab (siehe Kurzantwort).
- **`.env` versehentlich committet:** Die `.gitignore` muss vor dem ersten Commit stehen. Passiert es trotzdem, den Schlüssel sofort in der Console widerrufen und einen neuen erzeugen.
- **Auf die Testmails optimieren:** Wer die Mails ändert, bis die Quote stimmt, misst nichts mehr. Dafür gibt es den Härtetest mit neuen Mails.
- **Zu früh polieren:** Die Oberfläche kommt erst, wenn die Messung in Phase 2 stimmt.
- **Zu große Schritte in Claude Code:** eine Phase pro Prompt, testen, committen. Bei großen Aufträgen auf einmal verlierst du den Überblick über den Code.
- **Echte Mails „zum Testen“:** Keine echten Mieterdaten in der Demo, auch nicht von Bekannten. Das ist ein Datenschutzproblem und im Video ein schlechtes Signal.

## Von der Demo zum echten Pilot

Die Logik (Prompts, Kategorien, Notfall-Regel, Messung) nimmst du mit. Neu dazu kommen die Anbindung an das echte Postfach und der Datenschutz.

| Thema | Demo | Pilot bei einer Verwaltung |
|---|---|---|
| Mails | 20 erfundene in einer JSON-Datei | echtes Postfach, meist Microsoft 365 / Outlook [Annahme] |
| Anbindung | keine | Microsoft-Schnittstelle oder n8n bzw. Power Automate |
| Antworten | Anzeige in der Demo-App | Entwurf landet direkt im Outlook-Entwurfsordner |
| Wissen | erfundene Hausordnung | echte Unterlagen je Objekt |
| Datenschutz | kein Thema, alles fiktiv | Auftragsverarbeitungsvertrag, Datenverarbeitung in der EU, Löschkonzept |
| Kategorien | unsere Vorschläge | gemeinsam mit der Verwaltung festgelegt |
| Messung | 20 + 10 Testmails | 30–50 echte, anonymisierte Altfälle vor dem Start |

Welche KI-Anbieter Daten in der EU verarbeiten und welche Verträge sie anbieten, kläre ich mit dir, bevor der erste Pilot startet. Für die Demo spielt das keine Rolle, weil keine echten Daten fließen.

## Quellen

- [Claude Support – Claude Code mit Pro- oder Max-Abo (Abrechnung, API-Schlüssel)](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-max-plan)
- [Claude Support – Hinweis zu ANTHROPIC_API_KEY](https://support.claude.com/en/articles/11145838)
- [Claude Docs – Structured Outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- [Streamlit Blog – App kostenlos auf Community Cloud hosten](https://blog.streamlit.io/host-your-streamlit-app-for-free/)

---

## Ergänzungen (nach Abstimmung, nicht im Original-PDF)

### E1 – Arbeitsweise: mehrere Phasen pro Sitzung (Nov 4, 2026)

Phasen werden weiterhin einzeln nacheinander bearbeitet und je mit einem Commit abgeschlossen, dürfen aber in derselben Claude-Code-Sitzung laufen (siehe CLAUDE.md, Regel 2).

### E2 – Label-Entscheidung zu M09: Heizungsausfall kann ein Notfall sein (Nov 4, 2026)

Bei der Prüfung der Testmails wurde M09 (Therme ausgefallen, Baby im Haushalt, 16 Grad in der Wohnung) als **Notfall** gelabelt. Damit hat das Haupttestset 3 Notfälle und 3 Schadensmeldungen.

Folge für Phase 2: Die Notfall-Definition im Prompt umfasst zusätzlich **Heizungsausfall bei Kälte, wenn Kleinkinder oder andere schutzbedürftige Personen betroffen sind**.

### E3 – Phase 4b – Lernen aus Korrekturen (ca. 2 Std.) [Einschätzung]

Ziel: Korrigiert jemand im Team in der App die Einordnung einer Mail, merkt sich das System diese Entscheidung und berücksichtigt sie bei künftigen, ähnlichen Mails. Gilt für **alle Kategorien**; Vorzeigebeispiel sind Notfälle.

Das Modell wird dabei nicht neu trainiert: Gespeicherte Korrekturen werden Claude bei jeder Einordnung als Beispiele mitgegeben. Das ist nachvollziehbar und jederzeit rücknehmbar.

```
Ergänze app.py: In der Detailansicht können Kategorie, Dringlichkeit und Notfall manuell
geändert werden, optional mit kurzem Grund. Jede Korrektur wird in data/korrekturen.json
gespeichert (Mail-ID, Betreff, kurzer Auszug, vorher, nachher, Grund, Zeitpunkt).
Ergänze pipeline/classify.py: Gespeicherte Korrekturen werden als Beispiele
„Frühere Entscheidungen des Teams“ an den Prompt angehängt.
Korrekturen sind in der App einsehbar und einzeln löschbar.
```

Leitplanken:

- **Lernen macht nur strenger, nie lockerer:** Eine Korrektur weg von „Notfall“ schaltet die Schlüsselwort-Regel nicht ab. Ein Fehlalarm ist okay, ein übersehener Notfall nicht.
- **Ehrlich messen:** `eval.py` misst standardmäßig ohne Korrekturen. Korrekturen zu einer Mail zählen nie in die Messung derselben Mail.
- **Nachweis im Härtetest (Phase 5):** Härtetest zweimal messen, ohne und mit den Korrekturen aus dem Haupttest. Nur so zeigt sich, ob das Lernen auf neue Mails übertragbar ist.

Einschränkung: Die Streamlit Community Cloud verliert gespeicherte Dateien bei einem Neustart. Für die Demo reicht das; im Pilot braucht es eine Datenbank, Korrekturen je Verwaltung und eine verantwortliche Person, die sie prüft.

Mögliche Szene fürs Video: eine Mail manuell auf „Notfall“ umstellen, danach landet eine neue, ähnliche Mail direkt rot ganz oben.
