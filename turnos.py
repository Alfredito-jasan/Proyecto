# ORGANIZACION DINAMICA DE TURNOS LABORALES 
#------------------------------------------#
# PARA ESTE PROYECTO UTILIZARE LAS SIGUIENTES FUNCIONES #
# -------- FUNCIONES -------- #
# EXPRECIONES MATEMATICA 
# CONDICIONALES
# CICLOS 
# FUNCIONES
# LISTAS
# DICCIONARIOS 



print("------ALIMENTOS PARA APRENDER S.A.S GIRARDOT----")



import random
from datetime import datetime , timedelta

sedes = [f"sede {i+1}" for i in range (40)]


empleados = ["yanis tatiana hernandez ", "jhael hernandez", "jose alfredo sanchez,"]

turnos_empleados = {}

def generar_fecha():
    inicio = datetime(2025, 11, 1)
    dias_random = random.randint(0, 29)
    return inicio + timedelta(days=dias_random)


def generar_turno():
    horas_turno = random.choice([6, 8])
    valor_turno = horas_turno * 10000
    sede_asignada = random.choice(sedes)
    fecha = generar_fecha().strftime("%y-%m-%d")

    return { "fecha": fecha,"horas": horas_turno,"sede": sede_asignada,"valor": valor_turno}

for empleado in empleados:
    turnos = []
    cantidad_turnos = random.randint(10, 20)



    for i in range(cantidad_turnos):
        turno = generar_turno()
        turnos.append(turno)

    turnos_empleados[empleado] = turnos


print("\n------ORGANIZACION DE TURNOS - ALIMENTOS PARA APRENDER---------\n")

for empleado in empleados:

    print(f"empleado: {empleado}")
    print(f"cantidad de turnos en el mes: {len(turnos_empleados[empleado])}\n")

    
    for turno in turnos_empleados[empleado][:3]:
        print(f"- Fecha: {turno['fecha']}")
        print(f"  Horas: {turno['horas']}")
        print(f"  Sede: {turno['sede']}")
        print(f"  Valor del turno: {turno['valor']}\n")

    print("----------------------------------------")

    


   




    






