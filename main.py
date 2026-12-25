"""Run-length decoder: /input/*.in -> /output/*.out, byte scan."""
import os


def decode(data: bytes) -> bytes:
    out = []
    i = 0
    n = len(data)
    while i < n and data[i] != 10:
        ch = data[i : i + 1]
        i += 1
        num = 0
        while i < n and 48 <= data[i] <= 57:
            num = num * 10 + data[i] - 48
            i += 1
        out.append(ch * num)
    return b"".join(out) + b"\n"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
                fh.write(decode(data))


if __name__ == "__main__":
    main()
