from groq import Groq
from groq import AuthenticationError, APIError
from src.config import LLM_API_KEY, LLM_MODEL, validar_config
from src.prompts import SYSTEM_PROMPT


def generar_respuesta(historial: list[dict]) -> str:
    validar_config()

    # metemos primero el prompt del sistema y después los mensajes del historial
    mensajes = [{"role": "system", "content": SYSTEM_PROMPT}] + list(historial)

    cliente = Groq(api_key=LLM_API_KEY)
    try:
        respuesta = cliente.chat.completions.create(
            model=LLM_MODEL,
            messages=mensajes,
        )

        contenido = respuesta.choices[0].message.content
        return contenido.strip() if contenido else ""
    except AuthenticationError:
        return "⚠️ Error de autenticación: La API key de Groq no es válida. Configura una key válida en el archivo .env (LLM_API_KEY)."
    except APIError as e:
        return f"⚠️ Error en la API de Groq: {e}"
    except Exception as e:
        return f"⚠️ Error inesperado al generar respuesta: {e}"