import json
import os
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/catalogue/category/books/science_22/index.html"
ARCHIVO_HISTORIAL = "historial.json"

# 1. Cargar precios anteriores si el archivo ya existe
if os.path.exists(ARCHIVO_HISTORIAL):
  with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as f:
    historial = json.load(f)
else:
  historial = {}

# 2. Extraer precios actuales de la web
respuesta = requests.get(URL)
respuesta.encoding = "utf-8"
soup = BeautifulSoup(respuesta.text, "html.parser")
productos = soup.find_all("article", class_="product_pod")

nuevos_precios = {}

for item in productos:
  titulo = item.h3.a["title"]
  precio_texto = item.find("p", class_="price_color").text
  precio_actual = float(precio_texto.replace("£", "").strip())

  nuevos_precios[titulo] = precio_actual

  # 3. Comparar con el precio guardado anteriormente
  if titulo in historial:
    precio_anterior = historial[titulo]
    if precio_actual < precio_anterior:
      print(
          f"📉 ¡BAJÓ DE PRECIO! {titulo}: antes £{precio_anterior} -> ahora"
          f" £{precio_actual}"
      )
    elif precio_actual > precio_anterior:
      print(
          f"📈 Subió: {titulo}: antes £{precio_anterior} -> ahora"
          f" £{precio_actual}"
      )
  else:
    print(f"🆕 Producto registrado: {titulo} (£{precio_actual})")

# 4. Guardar los precios actuales como el nuevo historial
with open(ARCHIVO_HISTORIAL, "w", encoding="utf-8") as f:
  json.dump(nuevos_precios, f, indent=4, ensure_ascii=False)

print("\nHistorial actualizado en 'historial.json'.")