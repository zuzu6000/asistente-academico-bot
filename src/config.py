import os
from pathlib import Path


def _load_dotenv():
    env_file = Path(__file__).resolve().parent.parent / ".env"
    if not env_file.is_file():
        return

    for line in env_file.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key:
            os.environ.setdefault(key, value)


_load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
MAX_MENSAJES = 10  # cantidad máxima de mensajes a conservar en el historial


def validar_config():
    # cortamos rápido si falta la api key para no dar errores raros después
    if not LLM_API_KEY:
        raise ValueError("Falta LLM_API_KEY en el archivo .env")