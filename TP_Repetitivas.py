# Actividad 1

print("--- CAJA DEL KIOSCO ---")

cliente = input("Nombre del cliente: ").strip()
while cliente == "" or not cliente.isalpha():
    print("Error: ingrese un nombre válido (solo letras).")
    cliente = input("Nombre del cliente: ").strip()

cantidad_txt = input("Cantidad de productos: ").strip()
while not cantidad_txt.isdigit() or int(cantidad_txt) <= 0:
    print("Error: ingrese un número entero mayor a 0.")
    cantidad_txt = input("Cantidad de productos: ").strip()

cantidad = int(cantidad_txt)

total_sin_descuento = 0
total_con_descuento = 0.0

for i in range(1, cantidad + 1):
    precio_txt = input(f"Producto {i} - Precio: ").strip()
    while not precio_txt.isdigit() or int(precio_txt) <= 0:
        print("Error: ingrese un precio válido mayor a 0.")
        precio_txt = input(f"Producto {i} - Precio: ").strip()

    precio = int(precio_txt)
    total_sin_descuento += precio

    descuento = input(f"Producto {i} - ¿Descuento (S/N)?: ").strip().lower()
    while descuento != "s" and descuento != "n":
        print("Error: ingrese S o N.")
        descuento = input(f"Producto {i} - ¿Descuento (S/N)?: ").strip().lower()

    if descuento == "s":
        total_con_descuento += precio * 0.90
    else:
        total_con_descuento += precio

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n--- RESUMEN DE COMPRA ---")
print(f"Cliente: {cliente}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


#Actividad 2


print("--- ACCESO AL CAMPUS ---")

usuario_correcto = "alumno"
clave_correcta = "python123"

intento = 1
acceso = False

while intento <= 3 and acceso == False:
    usuario = input(f"Intento {intento}/3 - Usuario: ").strip()
    clave = input("Clave: ").strip()

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")
        intento += 1

if acceso == False:
    print("Cuenta bloqueada.")
else:
    opcion = ""

    while opcion != "4":
        print("\n1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mostrar mensaje motivacional")
        print("4) Salir")

        opcion = input("Opción: ").strip()

        while not opcion.isdigit():
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ").strip()

        while int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
            opcion = input("Opción: ").strip()

            while not opcion.isdigit():
                print("Error: ingrese un número válido.")
                opcion = input("Opción: ").strip()

        if opcion == "1":
            print("Estado de inscripción: Inscripto")

        elif opcion == "2":
            cambio_ok = False

            while cambio_ok == False:
                nueva_clave = input("Nueva clave: ").strip()

                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirmar = input("Confirmar nueva clave: ").strip()

                    if nueva_clave == confirmar:
                        clave_correcta = nueva_clave
                        print("Clave cambiada correctamente.")
                        cambio_ok = True
                    else:
                        print("Error: las claves no coinciden.")

        elif opcion == "3":
            print("¡Seguí practicando, vas muy bien!")

        elif opcion == "4":
            print("Sesión finalizada.")


#Actividad 3

print("--- AGENDA DE TURNOS ---")

operador = input("Nombre del operador: ").strip()
while operador == "" or not operador.isalpha():
    print("Error: ingrese solo letras.")
    operador = input("Nombre del operador: ").strip()

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("\n1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ").strip()

    while not opcion.isdigit():
        print("Error: ingrese un número válido.")
        opcion = input("Opción: ").strip()

    while int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción fuera de rango.")
        opcion = input("Opción: ").strip()

        while not opcion.isdigit():
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ").strip()

    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()

        paciente = input("Nombre del paciente: ").strip()
        while paciente == "" or not paciente.isalpha():
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente: ").strip()

        if dia == "1":
            if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                print("Error: el paciente ya tiene turno en Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado en Lunes - Turno 1.")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado en Lunes - Turno 2.")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado en Lunes - Turno 3.")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado en Lunes - Turno 4.")
                else:
                    print("No hay cupos disponibles en Lunes.")

        else:
            if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                print("Error: el paciente ya tiene turno en Martes.")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado en Martes - Turno 1.")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado en Martes - Turno 2.")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado en Martes - Turno 3.")
                else:
                    print("No hay cupos disponibles en Martes.")

    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()

        paciente = input("Nombre del paciente a cancelar: ").strip()
        while paciente == "" or not paciente.isalpha():
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente a cancelar: ").strip()

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado correctamente.")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado correctamente.")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado correctamente.")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado correctamente.")
            else:
                print("Ese paciente no tiene turno en Lunes.")

        else:
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado correctamente.")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado correctamente.")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado correctamente.")
            else:
                print("Ese paciente no tiene turno en Martes.")

    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error: ingrese 1 o 2.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ").strip()

        if dia == "1":
            print("\n--- Agenda Lunes ---")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print("Turno 4:", lunes4)

        else:
            print("\n--- Agenda Martes ---")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", martes1)

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", martes2)

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", martes3)

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\n--- RESUMEN GENERAL ---")
        print(f"Lunes -> Ocupados: {ocupados_lunes} | Disponibles: {disponibles_lunes}")
        print(f"Martes -> Ocupados: {ocupados_martes} | Disponibles: {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate: ambos días tienen la misma cantidad de turnos ocupados.")

    elif opcion == "5":
        print("Sistema cerrado.")


