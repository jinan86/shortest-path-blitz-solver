"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out
(stdin/stdout are not used).

Input: first line N M Q, then M lines "u v w" (directed edge u -> v with
non-negative integer weight w), then Q lines "s t" (query). For each query
the answer is the exact minimum total weight from s to t, or -1 when t is
unreachable; s == t answers 0. Weights are exact integers (answers can
pass 2**53), so no floats are used anywhere.

Method: Dijkstra with a binary heap (heapq), once per distinct query
source, stopping as soon as every target asked from that source is
settled. Queries sharing a source reuse the one search; repeated query
pairs are answered from the same result. Distances live in one list that
is reset only over the nodes a search touched, so sources on tiny
components cost almost nothing.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = os.environ.get("MF_INPUT_DIR", "/input")
    out_dir = os.environ.get("MF_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise SystemExit("no .in file in " + in_dir)
    in_path = os.path.join(in_dir, in_name)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source, then by target (repeated pairs share one slot).
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    touched = []
    push = heappush
    pop = heappop

    for s, tgt in by_src.items():
        # s == t answers 0 without any search.
        same = tgt.pop(s, None)
        if same is not None:
            for qi in same:
                ans[qi] = 0
        if not tgt:
            continue
        # A source with no outgoing edge reaches nothing else.
        if not adj[s]:
            continue
        targets = set(tgt)
        remaining = len(targets)
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                targets.discard(u)
                for qi in tgt[u]:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for x in touched:
            dist[x] = INF
        touched.clear()

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
