#!/bin/bash

set -e

uv run streamlit run /app/src/app.py --server.address=0.0.0.0 --server.port=5000