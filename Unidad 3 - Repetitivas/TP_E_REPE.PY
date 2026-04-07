# EJERCICIO 1 - CAJA DE KIOSCO
nombre = input("Cliente: ").strip()

while nombre == "" or not nombre.isalpha():
    print("Error: Ingrese correctamente su nombre, sin espacios, solo letras")
    nombre = input("Cliente: ").strip()

cantidad_str = input("Ingrese la cantidad de productos: ").strip()

while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("Error: Ingrese la cantidad solo con números positvos")
    cantidad_str = input("Ingrese la cantidad de productos: ").strip()

cantidad_int = int(cantidad_str)


total_sin_descuento = 0
total_con_descuento = 0.0


for i in range(1, cantidad_int + 1):
    precio_str = input(f"Producto {i} - Precio: ").strip()

    while not precio_str.isdigit() or int(precio_str) == 0:
        print("Error: El precio debe ser un número entero positivo")
        precio_str = input(f"Producto {i} - Precio: ").strip()
    precio_int = int(precio_str)

    desc = input("Descuento (S/N): ").strip().lower()

    while desc != "s" and desc != "n":
        print("Error: Ingrese S para SI y N para NO")
        desc = input("Descuento (S/N): ").strip().lower()
    
    total_sin_descuento += precio_int

    if desc == "s":
        precio_final = precio_int * 0.9
    else: 
        precio_final = precio_int

    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_int

print()
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_int}")
print()
print(f"Total sin descuento: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro:2f}")
print(f"Promedio: ${promedio:2f}")


# EJERCICIO 2 - ACCESO AL CAMPUS Y MENÚ SEGURO
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
acceso_concedido = False

while intentos < 3 and not acceso_concedido:
    user = input("Usuario: ")
    password = input("Contraseña: ")
    
    if user == usuario_correcto and password == clave_correcta:
        acceso_concedido = True        
    else: 
        intentos += 1
        print(f"Datos incorrectos. Intento {intentos} de 3")
if not acceso_concedido:
    print("Cuenta BLOQUEADA")
print()
if acceso_concedido:
    opcion = ""
    while opcion != 4:
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mensaje")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")
        print()

        if not opcion.isdigit() or not (1<= int(opcion) <=4):
            print("Error: Ingresá un número valido entre 1 o 4")
            continue

        if opcion == "1":
            print("Estado: Inscripto")
            print()
        elif opcion == "2":
            clave_actualizada = False
            while not clave_actualizada:
                nueva_clave = input("Ingrese su nueva contraseña (mín 6 caracteres): ")
                if len(nueva_clave) < 6:
                    print("ERROR: Su clave debe tener al menos 6 caracteres")
                    print()

                else: 
                    confirmacion = input("Confirme su nueva clave: ")
                    if nueva_clave == confirmacion:
                        clave_correcta = nueva_clave
                        print("Su clave se actualizo con éxito")
                        print()
                        clave_actualizada = True
                    else: 
                        print("ERROR: Las claves no coinciden. Intente denuevo")
                        print()
        elif opcion == "3":
            print("Mensaje: Cada día sale una nueva version tuya, aprovechala")
            print()

        elif opcion == "4":
            print("Cerrando sesión...")
            print()

#EJERCICIO 3 - AGENDA DE TURNOS CON NOMBRE

l1 = l2 = l3 = l4 =""
m1 = m2 = m3 = ""
menu = ""
nombre_op = input("Ingrese su nombre: ").strip()

while not nombre_op.isalpha():
    print("Su nombre solo debe contener letras")
    nombre_op = input("Ingrese su nombre: ").strip()
    print()

