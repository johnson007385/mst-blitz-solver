# Kruskal Flash — Minimum Spanning Tree Blitz solver
# Reads the graph from /input/<id>.in, writes the exact MST total
# (or -1 when disconnected) to /output/<id>.out.
# Python 3.13, stdlib only, fully deterministic.
#
# Speed notes: edges are packed into single ints (weight << 32 |
# vertex << 16 | vertex) so the sort is one fast C-level int sort
# instead of a tuple sort; union-find uses path halving + union by
# size, inlined, with an early stop once n-1 tree edges are taken.
# Packing is safe for n < 65536 (the rules cap n at 50,000); larger
# inputs fall back to a plain tuple sort.

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    n = next(nums)
    m = next(nums)

    parent = list(range(n))
    size = [1] * n
    p = parent
    s = size

    total = 0
    taken = 0
    need = n - 1

    if n < 65536:
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(nums, nums, nums)]
        edges.sort()
        for e in edges:
            w = e >> 32
            u = (e >> 16) & 0xFFFF
            v = e & 0xFFFF
            # Find root of u with path halving.
            while p[u] != u:
                p[u] = p[p[u]]
                u = p[u]
            ru = u
            # Find root of v with path halving.
            while p[v] != v:
                p[v] = p[p[v]]
                v = p[v]
            if ru != v:
                # Union by size.
                if s[ru] < s[v]:
                    ru, v = v, ru
                p[v] = ru
                s[ru] += s[v]
                total += w
                taken += 1
                if taken == need:
                    break
    else:
        edges = [(w, u, v) for u, v, w in zip(nums, nums, nums)]
        edges.sort()
        for w, u, v in edges:
            while p[u] != u:
                p[u] = p[p[u]]
                u = p[u]
            ru = u
            while p[v] != v:
                p[v] = p[p[v]]
                v = p[v]
            if ru != v:
                if s[ru] < s[v]:
                    ru, v = v, ru
                p[v] = ru
                s[ru] += s[v]
                total += w
                taken += 1
                if taken == need:
                    break

    ans = total if taken == need else -1

    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out, "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
