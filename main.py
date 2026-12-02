#eje1
from funciones.validarhorario import *
h=int(input("ingrese la hora: "))
d= input("ingrese el dia: ")
res= validar_horario(h,d)
#eje2
from funciones.calcularservicio import *
if res:
    tipo_servicio = input("ingrese mantenimiento, reparacion o urgencia")
    cantidad_horas = int(input("ingrese la cantidad de horas"))
    precio = calcular_servicio(tipo_servicio,cantidad_horas)
else:
    print("el horario no es valido")
