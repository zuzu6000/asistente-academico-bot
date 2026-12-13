from pathlib import Path
import sqlite3

# guardamos la base de datos en una carpeta data/ para no ensuciar src/
RUTA_DB = Path("data/asistente_academico.db")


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
        conexion.commit()


def guardar_cita(
    nombre: str,
    correo: str,
    motivo: str,
    fecha_preferida: str,
) -> int:
    inicializar_db()
    with _conectar() as conexion:
        cursor = conexion.execute(
            """
            INSERT INTO citas (nombre, correo, motivo, fecha_preferida)
            VALUES (?, ?, ?, ?)
            """,
            (nombre.strip(), correo.strip(), motivo.strip(), fecha_preferida.strip()),
        )
        conexion.commit()
        return int(cursor.lastrowid)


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