# Modelos 3D de la portadora Syx-E V1-R1

Envolventes STEP simplificadas creadas para comprobar ubicación, orientación y espacio. Las alturas de conectores, pines y componentes son aproximadas. El ensamble lleva el DevKitC-1 de hileras a **22,86 mm**. La PCB también admite una variante de **25,4 mm** con el mismo pinout. Centrar o dimensionar piezas impresas solo después de contrastar las cotas con los módulos del inventario.

| Archivo | Referencias | Cotas de la placa del módulo |
| --- | --- | --- |
| [ESP32-S3 DevKitC-1](ESP32_S3_DevKitC_44.step) | U1 | 25,40 × 62,74 mm de laminado. La antena del módulo sobresale. [Plano Espressif](https://dl.espressif.com/dl/schematics/esp_idf/DXF_ESP32-S3-DevKitC-1_V1.1_20220429.pdf) |
| [TB6612FNG](TB6612FNG_SparkFun_v11.step) | U2, U3 | 20,32 × 20,32 mm en el CAD de referencia. [SparkFun v11](https://github.com/sparkfun/Motor_Driver-Dual_TB6612FNG) |
| [LSM9DS1 azul](LSM9DS1_Blue_33x20p32.step) | U4 | 33,02 × 20,32 mm. El centro de IC1 coincide con la cruz `IMU` de la portadora. [Adafruit Classic Blue Rev A](https://github.com/adafruit/Adafruit-LSM9DS1-Breakout-PCB/blob/master/Adafruit%20LSM9DS1%20Rev%20A.brd) |
| [INA228](INA228_SparkFun_SEN31438.step) | U5 | 25,40 × 25,40 mm en el CAD de referencia. [SparkFun SEN-31438](https://github.com/sparkfun/SparkFun_Qwiic_Current_Sensor_INA2XX) |
| [Bornera fija de dos polos](TerminalBlock_MX126_2p_P5.step) | J1–J9, J12 | Paso de 5,00 mm. Envolvente nominal de 10,24 × 8,04 mm basada en la huella MaiXu MX126 de KiCad. |

Las huellas referencian los modelos locales con `${KIPRJMOD}`. Los headers de señal y pasivos usan la biblioteca 3D de KiCad cuando está instalada. El STEP y el GLB ensamblados incluyen las piezas previstas para montar. Los cables, módulos externos y fijaciones del chasis quedan fuera de las cotas del ensamble.

En Step Parts se buscaron las variantes ESP32-S3-DevKitC-1, ESP32 S3 DevKit, TB6612FNG, LSM9DS1, INA228 y SEN-31438. La consulta devolvió cero coincidencias. Los STEP locales se generaron con geometría original de este proyecto, usando las cotas de referencia citadas. KiCad y su biblioteca 3D conservan sus propias licencias. [Catálogo consultado](https://www.step.parts/) · [Licencia de la biblioteca de KiCad](https://www.kicad.org/libraries/license/)

Regeneración desde esta carpeta con Python 3.13 y cadgen 0.7.26, bajo licencia MIT. [Código generador](generar_modelos.py) · [Cadgen](https://github.com/earthtojake/text-to-cad)

```powershell
uvx --no-config --managed-python --python 3.13 --from cadgen==0.7.26 python generar_modelos.py
```
