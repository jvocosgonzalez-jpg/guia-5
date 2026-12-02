def mostrar_orden(concepto_servicio, monto_base, recargo_antiguedad, descuento, importe_total):
    print("--- ORDEN DE SERVICIO TÉCNICO ---")
    print(f"Servicio a Realizar: "[concepto_servicio])
    print(f"Costo Base: $" [monto_base])
    print(f"Recargo por Complejidad: $" [recargo_antiguedad])
    print(f"Descuento Aplicado: -$"[descuento])
    print("---------------------------------")
    print(f"Total Neto a Abonar: $"[importe_total])