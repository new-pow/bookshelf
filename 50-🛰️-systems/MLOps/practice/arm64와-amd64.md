---
tags: [cpu, architecture, docker, container, kubernetes]
---

# arm64와 amd64: 컨테이너 이미지가 CPU를 가리는 이유
> 『ML옵스와 머신러닝 엔지니어링』 3장 실습 중 정리. 맥(애플 실리콘)에서 빌드한 이미지가 회사 서버에서 `exec format error`로 죽는 이유를 이해하려고 만든 노트.
> 함께 보기: [맥에서 컨테이너 실습할 때 VM(colima)이 필요한 이유](./맥에서-컨테이너-실습-환경.md)

## 한 줄 요약
- arm64와 amd64는 **CPU의 명령어 체계(아키텍처)** 이름이다. 둘은 기계어가 완전히 다르다.
- 컨테이너 이미지는 **특정 OS + 특정 CPU용 기계어**를 담고 있어서, 아키텍처가 다른 노드에서는 실행되지 않는다.
- 애플 실리콘 맥은 arm64, 대부분의 회사 서버는 amd64다. 실무에서 가장 흔하게 걸리는 함정이 이 차이다.

## CPU 아키텍처란
CPU는 정해진 기계어 명령만 알아듣는다. 어떤 명령이 있고 각 명령을 어떤 비트 배열로 쓰는지 정한 규칙이 **명령어 집합(ISA)**, 곧 아키텍처다. 계열이 다르면 같은 "더하기"도 기계어가 다르다.

## 이름 정리
같은 것을 도구마다 다르게 부른다.

| 아키텍처 | 다른 이름 | 누가 이렇게 부르나 |
| --- | --- | --- |
| **arm64** | aarch64 | Docker·Go는 `arm64`, 리눅스 커널·colima는 `aarch64` |
| **amd64** | x86_64, x64 | Docker·Debian은 `amd64`, 리눅스는 `x86_64`, Windows는 `x64` |

- **64**는 레지스터(한 번에 다루는 데이터) 크기가 64비트라는 뜻이다. 32비트 시절의 4GB 메모리 한계가 없다.
- **Intel CPU도 amd64다.** 이름은 x86의 64비트 확장을 처음 만든 회사(AMD)에서 왔다.

## amd64라는 이름의 유래
| 시기 | 일 |
| --- | --- |
| 1978 | Intel 8086. x86 계열의 시작 |
| 1985 | Intel 386. 32비트 x86(i386) |
| 2000년대 초 | Intel은 x86과 호환되지 않는 새 64비트 아키텍처(Itanium, IA-64)를 밀었지만 실패 |
| 2003 | AMD가 x86을 그대로 64비트로 확장 → **AMD64**. 기존 32비트 프로그램이 그대로 돌아 시장을 잡음 |
| 이후 | Intel도 같은 방식을 채택(EM64T → Intel 64) |

## 둘을 비교하면
| | amd64 (x86_64) | arm64 (aarch64) |
| --- | --- | --- |
| 설계 사상 | CISC: 복잡하고 많은 명령 | RISC: 단순한 명령을 빠르게 |
| 강점 | 오랜 호환성, 넓은 생태계 | 전력 대비 성능 |
| 대표 CPU | Intel Xeon·Core, AMD EPYC·Ryzen | Apple M 시리즈, AWS Graviton, 스마트폰 |
| 주로 쓰는 곳 | **대부분의 서버**, 클라우드 기본 인스턴스, Windows PC, 2020년 이전 Intel 맥 | 애플 실리콘 맥, 모바일, 늘어나는 클라우드 arm 인스턴스 |

- 클라우드에서도 arm 인스턴스(Graviton 등)가 싸고 효율이 좋아서 늘고 있다. 그래도 회사 쿠버네티스 노드는 아직 amd64인 경우가 많다.

