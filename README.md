# 🎓 Asistente Académico Virtual

Asistente virtual conversacional desarrollado en Python para brindar atención académica a estudiantes de la Universidad del Istmo. Integra inteligencia artificial para responder consultas, permite agendar citas y almacena los registros en una base de datos local. También utiliza Make.com para automatizar el envío de información a Google Sheets.

## 📋 Funcionalidades principales

- **Chat académico con IA:** Responde consultas relacionadas con trámites, matrículas, carreras, sedes y orientación académica.
- **Historial de conversación:** Mantiene los mensajes durante la sesión para permitir consultas de seguimiento.
- **Agendamiento de citas:** Permite registrar citas mediante un formulario con nombre, correo, motivo, fecha y hora.
- **Validación de datos:** Comprueba que los campos obligatorios estén completos y que el correo tenga un formato válido.
- **Control de horarios duplicados:** Impide registrar dos citas en la misma fecha y hora.
- **Persistencia de datos:** Almacena las citas localmente mediante SQLite.
- **Automatización con Make.com:** Envía los datos de las citas mediante un webhook y los registra automáticamente en Google Sheets.

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje principal |
| Streamlit | Interfaz web |
| Groq API | Procesamiento de consultas con IA |
| GPT-OSS-20B | Modelo de lenguaje utilizado |
| SQLite | Almacenamiento de citas |
| Make.com | Automatización mediante webhooks |
| Google Sheets | Registro externo de citas |
| Requests | Envío de solicitudes HTTP |
| python-dotenv | Gestión de variables de entorno |

## 📁 Estructura del proyecto

```text
asistente-academico-bot/
│
├── data/
│   └── asistente_academico.db
│
├── src/
│   ├── config.py
│   ├── prompts.py
│   ├── historial.py
│   ├── llm_client.py
│   ├── database.py
│   └── webhook.py
│
├── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Descripción de los archivos

- `app.py`: Aplicación principal y diseño de la interfaz con Streamlit.
- `config.py`: Carga y validación de las variables de entorno.
- `prompts.py`: Define el comportamiento y las instrucciones del asistente.
- `historial.py`: Administra el historial de conversación.
- `llm_client.py`: Gestiona la conexión con Groq y la generación de respuestas.
- `database.py`: Crea las tablas y administra el registro y consulta de citas.
- `webhook.py`: Envía los datos de las citas a Make.com.
- `.env.example`: Plantilla de las variables de entorno necesarias.
- `requirements.txt`: Lista de dependencias del proyecto.

## ⚙️ Instalación y configuración

### 1. Requisitos previos

Antes de ejecutar el proyecto, necesitas:

- Python instalado.
- Git instalado.
- Una API Key de Groq.
- Una cuenta de Make.com.
- Una cuenta de Google para utilizar Google Sheets.

### 2. Descargar el proyecto

Clona el repositorio:

```bash
git clone https://github.com/zuzu6000/asistente-academico-bot.git
```

Entra en la carpeta:

```bash
cd asistente-academico-bot
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

Activarlo en Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Crea un archivo llamado `.env` en la carpeta principal del proyecto, tomando como referencia `.env.example`.

Debe contener:

```env
LLM_API_KEY=tu_api_key_de_groq
LLM_MODEL=openai/gpt-oss-20b
WEBHOOK_URL=tu_url_del_webhook
```

Reemplaza los valores de ejemplo por tus propias credenciales.

**Importante:** El archivo `.env` contiene información privada y no debe subirse a GitHub.

### 6. Ejecutar la aplicación

Con el entorno virtual activado, ejecuta:

```bash
python -m streamlit run app.py
```

Streamlit abrirá la aplicación en el navegador.

## 🗄️ Base de datos

El proyecto utiliza SQLite para almacenar las citas registradas.

La base de datos se encuentra en:

```text
data/asistente_academico.db
```

La tabla `citas` almacena información como:

- ID de la cita.
- Nombre del estudiante.
- Correo electrónico.
- Motivo de la cita.
- Fecha y hora preferidas.
- Estado de la cita.
- Fecha de creación del registro.

La base de datos se inicializa automáticamente al utilizar las funciones correspondientes del módulo `database.py`.

## 🔗 Integración con Make.com

El proyecto utiliza un webhook para enviar automáticamente los datos de las citas registradas.

El flujo de automatización es:

1. El estudiante registra una cita en Streamlit.
2. Python valida los datos y guarda la cita en SQLite.
3. Se envía una solicitud HTTP POST con los datos en formato JSON.
4. Make.com recibe la información mediante un Custom Webhook.
5. Google Sheets registra automáticamente la cita en una nueva fila.

Esta integración permite mantener un registro externo de las citas sin necesidad de ingresarlas manualmente.

## 🔒 Seguridad

- Las credenciales se almacenan en un archivo `.env`.
- El archivo `.env` está excluido del repositorio mediante `.gitignore`.
- La base de datos local también está excluida de Git.
- Se utiliza `python-dotenv` para gestionar la configuración del proyecto.
- Las consultas SQL utilizan parámetros para evitar concatenar directamente datos introducidos por los usuarios.

No compartas API Keys, contraseñas ni URLs privadas de webhooks en repositorios públicos.

## 🧪 Pruebas de funcionamiento

Se pueden realizar las siguientes pruebas para comprobar el funcionamiento del sistema:

1. Enviar una consulta académica al asistente.
2. Realizar una pregunta fuera del ámbito académico y comprobar que sea rechazada.
3. Registrar una cita con datos válidos.
4. Intentar registrar otra cita con la misma fecha y hora.
5. Comprobar que la cita duplicada sea rechazada.
6. Verificar que las citas válidas aparezcan en SQLite.
7. Comprobar que Make.com reciba los datos del webhook.
8. Verificar que Google Sheets registre automáticamente las citas.

## 👥 Proyecto académico

Desarrollado como parte del Proyecto Integrador de la carrera de Ingeniería en Ciberseguridad.

**Integrantes:**
- Miguel Chica
- Christopher Martinez
- Jaselle Mosquera
- Jose Caravallo

---

**Repositorio:** [GitHub - asistente-academico-bot](https://github.com/zuzu6000/asistente-academico-bot)
