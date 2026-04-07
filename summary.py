#summary.py

from datetime import date

def generar_resumen(noticias):
	hoy = date.today()

	print("\n" + "="*50)
	print(f"RESUMEN DE NOTICIAS - {hoy}")
	print("="*50)

	if not noticias:
		print("No se encontraron noticias con tus keywords.")
		return

	for i, noticia in enumerate(noticias, start=1):
		print(f"\n{i}. {noticia['titulo']}")
		print(f"URL - {noticia['url']}")
		print(f"FECHA - {noticia['fecha']}")

	print("\n" + "="*50)
	print(f"Total: {len(noticias)} noticias relevantes.")
