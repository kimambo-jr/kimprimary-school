#!/bin/bash
set -e

echo "=== Kim Primary School - Docker Deployment ==="

# Generate secret key
SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))")

# Create .env file
cat > .env << EOF
DJANGO_SECRET_KEY=$SECRET
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=localhost,yourdomain.com
DB_ENGINE=django.db.backends.postgresql
DB_NAME=kimprimary
DB_USER=kimprimary
DB_PASSWORD=changeme123
DB_HOST=db
DB_PORT=5432
CORS_ALLOWED_ORIGINS=http://localhost
EOF

# Build and start
docker compose up -d --build

echo ""
echo "=== Deployment Complete ==="
echo " Website: http://localhost"
echo " Admin: http://localhost/admin/"
echo " Login: admin / admin123"
