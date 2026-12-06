def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):

    total = 0

    for fila in catalogo:
        anio = fila[1]
        calificacion = fila[2]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            total += 1
    return total

def obtener_catalogo():
    return [
        ["Ecos del Futuro",      2024, 9, "Ciencia Ficción"],
        ["Caminos de Niebla",    2018, 7, "Drama"],
        ["Sombras en el Puerto", 2025, 10, "Suspenso"],
        ["Risas sin Filtro",     2022, 6, "Comedia"],
        ["Fuego en la Cumbre",   2023, 8, "Acción"],
        ["El Último Faro",       2016, 9, "Aventura"],
        ["Luz de Medianoche",    2026, 7, "Misterio"],
        ["Ritmo del Pacífico",   2024, 8, "Musical"],
    ]

def main():
    catalogo = obtener_catalogo()

    umbral_calificacion = 8
    anio_limite = 2023

    total = contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite)

    print("=== VIDEOTECA DIGITAL ===")
    print(f"Criterios: calificación >= {umbral_calificacion} y año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")

if __name__ == "__main__":
    main()
