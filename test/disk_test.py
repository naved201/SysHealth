import os
import time
import argparse

def write_file(path: str, mb: int):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    block = b"\0" * (1024 * 1024)  # 1MB
    with open(path, "wb") as f:
        for _ in range(mb):
            f.write(block)
        f.flush()
        os.fsync(f.fileno())

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dir", default="/tmp/syshealth_disk_test", help="Where to write the test file")
    p.add_argument("--mb", type=int, default=300, help="How many MB to write")
    p.add_argument("--seconds", type=int, default=120, help="How long to keep the file before deleting")
    args = p.parse_args()

    if args.mb <= 0:
        raise SystemExit("mb must be > 0")

    test_path = os.path.join(args.dir, "disk_fill.bin")
    print(f"[disk_load] Writing {args.mb}MB to {test_path}")
    write_file(test_path, args.mb)

    print(f"[disk_load] Holding for {args.seconds}s, then cleaning up")
    time.sleep(args.seconds)

    try:
        os.remove(test_path)
        # remove dir if empty
        try:
            os.rmdir(args.dir)
        except OSError:
            pass
        print("[disk_load] Cleaned up")
    except FileNotFoundError:
        print("[disk_load] File already gone")