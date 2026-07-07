#!/bin/bash

echo ""
echo "===================================="
echo " Network Copilot Startup"
echo "===================================="
echo ""

cd ~/network-copilot || exit 1

# Activate Python environment
source venv/bin/activate

echo "[OK] Virtual environment activated"

# Verify Ollama API
curl -s http://localhost:11434/api/tags >/dev/null

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Ollama is not running"
    echo ""
    echo "Try:"
    echo "sudo systemctl start ollama"
    echo ""
    exit 1
fi

echo "[OK] Ollama API reachable"

# Verify required packages

python - <<EOF
import ollama
import netmiko
import yaml
import networkx
print("[OK] Python dependencies verified")
EOF

if [ $? -ne 0 ]; then
    echo "[ERROR] Missing Python package"
    exit 1
fi

echo ""
echo "Starting Network Copilot..."
echo ""

python main.py
