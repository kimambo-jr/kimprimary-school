#!/bin/bash
# Deploy to Railway
set -e

echo "=== Deploying Kim Primary School to Railway ==="

# Install Railway CLI if not present
if ! command -v railway &> /dev/null; then
    echo "Installing Railway CLI..."
    curl -fsSL https://railway.app/install.sh | sh
fi

# Login
echo "Please login to Railway:"
railway login

# Init project
railway init

# Add PostgreSQL
railway add postgres

# Set environment variables
railway variables set DJANGO_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))")
railway variables set DJANGO_DEBUG=False
railway variables set DJANGO_ALLOWED_HOSTS=\${{RAILWAY_STATIC_URL}}

# Create Procfile
cat > Procfile << EOF
web: gunicorn config.wsgi:application --bind 0.0.0.0:\$PORT --workers 4 --timeout 120
release: python manage.py migrate --noinput && python manage.py seed_data
EOF

# Create runtime.txt
echo "python-3.12" > runtime.txt

# Deploy
git add .
git commit -m "Initial deploy"
railway up

echo "=== Deployment Complete ==="
