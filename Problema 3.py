
# Estructura de la matriz = ["Codigo del articulo", "Nombre del articulo", "Stock actual", "Stock minimo requerido"]

# Matriz de 5 filas 

list_matriz = [["A001", "Lapiz", 50, 20],
          ["A002", "Cuaderno", 10, 15],
          ["A003", "Borrador", 25, 10],
          ["A004", "Regla", 15, 25],
          ["A005", "Calculadora", 15, 15]]

# Funcion para verificar si el stock actual es menor al stock minimo requerido

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Condicion para verificar si el stock actual es menor al stock minimo requerido

print("--- REPORTE DE REABASTECIMIENTO ---")

for articulo in list_matriz:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    # Llamamos a la función
    cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
    
    # Imprimimos dentro del ciclo para mostrar los 5 artículos
    print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")