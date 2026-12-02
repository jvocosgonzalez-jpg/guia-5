def calcular_impuesto(monto_final_servicio):
    if monto_final_servicio > 6000:
        impuesto = 800
    else:
        impuesto = 0
        
    return impuesto