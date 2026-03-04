import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.chileautos.cl/vehiculos/?q=Tipo.Usado.&variant=merlin"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

autos = []
for item in soup.find_all("a", class_="iompba0"):  # bloque principal de cada auto
    try:
        titulo = item.find("h2").text.strip()
    except:
        titulo = None

    try:
        precio = item.find("div", class_="6xhztx0").text.strip()
    except:
        precio = None

    try:
        kilometraje = item.find("div", class_="llalutrh0").text.strip()
    except:
        kilometraje = None

    autos.append({
        "Título": titulo,
        "Precio": precio,
        "Kilometraje": kilometraje
    })

df = pd.DataFrame(autos)
df.to_csv("C:/Users/javie/Documents/developer/autos.csv", index=False)
print("Datos guardados en C:/Users/javie/Documents/developer/autos.csv")