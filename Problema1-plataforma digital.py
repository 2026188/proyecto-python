# ==========================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes
# Estudiante: Ingrid Rocío Salazar
# Grupo: 213022_2204
# ==========================================================

# ----------------------------------------------------------
# 1. Constantes: umbrales de la lógica de negocio
# ----------------------------------------------------------
DURACION_ALTA = 180   # segundos: para "Alto" la duración debe ser MAYOR a este valor
CLICS_ALTOS = 8       # para "Alto" los clics deben ser MAYORES a este valor
DURACION_BAJA = 60    # segundos: si la duración es MENOR a este valor es "Bajo"
CLICS_BAJOS = 3       # si los clics son MENORES a este valor es "Bajo"


# ----------------------------------------------------------
# 2. Función: clasifica el compromiso de UNA sesión
#    Recibe la duración (segundos) y el número de clics
#    Retorna "Alto", "Medio" o "Bajo"
# ----------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ----------------------------------------------------------
# 3. Procedimiento: recorre la matriz y muestra el informe
# ----------------------------------------------------------
def mostrar_informe(matriz):
    # Contadores para el resumen final
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    print("=" * 50)
    print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 50)
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Compromiso':>14}")
    print("-" * 50)

    # Recorremos la matriz fila por fila (cada fila es una sesión)
    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamamos a la función para obtener la clasificación
        nivel = clasificar_compromiso(duracion, clics)

        # Contamos cuántas sesiones hay de cada nivel
        if nivel == "Alto":
            total_alto = total_alto + 1
        elif nivel == "Medio":
            total_medio = total_medio + 1
        else:
            total_bajo = total_bajo + 1

        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{nivel:>14}")

    print("-" * 50)
    print("Resumen:")
    print("  Sesiones con compromiso Alto :", total_alto)
    print("  Sesiones con compromiso Medio:", total_medio)
    print("  Sesiones con compromiso Bajo :", total_bajo)
    print("  Total de sesiones evaluadas  :", len(matriz))
    print("=" * 50)


# ----------------------------------------------------------
# 4. Datos iniciales: matriz de sesiones
#    Formato de cada fila: [ID del cliente, duración (s), clics]
# ----------------------------------------------------------
sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 180, 9],
    ["C006", 300, 8],
    ["C007", 60, 3],
]

# ----------------------------------------------------------
# 5. Programa principal
# ----------------------------------------------------------
mostrar_informe(sesiones)
