# Syx-E · Plan del rover

Documento de traspaso para revisión técnica en Claude. Consolida las decisiones de diseño y los ensayos pendientes. El plan de V1 está listo para iniciar pruebas de banco. El rover, el cableado y la PCB están por construir y validar.

## Objetivo

Construir un rover pequeño que navegue de forma autónoma, pueda operar con energía renovable y aumente su velocidad a medida que se comprueben el frenado, la tracción y el sensado. La capacidad central es moverse hacia delante, de lado o en diagonal manteniendo la orientación, además de girar sobre su centro y combinar traslación con giro.

El primer entorno es un circuito interior de 20 m sobre piso liso y firme. El terreno final, la carga útil y el tiempo de operación diario son decisiones abiertas. El tope para la V1 es **S/400**, incluidos materiales de impresión 3D y fabricación de PCB. Rodrigo ya tiene impresora y la mayor parte de la electrónica.

## Inventario y decisiones de V1

| Disponible | Uso en V1 y comprobación pendiente |
| --- | --- |
| 4 motores TT amarillos y 3 TT azules | Ensayar los cuatro amarillos a la misma tensión. Comparar rpm y corriente, verificar eje y compatibilidad con las ruedas. Los azules son una alternativa si se consigue un cuarto del mismo modelo y reducción. |
| 4 ruedas mecanum | Medir diámetro y eje. Identificar los dos pares y montar en X según el sentido de los rodillos. Verificar la cinemática con el rover sobre el piso. |
| Varios TB6612FNG | Usar dos módulos, con un puente H por motor. Medir corriente de arranque, caída de tensión y temperatura con los cuatro motores activos. |
| ESP32 convencional y varios Super Mini | Usar el ESP32 convencional para motores, sensado y parada local. Los Super Mini quedan disponibles para ensayos o expansión. |
| Raspberry Pi 5 de 8 GB e IMX708 | Usar la Pi para visión y navegación. Identificar la placa de cámara y su conector. Si es Camera Module 3 estándar, confirmar cable CSI de cámara 22 a 15 pines. |
| Flujo óptico e IMU identificada provisionalmente como LSM9D | Identificar modelos, buses y niveles lógicos. Montar el flujo óptico hacia el piso y calibrar altura, escala y ejes. Usar el giroscopio de la IMU para medir el giro. |
| LiPo 3S de 3300 mAh y cargador para LiPo 3S | Confirmar estado del pack y función de balanceo del cargador. La batería llega a 12,6 V cargada y almacena unos 36,6 Wh nominales. Medir energía utilizable y consumo durante las pruebas. |
| Módulo Yahboom, header para Pi, módulo de salida fija de 5 V y varios buck/boost | Identificar modelo y función de cada placa. Si el Yahboom es el Power Supply Expansion Board SKU 6000400431, admite 6–24 V y ofrece 5 V/5 A por USB‑C PD. Las variantes de robot con entrada máxima de 8,4 V requieren otra alimentación. |
| Posible BMS 3S y módulo de carga USB‑C, portapilas e impresora 3D | Confirmar referencia y compatibilidad de las placas antes de incorporarlas. Imprimir soportes y una fijación ajustable para la cámara. |

## Arquitectura de V1

La [distribución de la PCB V1](PCB_V1.md) define los módulos soldados y los conectores. La [BOM electrónica](BOM_V1.md) detalla cantidades y valores.

**Mecánica.** Chasis de 25–30 cm con soportes de motor reemplazables, batería baja y centrada, cámara orientable y acceso al corte físico. Probar primero el conjunto motor–rueda en un soporte impreso. Mantener el sensor inferior a una altura que se pueda reproducir. Seleccionar dimensiones finales con los módulos y el pack reales.

**Potencia.** El primer banco usa una fuente limitada en corriente. Para el montaje con LiPo, prever un fusible cerca del pack en el arnés y un medio de desconexión física. El Yahboom alimenta VM de los TB6612FNG con su salida de 5 V verificada. Prever una fuente para la Pi en la otra rama. Si se evalúa compartir el Yahboom, medir la demanda simultánea y verificar los límites de sus salidas. Verificar niveles de lógica, masa común y una sola fuente de alimentación para el ESP32. Incorporar monitoreo de tensión por celda y parada por batería baja. Cargar la LiPo con un cargador balanceador compatible. La PCB portadora se define después de medir arranque, temperatura y estabilidad de las dos ramas en banco.

**Medición energética desde V1.** Integrar un medidor bidireccional de corriente y voltaje en la rama de la LiPo, antes de la distribución a los consumos y de forma que también mida la corriente de carga por la ruta prevista. El módulo SparkFun INA228 con shunt integrado de 10 mΩ es candidato, sujeto a comprobar la corriente del pack. El ESP32 o un registrador dedicado acumula por separado Wh de entrada y salida, y guarda fecha, modo, voltaje y corriente. El registro debe cubrir marcha, espera, Pi apagada y recarga. Contabilizar el consumo del propio registrador. Validar contra un vatímetro de referencia, verificar el signo de la corriente en ambos sentidos y comprobar precisión suficiente tanto en espera como al arrancar los motores. Reservar espacio y conexión en la PCB desde el primer esquema.

