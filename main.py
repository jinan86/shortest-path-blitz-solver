#!/usr/bin/env python3
"""Single-source shortest path queries.

Reads one case from /input/<id>.in (or a path given on the command line)
and writes answers to /output/<id>.out. stdin/stdout are not used.

Input format:
    N M Q
    M lines: u v w   (directed edge u -> v with weight w, 0 <= w <= 10^12)
    Q lines: s t     (query)

Output: one line per query, the exact minimum total weight from s to t
as a decimal integer, or -1 when unreachable; s == t gives 0.

Method: Dijkstra with a binary heap (heapq), run once per distinct
source, stopping as soon as every target asked from that source is
settled. Repeated (s, t) pairs are answered from a small cache.
All arithmetic is exact integer arithmetic (no floats). Parsing reads
the whole file at once and splits on whitespace.
Standard library only, no network.
"""

import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if len(nums) < 3:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    # Validate: the file must carry exactly 3 + 3M + 2Q integers.
    expected = 3 + 3 * m + 2 * q
    if len(nums) < expected:
        raise ValueError(
            "truncated input: expected %d integers, got %d" % (expected, len(nums))
        )
    if n < 0 or m < 0 or q < 0:
        raise ValueError("negative N, M or Q")

    adj = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("edge endpoint out of range: %d -> %d" % (u, v))
        if w < 0:
            raise ValueError("negative edge weight: %d" % w)
        adj[u].append((v, w))

    # Group query indices by source, then by target.
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [qi]}
        else:
            slot = per_src.get(t)
            if slot is None:
                per_src[t] = [qi]
            else:
                slot.append(qi)

    answers = [-1] * q

    for s, targets in by_source.items():
        same = targets.pop(s, None)
        if same is not None:
            for qi in same:
                answers[qi] = 0
        if not targets:
            continue
        if not adj[s]:
            continue
        wanted = set(targets)
        left = len(wanted)
        dist = {s: 0}
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist.get(u, INF):
                continue
            if u in wanted:
                wanted.discard(u)
                for qi in targets[u]:
                    answers[qi] = d
                left -= 1
                if left == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, INF):
                    dist[v] = nd
                    heappush(heap, (nd, v))

    return "\n".join(str(a) for a in answers) + ("\n" if answers else "")


def resolve_paths(argv):
    """Return (input_path, output_path) for this invocation."""
    if len(argv) >= 3:
        return argv[1], argv[2]
    if len(argv) == 2:
        arg = argv[1]
        if arg.endswith(".in") or os.path.sep in arg:
            return arg, None
        return os.path.join("/input", arg + ".in"), os.path.join("/output", arg + ".out")
    case = os.environ.get("CASE_ID") or os.environ.get("CASE") or ""
    if case:
        return os.path.join("/input", case + ".in"), os.path.join("/output", case + ".out")
    return "/input/case.in", "/output/case.out"


def main(argv):
    in_path, out_path = resolve_paths(argv)
    if out_path is None:
        out_path = os.path.splitext(in_path)[0] + ".out"
    with open(in_path, "rb") as f:
        data = f.read()
    result = solve(data)
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(result)


if __name__ == "__main__":
    main(sys.argv)
