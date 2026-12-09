import os
import sys
from heapq import heappush, heappop


def solve(data):
    vals = data.split()
    n = int(vals[0])
    m = int(vals[1])
    q = int(vals[2])
    qs = list(map(int, vals[3 + 3 * m:3 + 3 * m + 2 * q]))
    S = qs[0::2]
    T = qs[1::2]
    if m == 0:
        return "\n".join(["0" if a == b else "-1" for a, b in zip(S, T)]) + "\n"

    # group targets by source
    groups = {}
    for a, b in zip(S, T):
        g = groups.get(a)
        if g is None:
            groups[a] = {b}
        else:
            g.add(b)

    e = list(map(int, vals[3:3 + 3 * m]))
    adj = [[] for _ in range(n)]
    for u, v, w in zip(e[0::3], e[1::3], e[2::3]):
        if u != v:
            adj[u].append((v, (w << 15) | v))

    INF = 1 << 120
    best = [INF] * n
    ans = {}
    for s, tg in groups.items():
        remaining = len(tg)
        touched = [s]
        best[s] = s
        heap = [s]
        res = {}
        while heap:
            k = heappop(heap)
            u = k & 32767
            if k != best[u]:
                continue
            if u in tg:
                res[u] = k >> 15
                remaining -= 1
                if not remaining:
                    break
            base = k - u
            for v, wv in adj[u]:
                nk = base + wv
                if nk < best[v]:
                    best[v] = nk
                    touched.append(v)
                    heappush(heap, nk)
        for v in touched:
            best[v] = INF
        for t in tg:
            ans[(s, t)] = res.get(t, -1)

    return "\n".join([str(ans[p]) for p in zip(S, T)]) + "\n"


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        stem = names[0][:-3]
        with open("/input/" + names[0], "rb") as f:
            data = f.read()
        out = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + stem + ".out", "w") as f:
            f.write(out)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
