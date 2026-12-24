"""Fast run-length decoder: a3b2c1 -> aaabbc, read from stdin."""
import re
import sys

PAIR = re.compile(r"([a-z])(\d+)")


def decode(data: str) -> str:
    return "".join(ch * int(num) for ch, num in PAIR.findall(data))


def main() -> None:
    data = sys.stdin.buffer.read().decode().strip()
    sys.stdout.write(decode(data))


if __name__ == "__main__":
    main()
