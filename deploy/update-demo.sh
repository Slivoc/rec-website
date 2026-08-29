#!/usr/bin/env bash
set -euo pipefail

app_dir=/srv/rec-website
backup_dir=/var/backups/rec-website
demo_hostname=rec-demo.sproutt.io
timestamp="$(date -u +%Y%m%d_%H%M%S)"

cd "$app_dir"

if ! git diff --quiet || ! git diff --cached --quiet; then
    echo "Tracked files have local changes; refusing to overwrite them." >&2
    git status --short
    exit 1
fi

install -d -o postgres -g postgres -m 0700 "$backup_dir"
sudo -u postgres pg_dump \
    --format=custom \
    --file="$backup_dir/rec_website_${timestamp}.dump" \
    rec_website

git fetch origin main
git merge --ff-only origin/main

"$app_dir/.venv/bin/python" -m pip install -r "$app_dir/requirements.txt"
sudo -u recapp -g www-data bash -c \
    "set -a; source /etc/rec-website.env; set +a; cd '$app_dir'; .venv/bin/flask --app run.py upgrade-db"

install -o root -g root -m 0644 deploy/rec-website.service /etc/systemd/system/rec-website.service
install -o root -g root -m 0644 deploy/nginx.conf /etc/nginx/sites-available/rec-website
nginx -t
systemctl daemon-reload
systemctl restart rec-website
systemctl reload nginx

curl --fail --silent --show-error --head \
    --retry 10 --retry-delay 1 --retry-all-errors \
    --resolve "$demo_hostname:443:127.0.0.1" \
    "https://$demo_hostname/en" >/dev/null
curl --fail --silent --show-error --head \
    --retry 10 --retry-delay 1 --retry-all-errors \
    --resolve "$demo_hostname:443:127.0.0.1" \
    "https://$demo_hostname/it" >/dev/null

echo "REC demo updated to $(git rev-parse --short HEAD)."
echo "Database backup: $backup_dir/rec_website_${timestamp}.dump"
