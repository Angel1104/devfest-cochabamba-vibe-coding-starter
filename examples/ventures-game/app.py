"""Ventures: backend mínimo. Sirve index.html y expone /api/ai (Gemini en Vertex AI)."""
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai
from google.genai import types
from pydantic import BaseModel

os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "TRUE")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")

app = FastAPI()
_client = None


def client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client()  # lee GOOGLE_CLOUD_PROJECT / LOCATION del entorno
    return _client


# ---------- esquemas ----------
class State(BaseModel):
    month: int
    cash: int      # miles de USD
    morale: int    # 0-100
    product: int   # 0-100
    traction: int  # 0-100


class AiRequest(BaseModel):
    mode: Literal["event", "epilogue"] = "event"
    state: State
    history: list[str] = []
    outcome: str = ""  # solo epilogue: "win" | "cash" | "morale"


class Effects(BaseModel):
    cash: int
    morale: int
    product: int
    traction: int


class Choice(BaseModel):
    text: str
    effects: Effects


class GameEvent(BaseModel):
    title: str
    story: str
    choices: list[Choice]


class Epilogue(BaseModel):
    title: str
    story: str


def clamp(v: int, lo: int, hi: int) -> int:
    return max(lo, min(hi, v))


SYSTEM = (
    "Eres el narrador de 'Ventures', un juego de supervivencia de startups. "
    "El jugador es fundador/a. Escribe en español, tono ágil y con humor negro de Silicon Valley. "
    "Sé concreto: nombres de inversores, clientes y rivales inventados. Nunca repitas eventos del historial."
)


@app.post("/api/ai")
def ai(req: AiRequest):
    s = req.state
    ctx = (
        f"Mes {s.month}/12. Caja: {s.cash}k USD (gasto fijo mensual 40k). "
        f"Moral: {s.morale}/100. Producto: {s.product}/100. Tracción: {s.traction}/100.\n"
        f"Historial reciente: {' | '.join(req.history[-5:]) or 'ninguno'}"
    )
    if req.mode == "event":
        prompt = (
            f"{ctx}\n\nGenera UN evento dinámico coherente con este estado (si la caja es baja, "
            "presiona con dinero; si la moral es baja, conflictos de equipo, etc.). "
            "story: 2-3 frases. choices: exactamente 3 opciones con dilemas reales, "
            "cada una con efectos en cash (miles USD, -150..150), morale, product y traction (-25..25). "
            "Ninguna opción debe ser estrictamente mejor que las otras."
        )
        schema = GameEvent
    else:
        prompt = (
            f"{ctx}\nResultado final: {req.outcome}. Escribe un epílogo de 3-4 frases "
            "(title + story) que cierre la historia usando el historial."
        )
        schema = Epilogue

    try:
        resp = client().models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM,
                response_mime_type="application/json",
                response_schema=schema,
                temperature=1.0,
            ),
        )
        data = resp.parsed
        if data is None:
            raise ValueError("Respuesta vacía o no parseable")
    except Exception as e:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=f"Vertex AI: {e}")

    if req.mode == "event":
        data.choices = data.choices[:3]
        if len(data.choices) < 2:
            raise HTTPException(status_code=502, detail="El modelo devolvió menos de 2 opciones")
        for c in data.choices:  # el servidor es la autoridad sobre los rangos
            c.effects.cash = clamp(c.effects.cash, -150, 150)
            for k in ("morale", "product", "traction"):
                setattr(c.effects, k, clamp(getattr(c.effects, k), -25, 25))
    return data.model_dump()


@app.get("/")
def index():
    return FileResponse(Path(__file__).parent / "index.html")
