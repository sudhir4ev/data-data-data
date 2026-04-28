# Sandbox Data Stack

## Prerequisites
- Docker Desktop (or Docker Engine + Compose plugin)
- GNU Make
- Python 3.11+ (for local scripts if needed)

## Startup
1. Copy environment template:
   - `cp .env.example .env`
2. Start services:
   - `docker compose up -d --build`

## Verification
- Check service status:
  - `docker compose ps`
- Check logs:
  - `docker compose logs -f`

## Reset
- Stop stack and remove project resources:
  - `docker compose down -v`

> Sandbox/testing only. This stack is not production hardened.
