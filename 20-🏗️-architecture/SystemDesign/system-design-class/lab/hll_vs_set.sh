#!/usr/bin/env bash
# 3.8 HyperLogLog vs SET 비교 실험
# 사용법: docker compose up -d 후  ./hll_vs_set.sh [개수, 기본 100000]
set -euo pipefail
N=${1:-100000}
CLI="docker exec -i lab-redis redis-cli"

$CLI DEL users:set users:hll >/dev/null
# 1,000개씩 묶어서 SADD / PFADD
seq 1 "$N" | awk '{printf "user:%d ", $1} NR%1000==0 {print ""} END {print ""}' | while read -r batch; do
  [ -z "$batch" ] && continue
  echo "SADD users:set $batch"
  echo "PFADD users:hll $batch"
done | $CLI >/dev/null

SET_CNT=$($CLI SCARD users:set)
HLL_CNT=$($CLI PFCOUNT users:hll)
SET_MEM=$($CLI MEMORY USAGE users:set)
HLL_MEM=$($CLI MEMORY USAGE users:hll)

echo "실제 개수      : $N"
echo "SET  SCARD     : $SET_CNT   / memory: $SET_MEM bytes"
echo "HLL  PFCOUNT   : $HLL_CNT   / memory: $HLL_MEM bytes"
awk -v a="$HLL_CNT" -v b="$N" -v s="$SET_MEM" -v h="$HLL_MEM" \
  'BEGIN{printf "HLL 오차율     : %.2f%%\n메모리 비율    : SET이 HLL의 %.0f배\n", (a-b)/b*100, s/h}'
