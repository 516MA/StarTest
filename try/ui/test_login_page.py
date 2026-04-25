import pytest
from conftest import SETTINGS
from src.site.site import Site
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_google_search():
    # Configuración del driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    # Acción
    driver.get("https://www.google.com")
    
    # Verificación (Assert)
    assert "Google" in driver.title
    
    # Cierre
    driver.quit()

def test_get_settings():
    print( SETTINGS.to_str() )

def test_launch_startflex_site():
    site = Site()
    site.open()
    