# Prompt para tu asistente de IA

Para Gemini CLI, Antigravity, Claude Code o cualquier asistente **con acceso a terminal**. Abre una terminal (Cloud Shell o local), inicia el asistente y pega el prompt.

**Antes, lo que tú haces a mano** (el asistente no puede): canjear los créditos con tu @gmail.com (https://g.dev/credits/gdg-cochabamba-2) y, si estás en local, autenticarte con `gcloud auth application-default login`.

Reemplaza `TU_TEMA` por el que te dio la ruleta (https://project-randomizer-102be.web.app/).

---

```text
Quiero montar y construir un juego web con IA. Hazlo tú, paso a paso, ejecutando los comandos.

PARTE 1 — Setup
1. Clona https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git en una carpeta "juego" y entra en ella.
2. Lee README.md y USO.md.
3. Ejecuta `bash setup.sh`. Debe terminar con una llamada real a Gemini que responde.
4. Si algo falla, diagnostica con el mensaje real (nunca inventes uno). Reglas del proyecto:
   - Se usa Vertex AI con el SDK google-genai, NO AI Studio ni API keys.
   - GOOGLE_CLOUD_LOCATION debe ser "global" (los Gemini 3.x dan 404 en us-central1).
   - Si hay 404 de modelo, corre `.venv/bin/python probe.py` y usa la combinación que diga OK.
   - Si pide reautenticar en local: `gcloud auth application-default login`.
   - Si falta proyecto o facturación, dime exactamente qué hacer yo; no toques otros proyectos de Google Cloud.
5. No guardes claves ni credenciales en el repo. No hagas commit de .env.

PARTE 2 — El juego
Tema: TU_TEMA

Reemplaza la tarjeta "Demo" de index.html por un juego completo sobre ese tema, en un solo index.html.
Requisitos:
- Al menos una llamada en vivo a Gemini mediante la función askAI() que ya existe (por ejemplo diálogos de enemigos, eventos o desafíos generados en tiempo real).
- Muestra un error visible si la llamada falla, con un botón de reintentar. No inventes respuestas de respaldo.
- Que se vea bien en pantalla de proyector y se entienda sin instrucciones.
- Mantén la tarjeta "Probar Gemini" arriba.
Tienes unos 50 minutos: empieza con una versión jugable mínima, pruébala y luego mejórala.
Si necesitas rutas nuevas en app.py, añádelas sin romper /api/ai.

Al terminar, dime cómo abrirlo (Web Preview en puerto 8080 si estoy en Cloud Shell, o http://localhost:8080 en local).
```

---

## Si el asistente se atasca
Pégale el mensaje de error completo. Si sigue sin avanzar, vuelve a la guía manual en [USO.md](USO.md).
