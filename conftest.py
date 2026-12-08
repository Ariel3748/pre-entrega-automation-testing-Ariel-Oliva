import pytest   
from selenium import webdriver
##Para correr el programa usar python -m pytest
##Para el reRun -v --reruns 2(intentos adicionales) --reruns --delay 10 (segs de delay entre prueba y prueba)
WEB = "https://www.saucedemo.com"

import pytest_html
import pathlib
import base64


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    driver.get(WEB)
    yield driver
    
    driver.quit()
    
@pytest.hookimpl(hookwrapper=True)    
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        
        carpeta = pathlib.Path("reports/secreenshots")
        carpeta.mkdir(parents=True,exist_ok=True)
        archivo = carpeta / f"{item.name}.png"
        driver.save_screenshot(str(archivo))
        
        
        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        
        report.extras = [pytest_html.extras.png(imagen, name="Screenshot")]
        
        
        
##Agregar mas metodos para las API
##Agregar mas comentarios del logger
##Verificar README