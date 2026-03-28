#!/bin/bash
# Fast dev startup - runs all 3 services WITHOUT Docker

set -e
ROOT=$(cd "$(dirname "$0")" && pwd)

echo "============================================"
echo "  Resume Gap Analyzer - Dev Mode"
echo "============================================"

# ── 1. Python NLP Service ─────────────────────
start_nlp() {
  echo ""
  echo "▶ Starting NLP Service (port 8000)..."
  cd "$ROOT/nlp-service"

  if [ ! -d ".venv" ]; then
    echo "  Creating virtual environment..."
    python3 -m venv .venv
  fi

  source .venv/bin/activate
  pip install -q -r requirements.txt
  echo "  NLP Service ready → http://localhost:8000"
  uvicorn app.main:app --host 0.0.0.0 --port 8000 &
  NLP_PID=$!
  deactivate
  echo $NLP_PID > /tmp/nlp.pid
}

# ── 2. Spring Boot Backend ───────────────────
start_backend() {
  echo ""
  echo "▶ Starting Spring Boot Backend (port 8080)..."
  cd "$ROOT/backend"

  if ! command -v mvn &>/dev/null; then
    # Try mvnw if mvn not installed
    if [ ! -f "./mvnw" ]; then
      echo "  Downloading Maven wrapper..."
      mvn -N io.takari:maven:wrapper 2>/dev/null || \
      curl -sL https://repo.maven.apache.org/maven2/io/takari/maven/wrapper/0.5.6/wrapper-0.5.6.jar -o .mvn/wrapper/maven-wrapper.jar 2>/dev/null || true
    fi
    MVN_CMD="./mvnw"
  else
    MVN_CMD="mvn"
  fi

  NLP_SERVICE_URL=http://localhost:8000 \
  SPRING_PROFILES_ACTIVE=dev \
  $MVN_CMD spring-boot:run -q &
  BACKEND_PID=$!
  echo $BACKEND_PID > /tmp/backend.pid
  echo "  Backend starting → http://localhost:8080"
}

# ── 3. React Frontend ────────────────────────
start_frontend() {
  echo ""
  echo "▶ Starting React Frontend (port 5173)..."
  cd "$ROOT/frontend"

  if [ ! -d "node_modules" ]; then
    echo "  Installing npm packages..."
    npm install
  fi

  npm run dev &
  FRONTEND_PID=$!
  echo $FRONTEND_PID > /tmp/frontend.pid
  echo "  Frontend → http://localhost:5173"
}

# ── Cleanup on Ctrl+C ────────────────────────
cleanup() {
  echo ""
  echo "Stopping all services..."
  [ -f /tmp/nlp.pid ]      && kill $(cat /tmp/nlp.pid)      2>/dev/null; rm -f /tmp/nlp.pid
  [ -f /tmp/backend.pid ]  && kill $(cat /tmp/backend.pid)  2>/dev/null; rm -f /tmp/backend.pid
  [ -f /tmp/frontend.pid ] && kill $(cat /tmp/frontend.pid) 2>/dev/null; rm -f /tmp/frontend.pid
  exit 0
}
trap cleanup INT TERM

# ── Start all ────────────────────────────────
start_nlp
start_backend
start_frontend

echo ""
echo "============================================"
echo "  All services starting up!"
echo "  → App:     http://localhost:5173"
echo "  → API:     http://localhost:8080"
echo "  → NLP:     http://localhost:8000"
echo "  → Swagger: http://localhost:8080/swagger-ui.html"
echo ""
echo "  Press Ctrl+C to stop all services"
echo "============================================"

wait
