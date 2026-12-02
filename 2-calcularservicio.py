def calcular_servicio(tipo_servicio):
    servicio = tipo_servicio.lower()
    
    if servicio == "mantenimiento":
        return 5000
    elif servicio == "reparacion" or servicio == "reparación":
        return 9000
    elif servicio == "urgencia":
        return 14000
    else:
        return 0 
if horas > 0 and horas < 5 :
        costo_base += horas * 1000
elif horas > 5 and horas < 10:
    costo_base += horas * 2500
elif horas > 10:
    costo_base += horas * 3000

return costo_base