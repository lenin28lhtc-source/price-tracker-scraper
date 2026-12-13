# Price Tracker & Web Scraper (Python)

Script automatizado de monitoreo de precios en tiendas web construido en Python. Extrae títulos y precios actuales desde el DOM HTML, normaliza valores monetarios y mantiene un historial persistente en formato JSON para detectar bajadas de precio respecto a ejecuciones anteriores.

## Funcionalidades
* **Extracción Web (Scraping):** Conexión HTTP mediante `requests` y parseo de etiquetas HTML con `BeautifulSoup4`.
* **Normalización de Datos:** Limpieza de cadenas de texto y símbolos de moneda para conversión a tipo numérico (`float`).
* **Persistencia Local:** Registro automático y actualización de precios en `historial.json`.
* **Sistema de Alertas:** Comparación histórica en tiempo real que notifica variaciones (bajadas o subidas de precio) por consola.

## Tecnologías Utilizadas
* Python 3
* `requests`
* `beautifulsoup4`
* JSON (manejo de archivos nativo)

## Instalación y Uso

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/lenin28lhtc-source/price-tracker-scraper.git
   https://github.com/lenin28lhtc-source/price-tracker-scraper.git
   cd price-tracker-scraper