#!/usr/bin/env python3
"""Jump consistent hash — Google's fast bucket assignment."""
import sys

def jump_hash(key, num_buckets):
    b, j = -1, 0
    while j < num_buckets:
        b = j
        key = ((key * 2862933555777941757) + 1) & 0xFFFFFFFFFFFFFFFF
        j = int((b + 1) * (1 << 31) / ((key >> 33) + 1))
    return b

def str_hash(s):
    h = 0
    for c in s:
        h = (h * 31 + ord(c)) & 0xFFFFFFFFFFFFFFFF
    return h

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    from collections import Counter
    dist = Counter()
    for i in range(10000):
        bucket = jump_hash(str_hash(f"key-{i}"), n)
        dist[bucket] += 1
    print(f"Jump hash distribution ({n} buckets, 10000 keys):")
    for b in range(n):
        c = dist.get(b, 0)
        print(f"  bucket {b}: {c} ({c/100:.1f}%)")
