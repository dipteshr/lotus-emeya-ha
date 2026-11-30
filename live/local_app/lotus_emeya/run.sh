#!/bin/sh
set -eu
if [ ! -s /config/lotus2mqtt.yml ]; then
  echo 'Missing /config/lotus2mqtt.yml. Generate it with the upstream configure command and copy it into this app configuration folder.' >&2
  exit 1
fi
exec /app/lotus2mqtt -c /config/lotus2mqtt.yml run