while menu != 5:
    print("1. Reservar turno - 2. Cancelar turno - 3. Ver agenda del día - 4. Ver resumen general - 5. Cerrar sistema")
    menu = input("Seleccione la opción deseada: ")
    print()

    if not menu.isdigit() or not (1<= int(menu) <=5):
        print("Error: Ingrese un número valido entre 1 o 5")
        continue

    if menu == "1":
        dia = input("Día (1: Lunes / 2: Martes): ")
        if dia == "1" or dia == "2":
            paciente = input("Nombre del paciente: ").strip()
            while not paciente.isalpha():
                paciente = input("Debe ingresar el nombre (solo letras): ").strip()
            if dia == "1":
                if paciente in (l1, l2, l3, l4):
                    print("El paciente ya tiene un turno para el Lunes")
                elif l1 == "": 
                    l1 = paciente
                    print(f"Perfecto, turno 1 del Lunes agendado a {paciente}")
                elif l2 == "": 
                    l2 = paciente
                    print(f"Perfecto, turno 2 del Lunes agendado a {paciente}")
                elif l3 == "": 
                    l3 = paciente
                    print(f"Perfecto, turno 3 del Lunes agendado a {paciente}")
                elif l4 == "": 
                    l4 = paciente
                    print(f"Perfecto, turno 4 del Lunes agendado a {paciente}")
                else: 
                    print("No hay turnos disponibles para el Lunes")
        elif dia == "2":
            if paciente in (m1, m2, m3):
                print("El paciente ya tiene un turno el día Martes")
            elif m1 == "":
                m1 = paciente 
                print(f"Perfecto, turno 1 del Martes agendado a {paciente}")
            elif m2 == "":
                m2 = paciente 
                print(f"Perfecto, turno 2 del Martes agendado a {paciente}")
            elif m3 == "":
                m3 = paciente 
                print(f"Perfecto, turno 3 del Martes agendado a {paciente}")
            else: 
                print("Sin turnos disponibles para el Martes")
        else:
            print("Día inválido")
            print()
        
    elif menu == "2":
        encontrado = False
        dia = input("Cancelar el turno del día (1: Lunes / 2: Martes): ")
        while dia not in ("1", "2"):
            print("Error: Ingrese 1 para Lunes o 2 para Martes")
            dia = input("Día a cancelar: ")
            
        paciente = input("Nombre del paciente a cancelar: ").strip()
        while not paciente.isalpha():
            print("Error: El nombre debe contener solo letras.")
            paciente = input("Nombre del paciente a cancelar: ").strip()

        if dia == "1":
            if paciente == l1: 
                l1 = ""; encontrado = True
            elif paciente == l2: 
                l2 = ""; encontrado = True
            elif paciente == l3: 
                l3 = ""; encontrado = True
            elif paciente == l4: 
                l4 = ""; encontrado = True
        
        elif dia == "2":
            if paciente == m1: 
                m1 = ""; encontrado = True
            elif paciente == m2: 
                m2 = ""; encontrado = True
            elif paciente == m3: 
                m3 = ""; encontrado = True

        if encontrado:
            print("TURNO CANCELADO")
        else:
            print("Error: El paciente no tenía un turno reservado ese día.")

    elif menu == "3":
        dia = input("Ver agenda de (1: Lunes / 2: Martes): ")
        if dia == "1":
            print(f"Turno 1: {l1 if l1 != '' else '(libre)'}")
            print(f"Turno 2: {l2 if l2 != '' else '(libre)'}")
            print(f"Turno 3: {l3 if l3 != '' else '(libre)'}")
            print(f"Turno 4: {l4 if l4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {m1 if m1 != '' else '(libre)'}")
            print(f"Turno 2: {m2 if m2 != '' else '(libre)'}")
            print(f"Turno 3: {m3 if m3 != '' else '(libre)'}")
        else:
            print("Error: Día no válido.")

    elif menu == "4":
        ocu_l = 0
        if l1 != "": ocu_l += 1
        if l2 != "": ocu_l += 1
        if l3 != "": ocu_l += 1
        if l4 != "": ocu_l += 1
        
        ocu_m = 0
        if m1 != "": ocu_m += 1
        if m2 != "": ocu_m += 1
        if m3 != "": ocu_m += 1
        
        print(f"\nRESUMEN GENERAL:")
        print(f"Lunes: {ocu_l} ocupados y {4 - ocu_l} disponibles.")
        print(f"Martes: {ocu_m} ocupados y {3 - ocu_m} disponibles.")
        
        if ocu_l > ocu_m:
            print("Día con más turnos: Lunes")
        elif ocu_m > ocu_l:
            print("Día con más turnos: Martes")
        else:
            if ocu_l > 0:
                print("Día con más turnos: Empate entre Lunes y Martes")
            else:
                print("No hay turnos reservados en ningún día.")
    elif menu == "5":
        print(f"Cerrando sistema. ¡Hasta luego, {nombre_op}!")
        break 

