# Prompt para Cloud Shell

Para quien trabaja en Cloud Shell con Gemini CLI. Ahí ya estás autenticado, así que no hay login ni instalaciones.
Para un IDE en tu computadora usa [PROMPT-LOCAL.md](PROMPT-LOCAL.md).

## Lo que tienes que hacer TÚ (el asistente no puede)

1. **Canjear los créditos** con tu cuenta **@gmail.com personal** (no Workspace, no universitaria): https://g.dev/credits/gdg-cochabamba-2 (respaldo: https://g.dev/credits/gdg-cochabamba-2-bkp). Un canje por cuenta.
2. **Abrir Cloud Shell** con esa misma cuenta (https://console.cloud.google.com, icono `>_` arriba a la derecha) y **seleccionar tu proyecto con créditos**: `gcloud config set project TU_ID`.
3. **Tener el tema** de la ruleta: https://project-randomizer-102be.web.app/

## Cómo usarlo

1. En Cloud Shell, inicia el asistente (Gemini CLI).
2. Reemplaza `TU_TEMA` en el prompt y pégalo.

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

## Si el asistente se atasca
Pégale el mensaje de error completo. Si sigue sin avanzar, usa la guía manual de [USO.md](USO.md).
