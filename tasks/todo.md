# Tareas del rover Syx-E

## V0 · Base omnidireccional

- [ ] **1. Fijar misión e inventario.** Medir el circuito disponible y registrar superficie final, pendiente, obstáculos, carga útil, piezas y presupuesto. Adoptar mecanum para el prototipo si se ensaya sobre piso liso.
- [ ] **2. Dimensionar y montar la base.** Depende de 1. Registrar masa, diámetro de rueda, rpm bajo carga y capacidad de corriente. Con ruedas elevadas, comprobar orientación de rodillos, sentido de los cuatro motores, respuesta de encoders si se incorporan, parada por STBY y parada por pérdida de mando.
- [ ] **3. Validar movimiento y velocidad.** Depende de 2. Verificar traslación lateral y diagonal en ambos sentidos, giro y traslación combinada con giro. Cronometrar tres pasadas por dirección y velocidad objetivo. Medir la distancia total de parada, deriva, corriente pico y Wh/km, incluyendo la peor superficie disponible.

**Punto de control.** Los desplazamientos laterales y diagonales cumplen las tolerancias del plan, y el rover alcanza las velocidades de referencia dentro de una distancia de parada compatible con el área de prueba.

## V1 · Navegación

- [ ] **Medir Wh desde el primer montaje.** Instalar el medidor bidireccional antes de las pruebas integradas y reservar su conexión en la PCB. Comparar con un vatímetro de referencia, validar carga y descarga, y registrar marcha, espera y recarga durante 24 h, incluso con la Pi apagada.
- [ ] **4a. Probar Pi, cámara y enlace.** Verificar que la Pi detecta la IMX708 y que distingue marcas del circuito. Probar que el ESP32 detiene la tracción al perder las consignas serie. Repetir con alimentación a bordo mientras arrancan los motores y registrar si aparece baja tensión o reinicio.
- [ ] **4. Validar localización y parada.** Depende de 3. Comparar pose estimada con marcas físicas o video. Fijar el límite por maniobra a partir del frenado medido y el espacio libre en el circuito.
- [ ] **5. Ejecutar el circuito autónomo.** Depende de 4a y 4. Definir la ubicación de las marcas, puntos de paso, tramo lateral y zona de llegada. Registrar éxito, tiempo, intervención y contacto en 10 intentos. Usar un circuito despejado y supervisado. Ensayar pérdida de enlace y de referencia visual.

**Punto de control.** Lograr 8 de 10 recorridos sin intervención, cero contactos y parada ante los fallos ensayados.

## V2 · Recarga y detección de obstáculos

- [ ] **Integrar sensores de distancia.** Verificar cobertura y alcance en avance, retroceso, desplazamiento lateral, diagonal y giro. Evaluar el TCA9548A si los sensores elegidos comparten dirección I²C. Confirmar la parada ante obstáculos representativos.

- [ ] **6. Dimensionar generación y respaldo.** Usar el registro de 24 h verificado en V1. Incluir las pérdidas y el consumo de la estación y fijar un margen con las condiciones solares del lugar.
- [ ] **7. Validar recarga solar y almacenamiento.** Depende de 6. Medir producción solar, Wh de carga y descarga del rover, y Wh de carga y descarga del respaldo durante tres ciclos diarios. Operar con capacidad libre en el respaldo y demostrar que la batería del rover recupera su nivel inicial y que el respaldo gana energía útil por encima del error de medición.
- [ ] **8. Probar retorno y acoplamiento.** Depende de 5 y 7. Definir el umbral de retorno con los datos de consumo. Confirmar cinco retornos consecutivos desde posiciones distintas con inicio de carga. Repetir el ciclo de tres días con recarga autónoma.

**Punto de control.** El rover vuelve a cargar antes de agotar su reserva. El ensayo demuestra reposición de energía del rover y excedente almacenado y utilizable en el respaldo.

## V3 · Escalado

- [ ] **9. Probar un cambio de escala.** Depende de 8. Cambiar superficie, carga útil o velocidad y registrar la configuración. Repetir las métricas de movimiento, navegación y energía. Si la superficie obliga a cambiar el tipo de rueda, validar el módulo candidato antes de integrar un tren completo y comprobar de nuevo el desplazamiento lateral del conjunto.
