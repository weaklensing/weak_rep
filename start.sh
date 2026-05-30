#!/bin/bash

if [ ! -f .env ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo "Please edit .env file with your configuration."
fi

echo "Starting OpenCode LLM Router..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
