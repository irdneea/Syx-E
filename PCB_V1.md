# Syx-E · Distribución de la PCB V1

La V1 usa una PCB portadora de 90 × 77 mm. Los módulos de control se montan sobre ella y los componentes repartidos por el chasis se conectan con arneses. Validar las huellas y las corrientes con las piezas físicas. [Proyecto KiCad, revisión R1](hardware/v1-r1/README.md)

Ver [lista de componentes y cantidades](BOM_V1.md) y [guía de montaje por referencia](MONTAJE_PCB_V1.md).

## Montaje directo en la PCB

| Elemento | Montaje y criterio |
| --- | --- |
| ESP32-S3 N16R8 | Soldado por hileras pasantes con la antena hacia el borde y el USB accesible. La huella de 44 pines admite 22,86 y 25,4 mm entre hileras si el orden coincide con DevKitC-1. Alimentar desde la rama lógica. |
| Dos módulos TB6612FNG | Soldados por pines, un canal por motor. Colocarlos cerca de las cuatro salidas, con desacoplo y reserva de capacitancia en VM. Mantener STBY en bajo durante arranque y reset mediante una resistencia y verificar el comportamiento con los breakouts reales. |
| LSM9DS1 azul | Soldar el módulo por pines pasantes, con VIN en el pad cuadrado. R7 selecciona GND en pin 2 para el módulo confirmado. Verificar interferencias con los motores antes de utilizar el magnetómetro. |
| Monitor de energía | SparkFun INA228 con shunt integrado como candidato. Medir el pico de arranque y el consumo continuo antes de confirmar el módulo. Si se integra un shunt externo, llevar dos pistas Kelvin separadas del recorrido de potencia. El registrador conserva Wh de carga y descarga con la Pi apagada y contabiliza su propio consumo. |
| Regulación de motores y lógica | El Yahboom es el buck de motores y entrega VM por cable. El ESP32 DevKit recibe 5 V de una fuente disponible que siga activa con la Pi apagada. Su regulador interno genera los 3,3 V de lógica. Si la fuente existente cumple, basta una entrada de 5 V en la portadora. |
| Pasivos y servicios | Desacoplo, resistencias, adaptación de niveles, LED de estado, puntos de prueba y conectores soldados. Probar primero con fuente limitada en corriente. |

## Conectado por arnés

| Conexión | Qué sale de la PCB |
| --- | --- |
| Batería LiPo 3S | Bornera fija de tornillo en la PCB y conector polarizado en el extremo del pack. El conector de balance del pack sigue su propia ruta. |
| BMS o protección por celda | Arnés dedicado según el módulo. Confirmar si el BMS usa puerto común o puertos separados y cómo se alimenta el monitor por celda. La masa del sistema se toma del lado protegido según la arquitectura elegida. |
| Puerto de carga | Montado en el chasis. Definir pines según el cargador balanceador 3S y la protección elegida. Si el cargador exige conexión dedicada de balance, mantenerla según su manual. La ruta de carga de potencia debe ser compatible con el BMS y quedar instrumentada para contar Wh de entrada. Confirmarlo antes de fijar la huella o integrar un módulo USB-C. |
| Raspberry Pi 5 y Yahboom | El Yahboom recibe potencia de la rama protegida y alimenta VM. La Pi usa su fuente dedicada y se comunica con el ESP32 por UART de 3,3 V en J13. La IMX708 se conecta por flex CSI a la Pi. |
| Cuatro motores TT | Cuatro borneras fijas de tornillo de dos polos. Rotular delantero izquierdo, delantero derecho, trasero izquierdo y trasero derecho. Prever conectores de señal separados si se incorporan encoders. |
| Flujo óptico | Conector con retención. Fijar tensión, tierra y señales según modelo. Por su montaje hacia el piso, validar altura y longitud del arnés antes de cerrar mecánica y pinout. |


Usar borneras fijas de tornillo para motores y potencia en la PCB, dimensionadas con la corriente medida. Rotular polaridad, sujetar los arneses al chasis y usar punteras crimpadas en conductores flexibles si la bornera las admite. Reservar los headers pequeños para señal o alimentación de sensores acorde con sus especificaciones.

En banco, usar una fuente con límite de corriente y acceso a su desconexión. Comprobar la parada por STBY y verificar la protección del pack antes de las pruebas con LiPo.

## Antes de fabricar y energizar la portadora

1. Identificar el ESP32, TB6612FNG, IMU, flujo óptico, Yahboom, buck, BMS y cargador. Medir paso, ancho, orientación y altura de cada módulo que se monta sobre la PCB.
2. Dibujar el diagrama de potencia de marcha y carga con los puertos del BMS real. Verificar dónde pasa la corriente de la Pi, los motores y el cargador respecto del shunt. Comparar Wh en ambas direcciones con un medidor de referencia. Si hay un camino de balance externo, comprobar su efecto sobre el balance de energía registrado.
3. Hacer un presupuesto de pines del ESP32 con PWM, dirección, STBY, I²C, flujo óptico y la interfaz serie. Contar los GPIO útiles del DevKit concreto y comprobar pines de arranque y de solo entrada antes de asignarlos. Reservar encoders únicamente con una asignación viable.
4. Medir el arranque de cuatro motores con la Pi y la cámara activas. Validar caída de tensión, temperatura, parada, lecturas de espera y registro con la Pi apagada. Con esas pruebas se cierran conectores, pistas y huellas.

## Referencias

- [Espressif · ESP32 PCB Layout Design](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/pcb-layout-design.html)
- [Espressif · ESP32 Schematic Checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html)
- [Toshiba · Hoja de datos TB6612FNG](https://toshiba.semicon-storage.com/info/TB6612FNG_datasheet_en_20141001.pdf?did=10660)
- [SparkFun · Monitor de energía INA228](https://www.sparkfun.com/sparkfun-current-sensor-ina228-qwiic.html)
