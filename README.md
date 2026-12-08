# Proyecto Final - Automation Testing

Proyecto de automatización de pruebas funcionales (UI) sobre [Sauce Demo](https://www.saucedemo.com) y pruebas de API REST, desarrollado con Python, PyTest y Selenium WebDriver.

**Curso:** Talento Tech - Automation QA  
**Comisión:** 26221  
**Autor:** Ariel Oliva

## Propósito del proyecto

Validar de forma automática las funcionalidades principales de un e-commerce de prueba y endpoints de una API REST, aplicando buenas prácticas de testing automatizado:

- **Page Object Model (POM):** separación de la lógica de las páginas y los casos de prueba.
- **Data-Driven Testing:** lectura de datos de prueba externos desde archivos **CSV** y **JSON**.
- **Pruebas de API:** validación de endpoints mediante la librería `requests`.
- **Logging:** registro detallado del flujo de ejecución (implementado en las pruebas de login).
- **Reportes HTML:** generación automática de reportes autocontenidos.
- **CI/CD:** integración continua configurada con **GitHub Actions**.

### Casos de prueba cubiertos

| Área | Archivo / Alcance | Descripción |
|---|---|---|
| **UI** | `tests/test_login.py` | Inicio de sesión con datos externos y registro de eventos mediante logger. |
| **UI** | `tests/test_carrito.py` | Agregado de productos al carrito. |
| **UI** | `tests/test_navegacion.py` | Verificación de elementos principales tras el login (título, carrito y menú hamburguesa). |
| **API** | `tests/` *(tests de API)* | Pruebas automatizadas sobre endpoints de una API REST. |

## Tecnologías utilizadas

- Python 3.12+
- PyTest
- Selenium WebDriver
- Requests (pruebas de API)
- pytest-html (reportes HTML)
- python-dotenv (gestión de variables de entorno)
- GitHub Actions (CI/CD)
- Google Chrome

## Estructura del proyecto

```text
AutomationQa/
├── .github/
│   └── workflows/
│       └── test.yml        # Pipeline de CI/CD con GitHub Actions
├── data/                   # Archivos de datos de prueba (CSV y JSON)
├── logs/                   # Archivos .log generados durante la ejecución
├── paginas/                # Clases del patrón Page Object Model (POM)
├── reports/                # Reportes HTML de ejecución
├── tests/                  # Casos de prueba (UI y API)
├── utils/                  # Funciones auxiliares (lectores de datos, logger, etc.)
├── .env.example            # Plantilla de variables de entorno
├── conftest.py             # Fixtures y configuración global de PyTest
├── requirements.txt        # Dependencias del proyecto
└── README.md
```

## Requisitos previos

- Python 3.12 o superior.
- Google Chrome instalado en el equipo.
- Conexión a internet.
- Una API Key válida para ejecutar las pruebas de API.

## Instalación y configuración

1. Clonar el repositorio:

```bash
git clone https://github.com/Ariel3748/pre-entrega-automation-testing-Ariel-Oliva
cd AutomationQa
```

2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

3. Configurar las variables de entorno:
   - Crear un archivo `.env` en la raíz del proyecto tomando como base `.env.example`.
   - Agregar tu propia API Key dentro del archivo `.env`.

## Ejecución de las pruebas

Ejecutar toda la suite de pruebas:

```bash
python -m pytest
```

Ejecutar las pruebas y generar el reporte HTML en la carpeta `reports/`:

```bash
python -m pytest --html=reports/reporte.html --self-contained-html
```

Al finalizar, el reporte quedará guardado en `reports/reporte.html` (autocontenido para abrirlo o compartirlo sin archivos adicionales) y los registros de ejecución se guardarán en la carpeta `logs/`.

## Integración Continua (CI/CD)

El proyecto cuenta con un flujo de trabajo en `.github/workflows/test.yml` que ejecuta las pruebas de forma automática mediante GitHub Actions.