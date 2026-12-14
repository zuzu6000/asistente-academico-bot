
from groq import Groq, APIConnectionError, RateLimitError, APIError
from src.config import LLM_API_KEY, LLM_MODEL, validar_config
from src.prompts import SYSTEM_PROMPT

MSG_SIN_CONEXION = (
    "No pude conectarme con el servicio en este momento. "
    "Revisa tu conexión a internet e inténtalo de nuevo."
)
MSG_CUOTA = (
    "El asistente está recibiendo muchas consultas ahora mismo. "
    "Espera un minuto e inténtalo otra vez."
)
MSG_GENERAL = (
    "Tuve un problema para responder. Inténtalo de nuevo en un momento "
    "o agenda una cita con el formulario de la izquierda."
)


def generar_respuesta(historial: list[dict]) -> str:
    try:
        validar_config()
    except ValueError:
        return MSG_GENERAL

    mensajes = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + list(historial)

    try:
        cliente = Groq(api_key=LLM_API_KEY, timeout=20)

        respuesta = cliente.chat.completions.create(
            model=LLM_MODEL,
            messages=mensajes,
        )

    except RateLimitError:
        return MSG_CUOTA

    except APIConnectionError:
        return MSG_SIN_CONEXION

    except APIError:
        return MSG_GENERAL

    except Exception:
        return MSG_GENERAL

    contenido = respuesta.choices[0].message.content

    return contenido.strip() if contenido else MSG_GENERAL
