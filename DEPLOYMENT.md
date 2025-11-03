# 🚀 Guía de Deployment en Digital Ocean

## Requisitos Previos

1. Una cuenta en [Digital Ocean](https://www.digitalocean.com/)
2. Un Droplet creado (recomendado: Ubuntu 22.04 LTS)
3. Acceso SSH a tu Droplet

### Especificaciones Recomendadas del Droplet

Para este servicio de reconocimiento facial, necesitas recursos considerables:

- **CPU**: Mínimo 2 vCPUs (recomendado: 4 vCPUs)
- **RAM**: Mínimo 4GB (recomendado: 8GB)
- **Almacenamiento**: 25GB SSD
- **Plan recomendado**: Basic ($24/mes - 4GB RAM, 2 vCPUs) o mejor

> ⚠️ **Importante**: DeepFace con múltiples modelos requiere bastante RAM. Con menos de 4GB, el servicio podría quedarse sin memoria.

---

## 🎯 Opción 1: Deployment Rápido (Recomendado)

### Paso 1: Crear y Configurar tu Droplet

1. En Digital Ocean, crea un nuevo Droplet:
   - **Imagen**: Ubuntu 22.04 LTS
   - **Plan**: Basic - $24/mes (4GB RAM, 2 vCPUs)
   - **Región**: Elige la más cercana a tus usuarios
   - **Autenticación**: SSH Key (más seguro)

2. Conecta a tu Droplet vía SSH:
```bash
ssh root@TU_IP_DEL_DROPLET
```

### Paso 2: Instalar Docker

```bash
# Actualizar el sistema
apt update && apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Instalar Docker Compose
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# Verificar instalación
docker --version
docker-compose --version
```

### Paso 3: Subir tu Código

**Opción A: Usando Git (Recomendado)**

```bash
# Instalar git si no está instalado
apt install git -y

# Clonar tu repositorio
git clone https://github.com/TU_USUARIO/TU_REPO.git
cd TU_REPO
```

**Opción B: Usando SCP desde tu máquina local**

```bash
# Desde tu máquina Windows (PowerShell)
scp -r D:\dev\tembiapo\faceRecognition-service root@TU_IP:/opt/face-recognition
```

### Paso 4: Configurar Firewall

```bash
# Permitir tráfico HTTP/HTTPS y SSH
ufw allow 22/tcp
ufw allow 5000/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw enable
```

### Paso 5: Desplegar con Docker Compose

```bash
# Navegar al directorio del proyecto
cd /opt/face-recognition  # o donde hayas clonado el repo

# Construir y levantar el servicio
docker-compose up -d --build

# Ver logs para verificar
docker-compose logs -f
```

### Paso 6: Verificar el Deployment

```bash
# Verificar que el contenedor está corriendo
docker-compose ps

# Probar el health check
curl http://localhost:5000/health

# Debería retornar: {"status":"healthy","service":"Face Verification API"}
```

### Paso 7: Probar la API

Desde tu máquina local:

```bash
curl -X POST http://TU_IP:5000/verify-faces \
  -H "Content-Type: application/json" \
  -d '{
    "image1_url": "https://ejemplo.com/imagen1.jpg",
    "image2_url": "https://ejemplo.com/imagen2.jpg"
  }'
```

---

## 🔧 Opción 2: Deployment con Script Automatizado

### Usar el script de deployment incluido

```bash
# Dar permisos de ejecución
chmod +x deploy-digitalocean.sh

# Ejecutar el script
./deploy-digitalocean.sh
```

Este script automáticamente:
- ✅ Instala Docker y Docker Compose (si no están instalados)
- ✅ Construye la imagen Docker
- ✅ Levanta el servicio
- ✅ Verifica el estado de salud
- ✅ Muestra los logs

---

## 🌐 Configurar Nginx como Reverse Proxy (Opcional pero Recomendado)

Para producción, es mejor usar Nginx como proxy reverso:

### 1. Instalar Nginx

```bash
apt install nginx -y
```

### 2. Crear configuración

```bash
nano /etc/nginx/sites-available/face-recognition
```

Agregar:

```nginx
server {
    listen 80;
    server_name tu-dominio.com;  # o tu IP

    location / {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts largos para procesamiento de imágenes
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
        proxy_read_timeout 300s;
        
        # Límites de tamaño
        client_max_body_size 20M;
    }
}
```

### 3. Activar la configuración

```bash
ln -s /etc/nginx/sites-available/face-recognition /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

### 4. (Opcional) Configurar SSL con Let's Encrypt

```bash
apt install certbot python3-certbot-nginx -y
certbot --nginx -d tu-dominio.com
```

---

## 📊 Monitoreo y Mantenimiento

### Ver logs en tiempo real

```bash
docker-compose logs -f
```

### Reiniciar el servicio

```bash
docker-compose restart
```

### Actualizar el código

```bash
git pull origin main
docker-compose down
docker-compose up -d --build
```

### Ver uso de recursos

```bash
docker stats
```

### Limpiar recursos (cuidado!)

```bash
# Limpiar contenedores detenidos e imágenes sin usar
docker system prune -a
```

---

## 🔐 Seguridad - Configuraciones Adicionales

### 1. Cambiar puerto SSH (opcional pero recomendado)

```bash
nano /etc/ssh/sshd_config
# Cambiar: Port 22 → Port 2222
systemctl restart sshd
```

### 2. Instalar fail2ban

```bash
apt install fail2ban -y
systemctl enable fail2ban
systemctl start fail2ban
```

### 3. Configurar rate limiting en Nginx

Agregar en `/etc/nginx/nginx.conf`:

```nginx
http {
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    
    # ... resto de la configuración
}
```

Y en tu server block:

```nginx
location /verify-faces {
    limit_req zone=api_limit burst=20 nodelay;
    # ... resto de la configuración
}
```

---

## 💰 Estimación de Costos en Digital Ocean

| Plan | vCPUs | RAM | Disco | Precio/mes | Recomendado para |
|------|-------|-----|-------|------------|------------------|
| Basic | 2 | 4GB | 25GB | $24 | Testing/Bajo tráfico |
| Basic | 4 | 8GB | 50GB | $48 | Producción media |
| General Purpose | 4 | 16GB | 100GB | $96 | Producción alta |

---

## 🆘 Troubleshooting

### El servicio no inicia

```bash
# Ver logs detallados
docker-compose logs

# Verificar uso de memoria
free -h

# Reiniciar Docker
systemctl restart docker
docker-compose up -d
```

### Error "Out of Memory"

Tu Droplet necesita más RAM. Opciones:
1. Hacer resize del Droplet (recomendado)
2. Reducir el número de workers en `gunicorn_config.py`

### El servicio es muy lento

1. Verificar recursos: `docker stats`
2. Aumentar vCPUs/RAM del Droplet
3. Optimizar el número de workers de Gunicorn

### No puedo conectarme a la API

```bash
# Verificar que el puerto está abierto
ufw status

# Verificar que el contenedor está corriendo
docker-compose ps

# Verificar logs
docker-compose logs -f
```

---

## 📞 Soporte

Si tienes problemas con el deployment, verifica:
1. Los logs: `docker-compose logs`
2. Recursos del sistema: `htop` o `docker stats`
3. Conectividad: `curl http://localhost:5000/health`

---

## 🎉 ¡Listo!

Tu servicio de reconocimiento facial ahora está corriendo en producción en Digital Ocean.

Accede a tu API en: `http://TU_IP:5000/verify-faces`

