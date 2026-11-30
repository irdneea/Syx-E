"""Genera las envolventes STEP de la portadora en coordenadas de sus huellas."""

from pathlib import Path

from cadgen import build123d as bd


OUTPUT = Path(__file__).resolve().parent
BOARD_BLACK = "#262932"
BOARD_BLUE = "#104989"
BOARD_RED = "#A92128"
PLASTIC = "#26272C"
SILVER = "#BCBFC8"
GOLD = "#C79A48"
TERMINAL_BLUE = "#164A96"


def style(shape, label, color):
    shape.label = label
    shape.color = bd.Color(color)
    return shape


def box(label, size, position, color):
    shape = bd.Box(*size, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    return style(shape.moved(bd.Location(position)), label, color)


def cylinder(label, radius, height, position, color):
    cylinder_shape = bd.Cylinder(radius, height, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    return style(cylinder_shape.moved(bd.Location(position)), label, color)


def laminate(name, center, size, color, *, radius=0.0, holes=()):
    """Keep the mechanical board profile and mounting holes in the model."""
    width, length = size
    if radius:
        sketch = bd.Pos(*center[:2]) * bd.RectangleRounded(width, length, radius)
        board = bd.Pos(0, 0, center[2]) * bd.extrude(sketch, amount=1.6)
    else:
        board = box(name, (width, length, 1.6), center, color)
    for x, y, diameter in holes:
        board -= cylinder("Mounting drill", diameter / 2, 2.0, (x, y, center[2] - 0.2), GOLD)
    return style(board, name, color)


def pin_row(label, x, y, count, *, vertical=True):
    length = 2.54 * (count - 1)
    dx, dy = (0, -1) if vertical else (1, 0)
    carrier_size = (2.45, length + 2.45, 2.5) if vertical else (length + 2.45, 2.45, 2.5)
    parts = [box(label, carrier_size, (x + dx * length / 2, y + dy * length / 2, 0), PLASTIC)]
    for index in range(count):
        position = (x + dx * 2.54 * index, y + dy * 2.54 * index)
        parts.append(box(f"{label} {index + 1}", (0.64, 0.64, 6.4), (*position, -1.7), GOLD))
    return parts


def usb_c(label, x, y, z):
    shell = box(label, (8.9, 7.2, 3.15), (x, y, z), SILVER)
    opening = box("USB opening", (7.25, 1.1, 1.8), (x, y - 3.45, z + 0.65), PLASTIC)
    return style(shell - opening, label, SILVER)


def esp32_devkit():
    parts = pin_row("Left header", 0, 0, 22) + pin_row("Right header", 22.86, 0, 22)
    parts += [
        laminate("DevKitC-1", (11.43, -29.97, 2.5), (25.4, 62.74), BOARD_BLACK, radius=0.5),
        box("ESP32-S3-WROOM-1 RF laminate", (18, 25.5, 0.8), (11.43, -5.6, 4.1), BOARD_BLACK),
        box("ESP32-S3-WROOM-1 shield", (17.45, 18.8, 2.0), (11.43, -8.8, 4.9), SILVER),
        box("USB UART bridge", (5, 5, 0.9), (11.43, -41.0, 4.1), PLASTIC),
        box("3.3 V regulator", (5.8, 3.7, 1.3), (11.43, -26.2, 4.1), PLASTIC),
        usb_c("USB UART", 4.8, -58.4, 4.1),
        usb_c("USB native", 18.1, -58.4, 4.1),
    ]
    for name, x in (("BOOT", 6.5), ("RESET", 16.3)):
        parts.append(box(name + " body", (4.0, 3.2, 1.25), (x, -47.1, 4.1), PLASTIC))
        parts.append(cylinder(name + " actuator", 1.0, 0.25, (x, -47.1, 5.35), SILVER))
    return bd.Compound(children=parts, label="ESP32-S3 DevKitC-1")


def tb6612():
    parts = pin_row("Motor header", 0, 0, 8) + pin_row("Control header", 15.24, 0, 8)
    parts += [
        laminate("SparkFun TB6612FNG v11", (7.62, -8.89, 2.5), (20.32, 20.32), BOARD_RED),
        box("TB6612FNG SSOP24", (7.6, 5.6, 1.4), (7.62, -10.16, 4.1), PLASTIC),
        box("10 uF", (3.5, 2.8, 1.7), (7.62, -2.54, 4.1), "#CAA665"),
    ]
    for index in range(12):
        for y in (-13.5, -6.82):
            parts.append(box("SSOP lead", (0.24, 1.25, 0.16), (4.045 + 0.65 * index, y, 4.1), SILVER))
    return bd.Compound(children=parts, label="TB6612FNG v11")


def lsm9ds1():
    holes = [(x, y, 2.5) for x in (-3.81, 24.13) for y in (0, 15.24)]
    parts = pin_row("Power and data header", 0, 0, 9, vertical=False)
    parts += [
        laminate("LSM9DS1 blue PCB", (10.16, 7.62, 2.5), (33.02, 20.32), BOARD_BLUE, radius=2.54, holes=holes),
        box("LSM9DS1 IC1", (3.1, 3.5, 1.0), (10.16, 7.62, 4.1), PLASTIC),
        cylinder("IC1 pin 1", 0.20, 0.02, (9.27, 8.62, 5.1), "#BDC2C7"),
        box("VIN regulator", (2.9, 1.65, 1.1), (-0.38, 6.604, 4.1), PLASTIC),
    ]
    for index in range(5):
        parts.append(cylinder("Auxiliary header pad", 0.78, 0.03, (5.08 + 2.54 * index, 15.24, 4.1), GOLD))
    return bd.Compound(children=parts, label="LSM9DS1 azul")


def screw_terminal(count=2, pitch=5.0):
    body_width = (count - 1) * pitch + (5.24 if count == 2 else 3.5)
    body = box("Terminal housing", (body_width, 8.04, 9.2), ((count - 1) * pitch / 2, 0.10, 0), TERMINAL_BLUE)
    parts = []
    for index in range(count):
        x = pitch * index
        body -= box("Wire entrance", (2.9, 2.2, 3.2), (x, -3.6, 2.1), TERMINAL_BLUE)
        parts.append(box("Wire clamp", (2.55, 1.0, 2.65), (x, -2.8, 2.38), SILVER))
        body -= cylinder("Screw recess", 1.55, 2.0, (x, 0.10, 7.7), TERMINAL_BLUE)
        screw = cylinder("Slotted screw", 1.28, 1.0, (x, 0.10, 7.7), SILVER)
        screw -= box("Screw slot", (2.8, 0.43, 0.4), (x, 0.10, 8.45), PLASTIC)
        parts.append(style(screw, "Slotted screw", SILVER))
        parts.append(box("Terminal lead", (0.85, 0.70, 3.1), (x, 0, -3.1), SILVER))
    return bd.Compound(children=[style(body, "Terminal housing", TERMINAL_BLUE), *parts], label="Screw terminal")


def ina228():
    holes = [(x, y, 3.3) for x in (-5.08, 15.24) for y in (1.27, 21.59)]
    parts = pin_row("Signal header", 0, 0, 5, vertical=False)
    parts.extend([
        laminate("Current sensor PCB", (5.08, 11.48, 2.5), (25.4, 25.4), BOARD_RED, radius=1.7, holes=holes),
        screw_terminal(3, 3.5).moved(bd.Location((1.58, 20.32, 4.1), (0, 0, 180))).moved(bd.Location((7, 0, 0))),
        box("INA228", (3, 3, 0.95), (5.08, 9.21, 4.1), PLASTIC),
        box("Shunt", (6.3, 3.2, 0.8), (5.08, 13.65, 4.1), "#4C4C51"),
    ])
    for x in (-2.86, 13.02):
        parts.append(box("Qwiic connector", (4.2, 5.0, 2.0), (x, 11.43, 4.1), "#E5E2D7"))
    return bd.Compound(children=parts, label="SparkFun INA228")


MODELS = {
    "ESP32_S3_DevKitC_44": esp32_devkit,
    "TB6612FNG_SparkFun_v11": tb6612,
    "LSM9DS1_Blue_33x20p32": lsm9ds1,
    "INA228_SparkFun_SEN31438": ina228,
    "TerminalBlock_MX126_2p_P5": screw_terminal,
}


if __name__ == "__main__":
    for filename, create in MODELS.items():
        shape = create()
        assert shape.is_valid and all(solid.volume > 0 for solid in shape.solids()), filename
        if not bd.export_step(shape, OUTPUT / f"{filename}.step"):
            raise RuntimeError(f"STEP export failed: {filename}")
