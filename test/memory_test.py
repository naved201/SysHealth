import sys
import requests

AGENTS = ["http://localhost:8000", "http://localhost:8002"]

def main(mb=300, seconds=25):
    for a in AGENTS:
        r = requests.post(f"{a}/test/memory", params={"mb": mb, "seconds": seconds}, timeout=10)
        print(a, r.status_code, r.text)

if __name__ == "__main__":
    mb = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    secs = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    main(mb, secs)
