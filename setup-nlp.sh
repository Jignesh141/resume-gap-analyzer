#!/bin/bash
# One-time setup: installs Python deps and pre-downloads the NLP model
# Run this ONCE before using run-dev.sh to avoid slow first startup

set -e
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT/nlp-service"

echo "Setting up NLP service..."

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

source .venv/bin/activate
pip install -r requirements.txt

echo ""
echo "Pre-downloading sentence-transformers model (one-time, ~90MB)..."
python3 -c "
from sentence_transformers import SentenceTransformer
print('Downloading all-MiniLM-L6-v2...')
model = SentenceTransformer('all-MiniLM-L6-v2')
print('Model downloaded and cached!')
"

deactivate
echo ""
echo "✓ NLP service ready. Now run: ./run-dev.sh"
