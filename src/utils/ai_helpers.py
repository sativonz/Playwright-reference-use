from playwright.sync_api import Page
import re

class AIScraper:
    """
    Clase de utilidad para facilitar la extracción de datos para IA.
    """
    def __init__(self, page: Page):
        self.page = page

    def get_semantic_content(self):
        """
        Extrae el contenido principal basándose en roles de accesibilidad.
        IDEAL para alimentar prompts sin exceso de tokens.
        """
        # Intentamos capturar los roles más importantes
        headings = self.page.get_by_role("heading").all_inner_texts()
        articles = self.page.get_by_role("article").all_inner_texts()
        
        return {
            "headings": headings,
            "main_content": articles
        }

    def scroll_and_capture(self, selector: str):
        """
        Hace scroll infinito hasta que no carguen más elementos del selector dado.
        Común en redes sociales o feeds de datos.
        """
        prev_count = 0
        while True:
            self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            self.page.wait_for_timeout(1000) # Espera humana/red
            curr_count = self.page.locator(selector).count()
            if curr_count == prev_count:
                break
            prev_count = curr_count
        return curr_count

def clean_text(text: str) -> str:
    """Elimina espacios extra y caracteres no deseados para LLMs."""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
