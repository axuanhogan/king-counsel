#!/usr/bin/env sh
set -e

OLLAMA_HOST="${OLLAMA_HOST:-http://ollama}"
case "$OLLAMA_HOST" in
    *:[0-9]*) ;;
    *) OLLAMA_HOST="${OLLAMA_HOST}:${OLLAMA_PORT:-11434}" ;;
esac

echo "Waiting for Ollama at ${OLLAMA_HOST} ..."
until curl -sf "${OLLAMA_HOST}/api/tags" >/dev/null 2>&1; do
    sleep 3
done
echo "Ollama is ready."

# Pull the models the app needs (no-op if they already exist locally).
for model in "${OLLAMA_EMBED_MODEL}" "${OLLAMA_CHAT_MODEL}"; do
    [ -z "${model}" ] && continue
    echo "Ensuring model is available: ${model}"
    if ! curl -sf -X POST "${OLLAMA_HOST}/api/pull" \
            -H "Content-Type: application/json" \
            -d "{\"model\": \"${model}\", \"stream\": false}" >/dev/null; then
        echo "ERROR: failed to pull model '${model}'." >&2
        exit 1
    fi
done

echo "Starting application ..."
exec "$@"
