"""Base del taller Vibe Coding — DevFest Cochabamba 2026.

Backend mínimo: sirve index.html y expone /api/ai (Gemini en Vertex AI).
Para tu juego normalmente solo editas index.html y, si quieres, el prompt del sistema.
"""
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "TRUE")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

app = FastAPI()
_client = None


def client() -> genai.Client:
    global _client
    if _client is None:
        if not os.environ.get("GOOGLE_CLOUD_PROJECT"):
            raise RuntimeError("Falta GOOGLE_CLOUD_PROJECT (revisa tu .env)")
        _client = genai.Client()  # Vertex AI: usa las variables GOOGLE_* del entorno
    return _client


class AiRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    system: str = Field(default="", max_length=2000)  # rol/tono de la IA en tu juego
    json_mode: bool = False  # True → la respuesta es JSON válido (en `text`)
    temperature: float = Field(default=1.0, ge=0, le=2)


def generate(prompt: str, system: str = "", json_mode: bool = False, temperature: float = 1.0) -> str:
    try:
        resp = client().models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system or None,
                response_mime_type="application/json" if json_mode else "text/plain",
                temperature=temperature,
            ),
        )
        if not resp.text:
            raise ValueError("Respuesta vacía del modelo")
        return resp.text
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=f"Vertex AI: {e}")


@app.post("/api/ai")
def ai(req: AiRequest):
    return {"text": generate(req.prompt, req.system, req.json_mode, req.temperature)}


@app.get("/api/health")
def health():
    """Prueba de conexión real: hace una llamada mínima a Gemini."""
    t0 = time.time()
    text = generate("Responde solo con la palabra: OK", temperature=0)
    return {
        "ok": True,
        "model": MODEL,
        "project": os.environ.get("GOOGLE_CLOUD_PROJECT"),
        "location": os.environ.get("GOOGLE_CLOUD_LOCATION"),
        "reply": text.strip(),
        "ms": int((time.time() - t0) * 1000),
    }


@app.get("/")
def index():
    return FileResponse(Path(__file__).parent / "index.html")
