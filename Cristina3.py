mppt_phocos = {
    "0x10": {"hardware_source": "PV_ARRAY", "max_safe_value": 150.0, "system_flag": True},
    "0x11": {"hardware_source": "BATTERY", "max_safe_value": 60.0, "system_flag": True},
    "0x15": {"hardware_source": "LOAD_RELAY", "max_safe_value": 20.0, "system_flag": False}
}

ciclos = 0
while ciclos < 3: 
    registro = input("Digite el registro a consultar: ")
    info = mppt_phocos.get(registro, "Fallo: Dirección hexadecimal fuera de rango")
    print(f"Lectura: {info}")
    ciclos += 1