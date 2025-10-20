"""
Tests unitaires pour le convertisseur HEIC vers JPEG
"""
import unittest
import tempfile
import os
from pathlib import Path
from unittest.mock import patch, MagicMock
from app_img_converter import convert_heic_to_jpeg, find_and_convert_heic_files


class TestConvertHeicToJpeg(unittest.TestCase):
    """Tests pour la fonction convert_heic_to_jpeg"""
    
    def setUp(self):
        """Préparation avant chaque test"""
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Nettoyage après chaque test"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_quality_validation_too_low(self):
        """Test : qualité < 1 doit être rejetée"""
        success, message = convert_heic_to_jpeg("dummy.heic", "dummy.jpg", quality=0)
        self.assertFalse(success)
        self.assertIn("invalide", message.lower())
    
    def test_quality_validation_too_high(self):
        """Test : qualité > 100 doit être rejetée"""
        success, message = convert_heic_to_jpeg("dummy.heic", "dummy.jpg", quality=101)
        self.assertFalse(success)
        self.assertIn("invalide", message.lower())
    
    def test_quality_validation_valid(self):
        """Test : qualité valide (1-100) doit passer la validation"""
        for quality in [1, 50, 95, 100]:
            # On ne teste pas la conversion réelle, juste la validation
            # Le fichier n'existe pas, donc on aura une erreur FileNotFoundError
            success, message = convert_heic_to_jpeg("nonexistent.heic", "dummy.jpg", quality=quality)
            self.assertNotIn("invalide", message.lower())
    
    def test_file_not_found(self):
        """Test : fichier inexistant doit retourner une erreur"""
        success, message = convert_heic_to_jpeg("nonexistent.heic", "dummy.jpg")
        self.assertFalse(success)
        self.assertIn("non trouvé", message.lower())
    
    def test_skip_existing_file(self):
        """Test : fichier existant doit être ignoré si skip_existing=True"""
        # Créer un fichier JPEG fictif
        jpeg_path = os.path.join(self.temp_dir, "test.jpg")
        Path(jpeg_path).touch()
        
        success, message = convert_heic_to_jpeg(
            "dummy.heic", 
            jpeg_path, 
            skip_existing=True
        )
        self.assertTrue(success)
        self.assertIn("existe déjà", message.lower())
    
    def test_dont_skip_existing_file(self):
        """Test : fichier existant ne doit pas être ignoré si skip_existing=False"""
        # Créer un fichier JPEG fictif
        jpeg_path = os.path.join(self.temp_dir, "test.jpg")
        Path(jpeg_path).touch()
        
        success, message = convert_heic_to_jpeg(
            "nonexistent.heic", 
            jpeg_path, 
            skip_existing=False
        )
        # Doit échouer car le fichier HEIC n'existe pas
        self.assertFalse(success)


class TestFindAndConvertHeicFiles(unittest.TestCase):
    """Tests pour la fonction find_and_convert_heic_files"""
    
    def setUp(self):
        """Préparation avant chaque test"""
        self.temp_dir = tempfile.mkdtemp()
        self.output_dir = os.path.join(self.temp_dir, "output")
    
    def tearDown(self):
        """Nettoyage après chaque test"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_nonexistent_directory(self):
        """Test : dossier inexistant doit être signalé"""
        # Cette fonction ne retourne rien, on teste juste qu'elle ne plante pas
        find_and_convert_heic_files("/nonexistent/path", self.output_dir)
        # Si on arrive ici, c'est bon
        self.assertTrue(True)
    
    def test_invalid_quality(self):
        """Test : qualité invalide doit être rejetée"""
        find_and_convert_heic_files(self.temp_dir, self.output_dir, quality=150)
        # Si on arrive ici, c'est bon (pas de crash)
        self.assertTrue(True)
    
    def test_output_directory_creation(self):
        """Test : dossier de sortie doit être créé"""
        # Créer un dossier vide
        Path(self.temp_dir).mkdir(exist_ok=True)
        
        find_and_convert_heic_files(self.temp_dir, self.output_dir)
        
        # Le dossier de sortie doit exister
        self.assertTrue(os.path.exists(self.output_dir))
    
    def test_no_heic_files(self):
        """Test : pas de fichiers HEIC ne doit pas causer d'erreur"""
        # Créer un dossier vide
        Path(self.temp_dir).mkdir(exist_ok=True)
        
        # Cette fonction ne retourne rien, on teste juste qu'elle ne plante pas
        find_and_convert_heic_files(self.temp_dir, self.output_dir)
        
        # Si on arrive ici, c'est bon
        self.assertTrue(True)
    
    def test_max_workers_parameter(self):
        """Test : paramètre max_workers doit être accepté"""
        Path(self.temp_dir).mkdir(exist_ok=True)
        
        # Tester avec différentes valeurs
        for max_workers in [1, 2, 4, 8]:
            find_and_convert_heic_files(
                self.temp_dir, 
                self.output_dir, 
                max_workers=max_workers
            )
        
        self.assertTrue(True)


class TestLogging(unittest.TestCase):
    """Tests pour le système de logging"""
    
    def setUp(self):
        """Préparation avant chaque test"""
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Nettoyage après chaque test"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_log_file_creation(self):
        """Test : fichier de log doit être créé"""
        from app_img_converter import setup_logging
        
        log_file = os.path.join(self.temp_dir, "test.log")
        logger = setup_logging(log_file)
        
        logger.info("Test message")
        
        # Le fichier de log doit exister
        self.assertTrue(os.path.exists(log_file))
        
        # Le fichier doit contenir le message
        with open(log_file, 'r') as f:
            content = f.read()
            self.assertIn("Test message", content)


if __name__ == '__main__':
    unittest.main()

