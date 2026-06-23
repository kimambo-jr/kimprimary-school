#!/bin/bash
# Kim Primary School - Deployment Script
set -e

echo "========================================"
echo "  Kim Primary School - Deployment"
echo "========================================"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check for Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker not found. Please install Docker first.${NC}"
    exit 1
fi

# Check for docker-compose
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null 2>&1; then
    echo -e "${RED}Docker Compose not found.${NC}"
    exit 1
fi

echo -e "${YELLOW}Setting up environment...${NC}"
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${YELLOW}Created .env file from .env.example. Please update it with your settings.${NC}"
fi

echo -e "${YELLOW}Building Docker containers...${NC}"
docker-compose build

echo -e "${YELLOW}Starting services...${NC}"
docker-compose up -d db
sleep 5

echo -e "${YELLOW}Running migrations...${NC}"
docker-compose run --rm web python manage.py migrate --noinput

echo -e "${YELLOW}Collecting static files...${NC}"
docker-compose run --rm web python manage.py collectstatic --noinput --clear

echo -e "${YELLOW}Seeding data...${NC}"
docker-compose run --rm web python manage.py seed_data

echo -e "${YELLOW}Starting all services...${NC}"
docker-compose up -d

echo -e "${GREEN}"
echo "========================================"
echo "  Deployment Complete!"
echo "========================================"
echo -e "${NC}"
echo "  Website: http://localhost"
echo "  Admin:   http://localhost/admin/"
echo "  Dashboard: http://localhost/dashboard/"
echo "  API:     http://localhost/api/"
echo ""
echo "  Login: admin / admin123"
echo ""
echo -e "${YELLOW}Don't forget to update your .env file with production settings!${NC}"
