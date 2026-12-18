#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py seed
# cria o login da cliente na primeira vez (usa DJANGO_SUPERUSER_USERNAME / _EMAIL / _PASSWORD)
python manage.py createsuperuser --no-input || true
