FROM mcr.microsoft.com/vscode/devcontainers/python:3.12-bookworm

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends postgresql-client

# Download and install uv
COPY --from=ghcr.io/astral-sh/uv:0.10.9 /uv /uvx /bin/
ENV UV_SYSTEM_PYTHON=1

COPY setup-env.py /usr/local/bin/setup-env
RUN chmod +x /usr/local/bin/setup-env

USER vscode
ENV PATH="/home/vscode/.local/bin/:$PATH"
