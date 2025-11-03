# 🚀 Quick Start - Deploy en Digital Ocean en 10 minutos

Esta guía te llevará desde cero hasta tener tu servicio corriendo en Digital Ocean.

---

## ✅ Pre-requisitos

- [ ] Cuenta en Digital Ocean
- [ ] Tu código subido a un repositorio Git (GitHub, GitLab, etc.)
- [ ] Cliente SSH (viene por defecto en Windows 10+)

---

## 📝 Paso a Paso

### 1️⃣ Crear Droplet en Digital Ocean (3 minutos)

1. Ve a https://cloud.digitalocean.com/droplets/new
2. Selecciona:
   - **Imagen**: Ubuntu 22.04 LTS
   - **Plan**: Basic
   - **CPU options**: Regular (4 GB / 2 vCPUs) - $24/mes
   - **Región**: La más cercana a tus usuarios
   - **Authentication**: SSH Key (más seguro) o Password
3. Click en **Create Droplet**
4. Espera ~1 minuto hasta que esté listo
5. Copia la IP del droplet (ej: 142.93.45.123)

---

### 2️⃣ Conectar a tu Droplet (1 minuto)

Abre PowerShell en Windows y conecta:

```powershell
ssh root@TU_IP_DEL_DROPLET
# Responde 'yes' cuando pregunte sobre fingerprint
```

---

### 3️⃣ Instalar Docker (2 minutos)

Copia y pega estos comandos:

```bash
# Actualizar sistema
apt update && apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com | sh

# Instalar Docker Compose
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# Verificar
docker --version
docker-compose --version
```

---

### 4️⃣ Clonar tu Repositorio (1 minuto)

```bash
# Instalar git
apt install git -y

# Clonar tu repo (reemplaza con tu URL)
git clone https://github.com/TU_USUARIO/faceRecognition-service.git

# Entrar al directorio
cd faceRecognition-service
```

---

### 5️⃣ Configurar Firewall (1 minuto)

```bash
# Permitir puertos necesarios
ufw allow 22/tcp    # SSH
ufw allow 5000/tcp  # API
ufw allow 80/tcp    # HTTP (opcional, para Nginx)
ufw allow 443/tcp   # HTTPS (opcional, para Nginx)

# Activar firewall
ufw --force enable

# Verificar
ufw status
```

---

### 6️⃣ Desplegar con Docker (2 minutos)

```bash
# Construir y levantar el servicio
docker-compose up -d --build

# Ver logs (Ctrl+C para salir)
docker-compose logs -f
```

Espera a ver este mensaje en los logs:
```
face-recognition-service | Sistema de verificación facial inicializado
```

---

### 7️⃣ Probar que Funciona (30 segundos)

Dentro del droplet:

```bash
# Health check
curl http://localhost:5000/health
```

Deberías ver:
```json
{"status":"healthy","service":"Face Verification API"}
```

Desde tu máquina local (PowerShell):

```powershell
# Reemplaza TU_IP con la IP de tu droplet
curl -X POST http://TU_IP:5000/health
```

---

## 🎉 ¡Listo! Tu API está en producción

Puedes acceder a ella en: **http://TU_IP:5000**

---

## 🧪 Probar la API

Desde tu máquina local:

```bash
curl -X POST http://TU_IP:5000/verify-faces \
  -H "Content-Type: application/json" \
  -d "{
    \"image1_url\": \"https://ejemplo.com/foto1.jpg\",
    \"image2_url\": \"https://ejemplo.com/foto2.jpg\"
  }"
```

---

## 📊 Comandos Útiles

```bash
# Ver logs en tiempo real
docker-compose logs -f

# Ver estado del contenedor
docker-compose ps

# Reiniciar servicio
docker-compose restart

# Detener servicio
docker-compose down

# Ver uso de recursos
docker stats

# Actualizar código (después de hacer git push)
cd faceRecognition-service
git pull
docker-compose down
docker-compose up -d --build
```

---

## 🔧 Próximos Pasos (Opcional)

### Configurar Nginx como Proxy Reverso

Ver [DEPLOYMENT.md](./DEPLOYMENT.md) sección "Configurar Nginx"

### Agregar SSL/HTTPS

```bash
# Instalar certbot
apt install certbot python3-certbot-nginx -y

# Obtener certificado SSL gratuito
certbot --nginx -d tu-dominio.com
```

### Monitoreo con `htop`

```bash
apt install htop -y
htop
```

---

## ❓ ¿Problemas?

### El servicio no inicia

```bash
# Ver logs detallados
docker-compose logs

# Reiniciar Docker
systemctl restart docker
docker-compose up -d
```

### No puedo conectarme desde fuera

```bash
# Verificar firewall
ufw status

# Verificar que el contenedor está corriendo
docker-compose ps
```

### "Out of Memory"

Tu droplet necesita más RAM. Haz resize:
1. En Digital Ocean: Droplet → Resize
2. Selecciona plan con más RAM (8GB recomendado)

---

## 📞 Necesitas Ayuda?

Ver documentación completa en [DEPLOYMENT.md](./DEPLOYMENT.md)

