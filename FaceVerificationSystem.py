import os
from deepface import DeepFace
import uuid
import requests
import tempfile

# export FaceVerificationSystem
class FaceVerificationSystem:
    def __init__(self):
        # Umbrales personalizados
        self.custom_thresholds = {
            "VGG-Face": 0.75,      # Por defecto: ~0.68, ligeramente más permisivo
            "Facenet": 0.65,       # Por defecto: ~0.40, moderadamente más permisivo  
            "OpenFace": 0.35,      # Por defecto: ~0.10, más permisivo pero controlado
            "DeepID": 0.06,        # Por defecto: ~0.006, más permisivo pero controlado
            "ArcFace": 0.73        # Por defecto: ~0.68, mantener igual
        }
        
        # Configuración filtro moderado
        self.moderate_config = {
            "required_models": 3,  # Al menos 3 de 5 modelos
            "priority_models": ["ArcFace"]  # ArcFace obligatorio
        }

    def verify_single_model(self, img1_path, img2_path, model_name):
        """Verifica con un solo modelo usando umbral personalizado"""
        try:
            result = DeepFace.verify(img1_path=img1_path, img2_path=img2_path, model_name=model_name)
            
            # Usar nuestro umbral personalizado
            custom_verified = result["distance"] < self.custom_thresholds[model_name]
            
            return {
                "model": model_name,
                "original_verified": result["verified"],
                "custom_verified": custom_verified,
                "distance": result["distance"],
                "threshold_used": self.custom_thresholds[model_name]
            }
        except Exception as e:
            return {
                "model": model_name,
                "error": str(e),
                "original_verified": False,
                "custom_verified": False,
                "distance": float('inf')
            }

    def verify_images(self, img1_path, img2_path):
        """Verifica dos imágenes con todos los modelos y aplica filtro moderado"""
        models = ["VGG-Face", "Facenet", "OpenFace", "DeepID", "ArcFace"]
        results = []
        
        print(f"\n=== VERIFICACIÓN DE ROSTROS ===")
        print(f"Comparando: {img1_path} vs {img2_path}")
        print("-" * 80)
        
        # Probar todos los modelos
        for model in models:
            result = self.verify_single_model(img1_path, img2_path, model)
            results.append(result)
            
            if "error" not in result:
                status_orig = "✅" if result["original_verified"] else "❌"
                status_custom = "✅" if result["custom_verified"] else "❌"
                
                print(f"{model:12} | Orig: {status_orig} | Custom: {status_custom} | "
                      f"Dist: {result['distance']:.6f} | Umbral: {result['threshold_used']}")
            else:
                print(f"{model:12} | ERROR: {result['error']}")
        
        # Aplicar filtro moderado
        approved_models = [r for r in results if r.get("custom_verified", False)]
        approved_names = [r["model"] for r in approved_models]
        
        # Verificar que ArcFace apruebe (modelo prioritario)
        arcface_approved = any(r["model"] == "ArcFace" and r.get("custom_verified", False) for r in results)
        
        # Decisión final
        enough_models = len(approved_models) >= self.moderate_config["required_models"]
        final_decision = enough_models and arcface_approved
        
        print(f"\n--- FILTRO MODERADO ---")
        print(f"Modelos que aprueban: {len(approved_models)}/{len(results)} ({approved_names})")
        print(f"Requeridos: {self.moderate_config['required_models']}")
        print(f"ArcFace aprueba: {'✅' if arcface_approved else '❌'}")
        print(f"DECISIÓN FINAL: {'✅ APROBADO' if final_decision else '❌ RECHAZADO'}")
        
        return {
            "approved": final_decision,
            "approved_models": approved_names,
            "total_approved": len(approved_models),
            "arcface_approved": arcface_approved,
            "detailed_results": results
        }

    def download_image(self, url, temp_dir):
        """Descarga una imagen desde una URL y la guarda temporalmente"""
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Generar nombre único para el archivo temporal
            file_extension = url.split('.')[-1].lower()
            if file_extension not in ['jpg', 'jpeg', 'png', 'gif', 'bmp']:
                file_extension = 'jpg'
            
            filename = f"{uuid.uuid4()}.{file_extension}"
            filepath = os.path.join(temp_dir, filename)
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            return filepath
        except Exception as e:
            raise Exception(f"Error descargando imagen: {str(e)}")

    def verify_images_from_urls(self, url1, url2):
        """Verifica dos imágenes desde URLs"""
        temp_dir = tempfile.mkdtemp()
        temp_files = []
        
        try:
            # Descargar ambas imágenes
            img1_path = self.download_image(url1, temp_dir)
            img2_path = self.download_image(url2, temp_dir)
            temp_files = [img1_path, img2_path]
            
            # Realizar verificación
            result = self.verify_images(img1_path, img2_path)
            
            return result
            
        except Exception as e:
            return {
                "error": str(e),
                "approved": False
            }
        finally:
            # Limpiar archivos temporales
            for temp_file in temp_files:
                try:
                    if os.path.exists(temp_file):
                        os.remove(temp_file)
                except:
                    pass
            try:
                os.rmdir(temp_dir)
            except:
                pass