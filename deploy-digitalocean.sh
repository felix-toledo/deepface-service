#!/bin/bash

# Script de deployment para Digital Ocean
# Este script asume que ya tienes Docker instalado en tu Droplet

echo "🚀 Iniciando deployment de Face Recognition Service..."

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Verificar que Docker está instalado
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker no está instalado. Instalando...${NC}"
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    systemctl start docker
    systemctl enable docker
fi

# Verificar que Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo -e "${BLUE}📦 Instalando Docker Compose...${NC}"
    curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    chmod +x /usr/local/bin/docker-compose
fi

# Detener contenedores anteriores si existen
echo -e "${BLUE}🛑 Deteniendo contenedores anteriores...${NC}"
docker-compose down 2>/dev/null || true

# Limpiar imágenes antiguas (opcional, descomentar si quieres)
# docker system prune -af

# Construir nueva imagen
echo -e "${BLUE}🔨 Construyendo imagen Docker...${NC}"
docker-compose build --no-cache

# Iniciar servicios
echo -e "${BLUE}🚀 Iniciando servicios...${NC}"
docker-compose up -d

# Esperar a que el servicio esté listo
echo -e "${BLUE}⏳ Esperando a que el servicio esté listo...${NC}"
sleep 10

# Verificar estado
echo -e "${BLUE}🔍 Verificando estado del servicio...${NC}"
if curl -f http://localhost:5000/health &> /dev/null; then
    echo -e "${GREEN}✅ Servicio desplegado exitosamente!${NC}"
    echo -e "${GREEN}📡 API disponible en: http://$(curl -s ifconfig.me):5000${NC}"
else
    echo -e "${RED}❌ El servicio no responde. Verificando logs...${NC}"
    docker-compose logs --tail=50
    exit 1
fi

# Mostrar logs
echo -e "${BLUE}📋 Últimos logs:${NC}"
docker-compose logs --tail=20

echo ""
echo -e "${GREEN}✨ Deployment completado!${NC}"
echo ""
echo "📝 Comandos útiles:"
echo "  - Ver logs en tiempo real: docker-compose logs -f"
echo "  - Reiniciar servicio: docker-compose restart"
echo "  - Detener servicio: docker-compose down"
echo "  - Ver estado: docker-compose ps"

