# 🎭 Suite de Automatización de Pruebas con Playwright + Python

Suite de tests automatizados end-to-end (E2E) construida con **Playwright** y
**pytest**, con **integración continua (CI/CD)** en GitHub Actions. Automatiza
los flujos críticos de un e-commerce de práctica (SauceDemo): login y carrito
de compras, incluyendo casos positivos, negativos y un flujo completo de
checkout.

## 🎯 Por qué este proyecto

Playwright es hoy el framework de automatización más adoptado por equipos de
QA (por encima de Selenium y Cypress), y su combinación con Python es una de
las más solicitadas en ofertas de trabajo actuales. Este proyecto no solo
automatiza pruebas: las integra en un pipeline de CI/CD, que es justo la
parte que las empresas más valoran — que los tests corran solos en cada
cambio de código, no que alguien los ejecute manualmente.

## 🧠 Qué cubre la suite

**Login** (`test_login.py`)
- Login exitoso con credenciales válidas
- Login con contraseña incorrecta (negativo)
- Login con campos vacíos (negativo)
- Login con usuario bloqueado (edge case)

**Carrito de compras** (`test_carrito.py`)
- Agregar un producto al carrito
- Agregar varios productos (verifica el contador)
- Quitar un producto del carrito
- Flujo completo de checkout (end-to-end)

## 🛠️ Tecnologías

- **Python**
- **Playwright** (automatización de navegador)
- **pytest** + **pytest-playwright** (framework de tests)
- **pytest-html** (reportes de resultados)
- **GitHub Actions** (CI/CD)

## 🚀 Cómo correrlo localmente

1. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   playwright install --with-deps chromium
   ```
2. Corre todos los tests:
   ```bash
   pytest tests/ -v
   ```
3. Corre solo un archivo específico:
   ```bash
   pytest tests/test_login.py -v
   ```
4. El reporte HTML se genera automáticamente en `reporte.html` al finalizar.

## 🔁 CI/CD

Cada vez que se hace push a `main`, GitHub Actions ejecuta automáticamente
toda la suite de tests en un entorno limpio y sube el reporte como artefacto
descargable. Puedes ver el pipeline en `.github/workflows/tests.yml`.

## 💡 Posibles mejoras futuras

- Agregar pruebas de API además de UI
- Ejecutar en paralelo (Chromium, Firefox, WebKit)
- Integrar reportes con Allure o TestDino
- Agregar pruebas de accesibilidad básicas

## 📸 Demo

_Agrega aquí una captura del pipeline corriendo en verde en GitHub Actions._
