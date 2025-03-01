#!/bin/bash

FOLDER_NAME=$(basename "$(pwd)")

is_running() {
    docker inspect -f '{{.State.Running}}' "$1" 2>/dev/null
}

if [ "$(is_running "${FOLDER_NAME}-odoo-1")" == "true" ]; then
    docker restart "${FOLDER_NAME}-odoo-1"
else
    docker compose -f compose.yaml up -d
    sleep 4
fi

if command -v ccze &>/dev/null; then
    docker exec -it "${FOLDER_NAME}-odoo-1" tail -f /var/log/odoo/odoo.log | ccze -A
else
    docker exec -it "${FOLDER_NAME}-odoo-1" tail -f /var/log/odoo/odoo.log
fi
