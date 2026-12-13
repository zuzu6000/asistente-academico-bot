import requests
from src.config import WEBHOOK_URL


def enviar_notificacion_cita(cita: dict) -> bool:
    if not WEBHOOK_URL or not WEBHOOK_URL.strip():
        return False

    try:
        respuesta = requests.post(
            WEBHOOK_URL.strip(),
            json=cita,
            timeout=10,
        )
        respuesta.raise_for_status()
        return True
    except requests.RequestException as error:
        print(f"Error al enviar webhook: {error}")
        return False