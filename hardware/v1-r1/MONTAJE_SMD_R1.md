# Syx-E V1-R1 · Montaje SMD

La PCB tiene **19 huellas SMD en la cara inferior**. El [plano ampliado](SyxE_V1_R1_montaje_SMD_reverso.pdf) muestra la placa desde el lado de soldadura. El montaje inicial para el LSM9DS1 confirmado usa **R2, R6, R7 y D1**.

| Ref. | Cant. | Valor y encapsulado | Montaje en R1 |
| --- | ---: | --- | --- |
| R2 | 1 | 10 kΩ, 1 %, 0805 | Montar. Mantiene STBY en bajo durante el arranque y reset. |
| R3 | 1 | 10 kΩ, 1 %, 0805 | Reserva para la línea común STBY. |
| R4, R5 | 2 | 4,7 kΩ, 1 %, 0805 | Reserva para los pull-ups de SDA y SCL. Revisar los de los módulos I²C. |
| R6 | 1 | 1 kΩ, 1 %, 0805 | Montar en serie con D1. |
| R7 | 1 | 0 Ω, 0805 | Montar para el orden VIN, GND, 3V3, SCL, SDA. Dejar R8 libre. |
| R8 | 1 | 0 Ω, 0805 | Alternativa para la IMU con GND en pin 3. En ese caso dejar R7 libre. |
| D1 | 1 | LED verde, 0805 | Montar con el cátodo hacia el pad 1. Está en el reverso. |
| C1, C3 | 2 | 100 nF, 25 V, X7R, 0805 | Reserva de desacoplo de VM, una por driver. |
| C2, C4 | 2 | 100 nF, 25 V, X7R, 0805 | Reserva de desacoplo de VCC, una por driver. |
| C5, C7 | 2 | 10 µF, 16 V, X7R, 1206 | Reserva de desacoplo de VM, una por driver. |
| C6, C8 | 2 | 10 µF, 16 V, X7R, 1206 | Reserva de desacoplo de VCC, una por driver. |
| C9 | 1 | 100 nF, 25 V, X7R, 0805 | Reserva de desacoplo del INA228. |
| C10 | 1 | 100 nF, 25 V, X7R, 0805 | Reserva en VIN del LSM9DS1. |
| C11 | 1 | 10 µF, 16 V, X7R, 1206 | Reserva en la entrada de 5 V de lógica. |

R7 y R8 son excluyentes. Comprobar la etiqueta GND de la IMU antes de montar el puente y verificar continuidad a GND con la portadora desenergizada.

Las posiciones de reserva están ruteadas y se marcan **DNP** en el esquemático. Confirmar el desacoplo de los módulos para decidir qué capacitores poblar. [Circuito de referencia de Toshiba](https://toshiba.semicon-storage.com/info/TB6612FNG_datasheet_en_20141001.pdf?did=10660)

**C12**, 220 µF y 16 V, es una reserva pasante en VM. **C13–C16** son opcionales de 100 nF y 50 V para los terminales de los motores. El INA228 de esta revisión utiliza el shunt de su propio módulo.
