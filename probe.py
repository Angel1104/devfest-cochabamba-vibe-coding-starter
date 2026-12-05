"""Prueba qué modelo/región responde en tu proyecto. Uso: python probe.py"""
import os
import subprocess

from dotenv import load_dotenv
from google import genai

load_dotenv()
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "TRUE"
if not os.environ.get("GOOGLE_CLOUD_PROJECT"):
    os.environ["GOOGLE_CLOUD_PROJECT"] = subprocess.check_output(
        ["gcloud", "config", "get-value", "project"], text=True).strip()
print("Proyecto:", os.environ["GOOGLE_CLOUD_PROJECT"])

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
for loc in ["us-central1", "global"]:
    os.environ["GOOGLE_CLOUD_LOCATION"] = loc
    client = genai.Client()  # se guarda en una variable: si no, el GC lo cierra
    for mod in MODELS:
        try:
            r = client.models.generate_content(model=mod, contents="Di hola en 3 palabras")
            print(f"OK   {loc} / {mod}: {r.text.strip()}")
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {loc} / {mod}: {str(e)[:160]}")
