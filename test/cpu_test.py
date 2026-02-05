import time
import argparse
import math

def burn_cpu(seconds: int, duty: float):
    """
    duty=1.0 => max CPU usage
    duty=0.5 => ~50% duty cycle (busy half, sleep half)
    """
    end = time.time() + seconds
    busy_slice = 0.05  # 50ms slices
    while time.time() < end:
        slice_end = time.time() + busy_slice * duty
        # Busy loop
        x = 0.0
        while time.time() < slice_end:
            x = math.sqrt((x + 1.2345) * 1.000001)
        # Sleep remainder
        sleep_for = busy_slice * (1.0 - duty)
        if sleep_for > 0:
            time.sleep(sleep_for)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=int, default=120, help="How long to run")
    p.add_argument("--duty", type=float, default=1.0, help="0.0 to 1.0 approximate load")
    args = p.parse_args()

    duty = max(0.0, min(1.0, args.duty))
    print(f"[cpu_load] Running for {args.seconds}s at duty={duty}")
    burn_cpu(args.seconds, duty)
    print("[cpu_load] Done")