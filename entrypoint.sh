#!/bin/bash

set -e

uv run flask --app /app/src/app.py run --host=0.0.0.0 --port=5000 