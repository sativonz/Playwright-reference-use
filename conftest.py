import pytest
from playwright.sync_api import Browser, BrowserContext
from src.utils.ai_helpers import AIScraper

@pytest.fixture
def ai_scraper(page):
    """Fixture personalizado para inyectar nuestra utilidad de IA en los tests."""
    return AIScraper(page)

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """
    Configuración global de los contextos de navegador.
    Define el viewport, idioma, zona horaria, etc.
    """
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "locale": "es-ES",
        "timezone_id": "Europe/Madrid",
    }

def pytest_configure(config):
    """Configuración inicial de Pytest."""
    # Aquí podrías añadir markers personalizados
    pass
