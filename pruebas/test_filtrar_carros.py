from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import os
import time

def test_filtrar_carros_y_verificar():
    """
    Prueba el proceso de filtrado de vehículos en la página principal y
    verifica que los resultados se muestren correctamente o que no hay resultados.
    """
    print("\nIniciando prueba de filtrado de carros...")
    navegador = None

    try:
        directorio_script = os.path.dirname(__file__)
        ruta_driver = os.path.join(directorio_script, '..', 'drivers', 'chromedriver.exe')
        
        servicio = Service(executable_path=ruta_driver)
        navegador = webdriver.Chrome(service=servicio)
        wait = WebDriverWait(navegador, 20)

        # --- PASO 1: NAVEGAR A LA PÁGINA PRINCIPAL ---
        print("Navegando a la página principal...")
        navegador.get("https://www.muchoauto.com.do/index.php")
        wait.until(EC.title_contains("Muchoauto"))

        # --- PASO 2: APLICAR FILTROS ---
        print("Seleccionando la marca 'Toyota'...")
        selector_marca = Select(wait.until(EC.visibility_of_element_located((By.ID, "seleccion"))))
        selector_marca.select_by_value("74")

        print("Seleccionando rango de año: 2015 a 2023...")
        selector_anodes = Select(navegador.find_element(By.NAME, "anodes"))
        selector_anodes.select_by_visible_text("2015")
        
        selector_anohas = Select(navegador.find_element(By.NAME, "anohas"))
        selector_anohas.select_by_visible_text("2023")

        print("Seleccionando precio máximo: Menor a 3,000,000...")
        selector_precio = Select(navegador.find_element(By.NAME, "preciohas"))
        selector_precio.select_by_visible_text("Menor a 3,000,000")

        print("Seleccionando estado: Usado...")
        selector_estado = Select(navegador.find_element(By.NAME, "estado"))
        selector_estado.select_by_visible_text("Usado")

        # --- PASO 3: HACER CLIC EN EL BOTÓN PARA FILTRAR ---
        print("Haciendo clic en el botón 'Encuéntralo Ahora'...")
        boton_buscar = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-login.w-100")))
        boton_buscar.click()

        # --- PASO 4: VERIFICAR QUE SE MUESTREN RESULTADOS ---
        print("Verificando que se muestren resultados o un mensaje de no resultados...")
        
        # Esperamos un momento para que los resultados o el mensaje de error aparezcan
        time.sleep(3) 

        resultados = navegador.find_elements(By.CSS_SELECTOR, "#publicacion_list > div")
        
        if len(resultados) > 0:
            print("Filtros aplicados y resultados encontrados.")
            # --- CONTINUAR CON LOS PASOS PARA HACER CLIC EN EL RESULTADO ---
            print("Haciendo clic en el primer carro de la lista...")
            primer_resultado = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#publicacion_list > div:nth-child(1) a")))
            primer_resultado.click()
            wait.until(EC.url_contains("/detalles/"))
            print("¡Prueba completada con éxito! Se ha navegado a la página de detalles del carro.")
        else:
            # Si no hay resultados, verifica si aparece el mensaje de "No hay vehículos"
            no_resultados_mensaje = navegador.find_elements(By.XPATH, "//div[contains(text(), 'No hay vehículos para mostrar')]")
            if len(no_resultados_mensaje) > 0:
                print("No se encontraron resultados para los filtros aplicados. La prueba pasa al confirmar la ausencia de vehículos.")
            else:
                pytest.fail("Error: Ni se encontraron resultados ni se mostró el mensaje de 'No hay vehículos'.")

    except Exception as e:
        print(f"Ocurrió un error durante la prueba de filtrado: {e}")
        pytest.fail(f"La prueba falló debido a: {e}")
    finally:
        if navegador:
            print("Cerrando el navegador...")
            navegador.quit()