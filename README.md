# Posteingangs-Assistent – Demo

Demo für die fiktive „Hausverwaltung Muster GmbH“ in Wien: Mieter-Mails werden mit Claude
nach Kategorie und Dringlichkeit sortiert, Notfälle landen rot ganz oben, und für
Standardanliegen entstehen Antwortentwürfe. Die Demo verschickt nichts selbst, jede Antwort
gibt ein Mensch frei. Alle Daten sind frei erfunden.

Der vollständige Plan steht in [BAUPLAN.md](BAUPLAN.md), die Arbeitsregeln in [CLAUDE.md](CLAUDE.md).

## Stand

| Phase | Inhalt | Status |
|---|---|---|
| 0 | Setup | ✅ erledigt |
| 1 | Testdaten | ✅ erledigt (Labels manuell geprüft) |
| 2 | Klassifizierer und Messung | offen |
| 3 | Antwortentwürfe | offen |
| 4 | Oberfläche | offen |
| 4b | Lernen aus Korrekturen (Ergänzung E3 im Bauplan) | offen |
| 5 | Härtetest | offen |
| 6 | Veröffentlichen und Video | offen |

## Voraussetzungen

- **Python 3.11 oder neuer** (Streamlit braucht mindestens 3.11). Prüfen mit `python3 --version`.
- **Git**
- **Konto in der [Claude Console](https://platform.claude.com/)** mit kleinem Guthaben,
  **gesetztem Ausgabenlimit** und einem API-Schlüssel.
  Das Claude-Pro/Max-Abo deckt nur Claude Code, nicht die KI-Aufrufe dieser App.

## Setup

### 1. Repo klonen

```bash
git clone https://github.com/nilsvonchossy-arch/Posteingang-demo.git
cd Posteingang-demo
```

### 2. Virtuelle Umgebung anlegen und aktivieren

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Danach steht `(.venv)` vor der Eingabezeile. Bei jeder neuen Terminal-Sitzung die
Umgebung erneut aktivieren (nur die zweite Zeile).

### 3. Pakete installieren

```bash
pip install -r requirements.txt
```

### 4. API-Schlüssel eintragen

```bash
cp .env.example .env        # Windows: copy .env.example .env
```

Dann `.env` im Editor öffnen und den Platzhalter ersetzen:

```
DEMO_CLAUDE_KEY=dein-schluessel-aus-der-console
```

Wichtig:

- Der Schlüssel steht **nur** in `.env`. Die Datei ist in `.gitignore` und wird nie committet.
- **Nicht** als `ANTHROPIC_API_KEY` eintragen und nicht global im Terminal oder System setzen.
  Sonst rechnet auch Claude Code über die API statt über dein Abo ab.
- Ist der Schlüssel doch einmal ins Repo gelangt: sofort in der Console widerrufen und einen neuen erzeugen.

### 5. Prüfen

```bash
python -c "import config; config.get_api_key(); print('Schlüssel gefunden, Modell:', config.MODEL)"
git check-ignore .env       # muss ".env" ausgeben
```

Die erste Zeile ruft die API noch nicht auf, sie prüft nur, ob der Schlüssel gelesen wird.

## Projektstruktur

```
Posteingang-demo/
├── BAUPLAN.md          # Plan der Demo (alle Phasen)
├── CLAUDE.md           # Regeln für die Arbeit mit Claude Code
├── config.py           # Modellname + Laden des API-Schlüssels
├── pipeline/           # KI-Aufrufe und Notfall-Regel (ab Phase 2)
├── prompts/            # Systemprompts (ab Phase 2)
├── data/
│   ├── mails.json      # 20 erfundene Testmails + erwartete Labels
│   └── wissen/         # Hausordnung, FAQ, Objekte
├── requirements.txt
├── .env.example        # Vorlage für .env, ohne echten Schlüssel
├── .gitignore
└── README.md
```

`app.py`, `eval.py` und die Prompts kommen in den jeweiligen Phasen dazu.
