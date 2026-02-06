import sys
import time
import requests

AGENTS = ["http://localhost:8000", "http://localhost:8002"]

def main(seconds=20):
    for a in AGENTS:
        r = requests.post(
            f"{a}/test/cpu",
            params={"seconds": seconds},
            timeout=seconds + 10,  # give it time to finish
        )
    print(a, r.status_code, r.text)

if __name__ == "__main__":
    secs = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    main(secs)