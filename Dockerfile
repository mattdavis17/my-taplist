FROM --platform=arm64 ghcr.io/astral-sh/uv:debian

RUN mkdir /app 
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends gcc musl-dev linux-libc-dev

# Copy project files
COPY uv.lock .
COPY entrypoint.sh .
RUN chmod +x entrypoint.sh
COPY src ./src
COPY pyproject.toml .

RUN uv sync

EXPOSE 5000
ENTRYPOINT [ "/app/entrypoint.sh" ]