import os

TT = bytes(48 if i == 35 else 49 for i in range(256))

def solve_bitboard(grid, w, start, goal):
    n = len(grid)
    open_mask = int(grid.translate(TT), 2)
    fa = 1 << (n - 1 - start)
    fb = 1 << (n - 1 - goal)
    va = fa
    vb = fb
    da = db = 0
    step = 0
    while fa and fb:
        step += 1
        if step & 1 == 0 and fa.bit_count() > fb.bit_count():
            fa, fb = fb, fa
            va, vb = vb, va
            da, db = db, da
        fa = ((fa << 1) | (fa >> 1) | (fa << w) | (fa >> w)) & open_mask & ~va
        da += 1
        if fa & vb:
            return da + db
        va |= fa
        if not fa:
            break
        fa = ((fa << 1) | (fa >> 1) | (fa << w) | (fa >> w)) & open_mask & ~va
        da += 1
        if fa & vb:
            return da + db
        va |= fa
    return -1

def solve_list(grid, w, start, goal):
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
                for j in (i - w, i + w, i - 1, i + 1):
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
                for j in (i - w, i + w, i - 1, i + 1):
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
        start = grid.find(83)
        goal = grid.find(69)
        if grid.count(35) * 100 > len(grid) * 35:
            ans = solve_list(grid, w, start, goal)
        else:
            ans = solve_bitboard(grid, w, start, goal)
        out.append(str(ans))
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out))
        f.write("\n")

main()
