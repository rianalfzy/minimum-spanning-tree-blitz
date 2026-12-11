import os


def solve(data):
    it = map(int, data.split())
    n = next(it)
    next(it)
    if n == 1:
        return 0
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        ru = (e >> 16) & 65535
        rv = e & 65535
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
