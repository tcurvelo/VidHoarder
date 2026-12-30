FROM python:3.12-alpine AS prod

WORKDIR /app
EXPOSE 3000
ENV PATH=/app/.venv/bin:$PATH

RUN apk add --no-cache ffmpeg

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    --mount=type=bind,from=ghcr.io/astral-sh/uv:latest,source=/uv,target=/bin/uv \
    uv sync --frozen --no-dev

COPY . .

CMD ["./main.py"]
