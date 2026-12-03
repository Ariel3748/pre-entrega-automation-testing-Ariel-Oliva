from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from utils.reader import reader_users_csv

from paginas.login_pagina import LoginPagina
from utils.logger import logger
    
WEB = "https://www.saucedemo.com"

##@pytest.mark.flaky(reruns=2,delay=5)       
@pytest.mark.parametrize("data",reader_users_csv())
def test_login(driver, data):
    logger.info(f'Iniciando prueba con {data["user"],data["password"]}')
    login_pagina = LoginPagina(driver) 
    login_pagina.iniciar_sesion(data["user"],data["password"])
    
    es_valido = data["isValid"].strip().lower() == "true"
    if es_valido:
        logger.info("Test de login positivo")
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
        assert login_pagina.obtener_titulo().text == "Swag Labs"
    else:
        logger.info("Test de loggin negativo")
        assert login_pagina.obtener_cartel_error().is_displayed()