# EJERCICIO 4 - ESCAPE ROOM: LA BÓVEDA
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0

nombre_ag = input("Nombre del agente: ").strip()
while not nombre_ag.isalpha():
    print("El nombre solo debe contener letras")
    nombre_ag = input("Nombre del agente: ").strip()
    print()

while energia > 0 and tiempo > 0 and cerraduras_abiertas <3:
    if alarma == True and tiempo <= 3:
        break
    print(f"\n--- Agente {nombre_ag} | Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas} ---")
    print("1. Forzar cerradura\n2. Hackear panel\n3. Descansar")

    op = input("Elija una acción: ")
    while not op.isdigit() or op not in["1","2","3"]:
        op = input("Opción invalidad. Elija 1, 2 o 3: ")

    if op == "1":
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1
        
        if forzar_seguidos == 3:
            alarma = True
            print("¡La cerradura se trabó! Alarma activada por racha.")
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elija número (1-3): ")
                while not riesgo.isdigit() or riesgo not in ["1", "2", "3"]:
                    riesgo = input("Error. Elija 1, 2 o 3: ")
                
                if riesgo == "3":
                    alarma = True
                    print("¡Mala suerte! Activaste la alarma.")

            if not alarma:
                cerraduras_abiertas += 1
                print("¡Lograste forzar una cerradura!")
        
    elif op == "2":
        forzar_seguidos = 0
        energia -= 10
        tiempo -= 3
        for i in range(1, 5):
            print(f"Hackeando... paso {i}/4")
            codigo_parcial += "A" 
        
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Código completado! Se abrió una cerradura.")
        
    elif op == "3":
        forzar_seguidos = 0 
        energia += 15
        if alarma: 
            energia -= 10
            print("Descanso difícil por la alarma (-10 extra)...")
        if energia > 100:
            energia = 100
        tiempo -= 1
        
if cerraduras_abiertas == 3:
    print("¡VICTORIA! La bóveda se ha abierto.")
elif energia <= 0 or tiempo <= 0:
    print("¡DERROTA! Te has quedado sin recursos.")
else:
    print("¡DERROTA!El sistema se bloqueo por la alarma.")


# EJERCICIO 5 - ESCAPE ROOM: LA ARENA DEL GLADIADOR
vida_jugador = 100
vida_enemigo = 100
pocion = 3
daño_base_ataque_pesado = 15
dano_base_enemigo = 12
turno_gladiador = True

print("----BIENVENIDO A LA ARENA----")
nombre_gladiador = input("Ingrese el nombre del Gladiador: ").strip()
while not nombre_gladiador.isalpha():
    print("ERROR: El nombre debe contener solo LETRAS")
    nombre_gladiador = input("Ingrese el nombre del Gladiador: ").strip()
print("----INICIO DEL COMBATE----")

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"\n{nombre_gladiador} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pocion}")
    print("Elige una acción:\n1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")
    opciones = input("Opción: ")
    while not opciones.isdigit() or opciones not in ["1", "2", "3"]:
        print("ERROR: Ingrese un número válido (1,2 o 2).")
        opciones = input("Opción: ")
    if opciones == "1":
        daño_final = float(daño_base_ataque_pesado)
        if vida_enemigo < 20:
            daño_final *= 1.5
            print("¡GOLPE CRÍTICO!")
        vida_enemigo -= daño_final
        print(f"Atacaste al enemigo por {daño_final} puntos de daño")
    elif opciones == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for j in range (3):
            vida_enemigo -= 5
            print("> GOLPE CONECTADO POR 5 DE DAÑO")
    elif opciones == "3":
        if pocion > 0:
            vida_jugador += 30
            pocion -= 1
            print(f"¡Te has curado! Vida actual: {vida_jugador}")
        else: 
            print("No te quedan pociones! Pierdes el turno")

    if vida_enemigo > 0:
            vida_jugador -= 12
            print(">> ¡El enemigo te atacó por 12 puntos de daño!")
if vida_jugador > 0:
    print(f"\n¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")
