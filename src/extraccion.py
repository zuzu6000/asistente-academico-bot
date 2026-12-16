import json
import re

PATRON_CITA = re.compile(r"<CITA>\s*(\{.*?\})\s*(?:</CITA>|$)", re.DOTALL)
PATRON_FECHA = re.compile(r"^\d{2}/\d{2}/\d{4} a las \d{2}:\d{2}$")
CAMPOS = ("nombre", "correo", "motivo", "fecha_preferida")

MSG_ERROR_CITA = (
    "\n\nNo pude registrar la cita porque algún dato no es válido "
    "(revisa el correo y la fecha). Puedes intentarlo de nuevo o usar el formulario."
)
MSG_HORARIO_OCUPADO = (
    "\n\nPero ese horario ya está ocupado, así que no pude registrar la cita. "
    "¿Quieres elegir otra fecha u hora?"
)


def correo_valido(correo_texto: str) -> bool:
    limpio = correo_texto.strip()
    if "@" not in limpio:
        return False
    parte_local, parte_dominio = limpio.split("@", 1)
    return bool(parte_local) and "." in parte_dominio


def extraer_cita(respuesta: str) -> tuple[str, dict | None]:
    # devuelve el texto sin el bloque y la cita (o None si no hay o es inválida)
    coincidencia = PATRON_CITA.search(respuesta)
    if not coincidencia:
        return respuesta, None

    texto = PATRON_CITA.sub("", respuesta).strip()
    try:
        cita = json.loads(coincidencia.group(1))
    except json.JSONDecodeError:
        return texto + MSG_ERROR_CITA, None

    if not isinstance(cita, dict) or not all(str(cita.get(c, "")).strip() for c in CAMPOS):
        return texto + MSG_ERROR_CITA, None

    cita = {c: str(cita[c]).strip() for c in CAMPOS}
    if not correo_valido(cita["correo"]) or not PATRON_FECHA.match(cita["fecha_preferida"]):
        return texto + MSG_ERROR_CITA, None

    return texto, cita