import os


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return "-1"
    n = nums[0]
    if n <= 1:
        return "0"
    # Build (weight, u, v) triples; loops can never join a tree, drop them early.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = [(w, u, v) for u, v, w in zip(us, vs, ws) if u != v]
    if len(edges) < n - 1:
        return "-1"
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    par = parent
    siz = size
    total = 0
    picked = 0
    need = n - 1
    for w, u, v in edges:
        # find u with path halving
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue
        if siz[ru] < siz[rv]:
            ru, rv = rv, ru
        par[rv] = ru
        siz[ru] += siz[rv]
        total += w
        picked += 1
        if picked == need:
            return str(total)
    return "-1"


def main():
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    answer = solve_bytes(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(answer + "\n")


if __name__ == "__main__":
    main()
