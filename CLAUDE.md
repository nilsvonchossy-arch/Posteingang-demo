# CLAUDE.md – Regeln für dieses Projekt

Demo „Posteingangs-Assistent“ für die fiktive „Hausverwaltung Muster GmbH“ in Wien.
Der verbindliche Plan steht in [BAUPLAN.md](BAUPLAN.md). Vor jeder Sitzung lesen.

## Regeln (gelten für das ganze Projekt)

1. **Sprache:** Antworten und Code-Kommentare auf Deutsch.
2. **Eine Phase nach der anderen:** Immer nur eine Phase aus BAUPLAN.md gleichzeitig bearbeiten, in kleinen Schritten. Nach jeder Phase ein Commit. Mehrere Phasen nacheinander in derselben Sitzung sind erlaubt.
3. **Nur erfundene Daten:** Keine echten Personen- oder Kundendaten. Alle Testdaten sind frei erfunden (keine echten Namen, Adressen, Telefonnummern, E-Mail-Adressen).
4. **API-Schlüssel:**
   - steht nur in `.env` unter `DEMO_CLAUDE_KEY`,
   - wird über `config.get_api_key()` gelesen und explizit an den Client übergeben: `anthropic.Anthropic(api_key=config.get_api_key())`,
   - `ANTHROPIC_API_KEY` wird niemals verwendet oder gesetzt, weder im Code noch in `.env` noch im Terminal.
5. **Geheimnisse nie committen:** `.env` und `.streamlit/secrets.toml` kommen niemals ins Repo. Vor jedem Commit `git status` prüfen, und `git check-ignore .env` muss `.env` ausgeben.
6. **Testmails sind tabu:** Die Testmails (`data/mails.json`, später `data/mails_hart.json`) und ihre erwarteten Labels nie verändern, um Messwerte zu verbessern. Verbessert werden nur Prompts und Code.
7. **Abweichung vom Bauplan:** Wenn etwas vom Bauplan abweicht, erst fragen, dann umsetzen.

## Technische Eckdaten

- Python, offizielles `anthropic`-SDK, `streamlit`, `python-dotenv` (siehe `requirements.txt`).
- Modellname nur als Konstante `MODEL` in `config.py`, nirgends sonst fest eintragen.
- Die Demo verschickt nie selbst Mails. Jede Antwort gibt ein Mensch frei.
