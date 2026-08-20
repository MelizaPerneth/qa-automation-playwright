"""
test_login.py
Casos de prueba automatizados para la funcionalidad de login de SauceDemo.
Cubre: login exitoso, credenciales inválidas y usuario bloqueado.
"""

from playwright.sync_api import expect
from conftest import USUARIO_VALIDO, PASSWORD_VALIDO, USUARIO_BLOQUEADO


def test_login_exitoso(pagina_login):
    """CP-01: Un usuario válido debe poder iniciar sesión y ver el inventario."""
    pagina_login.fill("#user-name", USUARIO_VALIDO)
    pagina_login.fill("#password", PASSWORD_VALIDO)
    pagina_login.click("#login-button")

    expect(pagina_login).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(pagina_login.locator(".title")).to_have_text("Products")


def test_login_password_incorrecto(pagina_login):
    """CP-02: Una contraseña incorrecta debe mostrar un mensaje de error claro."""
    pagina_login.fill("#user-name", USUARIO_VALIDO)
    pagina_login.fill("#password", "contrasena_incorrecta")
    pagina_login.click("#login-button")

    mensaje_error = pagina_login.locator("[data-test='error']")
    expect(mensaje_error).to_be_visible()
    expect(mensaje_error).to_contain_text("Username and password do not match")


def test_login_campos_vacios(pagina_login):
    """CP-03: Intentar entrar sin usuario ni contraseña debe mostrar error."""
    pagina_login.click("#login-button")

    mensaje_error = pagina_login.locator("[data-test='error']")
    expect(mensaje_error).to_be_visible()
    expect(mensaje_error).to_contain_text("Username is required")


def test_login_usuario_bloqueado(pagina_login):
    """CP-04: Un usuario marcado como bloqueado no debe poder iniciar sesión."""
    pagina_login.fill("#user-name", USUARIO_BLOQUEADO)
    pagina_login.fill("#password", "secret_sauce")
    pagina_login.click("#login-button")

    mensaje_error = pagina_login.locator("[data-test='error']")
    expect(mensaje_error).to_be_visible()
    expect(mensaje_error).to_contain_text("locked out")
