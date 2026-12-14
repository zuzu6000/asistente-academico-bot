# bot-asistente-academico
Asistente virtual conversacional con IA en Python para atención al cliente, gestión de citas/tickets, persistencia de datos y automatización vía webhook.

# 🎓 Asistente Académico Virtual

Asistente virtual desarrollado en Python para atención de consultas académicas y agendamiento de citas estudiantiles, integrando un modelo de lenguaje (LLM), almacenamiento local en SQLite y automatización mediante webhooks.

---

## 📋 Funcionalidades principales

- **Chat académico con IA:** Responde consultas sobre trámites, matrículas, horarios y orientación académica manteniendo el historial de la conversación en sesión.
- **Agendamiento de citas:** Formulario interactivo en la barra lateral con validación de correo electrónico, selección de motivo, calendario de fecha y selector de hora.
- **Persistencia de datos:** Registro y consulta de citas almacenadas localmente en una base de datos SQLite (`data/asistente_academico.db`).
- **Notificaciones automatizadas:** Envío automático de los datos de cada cita registrada en formato JSON hacia un escenario en Make.com mediante webhook.

---

## 🛠️ Tecnologías y herramientas utilizadas

- **Lenguaje:** Python 3
- **Interfaz gráfica (UI):** [Streamlit](https://streamlit.io/)
- **Inteligencia Artificial / LLM:** [Groq API](https://console.groq.com/) (`openai/gpt-oss-20b`)
- **Base de datos:** SQLite (`sqlite3`)
- **Automatización No-Code:** [Make.com](https://www.make.com/) (Custom Webhooks)
- **Otras librerías:** `groq`, `requests`, `python-dotenv`

---

## 📁 Estructura del proyecto

```text
asistente-academico-bot/
├── data/                     # Base de datos SQLite generada localmente (ignorada en Git)
├── src/
│   ├── config.py             # Carga y validación de variables de entorno (.env)
│   ├── prompts.py            # Prompt del sistema que define el rol del asistente
│   ├── historial.py          # Gestión del historial de mensajes en sesión
│   ├── llm_client.py         # Conexión y consumo de la API de Groq
│   ├── database.py           # Creación de tablas, guardado y consulta de citas en SQLite
│   └── webhook.py            # Envío de notificaciones POST hacia Make.com
├── app.py                    # Aplicación principal e interfaz web en Streamlit
├── .env.example              # Plantilla de variables de entorno requeridas
├── requirements.txt          # Dependencias del proyecto
└── README.md                 # Documentación del repositorio