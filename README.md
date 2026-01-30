# Web Scraper con Django y Selenium

Este proyecto es un **web scraper desarrollado con Django y Selenium** como parte del Módulo 1 de la formación en IA.

El objetivo de ese repositorio es extraer información de libros desde el sitio web **Books to Scrape** y almacenarla en una base de datos SQLite usando el ORM de Django.

---

## 🧠 Origen del proyecto

La estructura base del proyecto y el flujo general fueron realizados siguiendo el paso a paso de la rama `master` del siguiente repositorio:

👉 https://github.com/Factoria-F5-madrid/webscraper/tree/master

A partir de esa base, el proyecto fue adaptado y personalizado.

---

## 🔧 Adaptaciones realizadas

- Se modificó el **modelo de datos** para incluir información específica de los libros:
  - Título
  - Precio
  - Rating
  - URL
  - Fecha de scraping
- Se adaptó el scraper para trabajar con la categoría **Travel** del sitio Books to Scrape:
  - https://books.toscrape.com/catalogue/category/books/travel_2/index.html
- Se ajustaron los selectores CSS para extraer correctamente los datos de cada libro.
- Los datos extraídos se almacenan en una base de datos SQLite.

---

## 🛠️ Tecnologías utilizadas

- Python 3
- Django
- Selenium
- WebDriver Manager
- SQLite

---

## ▶️ Cómo ejecutar el scraper

1. Activar el entorno virtual
2. Ejecutar el comando personalizado de Django:

```bash
python manage.py scraper
```

Este comando:
Accede al sitio web
Extrae los datos de los libros
Guarda la información en la base de datos

## 📦 Estructura relevante del proyecto
```
webscraper/
├── venv/                          # Entorno virtual
├── webscraper_project/
│   ├── scraper/                   # App Django encargada del scraping
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── __init__.py
│   │   │       └── scraper.py     # Comando personalizado: python manage.py scraper
│   │   ├── migrations/
│   │   │   ├── __init__.py
│   │   │   └── 0001_initial.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── scrape.py          # Lógica del scraper con Selenium
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py              # Modelo ScrapedData
│   │   ├── tests.py
│   │   └── views.py
│   ├── webscraper_project/        # Configuración principal del proyecto
│   │   ├── __init__.py
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── db.sqlite3                 # Base de datos SQLite
│   ├── manage.py                  # Archivo principal de comandos Django
│   ├── .gitignore
│   └── requirements.txt
```
La lógica de scraping se separó en un servicio (`services/scrape.py`) siguiendo el principio DRY, permitiendo reutilizar el scraper desde distintos puntos del proyecto.
El scraping se ejecuta mediante un comando personalizado de Django.

📌 Notas
---

**Autora:** Iris Fernanda Amorim 
Proyecto realizado como parte del Módulo 1 – Formación en IA & Data
Este proyecto tiene fines educativos y de práctica.
El sitio Books to Scrape es un entorno diseñado específicamente para aprender web scraping.
