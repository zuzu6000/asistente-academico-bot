from datetime import date, time
import streamlit as st
from src.database import guardar_cita, listar_citas
from src.historial import agregar_mensaje
from src.llm_client import generar_respuesta
from src.webhook import enviar_notificacion_cita

st.set_page_config(page_title="Asistente Académico", page_icon="🎓")
st.title("🎓 Asistente Académico")

if "historial" not in st.session_state:
    st.session_state.historial = []

MOTIVOS_CITA = [
    "Asesoría de matrícula",
    "Revisión de notas / calificaciones",
    "Homologación o convalidación de materias",
    "Trámites administrativos / certificados",
    "Orientación académica",
    "Otro",
]


def _correo_valido(correo_texto: str) -> bool:
    limpio = correo_texto.strip()
    if "@" not in limpio:
        return False
    parte_local, parte_dominio = limpio.split("@", 1)
    return bool(parte_local) and "." in parte_dominio


# barra lateral para agendar citas, ver guardadas y limpiar chat
with st.sidebar:
    if st.button("Limpiar chat", use_container_width=True):
        st.session_state.historial = []
        st.rerun()

    st.divider()
    st.header("Agendar cita")
    with st.form("form_cita", clear_on_submit=True):
        nombre = st.text_input("Nombre completo")
        correo = st.text_input("Correo institucional")
        motivo_seleccionado = st.selectbox("Motivo de la cita", MOTIVOS_CITA)
        detalle_otro = st.text_input("Si elegiste 'Otro', especifica el motivo (opcional)")
        fecha = st.date_input("Fecha preferida", min_value=date.today())
        hora = st.time_input("Hora preferida", value=time(9, 0), step=1800)
        enviado = st.form_submit_button("Guardar cita")

        if enviado:
            motivo_final = (
                detalle_otro.strip()
                if motivo_seleccionado == "Otro" and detalle_otro.strip()
                else motivo_seleccionado
            )
            fecha_hora_texto = f"{fecha.strftime('%d/%m/%Y')} a las {hora.strftime('%H:%M')}"

            if not nombre.strip():
                st.warning("Escribe tu nombre completo.")
            elif not _correo_valido(correo):
                st.warning("Escribe un correo institucional válido (ej. nombre@uni.edu).")
            else:
                cita_id = guardar_cita(nombre, correo, motivo_final, fecha_hora_texto)
                cita_data = {
                    "id": cita_id,
                    "nombre": nombre.strip(),
                    "correo": correo.strip(),
                    "motivo": motivo_final,
                    "fecha_preferida": fecha_hora_texto,
                }
                notificado = enviar_notificacion_cita(cita_data)
                st.success(f"Cita #{cita_id} guardada.")
                if notificado:
                    st.caption("Notificación enviada a Make.")
                st.rerun()

    st.subheader("Citas registradas")
    citas = listar_citas()
    if citas:
        for cita in citas[:5]:
            st.write(f"**#{cita['id']}** - {cita['nombre']} ({cita['fecha_preferida']})")
            st.caption(f"Motivo: {cita['motivo']}")
    else:
        st.caption("Aún no hay citas guardadas.")

# renderizar mensajes anteriores
for msg in st.session_state.historial:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# entrada del chat
prompt_usuario = st.chat_input("Escribe tu consulta académica...")
if prompt_usuario:
    st.session_state.historial = agregar_mensaje(
        st.session_state.historial, "user", prompt_usuario
    )
    with st.chat_message("user"):
        st.markdown(prompt_usuario)

    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            respuesta = generar_respuesta(st.session_state.historial)
            st.markdown(respuesta)

    st.session_state.historial = agregar_mensaje(
        st.session_state.historial, "assistant", respuesta
    )