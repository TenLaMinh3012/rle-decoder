"""Fast run-length decoder v2: manual byte scan, no regex, bytes out."""
import sys


def decode(data: bytes) -> bytes:
    out = []
    i = 0
    n = len(data)
    while i < n:
        ch = data[i : i + 1]
        i += 1
        num = 0
        while i < n and 48 <= data[i] <= 57:
            num = num * 10 + data[i] - 48
            i += 1
        out.append(ch * num)
    return b"".join(out)


def main() -> None:
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read().strip()))


if __name__ == "__main__":
    main()
