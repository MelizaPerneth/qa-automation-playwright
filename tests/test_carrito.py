"""
test_carrito.py
Casos de prueba automatizados para el flujo de carrito de compras en SauceDemo.
Requiere sesión ya iniciada (ver fixture 'sesion_iniciada' en conftest.py).
"""

from playwright.sync_api import expect


def test_agregar_producto_al_carrito(sesion_iniciada):
    """CP-05: Agregar un producto debe actualizar el contador del carrito."""
    pagina = sesion_iniciada
    pagina.click("#add-to-cart-sauce-labs-backpack")

    badge_carrito = pagina.locator(".shopping_cart_badge")
    expect(badge_carrito).to_have_text("1")


def test_agregar_varios_productos_al_carrito(sesion_iniciada):
    """CP-06: Agregar múltiples productos debe sumar correctamente el contador."""
    pagina = sesion_iniciada
    pagina.click("#add-to-cart-sauce-labs-backpack")
    pagina.click("#add-to-cart-sauce-labs-bike-light")
    pagina.click("#add-to-cart-sauce-labs-bolt-t-shirt")

    badge_carrito = pagina.locator(".shopping_cart_badge")
    expect(badge_carrito).to_have_text("3")


def test_quitar_producto_del_carrito(sesion_iniciada):
    """CP-07: Quitar un producto agregado debe hacer desaparecer el contador."""
    pagina = sesion_iniciada
    pagina.click("#add-to-cart-sauce-labs-backpack")
    expect(pagina.locator(".shopping_cart_badge")).to_have_text("1")

    pagina.click("#remove-sauce-labs-backpack")
    expect(pagina.locator(".shopping_cart_badge")).to_have_count(0)


def test_checkout_completo(sesion_iniciada):
    """CP-08 (edge case / flujo completo): Completar una compra de principio a fin."""
    pagina = sesion_iniciada
    pagina.click("#add-to-cart-sauce-labs-backpack")
    pagina.click(".shopping_cart_link")
    pagina.click("#checkout")

    pagina.fill("#first-name", "María")
    pagina.fill("#last-name", "Pérez")
    pagina.fill("#postal-code", "050001")
    pagina.click("#continue")

    pagina.click("#finish")

    mensaje_confirmacion = pagina.locator(".complete-header")
    expect(mensaje_confirmacion).to_have_text("Thank you for your order!")
