import sys
import math
from array import array

INF = float("inf")
def name(s):
    if s <= n:
        return f"P{s}"
    else:
        return f"D{s - n}"
def nextStop(state):
    status = [state // pw[i] % 3 for i in range(n)]
    inBag = status.count(1)
    picks = [
        i + 1
        for i in range(n)
        if status[i] == 0 and inBag < sizeOfbag
    ]
    drops = [
        n + 1 + i
        for i in range(n)
        if status[i] == 1
    ]
    return picks + drops

def Opt(state, cur):
    if state == DONE:
        return dist[cur][0]
    key = state * n + ((cur - 1) % n if cur else 0)
    if dp_table_[key] >= 0:
        return dp_table_[key]
    best = INF
    for s in nextStop(state):
        nxt = state + pw[(s - 1) % n]
        best = min(
            best,
            dist[cur][s] + Opt(nxt, s)
        )
    dp_table_[key] = best
    return best

def Routes(state, cur, soFar, path):
    if state == DONE:
        routes.append(path)
        return
    for s in nextStop(state):
        nxt = state + pw[(s - 1) % n]
        total = soFar + dist[cur][s]
        if abs(total + Opt(nxt, s) - optDist) <= 1e-9:
            Routes(
                nxt,
                s,
                total,
                path + [s]
            )
if __name__ == "__main__":

    inp = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    data = list(map(int, inp.read().split()))
    n, sizeOfbag = data[0], data[1]
    pts = [(data[2], data[3])] + [None] * (2 * n)
    for i in range(1, n + 1):
        px, py, dx, dy = data[4 * i:4 * i + 4]
        pts[i] = (px, py)
        pts[n + i] = (dx, dy)
    dist = [
        [
            math.hypot(a[0] - b[0], a[1] - b[1])
            for b in pts
        ]
        for a in pts
    ]
    pw = [3 ** i for i in range(n + 1)]
    DONE = pw[n] - 1
    dp_table_ = array("d", [-1.0]) * (pw[n] * n)
    optDist = Opt(0, 0)
    if optDist == INF:
        print("Solution not exist")
    else:
        routes = []
        Routes(0, 0, 0.0, [])
        print("Number of Optimal Routes:", len(routes))
        for k, r in enumerate(routes, 1):
            print(
                f"Route {k}: H -> "
                + " -> ".join(name(s) for s in r)
                + " -> H"
            )
        print(f"Total Distance: {optDist:.2f}")