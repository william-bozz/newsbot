#main.py

from scraper import obtener_noticias
from storage import guardar_noticias, cargar_noticias
from filter import filtrar_por_keywords
from summary import generar_resumen

def main():
    print("NewsBot está iniciando...")

    #buscar noticias
    noticias = obtener_noticias()

    #guardar noticias
    guardar_noticias(noticias)

    #noticias que quiero
    keywords = ["hacking", "deepweb", "darknet", "leak", "doxing", "python", "data science", "AI", "security", "linux", "libreoffice"]
    noticias_filtradas = filtrar_por_keywords(noticias, keywords)

    #generar resumen de noticias
    generar_resumen(noticias_filtradas)

    print("¡Listo! Resumen generado.")


if __name__ == "__main__":
    main()
