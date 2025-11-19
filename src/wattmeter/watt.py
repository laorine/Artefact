from DFRobot_INA219 import INA219
ina = INA219(1, INA219.INA219_I2C_ADDRESS4)  # adresse selon configuration DIP
ina.begin()
while True:
    voltage = ina.getBusVoltage_V()
    current = ina.getCurrent_mA()
    power   = ina.getPower_mW()
    print(f"Voltage: {voltage:.2f} V  Current: {current:.1f} mA  Power: {power:.1f} mW")
    time.sleep(1)