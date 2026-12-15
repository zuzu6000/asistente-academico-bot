
from pathlib import Path
import sqlite3

# guardamos la base de datos en data/ para no ensuciar src/
RUTA_DB = Path("data/asistente_academico.db")


class CitaDuplicadaError(Exception):
    pass


def _conectar() -> sqlite3.Connection:
    # aseguramos que exista la carpeta data antes de abrir el archivo .db
    RUTA_DB.parent.mkdir(parents=True, exist_ok=True)
    conexion = sqlite3.connect(RUTA_DB)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_db() -> None:
    with _conectar() as conexion:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS citas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT NOT NULL,
                motivo TEXT NOT NULL,
                fecha_preferida TEXT NOT NULL,
                estado TEXT NOT NULL DEFAULT 'pendiente',
                creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        # evitar que se repita la misma fecha y hora
        conexion.execute(
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_citas_fecha_hora
            ON citas (fecha_preferida)
            """
        )
        conexion.commit()


def guardar_cita(
    nombre: str,
    correo: str,
    motivo: str,
    fecha_preferida: str,
) -> int:
    inicializar_db()
    
    if existe_cita_en(fecha_preferida):
        raise CitaDuplicadaError

    with _conectar() as conexion:
        # comprobamos si ese horario ya está ocupado
        existente = conexion.execute(
            """
            SELECT id FROM citas
            WHERE fecha_preferida = ?
            """,
            (fecha_preferida.strip(),),
        ).fetchone()

        if existente:
            raise CitaDuplicadaError(
                "Ya existe una cita registrada para esa fecha y hora."
            )

        try:
            cursor = conexion.execute(
                """
                INSERT INTO citas (nombre, correo, motivo, fecha_preferida)
                VALUES (?, ?, ?, ?)
                """,
                (
                    nombre.strip(),
                    correo.strip(),
                    motivo.strip(),
                    fecha_preferida.strip(),
                ),
            )
            conexion.commit()
            return int(cursor.lastrowid)

        except sqlite3.IntegrityError:
            # por si dos personas intentan reservar el mismo horario a la vez
            raise CitaDuplicadaError(
                "Ya existe una cita registrada para esa fecha y hora."
            )


def listar_citas() -> list[dict]:
    inicializar_db()
    with _conectar() as conexion:
        filas = conexion.execute(
            """
            SELECT id, nombre, correo, motivo, fecha_preferida, estado, creado_en
            FROM citas
            ORDER BY id DESC
            """
        ).fetchall()
        return [dict(fila) for fila in filas]

def existe_cita_en(fecha_preferida: str) -> bool:
    # revisa si ya hay una cita guardada en esa fecha y hora
    inicializar_db()
    with _conectar() as conexion:
        fila = conexion.execute(
            "SELECT 1 FROM citas WHERE fecha_preferida = ? LIMIT 1",
            (fecha_preferida.strip(),),
        ).fetchone()
        return fila is not None