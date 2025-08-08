from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pytest

def test_inicio_sesion_exitoso():
    """Prueba el inicio de sesión con credenciales correctas."""
    servicio = Service(executable_path='./drivers/chromedriver.exe')
    navegador = webdriver.Chrome(service=servicio)
    wait = WebDriverWait(navegador, 15)

    try:
        print("\nIniciando prueba de inicio de sesión exitoso...")
        navegador.get("https://www.muchoauto.com.do/signin.php")
        
        print("Introduciendo credenciales correctas...")
        campo_correo = wait.until(EC.visibility_of_element_located((By.ID, "loginEmail")))
        campo_correo.send_keys("eliazarmendezpujols@gmail.com")
        
        campo_contrasena = navegador.find_element(By.ID, "loginPassword")
        campo_contrasena.send_keys("Tribilin")

        print("Haciendo clic en el botón de 'Iniciar Sesión' con JavaScript...")
        
        # Esperar a que el cargador de página sea invisible
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".page-loader.done")))

        boton_iniciar_sesion = navegador.find_element(By.CSS_SELECTOR, "button.btn-login")
        navegador.execute_script("arguments[0].click();", boton_iniciar_sesion)
        
        # Validar el login: se espera que el botón "Mi Perfil" sea visible
        print("Esperando la aparición del botón 'Mi Perfil' para validar...")
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/sign/profile.php']")))
        print("Prueba exitosa: El botón 'Mi Perfil' fue encontrado.")
        
    except Exception as e:
        print(f"Ocurrió un error durante la prueba: {e}")
        pytest.fail(f"La prueba de inicio de sesión exitoso falló: {e}")
    finally:
        navegador.quit()

#------------------------------------------------------------------------------------------------------------------------

def test_inicio_sesion_incorrecto():
    """Prueba el inicio de sesión con credenciales incorrectas."""
    servicio = Service(executable_path='./drivers/chromedriver.exe')
    navegador = webdriver.Chrome(service=servicio)
    wait = WebDriverWait(navegador, 15)

    try:
        print("\nIniciando prueba de inicio de sesión con credenciales incorrectas...")
        navegador.get("https://www.muchoauto.com.do/signin.php")
        
        campo_correo = wait.until(EC.visibility_of_element_located((By.ID, "loginEmail")))
        campo_correo.send_keys("correo_incorrecto@ejemplo.com")
        
        campo_contrasena = navegador.find_element(By.ID, "loginPassword")
        campo_contrasena.send_keys("contraseña_incorrecta")

        print("Haciendo clic en el botón de 'Iniciar Sesión' con JavaScript...")
        
        # Esperar a que el cargador de página sea invisible
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".page-loader.done")))
        
        boton_iniciar_sesion = navegador.find_element(By.CSS_SELECTOR, "button.btn-login")
        navegador.execute_script("arguments[0].click();", boton_iniciar_sesion)

        # Validar el login fallido: se espera un mensaje de error
        print("Esperando la aparición del mensaje de error...")
        modal_error = wait.until(EC.visibility_of_element_located((By.ID, "swal2-title")))
        mensaje_error = modal_error.text
        
        # Usa una aserción para que Pytest registre el éxito o fallo
        assert "Correo o contraseña incorrectos" in mensaje_error, f"Mensaje de error inesperado: '{mensaje_error}'"
        
        print(f"Prueba exitosa: Se encontró el mensaje esperado: '{mensaje_error}'")
        
        # Cerrar el modal de error
        boton_ok = navegador.find_element(By.CSS_SELECTOR, "button.swal2-confirm")
        boton_ok.click()
        
    except Exception as e:
        print(f"Ocurrió un error durante la prueba: {e}")
        pytest.fail(f"La prueba de inicio de sesión incorrecto falló: {e}")
    finally:
        navegador.quit()