def validar_codigo(codigo, juegos):
    """
    Valida las restricciones del código del videojuego.
    - No debe estar vacío ni contener solo espacios.
    - No debe existir previamente en el diccionario de juegos (case-insensitive).
    Retorna True si es válido, False si no.
    """
    # .strip() elimina espacios al inicio y al final. Si queda vacío, no es válido.
    if not codigo or codigo.strip() == "":
        return False
    
    # Convertimos a mayúsculas para asegurar que 'g001' y 'G001' se traten igual
    if codigo.upper() in juegos:
        return False # Ya existe, por ende no es válido para añadir
        
    return True


def validar_texto(texto):
    """Valida que una cadena de texto no esté vacía ni llena de espacios."""
    if not texto or texto.strip() == "":
        return False
    return True


def validar_horas(horas):
    """Valida que las horas estimadas sean un número entero mayor que cero."""
    if horas > 0:
        return True
    return False


# ==============================================================================
# 2. FUNCIONES OPERATIVAS DEL SISTEMA
# ==============================================================================

def leer_opcion():
    """
    Muestra la captura de la opción del menú.
    Usa 'try-except' para atrapar errores si el usuario ingresa letras en vez de números.
    Retorna el entero si es válido, o -1 si hubo un error o está fuera de rango.
    """
    try:
        opcion = int(input("Ingrese opción: "))
        # Validamos que esté dentro del rango de opciones del menú (1 al 6)
        if 1 <= opcion <= 6:
            return opcion
        else:
            return -1 # Opción numérica pero fuera de rango
    except ValueError:
        # Si el usuario ingresa por ejemplo 'hola', int() fallará y saltará aquí
        return -1 


def jugadores_por_plataforma(plataforma_buscar, juegos, metricas):
    """
    OPCIÓN 1: Busca juegos de una plataforma (ej. 'PC') y suma sus jugadores activos.
    - No retorna nada, muestra el resultado directamente en pantalla.
    - Es 'case-insensitive' (no distingue mayúsculas/minúsculas).
    """
    total_jugadores = 0
    
    # Usamos un ciclo FOR porque el tamaño del diccionario es conocido de antemano.
    # Recorremos el diccionario 'juegos' para filtrar por plataforma.
    for cod_juego, datos in juegos.items():
        plataforma_juego = datos[1] # El índice 1 corresponde a la plataforma
        
        # Comparamos ambas cadenas en minúsculas (.lower()) para que coincidan
        if plataforma_juego.lower() == plataforma_buscar.lower():
            # Si el código existe en el diccionario de métricas, extraemos los jugadores
            if cod_juego in metricas:
                # El índice 1 en métricas corresponde a 'jugadores_activos'
                total_jugadores += metricas[cod_juego][1]
                
    print(f"El total de jugadores activos en la plataforma es: {total_jugadores}")


def busqueda_por_precio(p_min, p_max, juegos, metricas):
    """
    OPCIÓN 2: Filtra juegos por rango de precio y que tengan jugadores activos (> 0).
    - Construye una lista de strings con formato 'Titulo-Genero--Código'.
    - Muestra los resultados ordenados alfabéticamente.
    """
    resultados = []
    
    # Usamos FOR para recorrer el diccionario operativo 'metricas'
    for cod_juego, datos_m in metricas.items():
        precio = datos_m[0]     # Índice 0: precio_usd
        jugadores = datos_m[1]  # Índice 1: jugadores_activos
        
        # Condición: El precio debe estar en el rango Y deben quedar jugadores disponibles
        if p_min <= precio <= p_max and jugadores > 0:
            # Buscamos los datos descriptivos en el otro diccionario usando la misma clave
            if cod_juego in juegos:
                titulo = juegos[cod_juego][0]
                genero = juegos[cod_juego][2]
                # Formateamos el texto según el estándar pedido
                formato_string = f"{titulo}-{genero}--{cod_juego}"
                resultados.append(formato_string)
                
    # Evaluamos si la lista quedó vacía
    if len(resultados) == 0:
        print("No hay videojuegos en ese rango de precios.")
    else:
        # .sort() ordena la lista alfabéticamente de forma automática
        resultados.sort()
        print(f"Los videojuegos encontrados son: {resultados}")


def buscar_codigo(codigo, diccionario):
    """
    Función auxiliar de búsqueda (Reutilizada por Opción 3, 4 y 5).
    Retorna True si la clave existe en el diccionario (en mayúsculas), False si no.
    """
    return codigo.upper() in diccionario


def actualizar_precio(codigo, nuevo_precio, metricas):
    """
    OPCIÓN 3: Busca un juego y actualiza su precio.
    - Reutiliza 'buscar_codigo' para verificar existencia.
    - Retorna True si se logró actualizar, False si el código no existía.
    """
    if buscar_codigo(codigo, metricas):
        # Buscamos la lista de valores y modificamos el índice 0 (precio)
        metricas[codigo.upper()][0] = nuevo_precio
        return True
    return False


def agregar_videojuego(codigo, titulo, plataforma, genero, horas, precio, jugadores, juegos, metricas):
    """
    OPCIÓN 4: Agrega de manera efectiva el registro en ambos diccionarios.
    - Solo llega aquí si el programa principal ya validó todos los campos individuales.
    - Retorna True si se agregó, False si el código se repitió a último momento.
    """
    cod_upper = codigo.upper()
    if cod_upper in juegos:
        return False # Doble seguridad: el código ya existe
        
    # Agregamos los datos respetando el orden de las listas en cada diccionario
    juegos[cod_upper] = [titulo, plataforma, genero, horas]
    metricas[cod_upper] = [precio, jugadores]
    return True


def eliminar_videojuego(codigo, juegos, metricas):
    """
    OPCIÓN 5: Elimina el registro por completo de las dos estructuras.
    - Usa 'buscar_codigo' internamente.
    - Retorna un booleano indicando el éxito de la operación.
    """
    if buscar_codigo(codigo, juegos):
        cod_upper = codigo.upper()
        # .pop() elimina la clave y su valor del diccionario
        juegos.pop(cod_upper)
        metricas.pop(cod_upper)
        return True
    return False