from src.config import MAX_MENSAJES


def agregar_mensaje(historial: list[dict], rol: str, contenido: str) -> list[dict]:
    # copiamos la lista para no mutar el historial anterior por accidente
    actualizado = list(historial)
    actualizado.append({"role": rol, "content": contenido})
    return recortar_historial(actualizado)


def recortar_historial(historial: list[dict], limite: int = MAX_MENSAJES) -> list[dict]:
    if limite <= 0:
        return []
    # nos quedamos solo con los últimos N mensajes
    return list(historial[-limite:])