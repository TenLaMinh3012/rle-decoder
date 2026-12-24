"""Fast run-length decoder: a3b2c1 -> aaabbc."""
import sys, re
def main() -> None:
    data = sys.stdin.read().strip()
    out = []
    for ch, num in re.findall(r"([a-z])(\d+)", data):
        out.append(ch * int(num))
    sys.stdout.write("".join(out))
if __name__ == "__main__":
    main()

# Revised: tightened wording/logic after a second read.
