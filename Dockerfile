FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1

COPY pyproject.toml uv.lock README.md ./

RUN uv sync --frozen --no-install-project

COPY src ./src
COPY tests ./tests

RUN uv sync --frozen

CMD ["uv", "run", "--no-sync", "pytest", "-q"]
