# Syx-E V1 · Portadora R1

**90 × 77 mm, dos capas.** La R1 monta el ESP32-S3 N16R8, dos TB6612FNG, el LSM9DS1 azul y el medidor bidireccional INA228 sobre la portadora. La Pi 5, el Yahboom, los motores, el flujo óptico y la batería se conectan por arnés.

| Archivo | Uso |
| --- | --- |
| [Proyecto KiCad](SyxE_V1_R1.kicad_pro) · [PCB](SyxE_V1_R1.kicad_pcb) | Diseño editable en KiCad 10 con biblioteca local. |
| [Esquemático KiCad](SyxE_V1_R1.kicad_sch) · [PDF](SyxE_V1_R1_esquematico.pdf) | Redes, GPIO y opciones de montaje. |
| [Frente](SyxE_V1_R1_frente.png) · [Reverso](SyxE_V1_R1_reverso.png) | Vistas de la portadora. Los módulos con huella local aparecen sin su cuerpo 3D. |
| [Plantilla 1:1](SyxE_V1_R1_plantilla_1a1.pdf) | Imprimir al 100 % y comprobar que el contorno mide 90 × 77 mm antes de presentar las piezas. |
| [Plano SMD del reverso](SyxE_V1_R1_montaje_SMD_reverso.pdf) · [Tabla de montaje SMD](MONTAJE_SMD_R1.md) | Ubicación, valores y estados de montaje. |
| [Gerbers y taladros de revisión](SyxE_V1_R1_Gerbers_REVISION.zip) | Inspección de capas. Confirmar el ajuste de los módulos antes de pedir la placa. |

## Módulos soldados

- **U1, ESP32-S3 N16R8.** La huella supone un DevKit de 44 pines, 22 por lado, con paso de 2,54 mm y el orden de pines del DevKitC-1. Se monta la hilera izquierda y **una sola** de las dos derechas, a 22,86 mm o 25,4 mm de centro a centro. La antena mira hacia el borde superior y el USB hacia las borneras inferiores. Presentar el módulo en la plantilla y cotejar las etiquetas de ambas hileras antes de fabricar. N16R8 identifica la memoria y puede aparecer en placas de otros formatos. [Pinout del DevKitC-1](https://documentation.espressif.com/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) · [Huella de Espressif](https://github.com/espressif/kicad-libraries/blob/main/footprints/Espressif.pretty/ESP32-S3-DevKitC.kicad_mod)
- **U4, LSM9DS1 azul.** Huella de 33,02 × 20,32 mm con 9 pads principales y 5 auxiliares. El pin cuadrado corresponde a VIN. Para el orden confirmado **VIN, GND, 3V3, SCL, SDA**, montar **solo R7**. Si otra placa azul trae GND y 3V3 intercambiados, montar solo R8. La portadora alimenta VIN con 3,3 V y deja libre la salida 3V3/3Vo del módulo. Comprobar paso, tamaño y etiquetas antes de soldar. [Guía del LSM9DS1 azul de referencia](https://learn.adafruit.com/adafruit-lsm9ds1-accelerometer-plus-gyro-plus-magnetometer-9-dof-breakout?view=all) · [CAD original](https://github.com/adafruit/Adafruit-LSM9DS1-Breakout-PCB/blob/master/Adafruit%20LSM9DS1%20Rev%20A.brd)
- **U2–U3, TB6612FNG.** Huella de referencia de 20,32 × 20,32 mm, con dos hileras separadas 15,24 mm. Presentar los módulos y comparar pinout. PWMA y PWMB reciben 3,3 V. El firmware aplica PWM a IN1 o IN2 y mantiene STBY bajo durante arranque y al caducar las órdenes. [CAD SparkFun](https://github.com/sparkfun/Motor_Driver-Dual_TB6612FNG) · [Hoja de datos Toshiba](https://toshiba.semicon-storage.com/info/TB6612FNG_datasheet_en_20141001.pdf?did=10660)
- **U5, SparkFun INA228.** La hilera de señal queda como GND, 3V3, SDA, SCL, ALERT. El positivo protegido de la batería entra por IN+ y sale por IN− hacia J5. El shunt está en el módulo. Cablear VBUS según la guía del módulo y verificar el puente VBUS–IN+ antes de conectar VBUS al lado de J5. Confirmar el valor del shunt para calibrar y medir los picos y el signo de corriente en marcha y carga. [Guía SparkFun](https://docs.sparkfun.com/SparkFun_Qwiic_Current_Sensor_INA2XX/)

## GPIO del ESP32-S3

| Función | GPIO |
| --- | --- |
| M1 a M4, IN1 / IN2 | 4 / 5, 6 / 7, 15 / 16, 17 / 18 |
| STBY de ambos drivers | 14 |
| I²C, SDA / SCL | 47 / 21 |
| Flujo por SPI, CLK / MOSI / MISO / CS | 42 / 41 / 1 / 2 |
| UART hacia Pi, TX / RX del ESP32 | 39 / 40 |
| LED activo en bajo / INA_ALERT | 13 / 12 |

## Borneras y arneses

| Ref. | Conexión |
| --- | --- |
| J1–J4 | M1–M4. Pin 1 = A y pin 2 = B. Orden de referencia: delantero izquierdo, delantero derecho, trasero izquierdo, trasero derecho. |
| J5 | VBAT_SYS, positivo después del INA228 y GND del lado protegido. |
| J6 | VM de los motores, 5 V desde el Yahboom y GND. |
| J7, J9 | VBAT_SYS hacia las entradas de los convertidores de la Pi y del Yahboom. Pueden llevar hasta 12,6 V del pack. |
| J8 | Carga protegida, unida a VBAT_SYS. Usar solo tras verificar la topología del BMS y el cargador. Verificar qué corriente de carga atraviesa el shunt. |
| J11 | Flujo óptico. Los pines 1–8 son 3V3, GND, CLK, MOSI, MISO, CS, SDA, SCL. Confirmar tensión e interfaz del sensor antes de armar el cable. |
| J12 | 5 V y GND de la fuente de lógica, con registro de Wh disponible cuando la Pi está apagada. Desconectar esa fuente antes de alimentar el ESP32 por USB. |
| J13 | UART a 3,3 V. Los pines 1–3 son GND, TX del ESP32 y RX del ESP32. Cruzar TX/RX y compartir GND con la Pi. |

Las borneras son fijas de paso 5,00 mm. Las pistas de batería, VM y salidas TT usan 1,00 mm, 0,80 mm y 0,55 mm respectivamente, con planos de masa en ambas capas. Comprobar el arranque y la temperatura en banco con fuente limitada, junto con la corriente nominal de arneses y borneras y el registro bidireccional de energía.

## Verificación digital

KiCad CLI 10.0.6 obtuvo **cero violaciones de ERC, cero violaciones de DRC, cero conexiones pendientes y cero diferencias de paridad** entre esquema y placa. Las dimensiones y el pinout se cotejan con las piezas físicas antes de fabricar. El ruteo inicial usó Freerouting CLI 2.6.0 vía DSN/SES. [CLI de KiCad 10](https://docs.kicad.org/10.0/en/cli/cli.html) · [Freerouting 2.6.0](https://github.com/freerouting/freerouting/releases/tag/v2.6.0)

```powershell
kicad-cli sch erc --exit-code-violations SyxE_V1_R1.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations SyxE_V1_R1.kicad_pcb
```

La huella de la bornera lateral deriva de MaiXu MX126 en KiCad, con su dibujo lateral en la capa de fabricación. [Licencia de las bibliotecas KiCad](https://www.kicad.org/libraries/license/)
