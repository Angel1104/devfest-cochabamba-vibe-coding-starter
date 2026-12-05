#!/usr/bin/env bash
# Setup de un solo comando para Cloud Shell: bash setup.sh
# Es idempotente: puedes correrlo varias veces sin romper nada.
set -euo pipefail
cd "$(dirname "$0")"

say() { printf '\n▶ %s\n' "$*"; }
die() { printf '\n❌ %s\n' "$*" >&2; exit 1; }

command -v gcloud >/dev/null || die "No encuentro gcloud. Abre Cloud Shell desde console.cloud.google.com."

say "Proyecto"
PROJECT="$(gcloud config get-value project 2>/dev/null || true)"
[ -n "$PROJECT" ] || die "No hay proyecto activo. Ejecuta: gcloud config set project TU_ID_DE_PROYECTO  y vuelve a correr bash setup.sh"
echo "$PROJECT"

say "Facturación"
BILLING="$(gcloud billing projects describe "$PROJECT" --format='value(billingEnabled)' 2>/dev/null || true)"
case "$BILLING" in
  True)  echo "vinculada ✅" ;;
  False) die "El proyecto $PROJECT NO tiene facturación vinculada. Canjea los créditos y vincula la cuenta de facturación al proyecto (console.cloud.google.com/billing)." ;;
  *)     echo "no pude comprobarla (sin permiso); sigo y lo sabremos en la prueba final" ;;
esac

say "Habilitando Vertex AI (puede tardar ~1 min)"
gcloud services enable aiplatform.googleapis.com

say "Entorno Python"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
echo "dependencias listas ✅"

say "Archivo .env"
[ -f .env ] || cp .env.example .env
set_kv() {  # set_kv CLAVE VALOR → reemplaza la línea o la agrega
  if grep -q "^$1=" .env; then sed "s|^$1=.*|$1=$2|" .env > .env.tmp && mv .env.tmp .env; else echo "$1=$2" >> .env; fi
}
set_kv GOOGLE_GENAI_USE_VERTEXAI TRUE
set_kv GOOGLE_CLOUD_PROJECT "$PROJECT"
set_kv GOOGLE_CLOUD_LOCATION global   # los Gemini 3.x dan 404 en us-central1
grep -q "^GEMINI_MODEL=" .env || echo "GEMINI_MODEL=gemini-3.8-flash" >> .env
sed 's/^/  /' .env

say "Prueba real de Gemini"
if ! .venv/bin/python - <<'PY'
import app
try:
    print("  Gemini responde:", app.generate("Di hola en 3 palabras", temperature=0).strip())
except Exception as e:
    print("  ", getattr(e, "detail", e))
    raise SystemExit(1)
PY
then
  die "Gemini no respondió (mensaje arriba). "Reauthentication" = en local corre: gcloud auth application-default login. 403 = permisos/facturación. 404 = modelo o región (prueba: .venv/bin/python probe.py)."
fi

say "Todo listo ✅  Abre Web Preview → Preview on port 8080"
echo "(Para volver a activar el entorno en otra terminal: source .venv/bin/activate)"
exec .venv/bin/uvicorn app:app --host 0.0.0.0 --port 8080
