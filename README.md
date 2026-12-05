# Base Vibe Coding — DevFest Cochabamba 2026

Backend FastAPI + `google-genai` sobre **Vertex AI** (`gemini-3.8-flash`). Frontend en un solo `index.html`.

## Cloud Shell (recomendado)

```bash
git clone https://github.com/Angel1104/devfest-cochabamba-vibe-coding-starter.git base && cd base
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
sed -i "s/tu-id-de-proyecto-gcp/$(gcloud config get-value project)/" .env
gcloud services enable aiplatform.googleapis.com
uvicorn app:app --host 0.0.0.0 --port 8080
```

Abre **Web Preview → Preview on port 8080** y pulsa **Probar Gemini**. Si ves ✅, ya puedes construir tu juego.

## Qué editar
- `index.html`: tu juego. Usa `askAI(prompt, {system, json})` para llamar a Gemini en vivo.
- `app.py`: solo si necesitas más rutas. `/api/ai` es genérica.

## Errores comunes
| Síntoma | Causa |
|---|---|
| `404 NOT_FOUND` del modelo | Modelo retirado o no disponible en la región. Cambia `GEMINI_MODEL` en `.env` (p. ej. `gemini-3.5-flash-lite`) (la región debe ser `global`: los Gemini 3.x dan 404 en `us-central1`). `gemini-2.5-flash` se retiró en Vertex el 20-oct-2026 |
| `Falta GOOGLE_CLOUD_PROJECT` | `.env` sin completar |
| No sé qué modelo funciona | `python probe.py` prueba modelos y regiones y dice cuál responde |
| `403` / `PERMISSION_DENIED` | Proyecto sin créditos/facturación, o API Vertex AI no habilitada |
| `Reauthentication` / `credentials` | Fuera de Cloud Shell: `gcloud auth application-default login` |
| Créditos rechazados | Solo cuentas @gmail.com personales, un canje por cuenta |

`examples/ventures-game/` contiene un juego completo de referencia (eventos generados por IA con salida JSON estructurada).
