#filter.py

def filtrar_por_keywords(noticias, keywords):
	resultado = []

	for noticia in noticias:
		titulo = noticia["titulo"].lower()

		for keyword in keywords:
			if keyword.lower() in titulo:
				resultado.append(noticia)
				break

	return resultado
