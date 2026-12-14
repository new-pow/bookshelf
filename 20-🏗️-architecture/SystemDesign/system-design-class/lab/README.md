# 3장 실습 환경

```bash
docker compose up -d                       # Redis 8 + RedisInsight
docker exec -it lab-redis redis-cli        # CLI 접속
open http://localhost:5540                 # GUI (호스트: redis, 포트: 6379)

python3 consistent_hashing.py              # 3.5 일관된 해싱 (Redis 불필요)
./hll_vs_set.sh 100000                     # 3.8 HLL vs SET

docker compose down                        # 정리
```

- `redis:8` 이미지를 쓰는 이유: Redis 8부터 Bloom / Cuckoo / Count-Min Sketch / Top-K가 기본 포함. 7.x에서는 `BF.ADD`가 unknown command.
- 설치 없이 해보려면: https://redis.io/try/sandbox/ (BF/CMS 지원 여부는 직접 확인)
- 블룸 필터 시각화: https://samwho.dev/bloom-filters/
