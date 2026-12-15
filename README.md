# 🎓 Asistente Académico Virtual

Asistente virtual conversacional desarrollado en Python para brindar atención académica a estudiantes de la Universidad del Istmo. Integra inteligencia artificial para responder consultas, permite agendar citas (por formulario o conversando con el bot) y almacena los registros en una base de datos local. También utiliza Make.com para automatizar el envío de información a Google Sheets.

## 📋 Funcionalidades principales

- **Chat académico con IA:** Responde consultas sobre trámites, matrículas, carreras, sedes y orientación académica de la Universidad del Istmo.
- **Respuesta fija fuera de tema:** Si la pregunta no tiene relación con la universidad, el asistente responde con un aviso indicando que solo atiende temas académicos.
- **Historial de conversación:** Conserva los últimos 10 mensajes de la sesión para permitir consultas de seguimiento.
- **Agendamiento de citas por formulario:** Permite registrar citas con nombre, correo, motivo, fecha y hora desde la barra lateral.
- **Agendamiento de citas por chat:** El asistente solicita los datos, muestra un resumen y, cuando el usuario confirma, registra la cita automáticamente.
- **Validación de datos:** Comprueba que los campos obligatorios estén completos y que el correo tenga un formato válido.
- **Control de horarios duplicados:** Impide registrar dos citas en la misma fecha y hora, tanto desde el formulario como desde el chat.
- **Manejo de errores del modelo:** Ante falta de conexión, cuota agotada o respuestas vacías, muestra mensajes amables y reintenta hasta 3 veces.
- **Persistencia de datos:** Almacena las citas localmente mediante SQLite.
- **Automatización con Make.com:** Envía los datos de cada cita mediante un webhook y los registra automáticamente en Google Sheets.

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje principal |
| Streamlit | Interfaz web |
| Groq API | Acceso al modelo de IA |
| GPT-OSS-20B (`openai/gpt-oss-20b`) | Modelo de lenguaje utilizado |
| SQLite | Almacenamiento de citas |
| Make.com | Automatización mediante webhooks |
| Google Sheets | Registro externo de citas |
| Requests | Envío de solicitudes HTTP al webhook |

## 📁 Estructura del proyecto

```text
asistente-academico-bot/
│
├── data/                      # Se crea al usar la app (la base de datos no se sube a Git)
│
├── src/
│   ├── config.py
│   ├── prompts.py
│   ├── historial.py
│   ├── llm_client.py
│   ├── extraccion.py
│   ├── database.py
│   └── webhook.py
│
├── tests/
│   └── test_historial.py      # pendiente de completar
├── docs/                      # carpeta reservada para documentación
│
├── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Descripción de los archivos

- `app.py`: Aplicación principal. Dibuja el chat, el formulario de citas y la lista de citas registradas.
- `src/config.py`: Lee el archivo `.env` con una función propia, expone las variables de configuración y define el máximo de mensajes del historial.
- `src/prompts.py`: Define las instrucciones del asistente: información de la universidad, carreras, sedes, temas permitidos, respuesta fuera de tema y reglas para agendar citas por chat.
- `src/historial.py`: Administra el historial de conversación y recorta los mensajes más antiguos.
- `src/llm_client.py`: Gestiona la conexión con Groq, los reintentos y los mensajes de error.
- `src/extraccion.py`: Detecta en la respuesta del asistente los datos de una cita pedida por chat y valida que sean correctos.
- `src/database.py`: Crea la tabla de citas, guarda y lista citas, y evita horarios duplicados.
- `src/webhook.py`: Envía los datos de las citas a Make.com.
- `.env.example`: Plantilla de las variables de entorno necesarias.
- `requirements.txt`: Lista de dependencias del proyecto.

## ⚙️ Instalación y configuración

### 1. Requisitos previos

- Python 3 instalado.
- Git instalado.
- Una API Key de Groq (se obtiene en console.groq.com/keys).
- Opcional, para la automatización: una cuenta de Make.com y una cuenta de Google para usar Google Sheets.

### 2. Descargar el proyecto

```bash
git clone https://github.com/zuzu6000/asistente-academico-bot.git
cd asistente-academico-bot
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

