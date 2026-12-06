"""Sistema integrado de monitoreo industrial UNAD."""

REGISTROS_HARDWARE = {
    "0x3B": {
        "nombre": "ACCEL_XOUT_H",
        "mascara_bits": 0xFF,
        "frecuencia_hz": 1000,
    },
    "0x10": {
        "origen": "PV_ARRAY",
        "valor_max_seguro": 150.0,
        "bandera_activa": True,
    },
}


def evaluar_nivel_hidraulico(nivel_porcentaje):
    """Evalúa el estado de la bomba hidroeléctrica."""
    if nivel_porcentaje in (0, 100):
        return "ERROR: Falla de lectura del sensor."
    if nivel_porcentaje < 15:
        return "CONTROL: Bomba encendida (nivel bajo)."
    if nivel_porcentaje <= 85:
        return "CONTROL: Operación hidráulica normal."
    return "CONTROL: Bomba apagada (tanque lleno)."


def evaluar_banco_baterias(voltaje_dc):
    """Evalúa protecciones del banco de baterías 24V."""
    if voltaje_dc > 30.0:
        return "PELIGRO: Sobretensión. Fusible abierto."
    if voltaje_dc < 21.0:
        return "PROTECCIÓN: Desconexión por descarga."
    if voltaje_dc <= 27.5:
        return "PROTECCIÓN: Operación en flotación."
    return "PROTECCIÓN: Disipador térmico activado."


def consultar_registro(direccion_hex):
    """Consulta segura de registros del hardware."""
    return REGISTROS_HARDWARE.get(
        direccion_hex,
        {"error": "Dirección fuera de rango."},
    )