**Control local.** El ESP32 convierte velocidad longitudinal, lateral y angular en cuatro consignas de rueda. Ofrece modo manual para puesta en marcha y modo autónomo para recibir órdenes por USB serie desde la Pi. El estado al encender es detenido. La tracción se detiene si caducan las órdenes autónomas, se activa la parada física, la batería llega al límite definido o se pierde la referencia necesaria para continuar la ruta. Si se montan encoders, pueden cerrar el lazo por rueda. El flujo óptico mide el desplazamiento del chasis y se evalúa por separado.

**Navegación.** La Pi lee AprilTags colocados en posiciones conocidas para corregir la pose y generar consignas de avance, lateral y giro. Entre marcas, la estimación usa flujo óptico e IMU. Calibrar la cámara y su montaje, y comprobar que las marcas sigan visibles durante los desplazamientos laterales. Definir cuánto puede avanzar con la incertidumbre acumulada antes de detenerse por pérdida de referencia. La ruta sigue puntos de paso en un entorno conocido.

**Detección de obstáculos en V2.** La V1 se prueba en un circuito despejado y supervisado. En V2 se añaden los sensores de distancia. Evaluar el TCA9548A si se usan módulos I²C de dirección compartida. Montar y verificar la cobertura con obstáculos representativos de distintos tamaños y materiales. Cada maniobra requiere que el alcance confiable supere la distancia total de parada, incluida la latencia, más un margen. Una zona ciega obliga a limitar esa maniobra o mejorar el sensado.

## Construcción y criterios de aceptación

V0 es el primer hito de integración de la misma base física que se usa en V1.

| Orden | Ensayo | Criterio para avanzar |
| --- | --- | --- |
| 1 · Banco eléctrico y mecánico | Probar un TT con su rueda y comparar los cuatro amarillos a la misma tensión. Medir diámetro, rpm, corriente y encaje. | Seleccionar un juego compatible. Verificar que el reductor, módulo y conexiones admitan la carga medida. |
| 2 · V0 manual | Probar salida de todos los motores, corte físico y pérdida de mando. Hacer tres pasadas de 1 m por sentido lateral y diagonal sobre marcas medibles. Ensayar giro y traslación con giro. | En el tramo de 1 m, hasta 5° de desviación de orientación y 10 cm de error final. Registrar velocidad, distancia de parada, corriente pico y Wh/km por maniobra. |
| 3 · V1 integrada | Detectar la IMX708 con `rpicam-hello --list-cameras`, leer marcas y comparar pose con medición externa. Probar la parada por corte del enlace serie y el arranque simultáneo de motores mientras la Pi procesa video. | Alimentación estable sin reinicios ni avisos de baja tensión en el ensayo, y parada reproducible ante pérdida de consignas. Cerrar el esquema y la PCB al validar módulos y conectores. |
| 4 · V1 autónoma | Ejecutar diez recorridos de 20 m con un tramo lateral en un circuito despejado y supervisado. Ensayar pérdida de referencia visual y de órdenes por serie. | Completar al menos 8 de 10 recorridos sin intervención, con cero contactos en los diez. Registrar tiempo, velocidad, paradas y consumo. Confirmar la respuesta de parada en los ensayos de fallo. |
| 5 · V1 energía | Contrastar lecturas de carga y descarga con el vatímetro de referencia y registrar un ciclo de 24 h con marcha, espera y recarga. | Obtener un registro de Wh de entrada y salida sin tramos sin medir, incluso con la Pi apagada. Usar el consumo medido para dimensionar V2. |

Iniciar la marcha autónoma a **0,2–0,3 m/s**, siempre que el frenado medido y el espacio libre lo permitan. La velocidad alcanzable con los TT se determinará bajo carga. **1 m/s longitudinal** es una meta posterior de rendimiento. Con 200 rpm y mecanum de 60 mm, la referencia geométrica es aproximadamente 0,63 m/s antes de las pérdidas y la reducción de velocidad bajo carga. Las rpm y el diámetro del inventario siguen pendientes de medición.

## Presupuesto de V1

| Partida por adquirir si hace falta | Reserva |
| --- | ---: |
| Regulación, protección y medidor bidireccional de Wh | S/60 provisionales. Usar parte del saldo si la cotización supera esta partida. |
| Reserva para pasivos y arneses | S/35 |
| Fabricación de PCB portadora y conectores | S/45 |
| Filamento | S/20 |
| Fijaciones y cableado | S/20 |
| **Base provisional** | **S/180** |
| Saldo hasta el tope, para CSI, alimentación de Pi, envíos, repuestos o encoders | **S/220** |

Estas cifras son reservas de planificación. La cotización de la PCB depende del tamaño, fabricación y envío. La partida de alimentación depende de confirmar el Yahboom y de medir los buck. Recalcular el total antes de comprar si los cuatro TT requieren reemplazo.

