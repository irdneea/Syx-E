# Syx-E · Qué va soldado a la PCB V1

Guía de montaje de la portadora. Las referencias coinciden con la [BOM V1](BOM_V1.md). Las huellas de los módulos y el pinout se cierran después de medir las piezas reales.

## Soldar a la PCB

| Ref. | Cant. | Pieza | Montaje previsto |
| --- | ---: | --- | --- |
| U1 | 1 | ESP32 DevKit | Soldar las dos hileras de pines pasantes a la portadora. Dejar accesibles el USB y los botones EN y BOOT. Colocar la antena al borde, con su zona libre. |
| U2–U3 | 2 | Módulos TB6612FNG | Soldar los módulos por sus pines pasantes, cerca de las borneras de motor. Identificar qué dos motores controla cada módulo. |
| U4 | 1 | Módulo IMU | Soldar por pines pasantes una vez confirmados modelo y huella. Marcar los ejes en la serigrafía. |
| U5 | 1 | Monitor bidireccional de Wh | Si el SparkFun INA228 pasa el ensayo de corriente, montar el módulo sobre la portadora y soldar únicamente sus pines de señal y alimentación lógica. Fijar mecánicamente la placa del monitor. La corriente medida pasa por su bornera de potencia y su shunt de 10 mΩ mediante cableado dimensionado. |
| J1–J4 | 4 | Borneras fijas de tornillo de dos polos | Una por motor. Soldar la bornera a la portadora y sujetar el cable con sus tornillos. Marcar cada esquina. |
| J5–J7 | 3 previstas | Borneras fijas de potencia | Para entrada de batería protegida, entrada de VM desde el Yahboom y derivación hacia la fuente de la Pi. Confirmar paso de pines, orientación y corriente nominal antes de fijar huellas. |
| J11 | 1 | Conector de flujo óptico | Soldar el conector a la portadora. El sensor va por cable. Definir número de vías y pinout con el módulo real. |
| R6, D1 | 1 de cada uno | Resistencia de 1 kΩ y LED verde | SMD 0805. Soldar la resistencia en serie y respetar la polaridad del LED. |

Los módulos que lleguen sin pines usan las tiras **H1** recortadas a su huella. Los puntos **TP1–TP9** se dibujan como pads de cobre. Servirán para medir BAT+, GND, VM, entrada de lógica, 3V3, STBY, SDA, SCL y ALERT si está expuesto.

## Soldar según lo que traigan los módulos y las pruebas

| Ref. | Cant. máx. | Pieza | Cuándo montarla |
| --- | ---: | --- | --- |
| R2–R3 | 2 | 10 kΩ, 1 %, 0805 | Pull-down de STBY, uno por driver, según la polarización de los breakouts. Verificar que los drivers queden deshabilitados durante encendido y reset. |
| R4–R5 | 2 | 4,7 kΩ, 1 %, 0805 | Pull-ups de SDA y SCL a 3,3 V, según las resistencias ya presentes y la carga del bus. |
| C1–C4 | 4 | 100 nF, 25 V, X7R, 0805 | Desacoplo de VCC y VM para ambos drivers. Montar donde falte en los breakouts. |
| C5–C8 | 4 | 10 µF, 16 V, X7R, 1206 | Desacoplo de VCC y VM para ambos drivers. Confirmar qué trae cada módulo. |
| C9–C10 | 2 | 100 nF, 25 V, X7R, 0805 | Reserva en las alimentaciones del medidor y la IMU. Montar según el desacoplo incorporado. |
| C11 | 1 | 10 µF, 16 V, X7R, 1206 | Reserva de la rama lógica. Revisar el regulador que se use. |
| C12 | 1 | 220 µF, 16 V, electrolítico | Reserva en VM. Montar si el arranque medido lo justifica y el Yahboom admite esa capacitancia. Respetar la polaridad. |
| R1 | 1 | Shunt Kelvin externo | Solo si se selecciona un monitor o una configuración que lo requiera. El INA228 candidato ya trae su shunt. |
| J8–J10 | Según interfaz | Terminaciones de BMS, carga y balance | Definir qué terminales se sueldan a la portadora después de confirmar el BMS y el cargador reales. |

## Piezas que van por cable

- **Pi 5 e IMX708.** La Pi se comunica por USB con el ESP32. El flex CSI de la cámara va directamente a la Pi.
- **Yahboom, fuente de la Pi y fuente de lógica U6.** El Yahboom lleva 5 V a VM por cable. La fuente que se reutilice para el ESP32 también puede ir por cable, con el registro activo cuando la Pi esté apagada.
- **Motores y flujo óptico.** Los motores entran por las borneras J1–J4. El sensor de flujo entra por J11. Si el ensayo requiere los capacitores opcionales **C13–C16**, se sueldan en los terminales de los motores.
- **LiPo, BMS y puerto de carga.** Van en sus arneses. La LiPo conserva su conector polarizado y la ruta de carga se verifica con el medidor de Wh.

## Orden de montaje

1. Presentar los módulos y las borneras en seco. Comprobar paso, polaridad, acceso a los tornillos y espacio para cables.
2. Montar los pasivos confirmados y los componentes de pines pasantes. Revisar continuidad y ausencia de cortos entre las líneas de alimentación antes de energizar.
3. Alimentar con fuente de banco limitada en corriente. Medir primero los rieles y comprobar STBY. Conectar después un motor y, por último, ensayar el conjunto de cuatro motores y la medición de Wh.
