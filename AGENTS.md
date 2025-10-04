# Repository Guidelines

## Project Structure & Module Organization
`docker-compose.yml` in the repo root provisions ZooKeeper, a three-broker Kafka cluster, and the Kafka UI; keep infrastructure assets here with `README.md`. Add client code under `src/` and mirror tests in `tests/` so execution and verification stay separate. Suggested layout:
```
src/producers/
src/consumers/
tests/integration/
scripts/
```
Store automation scripts in `scripts/` with executable permissions for CI or local reuse.

## Build, Test, and Development Commands
- `docker compose up -d` — boot the cluster in detached mode for local experiments.
- `docker compose ps` — verify brokers and the UI are healthy before running clients.
- `docker compose logs -f kafka-1` — tail broker logs while debugging topic creation or consumer lag.
- `docker compose down -v` — stop services and wipe volumes when you need a clean state.

## Coding Style & Naming Conventions
Indent YAML with two spaces. Shell scripts should begin with `#!/usr/bin/env bash` plus `set -euo pipefail`. Name Kafka topics in kebab-case (`orders-created`) and align package or module names with their role (`producer`, `consumer`, `monitor`). Document non-default configuration alongside the compose file in short Markdown notes.

## Testing Guidelines
Favor integration tests that publish and consume through the compose-hosted cluster. Place test files under `tests/` and suffix them with `_test.py`, `_test.sh`, or the language norm. Use Docker to drive assertions against the running stack, e.g. `docker compose exec kafka-1 kafka-topics --bootstrap-server kafka-1:9092 --list`. Cover topic lifecycle (create, produce, consume) before requesting review.

## Commit & Pull Request Guidelines
Write commits in the imperative mood with a concise subject (<60 chars), mirroring the `Initial commit`. Pull requests should include: a change summary, evidence of local testing (`docker compose ps`, sample client output, etc.), and follow-up tasks or TODOs. Link related issues and request review before merge so broker settings stay coordinated.

## Security & Configuration Tips
Keep credentials and API keys out of the repo; prefer environment variables or ignored `.env` files. Document any new ports or services in `README.md` and default them to localhost bindings. Test container image upgrades in a branch before landing them on `main` to avoid broker incompatibilities.
