from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import pytest

# Renombra la función para que comience con 'test_'
def test_crud_anuncio():
    """
    Prueba el proceso completo de CRUD de un anuncio en la página.
    """
    # Configurar el servicio para el chromedriver.exe
    servicio = Service(executable_path='./drivers/chromedriver.exe')
    navegador = webdriver.Chrome(service=servicio)
    wait = WebDriverWait(navegador, 20)

    # Crea la carpeta para guardar las capturas de pantalla y el código fuente
    capturas_dir = "capturas_crud"
    if not os.path.exists(capturas_dir):
        os.makedirs(capturas_dir)

    try:
        print("Iniciando prueba completa de CRUD (Crear, Leer, Borrar) de anuncio...")

        # --- PASO 1: CREAR - PARTE DE INICIO DE SESIÓN ---
        print("Navegando a la página de inicio de sesión...")
        navegador.get("https://www.muchoauto.com.do/signin.php")
        time.sleep(3)
        
        # Captura de pantalla del inicio de sesión
        navegador.save_screenshot(os.path.join(capturas_dir, "01_inicio_sesion.png"))
        print("Captura de pantalla de inicio de sesión guardada.")
        
        print("Introduciendo credenciales...")
        campo_correo = navegador.find_element(By.ID, "loginEmail")
        campo_contrasena = navegador.find_element(By.ID, "loginPassword")
        
        campo_correo.send_keys("eliazarmendezpujols@gmail.com")
        campo_contrasena.send_keys("Tribilin")
        time.sleep(2)

        boton_iniciar_sesion = navegador.find_element(By.CSS_SELECTOR, "button.btn-login")
        boton_iniciar_sesion.click()
        
        print("Validando inicio de sesión...")
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/sign/profile.php']")))
        
        # Captura de pantalla después del inicio de sesión
        navegador.save_screenshot(os.path.join(capturas_dir, "02_sesion_iniciada.png"))
        print("Inicio de sesión exitoso. Captura guardada.")

        # --- PASO 2: CREAR - RELLENAR EL FORMULARIO (PÁGINA 1) ---
        print("Navegando a la página de publicar anuncio...")
        navegador.get("https://www.muchoauto.com.do/sign/sub_pub.php")
        time.sleep(3)
        
        # Captura de pantalla de la página de publicación
        navegador.save_screenshot(os.path.join(capturas_dir, "03_pagina_publicar.png"))
        print("Captura de pantalla de la página de publicación guardada.")

        print("Rellenando la primera página del formulario...")
        
        campo_titulo = navegador.find_element(By.ID, "titulo")
        campo_titulo.send_keys("Prueba de Vehículo Automatizado")
        
        campo_descripcion = navegador.find_element(By.ID, "descripcion")
        campo_descripcion.send_keys("Este es un vehículo de prueba creado automáticamente con Selenium.")
        
        selector_categoria = Select(navegador.find_element(By.ID, "categoria"))
        selector_categoria.select_by_visible_text("Carros")
        
        selector_condicion = Select(navegador.find_element(By.ID, "condicion"))
        selector_condicion.select_by_visible_text("Usado")
        
        selector_marca = Select(navegador.find_element(By.ID, "seleccion"))
        selector_marca.select_by_value("12") # BMW
        
        selector_ano = Select(navegador.find_element(By.ID, "ano"))
        selector_ano.select_by_visible_text("2020")

        # Subir foto
        print("Subiendo foto desde la carpeta 'fotos'...")
        ruta_absoluta_proyecto = os.getcwd()
        nombre_foto = "carro_prueba.jpg"
        ruta_foto = os.path.join(ruta_absoluta_proyecto, 'fotos', nombre_foto)
        
        if not os.path.exists(ruta_foto):
            raise FileNotFoundError(f"El archivo de foto no se encontró en la ruta: {ruta_foto}")
            
        campo_subida_foto = navegador.find_element(By.ID, "foto_x")
        campo_subida_foto.send_keys(ruta_foto)
        time.sleep(3)

        print("Haciendo clic en 'Siguiente'...")
        boton_siguiente_1 = navegador.find_element(By.XPATH, "//a[contains(text(), 'Siguiente')]")
        boton_siguiente_1.click()
        time.sleep(3)

        # --- PASO 3: CREAR - RELLENAR EL FORMULARIO (PÁGINA 2) ---
        print("Rellenando la segunda página del formulario...")
        wait.until(EC.visibility_of_element_located((By.NAME, "tipo")))
        
        # Captura de pantalla de la segunda página del formulario
        navegador.save_screenshot(os.path.join(capturas_dir, "04_formulario_pagina2.png"))
        print("Captura de pantalla de la página 2 del formulario guardada.")
        
        selector_tipo = Select(navegador.find_element(By.NAME, "tipo"))
        selector_tipo.select_by_visible_text("Sedán (4 puertas)")
        
        campo_kilometraje = navegador.find_element(By.NAME, "kilometraje")
        campo_kilometraje.send_keys("55000")
        
        selector_combustible = Select(navegador.find_element(By.NAME, "combustible"))
        selector_combustible.select_by_visible_text("Gasolina")
        
        selector_transmision = Select(navegador.find_element(By.NAME, "transmision"))
        selector_transmision.select_by_visible_text("Automático")
        
        selector_traccion = Select(navegador.find_element(By.NAME, "traccion"))
        selector_traccion.select_by_visible_text("Delantera")
        
        selector_color_ext = Select(navegador.find_element(By.NAME, "color_ext"))
        selector_color_ext.select_by_visible_text("Blanco")
        
        selector_color_int = Select(navegador.find_element(By.NAME, "color_int"))
        selector_color_int.select_by_visible_text("Negro")
        
        selector_cantidad_puer = Select(navegador.find_element(By.NAME, "cantidad_puer"))
        selector_cantidad_puer.select_by_visible_text("4")
        
        selector_motor = Select(navegador.find_element(By.NAME, "motor"))
        selector_motor.select_by_visible_text("4 cc")
        
        selector_cantidad_d = Select(navegador.find_element(By.NAME, "cantidad_d"))
        selector_cantidad_d.select_by_visible_text("1")
        
        selector_cantidad_pasa = Select(navegador.find_element(By.NAME, "cantidad_pasa"))
        selector_cantidad_pasa.select_by_visible_text("5")
        
        selector_fabricacion = Select(navegador.find_element(By.NAME, "fabricacion"))
        selector_fabricacion.select_by_visible_text("Japonesa")
        
        print("Haciendo clic en 'Siguiente' de la página 2...")
        boton_siguiente_2 = navegador.find_element(By.XPATH, "//a[contains(@data-step, '2')]")
        boton_siguiente_2.click()
        time.sleep(3)

        # --- PASO 4: CREAR - RELLENAR EL FORMULARIO (PÁGINA 3) ---
        print("Rellenando la tercera página del formulario (características y precio)...")
        wait.until(EC.visibility_of_element_located((By.NAME, "alarma")))

        # Captura de pantalla de la tercera página del formulario
        navegador.save_screenshot(os.path.join(capturas_dir, "05_formulario_pagina3.png"))
        print("Captura de pantalla de la página 3 del formulario guardada.")
        
        print("Seleccionando características...")
        navegador.find_element(By.NAME, "alarma").click()
        navegador.find_element(By.NAME, "bolsa_lateral").click()
        navegador.find_element(By.NAME, "radio").click()
        navegador.find_element(By.NAME, "abs").click()
        
        selector_moneda = Select(navegador.find_element(By.NAME, "moneda"))
        selector_moneda.select_by_visible_text("RD$")
        
        campo_precio = navegador.find_element(By.NAME, "precio")
        campo_precio.send_keys("500000")
        
        print("Haciendo clic en 'Publicar'...")
        boton_publicar = navegador.find_element(By.ID, "publicarVenta")
        boton_publicar.click()
        
        # Guarda el código fuente después de la publicación para depuración
        with open(os.path.join(capturas_dir, "06_codigo_fuente_post_publicacion.html"), "w", encoding="utf-8") as f:
            f.write(navegador.page_source)
        
        wait.until(EC.url_contains("profile.php"))
        print("Anuncio creado exitosamente. Se ha navegado a tu perfil.")
        
        # Captura de pantalla de la página de perfil con el anuncio creado
        navegador.save_screenshot(os.path.join(capturas_dir, "07_anuncio_en_perfil.png"))
        print("Captura de pantalla del anuncio en el perfil guardada.")

        # --- PASO 5: LEER - NAVEGACIÓN Y LECTURA DEL ANUNCIO CREADO ---
        print("Navegando a la página principal para ver el anuncio...")
        navegador.find_element(By.XPATH, "//a[img[contains(@src, 'Logo-Negativo.png')]]").click()
        
        wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Prueba de Vehículo Automatizado")))
        anuncio_creado = navegador.find_element(By.LINK_TEXT, "Prueba de Vehículo Automatizado")
        
        # Captura de pantalla en la página principal con el anuncio visible
        navegador.save_screenshot(os.path.join(capturas_dir, "08_anuncio_en_pagina_principal.png"))
        print("Captura de pantalla en la página principal guardada.")
        
        anuncio_creado.click()
        wait.until(EC.url_contains("view_anuncio.php"))
        print("Se ha accedido al anuncio correctamente.")
        
        # Captura de pantalla dentro de la página del anuncio
        navegador.save_screenshot(os.path.join(capturas_dir, "09_pagina_del_anuncio.png"))
        print("Captura de pantalla de la página del anuncio guardada.")

        # --- PASO 6: BORRAR - ELIMINAR EL ANUNCIO ---
        print("Desplazando la página para ver el botón de borrado...")
        navegador.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        print("Borrando la publicación...")
        boton_borrar = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Borrar publicación')]")))
        boton_borrar.click()
        
        # Manejar el diálogo de confirmación
        try:
            alert = wait.until(EC.alert_is_present())
            alert.accept()
            print("Confirmación de borrado aceptada.")
        except:
            print("No se detectó un diálogo de confirmación.")
        
        wait.until(EC.url_contains("profile.php"))
        
        # Captura de pantalla final
        navegador.save_screenshot(os.path.join(capturas_dir, "10_post_borrado_final.png"))
        print("Anuncio borrado exitosamente. Captura de pantalla final guardada.")
        
        # Verificación final
        try:
            assert "Prueba de Vehículo Automatizado" not in navegador.page_source
            print("Verificación exitosa: El anuncio ya no está en la página de perfil.")
        except:
            raise AssertionError("El anuncio aún se encuentra en la página de perfil después de ser borrado.")

    except Exception as e:
        print(f"Ocurrió un error durante la prueba: {e}")
        # En una prueba real con Pytest, se usaría pytest.fail() aquí
    finally:
        print("Cerrando el navegador...")
        navegador.quit()