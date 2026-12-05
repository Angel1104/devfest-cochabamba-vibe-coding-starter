# Prompts para tu asistente de IA

Hay dos prompts. Elige según dónde trabajes:

| Dónde | Prompt |
|---|---|
| **VS Code, Antigravity, Cursor, Windsurf** u otro IDE en tu computadora | [Prompt A](#prompt-a--ide-en-tu-computadora) (instala y configura todo) |
| **Cloud Shell** (con Gemini CLI o el editor de Cloud Shell) | [Prompt B](#prompt-b--cloud-shell) |

## Lo que tienes que hacer TÚ (el asistente no puede)

1. **Canjear los créditos** con tu cuenta **@gmail.com personal** (no Workspace, no universitaria): https://g.dev/credits/gdg-cochabamba-2 (respaldo: https://g.dev/credits/gdg-cochabamba-2-bkp). Un canje por cuenta.
2. **Iniciar sesión en Google Cloud** con esa misma cuenta. En Cloud Shell ya viene hecho. En tu computadora, el asistente ejecutará los comandos de login, pero **tú completas el inicio de sesión en el navegador** que se abre.
3. **Usar un asistente con acceso a terminal** (modo agente), para que pueda ejecutar comandos. Si solo tienes un chat sin terminal, usa la guía manual de [USO.md](USO.md).
4. **Aprobar las instalaciones**: el IDE te pedirá permiso antes de ejecutar comandos. Lee qué va a instalar y acepta.
5. Tener el tema de la ruleta: https://project-randomizer-102be.web.app/

---

## Prompt A — IDE en tu computadora

Abre una **carpeta vacía** en tu IDE, abre el chat del asistente en modo agente, reemplaza `TU_TEMA` y pega:

```text
Quiero montar y construir un juego web con IA en esta carpeta. Hazlo tú ejecutando los comandos en la terminal, paso a paso. Antes de instalar cualquier cosa, dime qué vas a instalar y espera mi confirmación. Si algo requiere que yo haga algo en el navegador, dímelo claramente y espera.

PARTE 1 — Prerrequisitos (comprueba cada uno con --version; instala solo lo que falte)
- git
- Python 3.10 o superior
- Google Cloud CLI (gcloud). Instalación según mi sistema: macOS `brew install --cask google-cloud-sdk`; Windows `winget install Google.CloudSDK` (o usa WSL); Linux https://cloud.google.com/sdk/docs/install. Si el comando de instalación falla, dime el error real y busca la guía oficial.
Windows: si no hay WSL, usa PowerShell y adapta los comandos (.venv\Scripts\...). Avísame de lo que no puedas verificar.

PARTE 2 — Inicio de sesión (yo completo el navegador)
1. Ejecuta `gcloud auth login` y espera a que yo termine en el navegador (debo usar mi @gmail.com personal con los créditos).
2. Ejecuta `gcloud auth application-default login` y espera igual. Este es el que usa el SDK; sin él da error de "Reauthentication".
3. Pídeme el ID de mi proyecto de Google Cloud con créditos (lo veo en console.cloud.google.com). Luego:
   `gcloud config set project ID` y `gcloud auth application-default set-quota-project ID`.
   No uses ni toques ningún otro proyecto de Google Cloud.

PARTE 3 — Proyecto base
1. Clona https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git dentro de esta carpeta (en una subcarpeta "juego") y trabaja ahí.
2. Lee README.md y USO.md.
3. Ejecuta `bash setup.sh` (en Windows sin WSL, sigue los pasos manuales de USO.md). Debe terminar con una llamada real a Gemini que responde.
4. Si algo falla, diagnostica con el mensaje real; nunca inventes uno. Reglas:
   - Solo Vertex AI con el SDK google-genai. NO AI Studio ni API keys.
   - GOOGLE_CLOUD_LOCATION debe ser "global" (los Gemini 3.x dan 404 en us-central1).
   - Si hay 404 de modelo, corre `.venv/bin/python probe.py` y usa la combinación que diga OK.
   - 403: puede faltar facturación vinculada al proyecto, o la API de Vertex; dime exactamente qué debo hacer yo.
5. No guardes claves ni credenciales en el repo. No hagas commit de .env.

PARTE 4 — El juego
Tema: TU_TEMA

Reemplaza la tarjeta "Demo" de index.html por un juego completo sobre ese tema, en un solo index.html.
- Al menos una llamada en vivo a Gemini con la función askAI() que ya existe (diálogos de enemigos, eventos o desafíos generados en tiempo real).
- Si la llamada falla, muestra el error real con un botón de reintentar. No inventes respuestas de respaldo.
- Que se vea bien en proyector y se entienda sin instrucciones.
- Mantén la tarjeta "Probar Gemini" arriba.
Tengo unos 50 minutos: primero una versión jugable mínima, pruébala, y luego mejórala.
Si necesitas rutas nuevas en app.py, añádelas sin romper /api/ai.

Al terminar, dime cómo abrirlo (http://localhost:8080) y cómo volver a levantarlo otro día.
```

---

## Prompt B — Cloud Shell

Abre Cloud Shell con tu @gmail.com (ya estás autenticado), selecciona tu proyecto con créditos, inicia el asistente (Gemini CLI) y pega:

```text
Quiero montar y construir un juego web con IA. Hazlo tú ejecutando los comandos, paso a paso.

PARTE 1 — Setup
1. Clona https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git en una carpeta "juego" y entra en ella.
2. Lee README.md y USO.md.
3. Ejecuta `bash setup.sh`. Debe terminar con una llamada real a Gemini que responde.
4. Si algo falla, diagnostica con el mensaje real; nunca inventes uno. Reglas:
   - Solo Vertex AI con el SDK google-genai. NO AI Studio ni API keys.
   - GOOGLE_CLOUD_LOCATION debe ser "global".
   - Si hay 404 de modelo, corre `.venv/bin/python probe.py` y usa la combinación que diga OK.
   - Si falta proyecto o facturación, dime exactamente qué hacer yo; no toques otros proyectos.
5. No guardes claves en el repo. No hagas commit de .env.

PARTE 2 — El juego
Tema: TU_TEMA

Reemplaza la tarjeta "Demo" de index.html por un juego completo sobre ese tema, en un solo index.html.
- Al menos una llamada en vivo a Gemini con askAI() (diálogos de enemigos, eventos o desafíos generados en tiempo real).
- Si la llamada falla, muestra el error real con un botón de reintentar. No inventes respuestas de respaldo.
- Que se vea bien en proyector y se entienda sin instrucciones.
- Mantén la tarjeta "Probar Gemini" arriba.
Tengo unos 50 minutos: primero una versión jugable mínima, pruébala, y luego mejórala.

Al terminar, dime cómo abrirlo (Web Preview → puerto 8080).
```

---

## Si el asistente se atasca
Pégale el mensaje de error completo. Si sigue sin avanzar, usa la guía manual de [USO.md](USO.md).
