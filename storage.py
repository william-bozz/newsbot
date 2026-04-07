#storage.py

import json
import os

RUTA_DATOS = "data/noticias.json"

def guardar_noticias(noticias):
	"""
	Recibe una lista de noticias (diccionarios) y las guarda en un archivo JSON.
	"""

	os.makedirs("data", exist_ok=True)
	#ok.makedirs crea la carpeta data si no existe.
	#exist_ok=True significa que si ya existe, no hace nada.

	with open(RUTA_DATOS, "w", encoding="utf-8") as f:
		#json.dump convierte la lista de python a texto json y lo escribe en el archivo.
		json.dump(noticias, f, indent = 4, ensure_ascii = False)

	print(f"{len(noticias)} noticias guardadas en {RUTA_DATOS}.")

def cargar_noticias():
	if not os.path.exists(RUTA_DATOS): #os.path.xists verifica si el archivo existe ANTES de intentar abrirlo.
		print("No hay noticias guardas aún.")
		return []

	with open(RUTA_DATOS, "r", encoding="utf-8") as f:
		noticias = json.load(f) #convierte el texto JSON a lista de python

	return noticias
