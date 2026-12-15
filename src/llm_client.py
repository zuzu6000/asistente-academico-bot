from groq import Groq, APIConnectionError, RateLimitError, APIError
from src.config import LLM_API_KEY, LLM_MODEL, validar_config
from src.prompts import construir_system_prompt

INTENTOS = 3  # veces que reintenta si el modelo se confunde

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
        {"role": "system", "content": construir_system_prompt()}
    ] + list(historial)

    cliente = Groq(api_key=LLM_API_KEY, timeout=20)

    for intento in range(1, INTENTOS + 1):
        try:
            respuesta = cliente.chat.completions.create(
                model=LLM_MODEL,
                messages=mensajes,
                temperature=0.3,
            )
            contenido = respuesta.choices[0].message.content
            if contenido and contenido.strip():
                return contenido.strip()
            print(f"[LLM] Respuesta vacía (intento {intento}/{INTENTOS})")

        except RateLimitError as error:
            print(f"[LLM] RateLimitError: {error}")
            return MSG_CUOTA

        except APIConnectionError as error:
            print(f"[LLM] APIConnectionError: {error}")
            return MSG_SIN_CONEXION

        except APIError as error:
            # aquí cae el error 400 cuando el modelo se confunde: reintentamos
            print(f"[LLM] APIError (intento {intento}/{INTENTOS}): {error}")

        except Exception as error:
            print(f"[LLM] {type(error).__name__}: {error}")
            return MSG_GENERAL

    return MSG_GENERAL