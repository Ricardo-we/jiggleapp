import pyautogui
import random
import time
from datetime import datetime, timedelta

# =========================
# CONFIGURACIÓN DEFAULT
# =========================

MIN_WAIT = 20
MAX_WAIT = 40

MAX_OFFSET = 50

MIN_DURATION = 0.2
MAX_DURATION = 1.0

RUN_HOURS = 8

pyautogui.FAILSAFE = True


def safe_position(x, y):
    """Evita mover el mouse fuera de pantalla."""

    screen_width, screen_height = pyautogui.size()

    x = max(0, min(x, screen_width - 1))
    y = max(0, min(y, screen_height - 1))

    return x, y


def natural_move(max_offset, min_duration, max_duration):
    """Movimiento natural del mouse."""

    current_x, current_y = pyautogui.position()

    offset_x = random.randint(-max_offset, max_offset)
    offset_y = random.randint(-max_offset, max_offset)

    target_x = current_x + offset_x
    target_y = current_y + offset_y

    target_x, target_y = safe_position(target_x, target_y)

    duration = random.uniform(min_duration, max_duration)

    pyautogui.moveTo(
        target_x,
        target_y,
        duration=duration,
        tween=pyautogui.easeInOutQuad
    )

    # Micro movimiento ocasional
    if random.random() > 0.6:
        pyautogui.moveRel(
            random.randint(-5, 5),
            random.randint(-5, 5),
            duration=random.uniform(0.1, 0.3)
        )


def random_activity():
    """Actividad adicional aleatoria."""

    action = random.choice([
        "none",
        "none",
        "scroll",
        "key"
    ])

    if action == "scroll":
        pyautogui.scroll(random.randint(-3, 3))

    elif action == "key":
        pyautogui.press("shift")


def main():
    print("=== Jiggle App ===")

    run_hours = float(
        input("¿Cuántas horas quieres ejecutar? (default 8): ") or 8
    )

    min_wait = int(
        input("¿Tiempo mínimo entre movimientos? (default 20): ") or 20
    )

    max_wait = int(
        input("¿Tiempo máximo entre movimientos? (default 40): ") or 40
    )

    max_offset = int(
        input("¿Distancia máxima del movimiento? (default 50): ") or 50
    )

    end_time = time.time() + (run_hours * 3600)

    stop_time = datetime.now() + timedelta(hours=run_hours)

    print(f"\nScript iniciado.")
    print(f"Finaliza a las {stop_time.strftime('%H:%M:%S')}")
    print("Mover mouse a esquina superior izquierda para detener.\n")

    while time.time() < end_time:

        natural_move(
            max_offset=max_offset,
            min_duration=MIN_DURATION,
            max_duration=MAX_DURATION
        )

        random_activity()

        wait_time = random.randint(min_wait, max_wait)

        print(f"[{datetime.now().strftime('%H:%M:%S')}] "
              f"Actividad realizada | Esperando {wait_time}s")

        time.sleep(wait_time)

    print("\nTiempo completado.")
    print("Script finalizado.")


if __name__ == "__main__":
    main()