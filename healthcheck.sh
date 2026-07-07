#!/bin/bash

echo "===== Python ====="
which python

echo ""
echo "===== Packages ====="
pip list | egrep "ollama|netmiko|networkx|PyYAML"

echo ""
echo "===== Ollama ====="
curl -s http://localhost:11434/api/tags

echo ""
echo "===== Models ====="
ollama list

echo ""
echo "===== Project Files ====="
ls -1 *.py *.yaml 2>/dev/null
