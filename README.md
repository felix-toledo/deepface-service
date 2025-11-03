# 🔍 Face Recognition Service

Servicio de verificación facial utilizando múltiples modelos de DeepFace para mayor precisión y confiabilidad.

## 📋 Características

- ✅ Verificación facial usando 5 modelos diferentes (VGG-Face, Facenet, OpenFace, DeepID, ArcFace)
- ✅ Sistema de votación inteligente: requiere aprobación de al menos 3 modelos
- ✅ ArcFace como modelo obligatorio para mayor seguridad
- ✅ API REST simple con Flask
- ✅ Procesamiento de imágenes desde URLs
- ✅ Configuración lista para producción con Docker y Gunicorn
- ✅ Health check endpoint para monitoreo

## 🚀 Inicio Rápido (Desarrollo Local)

### Requisitos

- Python 3.10+
- pip

### Instalación

```bash
# Clonar el repositorio
git clone <tu-repo>
cd faceRecognition-service

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar en modo desarrollo
python main.py
```

El servidor estará disponible en `http://localhost:5000`

## 📡 API Endpoints

### POST /verify-faces

Verifica si dos rostros pertenecen a la misma persona.

**Request:**

```json
{
  "image1_url": "https://ejemplo.com/foto1.jpg",
  "image2_url": "https://ejemplo.com/foto2.jpg"
}
```

**Response (Match):**

```json
{
  "success": true,
  "match": true,
  "confidence": {
    "models_approved": 4,
    "total_models": 5,
    "approved_models": ["VGG-Face", "Facenet", "ArcFace", "DeepID"],
    "arcface_approved": true
  }
}
```

**Response (No Match):**

```json
{
  "success": true,
  "match": false,
  "confidence": {
    "models_approved": 2,
    "total_models": 5,
    "approved_models": ["VGG-Face", "OpenFace"],
    "arcface_approved": false
  }
}
```

### GET /health

Health check endpoint para monitoreo.

**Response:**

```json
{
  "status": "healthy",
  "service": "Face Verification API"
}
```

## 🐳 Deployment con Docker

### Usando Docker Compose (Recomendado)

```bash
# Construir y ejecutar
docker-compose up -d --build

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

### Usando Docker directamente

```bash
# Construir imagen
docker build -t face-recognition-api .

# Ejecutar contenedor
docker run -d -p 5000:5000 --name face-recognition face-recognition-api

# Ver logs
docker logs -f face-recognition
```

## 🌐 Deployment en Producción (Digital Ocean)

Ver [DEPLOYMENT.md](./DEPLOYMENT.md) para instrucciones detalladas de cómo deployar en Digital Ocean.

**Resumen rápido:**

```bash
# 1. Conectar a tu Droplet
ssh root@TU_IP

# 2. Instalar Docker
curl -fsSL https://get.docker.com | sh

# 3. Clonar el repo
git clone <tu-repo>
cd faceRecognition-service

# 4. Ejecutar script de deployment
chmod +x deploy-digitalocean.sh
./deploy-digitalocean.sh
```

## ⚙️ Configuración

### Variables de Entorno

Crea un archivo `.env` basado en `config.py`:

```bash
FLASK_ENV=production
PORT=5000
HOST=0.0.0.0
WORKERS=2
THREADS=4
TIMEOUT=300
LOG_LEVEL=INFO
```

### Ajustar Umbrales de Modelos

Edita `FaceVerificationSystem.py` para modificar los umbrales:

```python
self.custom_thresholds = {
    "VGG-Face": 0.75,
    "Facenet": 0.65,
    "OpenFace": 0.35,
    "DeepID": 0.06,
    "ArcFace": 0.73
}
```

### Configurar Sistema de Votación

```python
self.moderate_config = {
    "required_models": 3,  # Mínimo de modelos que deben aprobar
    "priority_models": ["ArcFace"]  # Modelos obligatorios
}
```

## 🧪 Pruebas

### Prueba manual con curl

```bash
curl -X POST http://localhost:5000/verify-faces \
  -H "Content-Type: application/json" \
  -d '{
    "image1_url": "https://ejemplo.com/persona1_foto1.jpg",
    "image2_url": "https://ejemplo.com/persona1_foto2.jpg"
  }'
```

### Health Check

```bash
curl http://localhost:5000/health
```

## 📊 Recursos Requeridos

### Para Desarrollo

- RAM: 4GB mínimo
- CPU: 2 cores
- Disco: 5GB

### Para Producción

- RAM: 8GB recomendado (4GB mínimo)
- CPU: 4 cores recomendado (2 mínimo)
- Disco: 25GB SSD
- Ancho de banda: Depende del tráfico

## 🔧 Troubleshooting

### Error "Out of Memory"

El servicio requiere bastante RAM. Soluciones:

1. Aumentar RAM del servidor
2. Reducir workers en `gunicorn_config.py`
3. Procesar menos modelos simultáneamente

### Servicio lento

1. Verificar recursos: `docker stats`
2. Aumentar número de workers
3. Usar SSD en lugar de HDD
4. Aumentar CPU cores

### Errores de descarga de modelos

La primera vez que se ejecuta, DeepFace descarga los modelos (puede tomar varios minutos). Esto es normal.

## 📝 Tecnologías Utilizadas

- **Flask**: Framework web
- **DeepFace**: Biblioteca de reconocimiento facial
- **Gunicorn**: WSGI HTTP Server para producción
- **Docker**: Containerización
- **TensorFlow**: Backend para modelos de ML
- **OpenCV**: Procesamiento de imágenes

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT.

## 👤 Autor

Tu nombre / Tembiapo

## 🙏 Agradecimientos

- [DeepFace](https://github.com/serengil/deepface) por la increíble biblioteca de reconocimiento facial
- Digital Ocean por el hosting confiable

