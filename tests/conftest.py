"""
conftest.py
Configuración compartida para todos los tests. Define la URL base del sitio
que vamos a automatizar: SauceDemo, un e-commerce de práctica creado
específicamente para que QAs aprendan automatización (https://www.saucedemo.com).
"""

import pytest

BASE_URL = "https://www.saucedemo.com"

USUARIO_VALIDO = "standard_user"
PASSWORD_VALIDO = "secret_sauce"
USUARIO_BLOQUEADO = "locked_out_user"


@pytest.fixture
def pagina_login(page):
    """Abre la página de login antes de cada test que use este fixture."""
    page.goto(BASE_URL)
    return page


@pytest.fixture
def sesion_iniciada(page):
    """Deja al usuario ya logueado, para tests que empiezan después del login."""
    page.goto(BASE_URL)
    page.fill("#user-name", USUARIO_VALIDO)
    page.fill("#password", PASSWORD_VALIDO)
    page.click("#login-button")
    page.wait_for_url("**/inventory.html")
    return page
