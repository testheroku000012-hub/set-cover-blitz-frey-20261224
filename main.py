import os
import sys
sys.setrecursionlimit(10000)


def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty
    seen = set()
    ms = []
    union = 0
    for m in masks:
        if m and m not in seen:
            seen.add(m)
            ms.append(m)
            union |= m
    if union != full:
        return -1
    # drop dominated subsets (subset of another), largest first
    ms.sort(key=int.bit_count, reverse=True)
    keep = []
    for m in ms:
        dominated = False
        for k in keep:
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            keep.append(m)
    ms = keep
    if ms[0] == full:
        return 1
    # element -> covering subset indices; neighborhood mask per element
    elem_sets = [[] for _ in range(U)]
    for i, m in enumerate(ms):
        mm = m
        while mm:
            b = mm & -mm
            elem_sets[b.bit_length() - 1].append(i)
            mm ^= b
    neigh = [0] * U
    for e in range(U):
        n = 0
        for i in elem_sets[e]:
            n |= ms[i]
        neigh[e] = n
    maxsz = ms[0].bit_count()
    # prefix sums of subset sizes, largest first: left subsets can cover
    # at most pref[left] new elements, a sharper cap than left * maxsz
    pref = [0]
    for m in ms:
        pref.append(pref[-1] + m.bit_count())

    # greedy upper bound
    unc = full
    ub = 0
    while unc:
        best = 0
        bestc = -1
        for m in ms:
            c = (m & unc).bit_count()
            if c > bestc:
                bestc = c
                best = m
        unc &= ~best
        ub += 1

    def packing_lb(unc, cap=99):
        cnt = 0
        u = unc
        while u:
            b = u & -u
            cnt += 1
            if cnt > cap:
                return cnt
            u &= ~neigh[b.bit_length() - 1]
        return cnt

    lb = packing_lb(full)
    ceil_lb = -(-U // maxsz)
    if ceil_lb > lb:
        lb = ceil_lb
    if lb >= ub:
        return ub

    # IDA* decision search: can `unc` be covered with `left` subsets?
    # Branch on the uncovered element with fewest covering subsets.
    failed = {}

    def dfs(unc, left):
        if not unc:
            return True
        if left == 0:
            return False
        prev = failed.get(unc)
        if prev is not None and prev >= left:
            return False
        # lower bounds: even the largest `left` subsets together must
        # be able to cover what is left uncovered
        if pref[left if left < len(pref) else -1] < unc.bit_count():
            failed[unc] = left
            return False
        if packing_lb(unc, left) > left:
            failed[unc] = left
            return False
        # pick rarest uncovered element
        best_e = -1
        best_n = 999
        u = unc
        while u:
            b = u & -u
            e = b.bit_length() - 1
            n = len(elem_sets[e])
            if n < best_n:
                best_n = n
                best_e = e
                if n == 1:
                    break
            u ^= b
        # try covering subsets, most new coverage first
        for i in elem_sets[best_e]:
            if dfs(unc & ~ms[i], left - 1):
                return True
        if failed.get(unc, -1) < left:
            failed[unc] = left
        return False

    k = ub - 1
    while k >= lb and dfs(full, k):
        k -= 1
    return k + 1


def main():
    inp = None
    if os.path.isdir("/input"):
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                inp = os.path.join("/input", name)
                break
    if inp:
        data = open(inp, "rb").read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    pos = 0
    T = nums[pos]
    pos += 1
    out = []
    for _ in range(T):
        U = nums[pos]
        M = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(M):
            k = nums[pos]
            pos += 1
            m = 0
            for _ in range(k):
                m |= 1 << nums[pos]
                pos += 1
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    text = "\n".join(out) + "\n"
    if inp:
        base = os.path.basename(inp)[:-3]
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", base + ".out"), "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
