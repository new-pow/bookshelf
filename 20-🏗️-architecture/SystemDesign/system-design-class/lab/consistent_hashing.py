"""
3.5 일관된 해싱 실험 (Redis 불필요, 파이썬 표준 라이브러리만 사용)

실행: python3 consistent_hashing.py

실행 전에 먼저 예측해 보세요.
  Q1. 노드 4개 -> 5개로 늘리면, mod N 방식에서 키의 몇 %가 이동할까?
  Q2. 해시 링 방식에서는 몇 %가 이동할까? (이론값 K/N)
  Q3. 가상 노드 수를 1 -> 100으로 늘리면 노드별 키 분포 편차는 어떻게 변할까?
"""
import bisect
import hashlib
import statistics

KEYS = [f"user:{i}" for i in range(100_000)]


def h(s: str) -> int:
    return int(hashlib.md5(s.encode()).hexdigest(), 16)


# ---------- 방식 1: hash(key) % N ----------
def mod_n(nodes):
    return {k: nodes[h(k) % len(nodes)] for k in KEYS}


# ---------- 방식 2: 해시 링 (+ 가상 노드) ----------
class Ring:
    def __init__(self, nodes, vnodes=1):
        self.ring = sorted((h(f"{n}#{v}"), n) for n in nodes for v in range(vnodes))
        self.points = [p for p, _ in self.ring]

    def get(self, key):
        i = bisect.bisect(self.points, h(key)) % len(self.ring)
        return self.ring[i][1]


def ring_assign(nodes, vnodes):
    r = Ring(nodes, vnodes)
    return {k: r.get(k) for k in KEYS}


def moved_ratio(a, b):
    return sum(a[k] != b[k] for k in KEYS) / len(KEYS)


def spread(assign, nodes):
    counts = [sum(1 for v in assign.values() if v == n) for n in nodes]
    return counts, statistics.pstdev(counts) / statistics.mean(counts)


before = ["A", "B", "C", "D"]
after = before + ["E"]

print("=== 노드 추가 시 이동한 키 비율 (4 -> 5) ===")
print(f"mod N            : {moved_ratio(mod_n(before), mod_n(after)):.1%}")
for v in (1, 10, 100):
    print(f"해시 링 vnode={v:<4}: {moved_ratio(ring_assign(before, v), ring_assign(after, v)):.1%}")
print(f"(이론값 K/N      : {1/len(after):.1%})")

print("\n=== 노드별 키 분포 (노드 5개) — 변동계수가 작을수록 고르게 분산 ===")
for v in (1, 10, 100):
    counts, cv = spread(ring_assign(after, v), after)
    print(f"vnode={v:<4} 분포={counts}  변동계수={cv:.2f}")
