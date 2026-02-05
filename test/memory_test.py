import time
import argparse

def allocate_mb(mb: int):
    # Allocate in chunks to avoid one huge alloc
    chunk = 5 * 1024 * 1024  # 5MB
    total = mb * 1024 * 1024
    blocks = []
    allocated = 0
    while allocated < total:
        blocks.append(bytearray(chunk))
        allocated += chunk
    return blocks

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mb", type=int, default=300, help="How many MB to allocate (bounded by your RAM)")
    p.add_argument("--seconds", type=int, default=120, help="How long to hold memory")
    args = p.parse_args()

    if args.mb <= 0:
        raise SystemExit("mb must be > 0")

    print(f"[memory_load] Allocating ~{args.mb}MB and holding for {args.seconds}s")
    blocks = allocate_mb(args.mb)

    # Touch memory periodically so it stays “hot”
    end = time.time() + args.seconds
    i = 0
    while time.time() < end:
        blocks[i % len(blocks)][0] = (blocks[i % len(blocks)][0] + 1) % 256
        i += 1
        time.sleep(0.01)

    print("[memory_load] Releasing memory")
    del blocks
    print("[memory_load] Done")