# Proyecto Scrapping

import requests
from bs4 import BeautifulSoup


url = "https://books.toscrape.com/"
respuesta = requests.get(url)


soup = BeautifulSoup(respuesta.text, "html.parser")


libros = soup.find_all("article", class_="product_pod")


with open("titulos.txt", "w", encoding="utf-8") as archivo:
    
    for libro in libros:
        titulo = libro.h3.a["title"]
        archivo.write(titulo + "\n")

print("Listo, títulos guardados.")
