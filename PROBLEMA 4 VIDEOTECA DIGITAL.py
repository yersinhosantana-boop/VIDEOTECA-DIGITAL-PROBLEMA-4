# Matriz de la videoteca

videos = [
    ["Avatar: The Way of Water", 2022, 8.5, "Ciencia Ficcion"],
    ["Dune", 2021, 8.2, "Ciencia Ficcion"],
    ["Top Gun Maverick", 2022, 8.7, "Accion"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["The Batman", 2022, 8.1, "Accion"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Encanto", 2021, 7.5, "Animacion"]
]

def contar_titulos(videos, calificacion_minima, anio_limite):

    contador = 0

    for video in videos:

        anio = video[1]
        calificacion = video[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador

calificacion_minima = 8
anio_limite = 2020

resultado = contar_titulos(
    videos,
    calificacion_minima,
    anio_limite
)

print("Cantidad de títulos que cumplen los criterios:", resultado)