# Cómo usar el starter (Cloud Shell, local y otros entornos)

La app es la misma en todos lados. Lo único que cambia es **cómo se autentica con Google Cloud**:

| Entorno | Autenticación | ¿Hace falta algo extra? |
|---|---|---|
| **Cloud Shell** | Automática (la cuenta con la que abriste la consola) | No |
| **Local (Mac / Linux)** | `gcloud auth application-default login` | Instalar gcloud y Python 3.10+ |
| **Local (Windows)** | Igual, dentro de **WSL** (recomendado) | WSL + gcloud + Python |
| **Codespaces / VS Code remoto / otra VM** | Igual que local, con `--no-launch-browser` | Instalar gcloud |

Requisitos comunes: una cuenta @gmail.com con los créditos canjeados, y un proyecto con facturación vinculada.

## Enlaces del taller

| Qué | Dónde |
|---|---|
| Canjear créditos (principal) | https://g.dev/credits/gdg-cochabamba-2 |
| Canjear créditos (respaldo) | https://g.dev/credits/gdg-cochabamba-2-bkp |
| Ruleta de temas | https://project-randomizer-102be.web.app/ |
| Consola de Google Cloud (abre Cloud Shell con el icono `>_` arriba a la derecha) | https://console.cloud.google.com |
| Facturación del proyecto | https://console.cloud.google.com/billing |
| Instalar gcloud (solo local) | https://cloud.google.com/sdk/docs/install |
| Repo | https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter |

Los créditos solo se canjean con cuentas **@gmail.com personales** (una vez por cuenta), y son de **Vertex AI**, no de AI Studio.

**Orden:** 1) canjear créditos → 2) abrir Cloud Shell (o terminal local) con esa misma cuenta → 3) `bash setup.sh` → 4) girar la ruleta → 5) construir.

---

## 1. Cloud Shell (lo más simple)

```bash
git clone https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git base && cd base
bash setup.sh
```
Abre **Web Preview → Preview on port 8080**.

## 2. Local (Mac / Linux)

1. Instala el [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) y Python 3.10 o superior.
2. Inicia sesión (abre el navegador; usa la cuenta @gmail.com de los créditos):
   ```bash
   gcloud auth login
   gcloud auth application-default login
   gcloud config set project TU_ID_DE_PROYECTO
   gcloud auth application-default set-quota-project TU_ID_DE_PROYECTO
   ```
   `application-default login` es el que usa el SDK `google-genai`. `gcloud auth login` solo no basta.
3. Clona y ejecuta:
   ```bash
   git clone https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git base && cd base
   bash setup.sh
   ```
4. Abre http://localhost:8080 y pulsa **Probar Gemini**.

Para volver a levantarlo otro día:
```bash
cd base && source .venv/bin/activate && uvicorn app:app --port 8080
```
(Con `--reload` se reinicia solo al guardar cambios en `app.py`.)

## 3. Local (Windows)

`setup.sh` es bash, así que lo más fácil es usar **WSL** (Ubuntu) y seguir la sección 2 tal cual.

Sin WSL, en PowerShell (después de instalar gcloud y Python, y hacer los 4 comandos `gcloud` de la sección 2):
```powershell
git clone https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git base; cd base
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
copy .env.example .env
# edita .env: pon tu ID en GOOGLE_CLOUD_PROJECT (deja GOOGLE_CLOUD_LOCATION=global)
gcloud services enable aiplatform.googleapis.com
.venv\Scripts\uvicorn app:app --port 8080
```
> Esta ruta de Windows sin WSL no está probada.

## 4. Codespaces, VM u otro entorno remoto

Instala gcloud si no viene incluido y autentica sin navegador local:
```bash
gcloud auth application-default login --no-launch-browser
```
Copia el enlace que muestra, ábrelo en tu navegador, y pega el código de vuelta. Luego `gcloud config set project ...` y `bash setup.sh`. Reenvía el puerto 8080 para verlo en el navegador.

**No uses claves de cuenta de servicio ni las subas al repo.** Para el taller, `application-default login` es suficiente.

---

## Variables de `.env`

| Variable | Valor | Nota |
|---|---|---|
| `GOOGLE_GENAI_USE_VERTEXAI` | `TRUE` | Obligatorio: usa Vertex AI, no AI Studio |
| `GOOGLE_CLOUD_PROJECT` | tu ID de proyecto | `setup.sh` lo rellena |
| `GOOGLE_CLOUD_LOCATION` | `global` | Los Gemini 3.x dan 404 en `us-central1` |
| `GEMINI_MODEL` | `gemini-3.8-flash` | Cámbialo si algún modelo se retira |

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| `Reauthentication is needed` / `could not find default credentials` | Local: `gcloud auth application-default login` |
| `403` / `PERMISSION_DENIED` | Proyecto sin facturación, API sin habilitar, o falta el rol `Vertex AI User` |
| `404` con el nombre del modelo | Región o modelo: `python probe.py` te dice qué combinación responde |
| `Falta GOOGLE_CLOUD_PROJECT` | `.env` sin completar: corre `bash setup.sh` |
| Créditos rechazados | Solo @gmail.com personales, un canje por cuenta |
