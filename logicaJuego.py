notas_desbloqueadas=False
skills_desbloqueadas=False
linea_desbloqueda=False

def validar_reglas(r1, r2):
    return r1== "80" and r2.lower() =="no"

def validar_notas(r1, r2):
    return r1=="10" and r2=="10"

def validar_skills(r1, r2):
    return r1.lower()=="desarrollar apps" and r2.lower()=="aplicaciones móviles"

def validar_linea(r1, r2):
    return r1 == "01-06-26" and r2 == "17-08-26"