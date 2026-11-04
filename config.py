"""Zentrale Einstellungen für den Posteingangs-Assistenten.

Hier stehen nur Einstellungen, keine Logik:
- der Modellname als Konstante,
- das Lesen des API-Schlüssels aus der .env-Datei.

Verwendung später (ab Phase 2):

    import anthropic
    import config

    client = anthropic.Anthropic(api_key=config.get_api_key())
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Projektordner = der Ordner, in dem diese Datei liegt.
PROJECT_DIR = Path(__file__).resolve().parent

# .env aus dem Projektordner laden. Der Schlüssel liegt nur dort und wird
# nicht global im System gesetzt.
load_dotenv(PROJECT_DIR / ".env")

# Claude-Modell für alle KI-Aufrufe (Startmodell laut Bauplan, Phase 2).
MODEL = "claude-sonnet-5-5"

# Name des Eintrags in .env, unter dem der API-Schlüssel steht.
# Bewusst NICHT ANTHROPIC_API_KEY: Ist diese Variable gesetzt, rechnet auch
# Claude Code über die API statt über das Abo ab.
API_KEY_ENV_VAR = "DEMO_CLAUDE_KEY"

# Platzhalter aus .env.example; zählt nicht als echter Schlüssel.
_PLACEHOLDER = "hier-deinen-schluessel-eintragen"


def get_api_key() -> str:
    """Gibt den API-Schlüssel aus DEMO_CLAUDE_KEY zurück.

    Bricht mit einer verständlichen Fehlermeldung ab, wenn der Schlüssel
    fehlt oder noch der Platzhalter aus .env.example drinsteht.
    """
    key = os.getenv(API_KEY_ENV_VAR, "").strip()
    if not key or key == _PLACEHOLDER:
        raise RuntimeError(
            f"Kein API-Schlüssel gefunden. Bitte .env.example nach .env kopieren "
            f"und dort {API_KEY_ENV_VAR}=<dein Schlüssel> eintragen."
        )
    return key
