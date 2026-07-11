import juegos as jg
def main():
    # Inicialización de los dos diccionarios relacionados (Base de datos local)
    juegos = {
        'G001': ['The Witcher 3', 'PC', 'RPG', 100],
        'G002': ['Halo Infinite', 'Xbox', 'Shooter', 20],
        'G003': ['Elden Ring', 'PC', 'RPG', 80],
        'G004': ['Uncharted 4', 'PS5', 'Aventura', 15],
    }
    
    metricas = {
        'G001': [40, 1500],
        'G002': [60, 0],     # Caso especial: 0 jugadores activos
        'G003': [60, 3400],
        'G004': [20, 500],
    }

    # Usamos un ciclo WHILE porque la condición de detención depende de la
    # decisión del usuario (cuando presione 6), no sabemos cuántas vueltas dará.
    ejecutando = True
    while ejecutando:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Jugadores activos por plataforma")
        print("2. Búsqueda de videojuegos por rango de precio")
        print("3. Actualizar precio de videojuego")
        print("4. Agregar videojuego")
        print("5. Eliminar videojuego")
        print("6. Salir")
        print("=====================================")
        
        # Invocamos la función encargada de leer y validar la entrada del menú
        opcion = jg.leer_opcion()
        
        # ----------------------------------------------------------------------
        # OPCIÓN 1: Jugadores por Plataforma
        # ----------------------------------------------------------------------
        if opcion == 1:
            plat = input("Ingrese plataforma a consultar: ")
            # Pasamos las estructuras locales como argumentos requeridos
            jg.jugadores_por_plataforma(plat, juegos, metricas)
            
        # ----------------------------------------------------------------------
        # OPCIÓN 2: Rango de Precios (Validación de enteros mediante Try-Except en Main)
        # ----------------------------------------------------------------------
        elif opcion == 2:
            # Ciclo infinito de captura que solo se rompe (break) si los datos son enteros válidos
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo USD: "))
                    p_max = int(input("Ingrese precio máximo USD: "))
                    
                    # Validaciones de lógica comercial básica
                    if p_min >= 0 and p_max >= p_min:
                        break # Entradas correctas, salimos del ciclo de captura
                    else:
                        print("El precio mínimo debe ser menor o igual al máximo.")
                except ValueError:
                    # Este bloque atrapa el error si el usuario digita texto
                    print("Debe ingresar valores enteros")
            
            # Una vez garantizados los enteros, llamamos a la función lógica
            jg.busqueda_por_precio(p_min, p_max, juegos, metricas)
            
        # ----------------------------------------------------------------------
        # OPCIÓN 3: Actualizar Precio (Ciclo de repetición interno)
        # ----------------------------------------------------------------------
        elif opcion == 3:
            procesar_otro = 's'
            # El sub-proceso se repite mientras el usuario responda 's' o 'S'
            while procesar_otro.lower() == 's':
                cod = input("Ingrese código del videojuego: ")
                try:
                    n_precio = int(input("Ingrese nuevo precio USD: "))
                    if n_precio > 0:
                        # Se toma la decisión de qué imprimir basándose estrictamente en el retorno True/False
                        if jg.actualizar_precio(cod, n_precio, metricas):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un entero positivo.")
                except ValueError:
                    print("Precio inválido (debe ser un número entero).")
                
                procesar_otro = input("¿Desea actualizar otro precio (s/n)?: ")
                
        # ----------------------------------------------------------------------
        # OPCIÓN 4: Agregar Registro (Validaciones independientes)
        # ----------------------------------------------------------------------
        elif opcion == 4:
            cod = input("Ingrese código del videojuego: ")
            tit = input("Ingrese título: ")
            plat = input("Ingrese plataforma: ")
            gen = input("Ingrese género: ")
            
            try:
                horas = int(input("Ingrese horas estimadas: "))
                precio = int(input("Ingrese precio USD: "))
                jugadores = int(input("Ingrese jugadores activos: "))
            except ValueError:
                print("Los valores numéricos deben ser enteros válidos.")
                continue # El 'continue' interrumpe esta vuelta y vuelve a mostrar el menú principal
                
            # Evaluamos de forma independiente cada campo llamando a sus respectivas funciones
            if (jg.validar_codigo(cod, juegos) and 
                jg.validar_texto(tit) and 
                jg.validar_texto(plat) and 
                jg.validar_texto(gen) and 
                jg.validar_horas(horas) and 
                precio >= 0 and jugadores >= 0):
                
                # Si pasa los filtros del main, se intenta agregar en los diccionarios
                if jg.agregar_videojuego(cod, tit, plat, gen, horas, precio, jugadores, juegos, metricas):
                    print("Videojuego agregado")
                else:
                    print("El código ya existe")
            else:
                # Si una sola función de validación retornó False, se gatilla este error general
                print("Error: Uno o más datos no cumplen con las validaciones requeridas.")
                
        # ----------------------------------------------------------------------
        # OPCIÓN 5: Eliminar Registro
        # ----------------------------------------------------------------------
        elif opcion == 5:
            cod = input("Ingrese código del videojuego a eliminar: ")
            # El main decide el mensaje interactivo según el booleano devuelto
            if jg.eliminar_videojuego(cod, juegos, metricas):
                print("Videojuego eliminado")
            else:
                print("El código no existe")
                
        # ----------------------------------------------------------------------
        # OPCIÓN 6: Salir del sistema
        # ----------------------------------------------------------------------
        elif opcion == 6:
            print("Programa finalizado.")
            ejecutando = False # Cambia la condición del ciclo principal rompiendo el bucle while
            
        # ----------------------------------------------------------------------
        # CONTROL DE OPCIÓN INVÁLIDA
        # ----------------------------------------------------------------------
        else:
            print("Debe seleccionar una opción válida")


# Punto de entrada estándar de Python para iniciar el programa
if __name__ == "__main__":
    main()