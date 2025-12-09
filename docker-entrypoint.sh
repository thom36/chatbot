#!/bin/sh
set -e

wait_for_port() {
  python - <<'PY'
import socket, time, sys
host = '127.0.0.1'
port = 8501
timeout = 60
start = time.time()
while True:
    try:
        with socket.create_connection((host, port), timeout=1):
            print('Port is open')
            sys.exit(0)
    except Exception:
        if time.time() - start > timeout:
            print('Timeout waiting for port', port)
            sys.exit(1)
        time.sleep(1)
PY
}

# If command-line args were provided, run them (docker-compose command overrides)
if [ "$#" -gt 0 ]; then
  exec "$@"
else
  # Start Streamlit in background, then wait for it to accept connections.
  streamlit run app/app_streamlit.py --server.port=8501 --server.address=0.0.0.0 --server.headless=true --logger.level=error &
  STREAMLIT_PID=$!

  # Wait for Streamlit to be ready on localhost:8501
  if wait_for_port; then
    echo "Streamlit is up (pid $STREAMLIT_PID)"
  else
    echo "Streamlit did not start in time" >&2
  fi

  # If NGROK_AUTH_TOKEN is provided, create an ngrok tunnel and print the public URL.
  if [ -n "$NGROK_AUTH_TOKEN" ]; then
    python - <<'PY'
import os
from pyngrok import ngrok
token = os.getenv('NGROK_AUTH_TOKEN')
if token:
    try:
        ngrok.set_auth_token(token)
    except Exception as e:
        print('Warning: could not set ngrok auth token:', e)
    try:
        tunnel = ngrok.connect(8501)
        print(f"🌐 Public URL: {tunnel.public_url}")
    except Exception as e:
        print(f"Could not start ngrok tunnel: {e}")
PY
  fi

  # Wait on Streamlit process to keep container running and show its logs.
  wait $STREAMLIT_PID
fi
