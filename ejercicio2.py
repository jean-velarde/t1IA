def solicitar_entero(mensaje, minimo=0):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"Debe ser un número mayor o igual a {minimo}.")
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")


def solicitar_flotante(mensaje, minimo=0.01):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"El precio debe ser mayor o igual a {minimo}.")
        except ValueError:
            print("Entrada inválida. Ingrese un número decimal.")


def registrar_producto(codigos_usados):
    while True:
        codigo = input("Ingrese el código del producto (único): ").strip()
        if not codigo:
            print("El código no puede estar vacío.")
        elif codigo in codigos_usados:
            print("Este código ya está registrado.")
        else:
            break

    nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría del producto: ").strip()

    precio = solicitar_flotante("Ingrese el precio unitario (S/.): ", 0.01)
    stock = solicitar_entero("Ingrese la cantidad en stock: ", 0)

    info_base = (codigo, nombre, categoria)
    producto = {
        "codigo": info_base[0],
        "nombre": info_base[1],
        "categoria": info_base[2],
        "precio": precio,
        "stock": stock
    }

    return producto


def mostrar_reporte(productos):
    print("REPORTE DE INVENTARIO")
    print(f"{'Código':<10}{'Nombre':<25}{'Categoría':<15}{'Precio':<10}{'Stock':<8}{'Valor':<10}")
    print("-" * 80)

    total_inventario = 0
    valores_por_categoria = {}
    mayor_valor = None
    menor_valor = None

    for p in productos:
        valor = p["precio"] * p["stock"]
        total_inventario += valor

        # Acumular por categoría
        cat = p["categoria"]
        valores_por_categoria[cat] = valores_por_categoria.get(cat, 0) + valor

        # Comparar productos
        if mayor_valor is None or valor > mayor_valor["valor"]:
            mayor_valor = {"producto": p, "valor": valor}
        if menor_valor is None or valor < menor_valor["valor"]:
            menor_valor = {"producto": p, "valor": valor}

        print(f"{p['codigo']:<10}{p['nombre']:<25}{p['categoria']:<15}S/.{p['precio']:<9.2f}{p['stock']:<8}{valor:.2f}")

    print("-" * 80)
    print(f"Valor total del inventario: S/. {total_inventario:.2f}")

    if valores_por_categoria:
        cat_mayor_valor = max(valores_por_categoria.items(), key=lambda x: x[1])
        print(f"Categoría con mayor valor en inventario: {cat_mayor_valor[0]} (S/. {cat_mayor_valor[1]:.2f})")

    if mayor_valor:
        p = mayor_valor["producto"]
        print(f"Producto con mayor valor: {p['nombre']} - S/. {mayor_valor['valor']:.2f}")
    if menor_valor:
        p = menor_valor["producto"]
        print(f"Producto con menor valor: {p['nombre']} - S/. {menor_valor['valor']:.2f}")


def main():
    print("=== REGISTRO DE INVENTARIO - FERRETERÍA 24/7 ===")
    cantidad = solicitar_entero("¿Cuántos productos desea registrar?: ", 1)

    productos = []
    codigos_registrados = set()

    for i in range(cantidad):
        print(f"Ingresando producto {i+1} de {cantidad}")
        producto = registrar_producto(codigos_registrados)
        codigos_registrados.add(producto["codigo"])
        productos.append(producto)

    mostrar_reporte(productos)


if __name__ == "__main__":
    main()
