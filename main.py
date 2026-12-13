import os

def solve(grid, w, start, goal):
    g = bytearray(grid)
    g[start] = 1
    g[goal] = 2
    fa = [start]
    fb = [goal]
    da = db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nxt = []
            ap = nxt.append
            for i in fa:
                j = i - w
                m = g[j]
                if m == 46:
                    g[j] = 1
                    ap(j)
                elif m == 2:
                    return da + db
                j = i + w
                m = g[j]
                if m == 46:
                    g[j] = 1
                    ap(j)
                elif m == 2:
                    return da + db
                j = i - 1
                m = g[j]
                if m == 46:
                    g[j] = 1
                    ap(j)
                elif m == 2:
                    return da + db
                j = i + 1
                m = g[j]
                if m == 46:
                    g[j] = 1
                    ap(j)
                elif m == 2:
                    return da + db
            fa = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for i in fb:
                j = i - w
                m = g[j]
                if m == 46:
                    g[j] = 2
                    ap(j)
                elif m == 1:
                    return da + db
                j = i + w
                m = g[j]
                if m == 46:
                    g[j] = 2
                    ap(j)
                elif m == 1:
                    return da + db
                j = i - 1
                m = g[j]
                if m == 46:
                    g[j] = 2
                    ap(j)
                elif m == 1:
                    return da + db
                j = i + 1
                m = g[j]
                if m == 46:
                    g[j] = 2
                    ap(j)
                elif m == 1:
                    return da + db
            fb = nxt
    return -1

def main():
    name = os.listdir("/input")[0]
    data = open("/input/" + name, "rb").read()
    if data[:3] == b"\xef\xbb\xbf":
        data = data[3:]
    tok = data.split()
    t = int(tok[0])
    p = 1
    out = []
    for _ in range(t):
        r = int(tok[p])
        c = int(tok[p + 1])
        p += 2
        w = c + 2
        border = b"#" * w
        rows = [border]
        for i in range(r):
            rows.append(b"#" + tok[p + i] + b"#")
        rows.append(border)
        p += r
        grid = b"".join(rows)
        out.append(str(solve(grid, w, grid.find(83), grid.find(69))))
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out))
        f.write("\n")

main()
