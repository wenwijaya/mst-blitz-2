#!/usr/bin/env python3
"""Minimum spanning tree solver for make.fun's MST Blitz bounty.

Reads one graph from /input/<id>.in and writes the exact total weight of
its minimum spanning tree (or -1 when the graph is disconnected) to
/output/<id>.out. The directories come from MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR, defaulting to /input and /output.

Method: Kruskal's algorithm. Every edge is packed into a single integer,
(weight << 32) | (u << 16) | (v), so one sort orders the edges by weight
first, then by endpoint. A union-find with path halving and union by size
then takes edges in that order, stopping as soon as n - 1 edges are taken.
Weights stay exact Python integers throughout: they reach 2**62 - 1 and
the answer can pass 2**63, so no float is ever involved.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3]

    with open(in_path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    # Pack the edges, dropping loops (u == v), which no spanning tree uses.
    edges = []
    append = edges.append
    for i in range(2, 2 + 3 * m, 3):
        u = nums[i]
        v = nums[i + 1]
        if u != v:
            append((nums[i + 2] << 32) | (u << 16) | v)
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
