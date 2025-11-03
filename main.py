from flask import Flask, request, jsonify
from FaceVerificationSystem import FaceVerificationSystem
from config import Config
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Crear la aplicación Flask
app = Flask(__name__)
app.config.from_object(Config)

# Inicializar el sistema de verificación facial
system = FaceVerificationSystem()
logger.info("Sistema de verificación facial inicializado")

@app.route('/verify-faces', methods=['POST'])
def verify_faces():
    """Endpoint para verificar dos rostros desde URLs"""
    try:
        logger.info("Recibida solicitud de verificación facial")
        
        # Obtener datos del request
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "No se enviaron datos JSON",
                "success": False
            }), 400
        
        url1 = data.get('image1_url')
        url2 = data.get('image2_url')
        
        if not url1 or not url2:
            return jsonify({
                "error": "Se requieren ambas URLs: image1_url e image2_url",
                "success": False
            }), 400
        
        # Verificar las imágenes
        logger.info(f"Verificando imágenes desde URLs")
        result = system.verify_images_from_urls(url1, url2)
        
        if "error" in result:
            logger.error(f"Error en verificación: {result['error']}")
            return jsonify({
                "error": result["error"],
                "success": False,
                "match": False
            }), 500
        
        # Respuesta exitosa
        logger.info(f"Verificación exitosa: match={result['approved']}")
        return jsonify({
            "success": True,
            "match": result["approved"],
            "confidence": {
                "models_approved": result["total_approved"],
                "total_models": 5,
                "approved_models": result["approved_models"],
                "arcface_approved": result["arcface_approved"]
            }
        }), 200
        
    except Exception as e:
        logger.error(f"Error interno: {str(e)}", exc_info=True)
        return jsonify({
            "error": f"Error interno del servidor: {str(e)}",
            "success": False,
            "match": False
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint para verificar que el servicio esté funcionando"""
    return jsonify({
        "status": "healthy",
        "service": "Face Verification API"
    }), 200

if __name__ == "__main__":
    print("🚀 Iniciando servidor de verificación facial...")
    print("📡 Endpoint disponible en: POST /verify-faces")
    print("💡 Ejemplo de uso:")
    print("""
    curl -X POST http://localhost:5000/verify-faces \\
      -H "Content-Type: application/json" \\
      -d '{
        "image1_url": "https://ejemplo.com/imagen1.jpg",
        "image2_url": "https://ejemplo.com/imagen2.jpg"
      }'
    """)
    
    # Usar configuración desde Config
    debug_mode = app.config.get('DEBUG', False)
    host = app.config.get('HOST', '0.0.0.0')
    port = app.config.get('PORT', 5000)
    
    logger.info(f"Iniciando servidor en {host}:{port} (debug={debug_mode})")
    app.run(host=host, port=port, debug=debug_mode)