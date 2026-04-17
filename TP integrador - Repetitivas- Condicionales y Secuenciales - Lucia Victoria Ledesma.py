
#1.Ejercicio 1— “Caja del Kiosco”
while True:
    nombre = input("Ingrese el nombre del cliente: ")
    if nombre.isalpha():
        break
    else:
        print("Error: el nombre debe contener solo letras y no estar vacío.")

while True:
    cantidad = input("Ingrese la cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    else:
        print("Error: ingrese un número entero positivo mayor a 0.")

total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):
    print(f"\nProducto {i+1}")
    
    while True:
        precio = input("Ingrese el precio del producto: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Error: el precio debe ser un número entero positivo.")
    total_sin_descuento += precio
    while True:
        descuento = input("¿Tiene descuento? (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: ingrese 'S' o 'N'.")
    if descuento == "s":
        precio_con_descuento = precio * 0.9
    else:
        precio_con_descuento = precio
    total_con_descuento += precio_con_descuento

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n--- RESUMEN DE COMPRA ---")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#2.Ejercicio 2  — “Acceso al Campus y Menú Seguro” 
user_ok = "alumno"
pass_ok = "python123"
inten = 0
log = False

while inten < 3:
    user = input("Usuario: ")
    pas = input("Clave: ")

    if user == user_ok and pas == pass_ok:
        log = True
        break
    else:
        inten += 1
        print("Datos incorrectos")

if log == False:
    print("Cuenta bloqueada")
else:
    while True:
        print("\n1. Ver estado")
        print("2. Cambiar clave")
        print("3. Mensaje")
        print("4. Salir")
        op = input("Opción: ")
        if not op.isdigit():
            continue
        op = int(op)
        if op < 1 or op > 4:
            continue
        if op == 1:
            print("Inscripto")
        elif op == 2:
            while True:
                new_p = input("Nueva clave: ")
                if len(new_p) < 6:
                    print("Mínimo 6 caracteres")
                    continue
                conf_p = input("Confirmar clave: ")
                if new_p == conf_p:
                    pass_ok = new_p
                    print("Clave cambiada")
                    break
                else:
                    print("No coinciden")
        elif op == 3:
            print("Seguí así, vas bien")
        elif op == 4:
            break

#3.Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
while True:
    op_nom = input("Nombre operador: ")
    if op_nom.isalpha():
        break

l1 = ""
l2 = ""
l3 = ""
l4 = ""
m1 = ""
m2 = ""
m3 = ""

while True:
    print("\n1. Reservar")
    print("2. Cancelar")
    print("3. Ver agenda")
    print("4. Resumen")
    print("5. Salir")
    op = input("Opción: ")
    if not op.isdigit():
        continue
    op = int(op)
    if op < 1 or op > 5:
        continue
    if op == 1:
        d = input("Día (1=Lunes, 2=Martes): ")
        if d != "1" and d != "2":
            continue
        while True:
            nom = input("Paciente: ")
            if nom.isalpha():
                break
        if d == "1":
            if nom == l1 or nom == l2 or nom == l3 or nom == l4:
                print("Ya existe")
            else:
                if l1 == "":
                    l1 = nom
                elif l2 == "":
                    l2 = nom
                elif l3 == "":
                    l3 = nom
                elif l4 == "":
                    l4 = nom
                else:
                    print("Sin cupo")
        else:
            if nom == m1 or nom == m2 or nom == m3:
                print("Ya existe")
            else:
                if m1 == "":
                    m1 = nom
                elif m2 == "":
                    m2 = nom
                elif m3 == "":
                    m3 = nom
                else:
                    print("Sin cupo")
    elif op == 2:
        d = input("Día (1=Lunes, 2=Martes): ")
        if d != "1" and d != "2":
            continue
        while True:
            nom = input("Paciente: ")
            if nom.isalpha():
                break
        if d == "1":
            if nom == l1:
                l1 = ""
            elif nom == l2:
                l2 = ""
            elif nom == l3:
                l3 = ""
            elif nom == l4:
                l4 = ""
            else:
                print("No encontrado")
        else:
            if nom == m1:
                m1 = ""
            elif nom == m2:
                m2 = ""
            elif nom == m3:
                m3 = ""
            else:
                print("No encontrado")
    elif op == 3:
        d = input("Día (1=Lunes, 2=Martes): ")
        if d == "1":
            print("\nLunes")
            print("Turno 1:", l1 if l1 != "" else "(libre)")
            print("Turno 2:", l2 if l2 != "" else "(libre)")
            print("Turno 3:", l3 if l3 != "" else "(libre)")
            print("Turno 4:", l4 if l4 != "" else "(libre)")
        elif d == "2":
            print("\nMartes")
            print("Turno 1:", m1 if m1 != "" else "(libre)")
            print("Turno 2:", m2 if m2 != "" else "(libre)")
            print("Turno 3:", m3 if m3 != "" else "(libre)")
    elif op == 4:
        ocu_l = 0
        ocu_m = 0
        if l1 != "": ocu_l += 1
        if l2 != "": ocu_l += 1
        if l3 != "": ocu_l += 1
        if l4 != "": ocu_l += 1
        if m1 != "": ocu_m += 1
        if m2 != "": ocu_m += 1
        if m3 != "": ocu_m += 1
        print("\nResumen")
        print("Lunes -> Ocupados:", ocu_l, "Libres:", 4 - ocu_l)
        print("Martes -> Ocupados:", ocu_m, "Libres:", 3 - ocu_m)
        if ocu_l > ocu_m:
            print("Más turnos: Lunes")
        elif ocu_m > ocu_l:
            print("Más turnos: Martes")
        else:
            print("Empate")
    elif op == 5:
        break

