"""Ejemplos de desempaquetado en comprensiones según PEP 798 (Python 3.15).

El operador * expande los elementos de un iterable y ** expande las claves y
valores de un diccionario dentro de la expresión de salida de la comprensión.
"""


def main() -> None:
    # Lista: combina los elementos de listas, tuplas y rangos.
    lotes = [[1, 2], (3, 4), range(5, 7)]
    numeros = [*lote for lote in lotes]
    print(f"Lista aplanada: {numeros}")

    # Cadena: al ser iterable, cada palabra se expande en sus caracteres.
    palabras = ("sol", "luna")
    letras = [*palabra for palabra in palabras]
    print(f"Caracteres de las palabras: {letras}")

    # Conjunto: une los elementos y elimina automáticamente los duplicados.
    grupos = ({1, 2, 3}, [3, 4], (4, 5))
    numeros_unicos = {*grupo for grupo in grupos}
    print(f"Unión de grupos: {sorted(numeros_unicos)}")

    # Diccionario: combina mapas; si una clave se repite, gana el valor posterior.
    configuraciones = (
        {"region": "eu", "debug": False},
        {"region": "us", "debug": True, "timeout": 30},
    )
    configuracion = {**opciones for opciones in configuraciones}
    print(f"Configuración combinada: {configuracion}")

    # Generador: produce los elementos de forma perezosa, al consumirlos.
    bloques = ((10, 11), [12, 13], range(14, 16))
    valores = (*bloque for bloque in bloques)
    print(f"¿Es un generador?: {iter(valores) is valores}")
    print(f"Primer valor: {next(valores)}")
    print(f"Valores restantes: {list(valores)}")


if __name__ == "__main__":
    main()
