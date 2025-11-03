import multiprocessing
import os

# Configuración de Gunicorn para producción

# Dirección de binding
bind = f"{os.getenv('HOST', '0.0.0.0')}:{os.getenv('PORT', '5000')}"

# Workers (procesos)
# Recomendación: 2-4 x número de núcleos CPU
workers = int(os.getenv('WORKERS', multiprocessing.cpu_count() * 2 + 1))

# Threads por worker
threads = int(os.getenv('THREADS', 4))

# Clase de worker
worker_class = 'gthread'

# Timeout para requests largos (procesamiento de imágenes puede demorar)
timeout = int(os.getenv('TIMEOUT', 300))

# Timeout para graceful shutdown
graceful_timeout = 30

# Keep alive
keepalive = 5

# Logging
accesslog = '-'  # Stdout
errorlog = '-'   # Stderr
loglevel = os.getenv('LOG_LEVEL', 'info').lower()

# Preload app para mejor performance
preload_app = True

# Límite de requests por worker (previene memory leaks)
max_requests = 1000
max_requests_jitter = 50

# Process naming
proc_name = 'face-recognition-api'

# Configuración de límites
limit_request_line = 4096
limit_request_fields = 100
limit_request_field_size = 8190

