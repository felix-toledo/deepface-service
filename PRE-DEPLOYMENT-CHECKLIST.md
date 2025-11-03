# ✅ Checklist Pre-Deployment

Usa esta lista antes de hacer deploy a producción para asegurarte de que todo está listo.

---

## 📋 Código y Configuración

- [ ] **requirements.txt** está actualizado con todas las dependencias
- [ ] **Dockerfile** está optimizado (sin dependencias innecesarias)
- [ ] **.dockerignore** excluye archivos innecesarios (cache, logs, etc.)
- [ ] **docker-compose.yml** tiene los límites de recursos correctos
- [ ] **config.py** tiene `FLASK_ENV=production` por defecto
- [ ] **gunicorn_config.py** tiene el número correcto de workers/threads
- [ ] **.gitignore** está configurado (no subir .env, logs, cache)
- [ ] Código subido a Git y pusheado al repositorio remoto

---

## 🔒 Seguridad

- [ ] Variables sensibles están en archivo `.env` (NO en el código)
- [ ] `.env` está en `.gitignore` (no se sube al repositorio)
- [ ] Debug mode está DESACTIVADO en producción (`DEBUG=False`)
- [ ] Rate limiting configurado en Nginx (si usas)
- [ ] CORS configurado correctamente (si tu API se consume desde web)
- [ ] Autenticación/API Keys implementada (si es necesario)

---

## 🌐 Infraestructura Digital Ocean

- [ ] Droplet creado con recursos suficientes:
  - **Mínimo**: 4GB RAM, 2 vCPUs
  - **Recomendado**: 8GB RAM, 4 vCPUs
- [ ] Firewall configurado (UFW):
  - Puerto 22 (SSH) abierto
  - Puerto 5000 (API) abierto
  - Puerto 80 (HTTP) abierto (si usas Nginx)
  - Puerto 443 (HTTPS) abierto (si usas SSL)
- [ ] SSH Key configurado (más seguro que password)
- [ ] Docker y Docker Compose instalados
- [ ] Swap configurado (si tienes poca RAM)

---

## 🐳 Docker

- [ ] Imagen Docker construye sin errores: `docker-compose build`
- [ ] Contenedor inicia correctamente: `docker-compose up`
- [ ] Health check responde: `curl http://localhost:5000/health`
- [ ] Logs no muestran errores críticos: `docker-compose logs`
- [ ] Recursos del contenedor son adecuados (memory, CPU limits)
- [ ] Contenedor se reinicia automáticamente: `restart: unless-stopped`

---

## 🧪 Testing

- [ ] Health check endpoint funciona: `GET /health`
- [ ] API endpoint funciona: `POST /verify-faces`
- [ ] Probado con imágenes reales (casos de éxito y falla)
- [ ] Timeouts configurados correctamente (requests largos)
- [ ] Límite de tamaño de request configurado (MAX_CONTENT_LENGTH)
- [ ] Manejo de errores funciona correctamente
- [ ] Logs se generan correctamente

---

## 📊 Monitoreo y Logs

- [ ] Logs de aplicación se guardan/muestran correctamente
- [ ] Logs de Nginx configurados (si usas Nginx)
- [ ] Sistema de alertas configurado (opcional)
- [ ] Monitoreo de recursos (CPU, RAM, Disco)
- [ ] Health checks programados (opcional, ej: UptimeRobot)

---

## 🚀 Deployment

- [ ] Código más reciente pulleado: `git pull`
- [ ] Imagen Docker construida: `docker-compose build`
- [ ] Servicios iniciados: `docker-compose up -d`
- [ ] Health check responde desde internet: `curl http://TU_IP:5000/health`
- [ ] API funciona desde internet: testeado con curl o Postman
- [ ] Logs verificados: `docker-compose logs -f`

---

## 🔧 Post-Deployment (Opcional pero Recomendado)

- [ ] Nginx configurado como reverse proxy
- [ ] SSL/HTTPS configurado con Let's Encrypt
- [ ] Dominio configurado (en lugar de usar IP directa)
- [ ] Backups automáticos configurados
- [ ] Monitoring/alerting configurado (ej: Digital Ocean Monitoring)
- [ ] Documentación actualizada (README, API docs)

---

## 📝 Documentación

- [ ] README.md actualizado con instrucciones
- [ ] DEPLOYMENT.md revisado
- [ ] API endpoints documentados
- [ ] Variables de entorno documentadas (env.example)
- [ ] Troubleshooting común documentado

---

## 🎯 Performance

- [ ] Número de workers Gunicorn optimizado para tu CPU
- [ ] Timeout configurado para requests largos (300s recomendado)
- [ ] Límites de recursos Docker apropiados
- [ ] Droplet tiene recursos suficientes (no >80% RAM/CPU usado)
- [ ] Primera descarga de modelos DeepFace completada

---

## ✨ Checklist Final - Día del Deploy

Antes de hacer el deploy final:

1. [ ] ¿El código fue revisado/testeado localmente?
2. [ ] ¿Todos los tests pasan?
3. [ ] ¿Las credenciales/secretos están seguros?
4. [ ] ¿El equipo está informado del deploy?
5. [ ] ¿Tienes un plan de rollback si algo sale mal?
6. [ ] ¿Es un buen momento para deployar? (¿hay poco tráfico?)

---

## 🆘 Plan de Rollback

Si algo sale mal después del deploy:

```bash
# Opción 1: Volver a versión anterior
cd faceRecognition-service
git checkout HEAD~1  # o el commit específico
docker-compose down
docker-compose up -d --build

# Opción 2: Detener servicio temporalmente
docker-compose down

# Opción 3: Ver qué está pasando
docker-compose logs -f
docker stats
```

---

## 📞 Contactos de Emergencia

- **Digital Ocean Support**: https://www.digitalocean.com/support
- **Documentación DeepFace**: https://github.com/serengil/deepface
- **Stack Overflow**: Para problemas técnicos específicos

---

**💡 Tip**: Imprime esta lista y marca cada ítem antes de hacer deploy a producción.