## Versiones siguientes

| Versión | Qué añade | Cuándo se considera validada |
| --- | --- | --- |
| **V2 · Recarga solar, reserva y retorno a base** | Dimensionar panel y batería de respaldo con el consumo medido en V1. Usar una estación solar fija si la misión lo permite. Medir la energía entregada al rover y la entrada y salida del banco de respaldo por separado. Validar el retorno, el acoplamiento y la confirmación de carga. Si el rover debe llevar el panel, dimensionar con el área y la exposición reales. | Cinco retornos desde posiciones distintas con inicio de carga. Sostener tres ciclos de 24 h sin red, con 30 min de marcha por día y al menos 25 % de batería del rover al cierre de cada día. Al finalizar, recuperar el nivel inicial de la batería principal dentro de la incertidumbre y demostrar un aumento de energía útil en el respaldo superior al error de medición. |
| **V3 · Más velocidad, carga o terreno** | Cambiar una variable por ensayo. En piso liso, evaluar motores y transmisión para acercarse a 1 m/s en recta. Si tierra, grava o césped limitan la tracción o el movimiento lateral de mecanum, probar un módulo swerve con rueda convencional en el terreno real antes de fabricar el tren completo. | Repetir el circuito y comparar velocidad, precisión, distancia de parada, Wh/km, corriente y temperatura. Si se cambia el tren de rodaje, medir también el tiempo de reorientación y comprobar que conserva la capacidad lateral bajo carga. |
| **V4 · Misión de campo, opcional** | Si el uso final lo requiere, pasar del circuito de referencia a una misión con carga útil, superficies y condiciones propias. Elegir localización y sensado según esa misión y comprobar la respuesta ante pérdida de posición o cobertura. | Definir criterios con la misión real: distancia, horas de operación, carga, terreno y disponibilidad de recarga. Repetir los ensayos de movilidad, navegación y energía bajo esas condiciones. |

**Balance de V2.** Si una misión extrae 36,63 Wh, el sistema solar debe cubrir la reposición de esos 36,63 Wh útiles, las pérdidas y consumos de la estación, y dejar energía útil en el respaldo. 36,63 Wh es también la capacidad nominal calculada para la LiPo actual. La energía extraída por una misión se obtiene del registro y la capacidad utilizable se mide respetando el límite de descarga. Registrar la producción después del regulador solar, los Wh que cruzan los bornes de la batería del rover y los Wh que cruzan los del respaldo. Comparar estados inicial y final, estimar la energía recuperable del respaldo mediante medición calibrada o descarga de referencia y evitar sumar como excedente la energía transferida del respaldo al rover. Iniciar el ensayo con capacidad libre en el respaldo. El banco debe tener un sistema de carga y protección compatible con sus celdas.

Dimensionar el panel para el día solar de referencia del lugar y usar la reserva para días de menor generación. El tamaño del excedente y los días de operación que cubrirá el respaldo se fijarán tras medir la demanda de 24 h. Por ejemplo, 30 minutos a 15 W y 2,5 Wh de espera dan 10 Wh diarios. Un panel de 10 W con tres horas solares pico y un rendimiento supuesto del 60 % aportaría unos 18 Wh al punto donde se aplique ese rendimiento. El excedente efectivo se confirma en el respaldo tras reponer al rover y contabilizar las pérdidas restantes.

## Primer trabajo después de la revisión

1. Registrar referencias y fotos de los TT, mecanum, IMX708, flujo óptico, IMU, Yahboom y convertidores. Confirmar el rango de entrada del Yahboom antes de conectarle la LiPo.
2. Montar un solo motor con una rueda. Ensayar a tensión confirmada con una fuente limitada en corriente, comparar los otros tres TT e instalar la medición de energía en el primer montaje.
3. En paralelo, arrancar Pi y cámara con alimentación de banco. Luego comprobar la alimentación a bordo con la cámara activa y los motores arrancando.
4. Revisar el primer conjunto de medidas antes de fijar el tamaño final, el cableado, las compras y los Gerbers.

## Referencias técnicas

- [Modern Robotics, capítulo 13 sobre robots con ruedas](https://modernrobotics.northwestern.edu/chapters/chapter13/)
- [Toshiba TB6612FNG](https://toshiba.semicon-storage.com/info/datasheet_en_20141001.pdf?did=10660)
- [Instalación y software de cámaras Raspberry Pi](https://www.raspberrypi.com/documentation/accessories/camera-software.html)
- [USB Power Delivery en Raspberry Pi 5](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf)
- [Yahboom Power Supply Expansion Board para Pi 5](https://category.yahboom.net/products/power-board-pi5)
- [Yahboom Raspbot V2, ejemplo de entrada de 8,4 V](https://www.yahboom.net/study/RASPBOT-V2/12100/)
- [Cinemática swerve de WPILib](https://docs.wpilib.org/en/stable/docs/software/kinematics-and-odometry/swerve-drive-kinematics.html)
- [Monitor bidireccional INA226 de Texas Instruments](https://www.ti.com/product/INA226)
