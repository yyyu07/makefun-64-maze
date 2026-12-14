import os
import sys


def solve(data):
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + r]
        idx += r
        w = c + 2
        border = b"#" * w
        parts = [border]
        ap = parts.append
        for row in rows:
            ap(b"#" + row + b"#")
        ap(border)
        grid = bytearray(b"".join(parts))
        s = grid.find(83)  # 'S'
        e = grid.find(69)  # 'E'
        # Level-by-level BFS; visited cells are overwritten with '#'.
        grid[s] = 35
        frontier = [s]
        dist = 0
        ans = -1
        while frontier:
            dist += 1
            nxt = []
            nap = nxt.append
            for p in frontier:
                q = p - w
                if grid[q] != 35:
                    if q == e:
                        ans = dist
                        frontier = None
                        break
                    grid[q] = 35
                    nap(q)
                q = p + w
                if grid[q] != 35:
                    if q == e:
                        ans = dist
                        frontier = None
                        break
                    grid[q] = 35
                    nap(q)
                q = p - 1
                if grid[q] != 35:
                    if q == e:
                        ans = dist
                        frontier = None
                        break
                    grid[q] = 35
                    nap(q)
                q = p + 1
                if grid[q] != 35:
                    if q == e:
                        ans = dist
                        frontier = None
                        break
                    grid[q] = 35
                    nap(q)
            else:
                frontier = nxt
                continue
            break
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
