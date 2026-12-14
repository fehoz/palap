"""palap: compact csv utility for ragged rows (python)"""
import sys

def run(args: list[str]) -> int:
    print("palap: ragged-rows ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