#4.Ejercicio 4  — “Escape Room: La Bóveda” 
while True:
    ag = input("Nombre del agente: ")
    if ag.isalpha():
        break

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:
    print("\nAgente:", ag)
    print("Energia:", energia, "| Tiempo:", tiempo, "| Cerraduras:", cerraduras_abiertas)
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    while True:
        op = input("Opcion: ")
        if op.isdigit() and int(op) >= 1 and int(op) <= 3:
            op = int(op)
            break
    if op == 1:
        racha_forzar += 1
        if racha_forzar == 3:
            energia -= 20
            tiempo -= 2
            alarma = True
            print("Se trabo la cerradura! Alarma activada")
            continue
        energia -= 20
        tiempo -= 2
        if energia < 40:
            while True:
                r = input("Riesgo! Elegi 1-3: ")
                if r.isdigit() and int(r) >= 1 and int(r) <= 3:
                    r = int(r)
                    break
            if r == 3:
                alarma = True
                print("Alarma activada")
                continue
        if alarma == False:
            cerraduras_abiertas += 1
    elif op == 2:
        racha_forzar = 0
        energia -= 10
        tiempo -= 3
        for i in range(4):
            print("Hackeo paso", i+1)
            codigo_parcial += "A"
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura por codigo!")
    elif op == 3:
        racha_forzar = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma == True:
            energia -= 10

print("--- RESULTADO ---")
if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
    print("Sistema bloqueado por alarma")
elif cerraduras_abiertas == 3:
    print("Victoria")
elif energia <= 0 or tiempo <= 0:
    print("Derrota")
else:
    print("Fin")

#5.Ejercicio 5  — “Escape Room:"La Arena del Gladiador" 
while True:
    nom = input("Nombre del Gladiador: ")
    if nom.isalpha():
        break
    else:
        print("Error: Solo se permiten letras")

hp_j = 100     # vida jugador (int)
hp_e = 100     # vida enemigo (int)
poc = 3        # pociones (int)
dmg_j = 15     # daño base jugador (int)
dmg_e = 12     # daño enemigo (int)
turno_j = True  # turno jugador (bool)

while hp_j > 0 and hp_e > 0:
    print("\n-------------------")
    print("Jugador:", nom, "| HP:", hp_j, "| Pociones:", poc)
    print("Enemigo HP:", hp_e)
    print("-------------------")

    # TURNO DEL JUGADOR
    if turno_j == True:
        print("1. Ataque Pesado")
        print("2. Rafaga Veloz")
        print("3. Curar")
        while True:
            op = input("Opcion: ")
            if op.isdigit() and int(op) >= 1 and int(op) <= 3:
                op = int(op)
                break
            else:
                print("Error: opcion invalida")

        # -------- OPCION 1 --------
        if op == 1:
            dmg = float(dmg_j)
            if hp_e < 20:
                dmg = dmg * 1.5
                print("¡Golpe critico!")
            hp_e -= int(dmg)
            print("¡Atacaste al enemigo por", dmg, "de daño!")

        # -------- OPCION 2 --------
        elif op == 2:
            for i in range(3):
                hp_e -= 5
                print(" > Golpe conectado por 5 de daño")

        # -------- OPCION 3 --------
        elif op == 3:
            if poc > 0:
                hp_j += 30
                if hp_j > 100:
                    hp_j = 100
                poc -= 1
                print("Te curaste +30 HP")
            else:
                print("¡No quedan pociones!")

        # TURNO DEL ENEMIGO
        if hp_e > 0:
            hp_j -= dmg_e
            print("¡El enemigo te atacó por 12 puntos de daño!")

# FIN DEL JUEGO
print("\n--- RESULTADO ---")
if hp_j > 0:
    print("¡VICTORIA!", nom, "ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")