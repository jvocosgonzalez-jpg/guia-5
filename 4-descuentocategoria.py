def aplicar_descuento_cliente(monto_actual,tipo_cliente):
    if cliente == "frecuente":
        monto_actual = monto_actual / 0.10
        return monto_actual
    elif cliente == "estudiante":
        monto_actual = monto_actual / 0.20
        return monto_actual
    elif cliente == "particular":
        return monto_actual