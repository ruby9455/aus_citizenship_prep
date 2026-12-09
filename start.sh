#!/usr/bin/env bash
# Launch the citizenship test prep app on your own computer (needs uv: https://docs.astral.sh/uv/).
#   ./start.sh                   -> http://localhost:8731 (this computer only)
#   PORT=9000 ./start.sh         -> different port
#   HOST=0.0.0.0 ./start.sh      -> also reachable from other devices on your network (only on a network you trust)
# Progress is saved per profile name in progress.db, so the same name works on every device that reaches this server.
set -euo pipefail
cd "$(dirname "$0")"

PORT="${PORT:-8731}"
HOST="${HOST:-127.0.0.1}"

echo "Citizenship Prep"
echo "  This computer:   http://localhost:$PORT"
[ "$HOST" = "127.0.0.1" ] || echo "  Other devices:   http://<this computer's IP address>:$PORT"
echo

exec uv run uvicorn server:app --host "$HOST" --port "$PORT" "$@"
