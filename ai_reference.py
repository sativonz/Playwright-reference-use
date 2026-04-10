from playwright.sync_api import sync_playwright
import json

def run_ai_automation():
    """
    Ejemplo de script directo (no test) para una tarea de automatización con IA.
    Objetivo: Navegar a un sitio de noticias, buscar un tema y extraer contenido.
    """
    with sync_playwright() as p:
        # Lanzar navegador (puedes cambiar a 'firefox' o 'webkit')
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        print("--- Iniciando automatización enfocada a IA ---")
        
        # 1. Navegación inteligente
        page.goto("https://news.ycombinator.com/")
        
        # 2. Búsqueda
        search_selector = "input[name='q']"
        # HN a veces requiere ir a la página de búsqueda directamente
        page.goto("https://hn.algolia.com/")
        page.get_by_placeholder("Search stories by title, url, or author").fill("GPT-4o")
        page.press("input[type='search']", "Enter")

        # 3. Esperar a que los resultados carguen (patrón AI: esperar contenido dinámico)
        page.wait_for_selector(".Story_title")

        # 4. Extracción masiva para procesamiento posterior
        results = page.locator(".Story_title").all_inner_texts()
        
        print(f"Encontrados {len(results)} resultados sobre IA.")
        
        # 5. Guardado de datos para entrenamiento o RAG (Retrieval Augmented Generation)
        with open("ai_results.json", "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        print("Datos guardados en ai_results.json")
        browser.close()

if __name__ == "__main__":
    run_ai_automation()