## 왜 컨테이너 이미지에서 중요한가
```
이미지 = 리눅스용 + arm64 기계어로 된 python3·C 확장 모듈 + main.py
          └ OS          └ CPU                                └ 텍스트라 상관없음
```
- `main.py` 같은 스크립트는 텍스트라 아키텍처를 가리지 않는다.
- 하지만 그걸 실행하는 `python3`, 그리고 numpy·uvloop·httptools 같은 **C 확장 모듈**은 특정 CPU용 기계어로 컴파일돼 있다.
- 실습 빌드 로그에서도 pip가 아키텍처에 맞는 wheel을 골랐다.
  ```
  httptools-0.9.0-cp311-cp311-manylinux2014_aarch64...whl
                 └ Python 3.11   └ 리눅스(manylinux)  └ arm64
  ```
- 그래서 arm64 이미지를 amd64 노드에서 실행하면 CPU가 명령을 해석하지 못해 `exec format error`로 죽는다.

> 백엔드로 치면: Java 바이트코드는 JVM이 CPU에 맞게 번역해 줘서 아키텍처를 신경 쓸 일이 없었다. 컨테이너 이미지는 번역이 끝난 기계어를 담고 있어서 처음부터 대상 CPU에 맞춰 빌드해야 한다. GraalVM native-image를 OS·CPU별로 따로 빌드하는 것과 같다.

## 맥에서 빌드하면 무엇이 나오나
맥에서 `docker build`를 해도 빌드는 colima VM 안의 **리눅스** 엔진이 한다. 그래서 OS는 이미 리눅스다. 챙길 것은 CPU다.

| 무엇으로 | 결과물 | 어디서 돌아가나 |
| --- | --- | --- |
| 맥 `.venv` + `uvicorn` | 맥용(Mach-O) 실행 | 내 맥에서만 |
| `docker build .` | **linux/arm64 이미지** | colima, kind, arm 서버(Graviton 등) |
| `docker build --platform linux/amd64 .` | linux/amd64 이미지 | 대부분의 회사 서버, 클라우드 x86 노드 |
| `docker buildx build --platform linux/amd64,linux/arm64 .` | 멀티 아키텍처 이미지 | 노드가 자기 아키텍처에 맞는 걸 골라 받음 |

- arm 맥에서 amd64로 빌드하면 **에뮬레이션**(QEMU나 Rosetta)을 거치므로 느리다. Rosetta 2는 맥에서 Intel용 앱을 돌릴 때 amd64 기계어를 arm64로 번역해 주는 바로 그 도구다.
- `python:3.12-slim` 같은 공식 이미지가 맥에서도 서버에서도 그냥 받아지는 건, 하나의 태그 아래 아키텍처별 이미지를 묶어 둔 **멀티 아키텍처 이미지(manifest list)**이기 때문이다.

## 확인 명령
```bash
uname -m                                                     # 내 맥: arm64
colima list                                                  # VM: aarch64
docker image inspect hello-joker:v1 --format '{{.Os}}/{{.Architecture}}'   # linux/arm64
docker manifest inspect python:3.12-slim | grep architecture # 공식 이미지가 지원하는 아키텍처들
kubectl get nodes -L kubernetes.io/arch                      # 클러스터 노드의 아키텍처
```

## 토론거리
- ==? 회사 클러스터 노드가 amd64와 arm64 혼합이면, 멀티 아키텍처 이미지가 아닐 때 스케줄러가 아키텍처를 보고 파드를 배치해 주나, 아니면 nodeSelector·affinity를 직접 걸어야 하나?==
- ==? 맥에서 `--platform linux/amd64`로 에뮬레이션 빌드한 이미지는, 빌드가 느린 것 말고 런타임 동작이 네이티브 빌드와 달라질 수 있나? CI에서 amd64 러너로 빌드하는 것과 무엇이 다른가?==
- ==? arm 인스턴스가 싸고 효율이 좋다면, 서버를 arm64로 옮길 때 막히는 건 주로 무엇인가? (네이티브 의존성, 베이스 이미지, 사내 도구)==
