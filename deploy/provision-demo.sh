#!/usr/bin/env bash
set -euo pipefail

app_dir=/srv/rec-website
database_name=rec_website
database_user=rec_user
database_password="$(openssl rand -hex 24)"
flask_secret="$(openssl rand -hex 48)"
database_url="postgresql+psycopg://${database_user}:${database_password}@127.0.0.1:5432/${database_name}"

sudo -u postgres psql \
    --set=database_name="$database_name" \
    --set=database_user="$database_user" \
    --set=database_password="$database_password" <<'SQL'
SELECT format('CREATE ROLE %I LOGIN', :'database_user')
WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = :'database_user') \gexec
ALTER ROLE :"database_user" PASSWORD :'database_password';
SELECT format('CREATE DATABASE %I OWNER %I', :'database_name', :'database_user')
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = :'database_name') \gexec
SQL

install -o root -g www-data -m 0640 /dev/null /etc/rec-website.env
printf 'SECRET_KEY=%s\nDATABASE_URL=%s\n' "$flask_secret" "$database_url" > /etc/rec-website.env

chown -R recapp:www-data "$app_dir"
find "$app_dir" -path "$app_dir/.venv" -prune -o -type d -exec chmod u=rwx,g=rx,o= {} +
find "$app_dir" -path "$app_dir/.venv" -prune -o -type f -exec chmod u=rw,g=r,o= {} +

python3 -m venv "$app_dir/.venv"
"$app_dir/.venv/bin/python" -m pip install --upgrade pip
"$app_dir/.venv/bin/python" -m pip install -r "$app_dir/requirements.txt"
chown -R recapp:www-data "$app_dir/.venv"
find "$app_dir/.venv/bin" -maxdepth 1 -type f -exec chmod u=rwx,g=rx,o= {} +

sudo -u recapp -g www-data bash -c \
    "set -a; source /etc/rec-website.env; set +a; cd '$app_dir'; .venv/bin/flask --app run.py init-db --seed; .venv/bin/flask --app run.py upgrade-db"

install -o root -g root -m 0644 "$app_dir/deploy/rec-website.service" /etc/systemd/system/rec-website.service
install -o root -g root -m 0644 "$app_dir/deploy/nginx.conf" /etc/nginx/sites-available/rec-website
ln -sfn /etc/nginx/sites-available/rec-website /etc/nginx/sites-enabled/rec-website
rm -f /etc/nginx/sites-enabled/default

nginx -t
systemctl daemon-reload
systemctl enable --now rec-website nginx
systemctl restart rec-website
systemctl reload nginx

ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw --force enable

systemctl --no-pager --full status rec-website
curl --fail --silent --show-error --head http://127.0.0.1/en
