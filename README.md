# Syx-E

**Rover omnidireccional de bajo costo para navegación autónoma y recarga solar.**

![Vista conceptual del rover Syx-E V1, con cuatro ruedas mecanum, chasis abierto, cámara frontal y Raspberry Pi](assets/syx-e-v1-concept.png)

*Vista conceptual de la V1 generada con ImageGen. La distribución final se definirá con las piezas reales.*

[Plan completo](PLAN_SYX_E.md) · [BOM con precios y fotos](BOM_V1.md) · [Montaje de la PCB](MONTAJE_PCB_V1.md) · [Construcción y pruebas](tasks/todo.md)

[Portadora V1-R1](hardware/v1-r1/README.md) · [Proyecto KiCad en ZIP](hardware/v1-r1/SyxE_V1_R1_KiCad.zip) · [PCB para EasyEDA Standard](hardware/v1-r1/PCB_SyxE_V1_R1_EasyEDA_STD.json)

## Qué estamos construyendo

Syx-E empieza como un prototipo de **25–30 cm** para piso liso. Sus cuatro ruedas mecanum le permitirán avanzar, desplazarse de lado o en diagonal manteniendo la orientación, y girar sobre su centro. La primera meta es completar un circuito autónomo de **20 m** con un tramo lateral. El presupuesto de la V1 tiene un tope de **S/400**, incluida la fabricación de la PCB y los materiales de impresión 3D.

**Estado del proyecto.** Diseño de V1 definido para pruebas de banco. El montaje, la PCB y los ensayos de autonomía están pendientes.

## Cómo funciona la V1

| Subsistema | Diseño previsto |
| --- | --- |
| **Tracción** | Cuatro motores TT, cuatro mecanum y dos TB6612FNG. El ESP32 controla cada rueda y ejecuta la parada local. |
| **Navegación** | Una Raspberry Pi 5 y una cámara IMX708 localizan marcas AprilTag. El flujo óptico hacia el piso y la IMU estiman el movimiento entre marcas. |
| **Alimentación** | Una LiPo 3S alimenta ramas separadas para la Pi y los motores. El Yahboom es el buck previsto para los motores. La alimentación de la Pi se valida bajo carga. |
| **Medición energética** | Un medidor bidireccional registra desde la V1 los Wh que salen y entran a la batería durante marcha, espera y recarga, incluso con la Pi apagada. |

## Ruta de desarrollo

| Versión | Qué se quiere demostrar |
| --- | --- |
| **V0 · Movilidad manual** | Desplazamiento longitudinal, lateral y diagonal. Medir precisión, velocidad, frenado y consumo por maniobra. |
| **V1 · Navegación autónoma** | Completar al menos 8 de 10 recorridos sin intervención y con cero contactos en los diez intentos. Obtener un registro energético de 24 horas. |
| **V2 · Recarga solar y reserva** | Volver a una estación de carga, reponer la energía consumida y almacenar excedente utilizable en las celdas de respaldo. Verificar el balance durante tres días de ensayo sin red. Incorporar sensores de distancia y comprobar la parada ante obstáculos. |
| **V3 · Escalado** | Aumentar velocidad, carga o dificultad del terreno, una variable por ensayo. Medir el efecto en tracción, frenado y Wh/km. |
| **V4 · Misión de campo, opcional** | Validar la configuración en una tarea concreta, con su terreno, carga útil y ciclo de trabajo. |

La primera prueba es montar **un motor y una rueda**, verificar su encaje y medir corriente y rpm. Esas mediciones guían la selección del juego de motores y el diseño de los soportes. [Ver la secuencia de pruebas](tasks/todo.md)
