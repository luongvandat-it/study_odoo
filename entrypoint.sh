#!/bin/bash

source /opt/odoo/venv/bin/activate
exec python3.11 /opt/odoo/odoo-bin --config=/opt/odoo/config/odoo.conf --without-demo=all "$@"
