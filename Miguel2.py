# ESCENARIO 5: Copie exactamente este bloque para auditar
chequeo_baterias=True;
voltios=19;

while chequeo_baterias:
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0
    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2
    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5