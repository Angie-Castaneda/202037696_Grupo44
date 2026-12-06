registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "sampling_rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_L", "bit_mask": 0xE0, "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": 0x40, "sampling_rate": 100}
}

print("--- Interfaz de Consulta MPU6050 ---")
for intento in range(3):
    direccion = input("Ingrese la dirección de memoria (ej. 0x3B): ")
    resultado = registro_mpu.get(direccion, {"Error": "Dirección no encontrada en el mapa de memoria"})
    print(f"Datos del registro: {resultado}")
