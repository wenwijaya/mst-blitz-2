import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise SystemExit("no .in file in input dir")

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]

    # Edges as (weight, u, v) triples so the builtin sort orders by weight.
    # Loops can never join a spanning tree; dropping them shrinks the sort.
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3) if nums[i] != nums[i + 1]]
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined so the hot loop avoids calls.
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
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    os.makedirs(out_dir, exist_ok=True)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
