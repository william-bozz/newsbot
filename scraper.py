#scraper.py

import requests
from bs4 import BeautifulSoup
from datetime import date

URL = "https://news.ycombinator.com"

def obtener_noticias():

    print("Conectando a Hackers News...")

    #============================================
    # Paso 1: Pedir el HTML
    #============================================
    # requests.get() pide el html de la página
    # response es el objeto que contiene TODO.

    response = requests.get(URL)

    # 200 = todo bien
    # 404 = página no encontrada
    # 500 = error del servidor

    if response.status_code != 200:
        print(f"Error al conectar. Código: {response.status_code}")
        return []

    print(f"Conexión exitosa. Código: {response.status_code}")

    #============================================
    # Paso 2: Parsear el HTML
    #============================================
    # response.text me da el HTML en formado raw
    # BeautifulSoup le da el estilo navegable
    #
    # html.parser es lo que lee el HTML

    soup = BeautifulSoup(response.text, "html.parser")

    #=============================================
    # Paso 3: Encontrar las noticias
    #=============================================
    # soup.find_all() busca todas las etiquetas que coincidan
    # en este caso busco <span> con class="titleline"

    titulos = soup.find_all("span", class_="titleline")

    #=============================================
    # Paso 4: Construir la lista de diccionarios
    # ============================================

    noticias = []
    hoy = str(date.today())

    for titulo in titulos:
        # Dentro de cada <span class=titleline> hay un <a>
        # .find("a") busca el primero <a>
        link = titulo.find("a")

        # Hago un tipo de try/except con if
        if not link:
            continue

        texto = link.text   # El texto visible del link

        url = link.get("href", "")

        if url.startswith("item"):
            url = f"https://news.ycombinator.com/{url}"
        
        noticia = {
            "titulo": texto,
            "url": url,
            "fecha": hoy,
            "categoria": "tecnología"
        }

        noticias.append(noticia)

    print(f"{len(noticias)} noticias encontradas.")
    return noticias
