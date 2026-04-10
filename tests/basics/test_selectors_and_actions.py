import pytest
from playwright.sync_api import Page, expect

def test_navigation_and_selectors(page: Page):
    """
    Demostración de los selectores recomendados (Locators) y navegación básica.
    """
    print(f"\n[INICIO] Navegando a TodoMVC...")
    page.goto("https://demo.playwright.dev/todomvc/")
    
    new_todo = page.get_by_placeholder("What needs to be done?")
    
    print("[PASO] Añadiendo tareas...")
    new_todo.fill("Aprender Playwright")
    new_todo.press("Enter")
    new_todo.fill("Integrar con IA")
    new_todo.press("Enter")

    print("[VERIFICACIÓN] Validando que hay 2 tareas en la lista...")
    todo_items = page.get_by_test_id("todo-item")
    expect(todo_items).to_have_count(2)
    
    print("[PASO] Marcando la primera tarea como completada...")
    page.get_by_test_id("todo-item").filter(has_text="Aprender Playwright").get_by_role("checkbox").check()
    
    expect(page.get_by_test_id("todo-item").first).to_have_class("completed")
    print("[FIN] Test completado con éxito.")

def test_various_locators(page: Page):
    """
    Demostración de diferentes formas de encontrar elementos.
    """
    print(f"\n[INICIO] Probando diferentes locators en the-internet...")
    page.goto("https://the-internet.herokuapp.com/login")
    
    print("[PASO] Rellenando formulario por Label e ID...")
    page.get_by_label("Username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    
    print("[PASO] Click en el botón Login (por Rol)...")
    page.get_by_role("button", name="Login").click()
    
    print("[VERIFICACIÓN] Comprobando redirección a zona segura...")
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    
    # El mensaje de éxito tiene el id 'flash'
    flash_message = page.locator("#flash")
    expect(flash_message).to_contain_text("You logged into a secure area!")
    
    print(f"[INFO] Mensaje encontrado: {flash_message.inner_text().strip()}")
    print("[FIN] Login verificado correctamente.")
