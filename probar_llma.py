from groq import Groq
from src.config import LLM_API_KEY, LLM_MODEL, validar_config

validar_config()
cliente = Groq(api_key=LLM_API_KEY)
respuesta = cliente.chat.completions.create(
    model=LLM_MODEL,
    messages=[{"role": "user", "content": "Responde solo con la palabra: listo"}],
)
print(respuesta.choices[0].message.content)