#!/bin/bash

set -o errexit
set -o pipefail
set -o nounset


python manage.py migrate

python manage.py shell <<EOF
from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print('Superuser created with username: admin and password: admin')
else:
    print('Superuser already exists.')
EOF

python manage.py runserver 0.0.0.0:8000
