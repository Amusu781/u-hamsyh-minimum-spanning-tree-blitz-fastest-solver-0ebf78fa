import os


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        out = "0\n"
    elif m < n - 1:
        out = "-1\n"
    else:
        # Pack each edge into one int so the sort compares plain ints:
        # key = w << 34 | u << 17 | v (n <= 50000 < 2**17, so u, v fit).
        # Loops (u == v) can never join the tree, so drop them here.
        keys = [(w << 34) | (u << 17) | v
                for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
                if u != v]
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            u = (k >> 17) & 131071
            v = k & 131071
            # Iterative find with path halving; no recursion.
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
                total += k >> 34
                taken += 1
                if taken == need:
                    break
        out = (str(total) + "\n") if taken == need else "-1\n"
    out_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_id + ".out", "w") as f:
        f.write(out)


main()