#Actividad 4


print("--- ESCAPE ROOM: LA BÓVEDA ---")

agente = input("Nombre del agente: ").strip()
while agente == "" or not agente.isalpha():
    print("Error: ingrese solo letras.")
    agente = input("Nombre del agente: ").strip()

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False:
    print("\n--- ESTADO ---")
    print(f"Agente: {agente}")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elegí una acción: ").strip()
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese una opción válida (1, 2 o 3).")
        opcion = input("Elegí una acción: ").strip()

    if opcion == "1":
        forzar_seguidas += 1
        energia -= 20
        tiempo -= 2

        if forzar_seguidas == 3:
            alarma = True
            print("¡La cerradura se trabó! Se activó la alarma y no lograste abrirla.")
            forzar_seguidas = 0
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elegí un número del 1 al 3: ").strip()
                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    print("Error: ingrese un número entre 1 y 3.")
                    riesgo = input("Riesgo de alarma. Elegí un número del 1 al 3: ").strip()

                if riesgo == "3":
                    alarma = True
                    print("¡Se activó la alarma!")

            if alarma == False:
                cerraduras_abiertas += 1
                print("¡Abriste una cerradura!")

    elif opcion == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3

        print("Hackeando panel...")
        for paso in range(1, 5):
            print(f"Paso {paso}/4 completado")

            if paso == 1:
                codigo_parcial += "A"
            elif paso == 2:
                codigo_parcial += "B"
            elif paso == 3:
                codigo_parcial += "C"
            else:
                codigo_parcial += "D"

        print(f"Código parcial actual: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡El panel abrió automáticamente una cerradura!")

    elif opcion == "3":
        forzar_seguidas = 0
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1

        if alarma == True:
            energia -= 10
            print("Descansaste, pero la alarma activa te desgastó (-10 energía extra).")
        else:
            print("Descansaste y recuperaste energía.")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True
        print("¡El sistema se bloqueó por la alarma!")

print("\n--- RESULTADO FINAL ---")
if cerraduras_abiertas == 3:
    print("¡VICTORIA! Abriste la bóveda a tiempo.")
elif bloqueado == True:
    print("DERROTA. La bóveda quedó bloqueada por la alarma.")
else:
    print("DERROTA. Te quedaste sin energía o sin tiempo.")



#Actividad 5


print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ").strip()
while nombre == "" or not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ").strip()

vida_jugador = 100
vida_enemigo = 100
pociones = 3
dmg_base = 15
dmg_enemigo = 12
turno_gladiador = True
juego_activo = True

print("\n=== INICIO DEL COMBATE ===")

while juego_activo == True:
    if vida_jugador > 0 and vida_enemigo > 0:
        if turno_gladiador == True:
            print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
            print("Elige acción:")
            print("1. Ataque Pesado")
            print("2. Ráfaga Veloz")
            print("3. Curar")

            opcion = input("Opción: ").strip()

            while not opcion.isdigit():
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ").strip()

            while int(opcion) < 1 or int(opcion) > 3:
                print("Error: Opción fuera de rango.")
                opcion = input("Opción: ").strip()

                while not opcion.isdigit():
                    print("Error: Ingrese un número válido.")
                    opcion = input("Opción: ").strip()

            if opcion == "1":
                dmg = dmg_base

                if vida_enemigo < 20:
                    dmg = dmg_base * 1.5
                    print("¡Golpe crítico!")

                vida_enemigo -= dmg
                print(f"¡Atacaste al enemigo por {dmg:.1f} puntos de daño!")

            elif opcion == "2":
                print(">> ¡Inicias una ráfaga de golpes!")
                for i in range(3):
                    vida_enemigo -= 5
                    print("> Golpe conectado por 5 de daño")

            elif opcion == "3":
                if pociones > 0:
                    vida_jugador += 30
                    pociones -= 1
                    print("¡Usaste una poción y recuperaste 30 de vida!")
                else:
                    print("¡No quedan pociones!")

            turno_gladiador = False

        else:
            if vida_enemigo > 0:
                vida_jugador -= dmg_enemigo
                print(f">> ¡El enemigo contraataca por {dmg_enemigo} puntos!")

            turno_gladiador = True
            print("=== NUEVO TURNO ===")

    else:
        juego_activo = False

print("\n--- FIN DEL JUEGO ---")
if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")