import pyautogui
import random
import time
import math
from datetime import datetime, timedelta

# =========================
# CONFIGURACIÓN
# =========================

# Tiempo mínimo y máximo entre movimientos (segundos)
MIN_WAIT = 20
MAX_WAIT = 90

# Distancia máxima de movimiento del mouse
MAX_OFFSET = 100

# Duración mínima y máxima del movimiento
MIN_DURATION = 0.3
MAX_DURATION = 1.5

# Tiempo total de ejecución (horas)
RUN_HOURS = 8

# Fail-safe:
# mover el mouse a la esquina superior izquierda detiene el script
pyautogui.FAILSAFE = True


def natural_move():
    """Mueve el mouse de forma más humana."""

    current_x, current_y = pyautogui.position()

    # Movimiento aleatorio pequeño
    offset_x = random.randint(-MAX_OFFSET, MAX_OFFSET)
    offset_y = random.randint(-MAX_OFFSET, MAX_OFFSET)

    target_x = current_x + offset_x
    target_y = current_y + offset_y

    duration = random.uniform(MIN_DURATION, MAX_DURATION)

    # Movimiento suave
    pyautogui.moveTo(
        target_x,
        target_y,
        duration=duration,
        tween=pyautogui.easeInOutQuad
    )

    # A veces hace un micro movimiento adicional
    if random.random() > 0.6:
        pyautogui.moveRel(
            random.randint(-10, 10),
            random.randint(-10, 10),
            duration=random.uniform(0.1, 0.4)
        )


def main():
    print("Bienvenido a Jiggle APp")
    RUN_HOURS = float(input("¿Cuántas horas quieres que el script se ejecute? (default 8): ") or 8)
    MIN_WAIT = int(input("¿Tiempo mínimo entre movimientos en segundos? (default 20): ") or 20)
    MAX_WAIT = int(input("¿Tiempo máximo entre movimientos en segundos? (default 30): ") or 30)
    MAX_OFFSET = int(input("¿Distancia máxima de movimiento del mouse? (default 50): ") or 50)

    end_time = time.time() + (RUN_HOURS * 3600)

    stop_time = datetime.now() + timedelta(hours=RUN_HOURS)
    print(f"Script iniciado. Se detendrá a las {stop_time.strftime('%H:%M:%S')}.")
    print("Mueve el mouse a la esquina superior izquierda para detenerlo.")

    while time.time() < end_time:
        natural_move()

        wait_time = random.randint(MIN_WAIT, MAX_WAIT)

        print(f"Mouse movido. Esperando {wait_time} segundos...")
        time.sleep(wait_time)

    print("Tiempo completado. Script finalizado.")


if __name__ == "__main__":
    main()