FROM datluongdayone/odoo-18-enterprise:20250221

COPY ./dependencies.txt /opt/odoo/dependencies.txt

RUN apt-get update && apt-get install -y wget gnupg2 && \
    echo "deb http://apt.postgresql.org/pub/repos/apt/ bookworm-pgdg main" > /etc/apt/sources.list.d/pgdg.list && \
    wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | apt-key add - && \
    apt-get update && \
    apt-get install postgresql-client-16 -y && \
    rm -rf /var/lib/apt/lists/*

RUN /bin/bash -c "cd /opt/odoo && \
    source venv/bin/activate && \
    pip install -r dependencies.txt"

# COPY ./custom_addons /opt/odoo/custom_addons
COPY ./entrypoint.sh /opt/odoo/entrypoint.sh

EXPOSE 8069

RUN chmod +x /opt/odoo/entrypoint.sh

ENTRYPOINT ["/opt/odoo/entrypoint.sh"]
