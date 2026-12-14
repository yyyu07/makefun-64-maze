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
        # Level-by-level BFS on one queue list with a level boundary index;
        # visited cells are overwritten with '#', so no separate visited set.
        grid[s] = 35
        queue = [s]
        qap = queue.append
        head = 0
        dist = 0
        ans = -1
        g = grid
        while head < len(queue):
            dist += 1
            level_end = len(queue)
            while head < level_end:
                p = queue[head]
                head += 1
                q = p - w
                if g[q] != 35:
                    if q == e:
                        ans = dist
                        head = len(queue)
                        break
                    g[q] = 35
                    qap(q)
                q = p + w
                if g[q] != 35:
                    if q == e:
                        ans = dist
                        head = len(queue)
                        break
                    g[q] = 35
                    qap(q)
                q = p - 1
                if g[q] != 35:
                    if q == e:
                        ans = dist
                        head = len(queue)
                        break
                    g[q] = 35
                    qap(q)
                q = p + 1
                if g[q] != 35:
                    if q == e:
                        ans = dist
                        head = len(queue)
                        break
                    g[q] = 35
                    qap(q)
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
