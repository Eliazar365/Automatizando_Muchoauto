from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pytest

# Optional: Use a fixture to set up and tear down the browser
@pytest.fixture
def browser():
    servicio = Service(executable_path='drivers/chromedriver.exe')
    navegador = webdriver.Chrome(service=servicio)
    yield navegador
    navegador.quit()

def test_anadir_a_favoritos(browser):
    wait = WebDriverWait(browser, 10)

    print("Iniciando prueba de añadir a favoritos...")

    # --- PASO 1: INICIAR SESIÓN CON CREDENCIALES VÁLIDAS ---
    print("Navegando a la página de inicio de sesión...")
    browser.get("https://www.muchoauto.com.do/signin.php")
    time.sleep(2)
    
    print("Introduciendo credenciales...")
    campo_correo = wait.until(EC.visibility_of_element_located((By.ID, "loginEmail")))
    campo_correo.send_keys("eliazarmendezpujols@gmail.com")
    
    campo_contrasena = browser.find_element(By.ID, "loginPassword")
    campo_contrasena.send_keys("Tribilin")
    
    boton_login = browser.find_element(By.CSS_SELECTOR, "button.btn-login")
    boton_login.click()
    
    print("Sesión iniciada con éxito.")
    time.sleep(5)

    # --- PASO 2: SELECCIONAR EL PRIMER VEHÍCULO ---
    print("Seleccionando el vehículo...")
    primer_vehiculo_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Nissan Np300 Pick Up 2016')]")))
    nombre_vehiculo = primer_vehiculo_link.text
    print(f"Vehículo seleccionado: '{nombre_vehiculo}'.")
    primer_vehiculo_link.click()
    time.sleep(3)

    # --- PASO 3: AÑADIR A FAVORITOS ---
    print("Haciendo clic en el botón 'Añadir a favoritos'...")
    try:
        boton_favoritos = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.btn-danger.btn-icon[href*='action=fav']")))
        browser.execute_script("arguments[0].scrollIntoView(true);", boton_favoritos)
        time.sleep(1)
        boton_favoritos.click()
        print("Vehículo añadido a favoritos.")
    except Exception as e:
        print(f"Error al intentar clic en 'Añadir a favoritos': {e}")
        browser.execute_script("document.querySelector(\"a.btn-danger.btn-icon[href*='action=fav']\").click();")
        print("Clic ejecutado con JavaScript.")
    
    time.sleep(5)

    # --- PASO 4: NAVEGAR A LA PÁGINA DE FAVORITOS ---
    print("Navegando a la sección de favoritos...")
    enlace_perfil = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/sign/profile.php']")))
    enlace_perfil.click()
    time.sleep(2)
    
    enlace_favoritos_menu = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Favoritos")))
    enlace_favoritos_menu.click()
    
    print("Se ha llegado a la página de favoritos.")
    time.sleep(3)

    # --- PASO 5: VERIFICAR QUE EL VEHÍCULO ESTÉ EN LA LISTA ---
    print(f"Verificando que '{nombre_vehiculo}' está en la lista de favoritos...")
    vehiculo_encontrado = wait.until(EC.visibility_of_element_located((By.XPATH, f"//*[contains(text(), '{nombre_vehiculo}')]")))
    
    #
    assert vehiculo_encontrado is not None, f"El vehículo '{nombre_vehiculo}' no se encontró en la lista de favoritos."
    print("¡Prueba completada con éxito! El vehículo se encontró en la lista de favoritos.")