Activarlo en Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Activarlo en Mac o Linux:

```bash
source venv/bin/activate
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

Reemplaza los valores de ejemplo por tus propias credenciales. `WEBHOOK_URL` es opcional: si se deja vacía, la aplicación funciona igual pero no envía avisos a Make.

**Importante:** El archivo `.env` contiene información privada y no debe subirse a GitHub.

### 6. Ejecutar la aplicación

Con el entorno virtual activado:

```bash
python -m streamlit run app.py
```

Streamlit abrirá la aplicación en el navegador (normalmente en http://localhost:8501).

## 🗄️ Base de datos

El proyecto utiliza SQLite para almacenar las citas registradas. La base de datos se crea automáticamente la primera vez que se necesita, en:

```text
data/asistente_academico.db
```

La tabla `citas` almacena:

- ID de la cita.
- Nombre del estudiante.
- Correo electrónico.
- Motivo de la cita.
- Fecha y hora preferidas.
- Estado de la cita (por defecto, `pendiente`).
- Fecha de creación del registro.

La tabla tiene un índice único sobre la fecha y hora, por lo que no se pueden registrar dos citas en el mismo horario.

## 🔗 Integración con Make.com

El proyecto utiliza un webhook para enviar automáticamente los datos de las citas registradas. El flujo es:

1. El estudiante registra una cita, ya sea con el formulario o conversando con el asistente.
2. Python valida los datos y guarda la cita en SQLite.
3. Se envía una solicitud HTTP POST con los datos en formato JSON (con un tiempo máximo de espera de 10 segundos).
4. Make.com recibe la información mediante un Custom Webhook.
5. Google Sheets registra automáticamente la cita en una nueva fila.

Si el envío al webhook falla, la cita queda guardada igualmente en la base de datos.

## 🔒 Seguridad

- Las credenciales se almacenan en un archivo `.env`.
- El archivo `.env` y la base de datos local están excluidos del repositorio mediante `.gitignore`.
- `.env.example` contiene solo valores de ejemplo, sin claves reales.
- Las consultas SQL utilizan parámetros para evitar concatenar directamente datos introducidos por los usuarios.

No compartas API Keys, contraseñas ni URLs privadas de webhooks en repositorios públicos. Si una clave se sube por accidente, debe revocarse y reemplazarse por una nueva, ya que permanece en el historial de Git.

## 🧪 Pruebas de funcionamiento

Se pueden realizar las siguientes pruebas para comprobar el funcionamiento del sistema:

1. Enviar una consulta académica al asistente.
2. Realizar una pregunta fuera del ámbito académico y comprobar que responda con el aviso fijo.
3. Registrar una cita con datos válidos desde el formulario.
4. Intentar registrar otra cita con la misma fecha y hora y comprobar que sea rechazada.
5. Agendar una cita conversando con el asistente y confirmarla.
6. Verificar que las citas válidas aparezcan en la lista de "Citas registradas".
7. Comprobar que Make.com reciba los datos del webhook.
8. Verificar que Google Sheets registre automáticamente las citas.
9. Provocar un fallo del modelo (sin internet o sin clave) y comprobar que se muestre un mensaje amable.

## 🚧 Limitaciones conocidas

- No hay pruebas automáticas todavía (`tests/test_historial.py` está vacío).
- Las citas se pueden crear y consultar, pero no editar ni cancelar.
- Si falla el aviso a Make, no se reintenta.
- Los errores se imprimen solo en la consola, sin registro (log).
- El control de horarios compara solo fecha y hora, y no hay un horario de atención definido en el programa.

## 👥 Proyecto académico

Desarrollado como parte del Proyecto Integrador de la carrera de Ingeniería en Ciberseguridad, en la Universidad del Istmo.

**Integrantes:**
- Miguel Angel Chica
- Christopher Martínez
- Jaselle Mosquera
- José Caraballo

---

**Repositorio:** [GitHub - asistente-academico-bot](https://github.com/zuzu6000/asistente-academico-bot)
