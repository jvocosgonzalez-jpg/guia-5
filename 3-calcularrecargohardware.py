def calcular_recargo_hardware(monto_base, antiguedad_equipo):
    if 0 <= antiguedad_equipo <= 3:
        nuevo_monto = monto_base
    elif 4 <= antiguedad_equipo <= 7:
        nuevo_monto = monto_base + 1500
    elif antiguedad_equipo > 7:
        recargo_porcentaje = monto_base * 0.25
        nuevo_monto = monto_base + recargo_porcentaje + 2000    
    else:
        nuevo_monto = monto_base 
    return nuevo_monto
    