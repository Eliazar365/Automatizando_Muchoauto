from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pytest

@pytest.fixture
def navegador():
    servicio = Service(executable_path='drivers/chromedriver.exe')
    navegador = webdriver.Chrome(service=servicio)
    yield navegador
    navegador.quit()

def test_eliminar_de_favoritos(navegador):
    wait = WebDriverWait(navegador, 20)  # Aumenta el tiempo de espera

    print("Iniciando prueba de eliminación de favoritos...")

    # --- PASO 1: INICIAR SESIÓN CON CREDENCIALES VÁLIDAS ---
    print("Navegando a la página de inicio de sesión...")
    navegador.get("https://www.muchoauto.com.do/signin.php")
    time.sleep(2)
    
    print("Introduciendo credenciales...")
    campo_correo = wait.until(EC.visibility_of_element_located((By.ID, "loginEmail")))
    campo_correo.send_keys("eliazarmendezpujols@gmail.com")
    
    campo_contrasena = navegador.find_element(By.ID, "loginPassword")
    campo_contrasena.send_keys("Tribilin")
    
    boton_login = navegador.find_element(By.CSS_SELECTOR, "button.btn-login")
    boton_login.click()
    
    print("Sesión iniciada con éxito.")
    time.sleep(5)
    navegador.save_screenshot("captura_inicio_sesion.png")
    print("Captura de pantalla post-login guardada como 'captura_inicio_sesion.png'.")
    
    # Verificar que el inicio de sesión sea exitoso
    try:
        error_message = wait.until(EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Invalid') or contains(text(), 'Error')]")))
        raise AssertionError(f"El inicio de sesión falló: {error_message.text}")
    except:
        print("No se encontró mensaje de error, continuando...")
    assert "index.php" in navegador.current_url, "El inicio de sesión falló, no se redirigió a la página de inicio."
    try:
        profile_link = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "a[href='/sign/profile.php']")))
        print("Enlace al perfil encontrado, inicio de sesión confirmado.")
    except:
        raise AssertionError("El inicio de sesión falló: No se encontró el enlace al perfil.")
    
    with open("codigo_fuente_inicio_sesion.html", "w", encoding="utf-8") as f:
        f.write(navegador.page_source)
    print("Código fuente de la página de inicio de sesión guardado como 'codigo_fuente_inicio_sesion.html'.")

    # --- PASO 2: NAVEGAR A LA PÁGINA DE FAVORITOS ---
    print("Navegando a la sección de favoritos...")
    navegador.get("https://www.muchoauto.com.do/sign/favoritos.php")
    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//h2[contains(@class, 'post-title')]")))
        print("Lista de favoritos encontrada.")
    except:
        try:
            wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'No favorites') or contains(text(), 'Sin favoritos')]")))
            pytest.skip("La lista de favoritos está vacía al cargar inicialmente.")
        except:
            raise AssertionError("No se encontró la lista de favoritos, y tampoco el mensaje 'Sin favoritos'.")
    print("Se ha llegado a la página de favoritos.")
    navegador.save_screenshot("captura_pagina_favoritos.png")
    print("Captura de pantalla de la página de favoritos guardada como 'captura_pagina_favoritos.png'.")

    # --- PASO 3: ELIMINAR EL PRIMER VEHÍCULO DE LA LISTA ---
    print("Buscando el primer vehículo en favoritos para eliminarlo...")
    
    # Verificar si hay favoritos
    delete_buttons = navegador.find_elements(By.XPATH, "//a[contains(@class, 'btn-danger') and contains(@href, 'remove_fav')]")
    if not delete_buttons:
        pytest.skip("No hay vehículos en la lista de favoritos.")
    
    # Encontrar la entrada del primer vehículo
    vehicle_container = wait.until(EC.presence_of_element_located((By.XPATH, "(//div[contains(@class, 'project')])[1]")))
    primer_vehiculo = vehicle_container.find_element(By.XPATH, ".//h2[contains(@class, 'post-title')]//a")
    nombre_vehiculo_a_eliminar = primer_vehiculo.text.strip()
    print(f"Vehículo a eliminar: '{nombre_vehiculo_a_eliminar}'.")
    
    # Encontrar y hacer clic en el botón de eliminar dentro del mismo contenedor
    boton_eliminar = vehicle_container.find_element(By.XPATH, ".//a[contains(@class, 'btn-danger') and contains(@href, 'remove_fav')]")
    print(f"Botón href: {boton_eliminar.get_attribute('href')}")
    navegador.execute_script("arguments[0].scrollIntoView(true);", boton_eliminar)
    time.sleep(1)
    
    # Verificar el estado del botón
    assert boton_eliminar.is_displayed() and boton_eliminar.is_enabled(), "Botón 'Eliminar de Favoritos' no está visible o habilitado."
    print("Botón 'Eliminar de Favoritos' visible y habilitado.")
    
    # Intentar hacer clic con reintentos
    for attempt in range(3):
        try:
            boton_eliminar.click()
            print("Vehículo eliminado de favoritos (clic estándar).")
            break
        except Exception as e:
            print(f"Intento {attempt + 1} fallido al clic en 'Eliminar de Favoritos': {e}")
            if attempt < 2:
                print("Reintentando clic con JavaScript...")
                navegador.execute_script("arguments[0].click();", boton_eliminar)
                time.sleep(2)
            else:
                raise Exception("No se pudo clicar el botón tras varios intentos.")
    
    # Manejar el posible diálogo de confirmación
    try:
        alert = wait.until(EC.alert_is_present())
        alert.accept()
        print("Confirmación de eliminación aceptada.")
    except:
        print("ℹNo se detectó diálogo de confirmación.")
    
    time.sleep(5)  # Esperar a que la página se actualice
    navegador.save_screenshot("captura_post_eliminacion.png")
    print("Captura de pantalla tras eliminación guardada como 'captura_post_eliminacion.png'.")

    # --- PASO 4: VERIFICAR QUE EL VEHÍCULO YA NO ESTÉ EN LA LISTA ---
    print(f"Verificando que '{nombre_vehiculo_a_eliminar}' ya no esté en la lista...")
    try:
        wait.until_not(EC.presence_of_element_located((By.XPATH, f"//h2[contains(@class, 'post-title')]//a[contains(text(), '{nombre_vehiculo_a_eliminar}')]")))
        print("¡Prueba completada con éxito! El vehículo no se encontró en la lista de favoritos.")
    except:
        raise AssertionError(f"El vehículo '{nombre_vehiculo_a_eliminar}' aún se encuentra en la lista de favoritos.")

    # --- PASO 5: RECARGAR LA PÁGINA ---
    print("Recargando la página de favoritos...")
    navegador.refresh()
    print("Página recargada.")
    navegador.save_screenshot("captura_post_recarga.png")
    print("Captura de pantalla tras recarga guardada como 'captura_post_recarga.png'.")
    
    # Guardar código fuente para depuración
    with open("codigo_fuente_post_recarga.html", "w", encoding="utf-8") as f:
        f.write(navegador.page_source)
    print("Código fuente de la página post-recarga guardado como 'codigo_fuente_post_recarga.html'.")
    
    # Verificar si la lista de favoritos está vacía o presente
    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//h2[contains(@class, 'post-title')]")))
        print("Lista de favoritos encontrada después de la recarga.")
    except:
        try:
            wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'No favorites') or contains(text(), 'Sin favoritos')]")))
            print("Mensaje de 'Sin favoritos' encontrado, la lista está vacía.")
        except:
            raise AssertionError("No se encontró la lista de favoritos, y tampoco el mensaje 'Sin favoritos' después de la recarga.")

    # --- PASO 6: RE-VERIFICAR DESPUÉS DE LA RECARGA ---
    print("Verificando nuevamente tras recarga...")
    try:
        wait.until_not(EC.presence_of_element_located((By.XPATH, f"//h2[contains(@class, 'post-title')]//a[contains(text(), '{nombre_vehiculo_a_eliminar}')]")))
        print("Confirmado: El vehículo no aparece tras recargar.")
    except:
        raise AssertionError(f"El vehículo '{nombre_vehiculo_a_eliminar}' aún aparece tras recargar la página.")

    # Guardar código fuente final para depuración
    with open("codigo_fuente_final.html", "w", encoding="utf-8") as f:
        f.write(navegador.page_source)
    print("Fuente de la página guardada como 'codigo_fuente_final.html'.")