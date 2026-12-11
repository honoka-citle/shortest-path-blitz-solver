#!/usr/bin/env python3
"""Shortest Path Blitz: exact directed shortest paths, one Dijkstra per source.

Reads the single case file /input/<id>.in and writes /output/<id>.out,
one answer per query: the least total weight from s to t, or -1 when t is
unreachable from s. Weights are non-negative integers up to 10^12 and
answers are exact Python ints, so paths past 2^53 stay precise.

The work is shaped by the test bounds (reach at most 160,000 summed over
the distinct query sources): parse once with map(int, split), build the
adjacency once, group queries by source, and run a binary-heap Dijkstra
per distinct source that stops as soon as every target asked from that
source is settled. Distance and visited state live in two flat lists
reused across sources via a generation stamp, so a test with hundreds of
sources pays no O(N) re-initialisation per source.
"""

import os
from heapq import heappop, heappush
from os import listdir, makedirs, path


def solve(data):
    """Return the answer file's bytes for one case's input bytes."""
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    ans = [-1] * q
    qbase = 3 + 3 * m

    if m == 0:
        # No edges: only the trivial s == t queries are reachable.
        for i in range(q):
            j = qbase + 2 * i
            if nums[j] == nums[j + 1]:
                ans[i] = 0
        return ("\n".join(map(str, ans)) + "\n").encode()

    # Adjacency, built once. Self-loops can never shorten a path with
    # non-negative weights, so they are dropped here; parallel edges are
    # all kept and Dijkstra simply takes the lightest relaxation.
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if u != v:
            adj[u].append((v, w))

    # Group queries by source so each distinct source costs one search.
    # s == t is answered on the spot and never enters a target set.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[i] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(t, i)]
            else:
                lst.append((t, i))

    # dist/seen are shared across sources; seen[v] == mark means dist[v]
    # holds this source's current best distance to v. is_target uses the
    # same stamp trick so the per-settled-node "was that the last target?"
    # check is a list index rather than a set lookup, and no set is
    # allocated per source.
    dist = [0] * n
    seen = [0] * n
    is_target = [0] * n
    mark = 0
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        mark += 1
        left = 0
        for t, _ in targets:
            if is_target[t] != mark:
                is_target[t] = mark
                left += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue  # stale heap entry, u already settled cheaper
            if is_target[u] == mark:
                left -= 1
                if left == 0:
                    break  # every target from s is settled
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, i in targets:
            if seen[t] == mark:
                ans[i] = dist[t]

    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    # The grader mounts one case at /input/<id>.in and reads
    # /output/<id>.out. The env overrides exist only so the same program
    # can be pointed at scratch directories for local testing.
    in_dir = os.environ.get("SP_INPUT_DIR", "/input")
    out_dir = os.environ.get("SP_OUTPUT_DIR", "/output")
    name = None
    for fn in listdir(in_dir):
        if fn.endswith(".in"):
            name = fn
            break
    if name is None:
        name = listdir(in_dir)[0]
    with open(path.join(in_dir, name), "rb") as f:
        data = f.read()
    out = solve(data)
    makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(path.join(out_dir, out_name), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
