from groq import Groq
from src.config import LLM_API_KEY, LLM_MODEL, validar_config
from src.prompts import SYSTEM_PROMPT


def generar_respuesta(historial: list[dict]) -> str:
    validar_config()

    # metemos primero el prompt del sistema y después los mensajes del historial
    mensajes = [{"role": "system", "content": SYSTEM_PROMPT}] + list(historial)

    cliente = Groq(api_key=LLM_API_KEY)
    respuesta = cliente.chat.completions.create(
        model=LLM_MODEL,
        messages=mensajes,
    )

    contenido = respuesta.choices[0].message.content
    return contenido.strip() if contenido else ""