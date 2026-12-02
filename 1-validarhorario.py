def validar_horario(hora_solicitada,dia_semana):
    if dia_semana.lower() in ["lunes","martes","miercoles","jueves","viernes"] and 8 <= hora_solicitada < 16:
        return True
    else:
        return False
