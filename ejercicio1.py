#import pandas as pd

def solicitar_entero(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"El valor debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada inválida. Debe ser un número entero.")


def solicitar_flotante(mensaje, minimo, maximo):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"La nota debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Entrada inválida. Debe ser un número decimal.")


def registrar_participante(codigos_existentes):
    while True:
        codigo = input("Ingrese el código del participante (único): ").strip()
        if codigo in codigos_existentes:
            print("El código ya fue registrado. Intente otro.")
        elif not codigo:
            print("El código no puede estar vacío.")
        else:
            break

    nombre = input("Ingrese el nombre completo: ").strip()

    notas = (
        solicitar_flotante("Nota Actividad 1 (0-20): ", 0, 20),
        solicitar_flotante("Nota Actividad 2 (0-20): ", 0, 20),
        solicitar_flotante("Nota Actividad 3 (0-20): ", 0, 20),
        solicitar_flotante("Nota Examen Final (0-20): ", 0, 20)
    )

    promedio = calcular_promedio(notas)
    clasificacion = clasificar_promedio(promedio)

    return {
        "codigo": codigo,
        "nombre": nombre,
        "notas": notas,
        "promedio": promedio,
        "clasificacion": clasificacion
    }


def calcular_promedio(notas):
    pesos = (0.15, 0.20, 0.25, 0.40)
    return round(sum(nota * peso for nota, peso in zip(notas, pesos)), 2)


def clasificar_promedio(prom):
    if prom >= 19:
        return "Destacado"
    elif 17 <= prom < 19:
        return "Satisfactorio"
    elif prom < 15:
        return "Necesita mejora"
    else:
        return "Regular"


def mostrar_reporte(participantes):
    print("REPORTE FINAL")
    print(f"{'Código':<15}{'Nombre':<30}{'Promedio':<10}{'Clasificación'}")
    print("-" * 65)
    for p in participantes:
        print(f"{p['codigo']:<15}{p['nombre']:<30}{p['promedio']:<10}{p['clasificacion']}")
    print("-" * 65)


def resumen_estadistico(participantes):
    from collections import Counter

    clasificaciones = Counter(p["clasificacion"] for p in participantes)
    print("TOTAL POR CLASIFICACIÓN:")
    for clas, cantidad in clasificaciones.items():
        print(f"{clas}: {cantidad} participante(s)")

    mejor = max(participantes, key=lambda x: x["promedio"])
    peor = min(participantes, key=lambda x: x["promedio"])

    print("Mejor promedio:")
    print(f"{mejor['codigo']} - {mejor['nombre']} - {mejor['promedio']}")

    print("\nPeor promedio:")
    print(f"{peor['codigo']} - {peor['nombre']} - {peor['promedio']}")


def main():
    print("=== REGISTRO DE PARTICIPANTES - CURSO ML ===")
    total = solicitar_entero("Ingrese la cantidad de participantes: ", 1, 1000)

    participantes = []
    codigos_usados = set()

    for i in range(total):
        print(f"Registrando participante {i+1}/{total}")
        participante = registrar_participante(codigos_usados)
        codigos_usados.add(participante["codigo"])
        participantes.append(participante)

    mostrar_reporte(participantes)
    resumen_estadistico(participantes)


if __name__ == "__main__":
    main()
