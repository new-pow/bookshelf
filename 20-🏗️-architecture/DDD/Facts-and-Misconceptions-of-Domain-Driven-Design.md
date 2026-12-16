---
tags: [architecture]
---

# 🤔 도메인 주도 설계의 사실과 오해
- 일시 : 2024. 9.
- 조용호 개발자 강의

## part1. DDD와 객체지향이 어떤 차이가 있는가
- 객체지향
	- 작은 목표를 구현하는 것
	- 코드 배치를 결정하는 것
- DDD
	- 크다
	- 조직적인 이슈까지 감.

### 도메인 주도 설계의 핵심
- 도메인 주도 설계는 복잡한 도메인을 다뤄야 하는 소프트웨어 프로젝트에 박차를 가하는 것을 목표로 삼는 사고 방식이자 우선순위의 모음이다.
- 도메인 Domain 이란?
	- 사용자가 프로그램을 사용하는 주제 영역
	- 어디까지 구현할 것인가? 범위 자르기
- 모델 이란?
	- 대상의 단순화
	- 수준 자르기
	- 왜 모델을 만들어야하는가? 여러 사람이랑 같이 눈높이view를 맞추기 위하여
- 도메인 모델 domain model
	- 사용자가 프로그램을 사용하는 주제 영역 안에서 당면한 문제를 해결하는 것과 관련된 측면을 추상화하고 중요하지 않은 세부사항은 생략한다.
	- DDD맥락에서 도메인 모델은 코드와 같다고 생각하면 된다.
- 모델 주도 설계 model-driven design
	- 모델과 핵심 설계는 서로 영향을 주며 반복을 통해 구체화된다
- 유비쿼터스 언어 ubiquitous language
	- 모델은 모든 팀 구성원들이 사용하는 언어의 중추
- 원래 DDD의 본질...
```mermaid
flowchart LR
    team["전체 팀<br/>Domain Expert + Developer"]
    lang(("유비쿼터스 언어"))
    know{{"지식 탐구"}}
    model["도메인 모델"]
    code["코드"]
    team -- "유비쿼터스 언어를 함께 만들고<br/>커뮤니케이션에 이용" --> lang
    team --> know -- "함께 도메인 모델을 창조" --> model
    model <-- "도메인 모델의 용어" --> lang
    model <-- "반복" --> code
    code <--> lang
```
- 이렇게 하는 이유?
	- 이상적인 무엇인가를 만드는 것 X
	- 유지보수에 용이하기 위해서
		- 수정할 코드를 잘 찾는다 -> 사업에서 말하는 용어그대로 코드를 찾을 수 있다.
		- 사이드 이펙트가 적게 간다
		- 『도메인 주도 설계』 파트 1. 동작하는 도메인 모델 만들기
			- 1장. 지식 탐구 (Crunching Knowledge) → 지식 탐구
			- 2장. 의사소통과 언어 사용 → 유비쿼터스 언어
			- 3장. 모델과 구현의 연계 → 모델 주도 설계
- 따라서 어떤 언어나 어떤 프로그래밍 패러다임을 전제하지 않습니다.
	- 그러나 DDD가 등장했던 2003년 상황에서는...
		- 객체지향, 애자일이 굉장히 떠오르고 있었다. -> 도메인 주도 설계의 개념적 바탕이 되었다.

### 객체지향 설계에서 도메인 주도 설계로
- 객체가 흥해진 이유?
	- GUI 때문
		- UI에서는 객체지향이다.
		- 상태가 있고, 메시지를 준다.
- 웹의 부상
	- 브라우저 성능이 떨어지자 애플리케이션 태어로 객체의 도메인 로직을 넘긴다.

```mermaid
flowchart LR
    client["클라이언트 티어<br/>(브라우저)"] <--> app["애플리케이션 티어<br/>대부분의 도메인 로직이 이쪽으로 이동"] <--> db[("데이터베이스 티어")]
```

- 분산 객체 기술의 유행
	- EJB 컨테이너
	- 침투적인 아키텍처
		- 컨테이너의 기술 적인 지원을 받기 위해 EJB가 강요하는 인터페이스나 추상클래스 상속해야함
		- 비판 : 관심사 분리가 안된다. 서로 다른 이유로 바뀌는 것들을 뭉쳐놓으므로 변경가능성이 2배. 고려해야할 문제도 2배가 된다.
- POJO
	- plan old java object
	- 인프라에 의존성을 없애는 것.
	- spring 이 관심사를 분리할 수 있도록 도와줄게 :)
- 90년대에 기술에 대한 주목도가 컸기 때문에 이런 논의가 진행되었다.
- 도메인 주도 설계 출간
	- 기술적인 것을 제외하고 사고방식으로 나온 것이 DDD
- 분산 객체 기술의 문제점
	- 표현적 차이
		- 도메인에 대한 멘탈 모델과 소프트웨어 내부에 표현도니 도메인 개념 사이의 거리
		- 모델 주도 설계
	- 침투적인 기술로 인한 커뮤니케이션의 복잡성
		- 
	- 유비쿼터스 언어

## 모델주도설계의 빌딩 블록
### 도메인 로직의 격리
- 도메인 주도 설계의 전제 조건은 도메인 구현을 격리하는 것
- 레이어 아키텍처는 예시

### 모델 주도 설계의 빌딩 블록
- 구현 가능한 도메인 모델을 구성하는 요소들의 목록
- 가이드라인 빌딩블록
- 각 구성 요소에는 구현과 관련된 다양한 가정 내포
- 모델과 구현에 관한 의사 결정을 내리기 위해 필요한 용어 제공
- 도메인을 표현하기 위한 빌딩 블록
	- association
	- entity
	- value object
	- service
	- module
- 생명 주기를 관리하기 위한 빌딩 블록
	- aggregate
	- repository
	- factory
- 구현에 대한 가이드를 제공해서 복잡도를 낮추는 것
- 불변식 invariant
	- 항상 true여야 되는 식
	- 데이터 중심의 관점으로는 이 불변식이 깨질 수 있다.
	- -> aggregate 로 해결할 수 있음
### aggregate
- 불변식 (도메인의 룰)에 따름
- 트랜잭션의 단위
	- aggregate 단위로 트랜잭션 처리하면 됨.
- 저장 단위
- 『도메인 주도 설계』 파트 2. 모델 주도 설계의 빌딩 블록
	- 4장. 도메인의 격리 → 레이어 아키텍처
	- 5장. 소프트웨어에서 표현되는 모델 → 연관관계, 엔티티, 값 객체, 서비스, 모듈
	- 6장. 도메인 객체의 생명주기 → 애그리게이트, 리파지토리, 팩토리
	- 7장. 언어 사용: 확장 예제

### 참고자료
- 엔터프라이즈 애플리케이션 아키텍처 패턴
	- 도메인 모델 (패턴)
	- 트랜잭션 스크립트
	- 액티브 레코드 등의 용어 참고하기 좋음
- 트랜잭션 스크립트
	- 도메인 레이어
	- 메서드 하나에 스크립트 작성
	- 스크립트가 트랜잭션 단위로 작성됨. (트랜잭션 시작 - 로직 - 업데이트 - 트랜잭션 종료)
```mermaid
timeline
    title 도메인 주도 설계와 사건들 (기술)
    1998 : EJB 1.0
    2000 : POJO
    2001 : EJB 2.0 : Hibernate 1.0
    2002 : 『J2EE Design and Development』 : 『엔터프라이즈 애플리케이션 아키텍처 패턴』 : 『Agile Software Development』
    2003 : 『도메인 주도 설계』 (에릭 에반스)
    2004 : Spring Framework 1.0
    2006 : EJB 3.0
```

## 애자일과 도메인 주도 설계
- 애자일에서의 핵심
	- 코드레벨에서는 **리팩토링**
- 리팩터링
	- 소프트웨어의 겉보기 동작은 그대로 유지한 채 코드를 이해하고 수정하기 쉽도록 내부 구조를 변경하는 기법
- 모델 주도 설계 Model driven design
	- 도메인 모델 변경 -> 코드 변경
- 도메인 주도 설계의 핵심은 도메인 모델의 리팩터링

```mermaid
flowchart LR
    m1["모델"] -- "리팩터링" --> m2["모델 + 새로 발견한 개념"] -- "리팩터링" --> m3["모델 + 개념 + 개념"]
```
- 완벽한 도메인을 처음부터 만들지 말자.
	- 점점 개선
```mermaid
timeline
    title 도메인 주도 설계와 사건들 (애자일)
    1997 : JUnit 1.0
    1998 : 『Extreme Programming Explained』
    1999 : 『Refactoring』
    2001 : 애자일 선언
    2002 : 『Test-Driven Development』 : 『Agile Software Development』
    2003 : 『도메인 주도 설계』 (에릭 에반스)
```

## 전략적 설계
- 개발과 정치가 만나는 곳
- 시스템에서 도메인 모델은 여러개여야 한다.
- 응집도가 낮은 코드
	- SRP
	- 여러 사람이 함께 고치는 경우
- 코드 중복?
	- 나는 것이 나쁘지 않을 수 있음
	- 데이터 중복, 코드 중복은 조직의 사이즈가 커지면 어쩔수 없을 수 있음.
- 바운디드 컨텍스트
	- 특정한 도메인 모델이 적용되는 범위
	- 같은 바운디드 컨텍스트 안에서 도메인 모델의 통합성을 유지
	- 서로 다른 바운디드 컨텍스트 사이에서는 통합성에 신경쓰지 않는다.
	- DDD에서 바운디드 컨텍스트는 논리적으로 나눈다.
- 컨텍스트 맵 context map
	- 컨텍스트 사이의 관계와 모델 변환 방식 정의
- 바운디드 컨텍스트는 조직 관리와 설계가 만나는 곳
- 전략적 디스틸레이션
	- 서브 도메인의 우선순위 매기기
	- 리소스를 어떻게 결정할 것인가?
	- 코어 서브 도메인 > 제네릭 서브 도메인(타사와 비슷하게 해도됨, 기성 소프트웨어, 주니어 개발자 배정 등) > 지원 서브도메인(외주, 개발자 성장을 위한 기회)
	- 코어 서브 도메인은 바뀔 수도 있다.
- 
- 에릭 에반스가 꼽은 핵심 파트는 3·4부
	- 파트 3. 더 심층적인 통찰력을 향한 리팩터링
		- 8장. 도약 (Breakthrough)
		- 9장. 암시적인 개념을 명확하게 → 리팩터링
		- 10장. 유연한 설계 → 리팩터링
		- 11장. 분석 패턴의 적용
		- 12장. 모델과 디자인 패턴의 연결
		- 13장. 더 심층적인 통찰력을 향한 리팩터링
	- 파트 4. 전략적 설계
		- 14장. 모델의 무결성 유지 → 바운디드 컨텍스트, 컨텍스트 맵
		- 15장. 디스틸레이션 (Distillation) → 핵심 도메인, 일반 하위 도메인, 지원 도메인
		- 16장. 대규모 구조 (Large-Scale Structure)
		- 17장. 전략의 종합

## 도메인 주도 설계 그 후
- 전략적 패턴
	- 문제 공간
	- 솔루션 공간
- 전술적 패턴
- **참고**
	- 도메인 주도 설계 구현 by 반 버논

| 구분 | 장 |
|---|---|
| | 1장 DDD를 시작하며 |
| 전략적 패턴 | 2장 도메인, 서브도메인, 바운디드 컨텍스트 / 3장 컨텍스트 맵 |
| | 4장 아키텍처 |
| 전술적 패턴 | 5장 엔티티 / 6장 값 객체 / 7장 서비스 / 8장 도메인 이벤트 |
| 전술적 패턴 | 9장 모듈 / 10장 애그리게이트 / 11장 팩토리 / 12장 리파지토리 / 13장 바운디드 컨텍스트 통합 / 14장 애플리케이션 |

- 문제공간 = 도메인
- 솔루션 공간 = 바운디드 컨텍스트
- 어떻게 DDD를 구현하면 되는데?
	- 지금의 DDD책에서 많이 다루는 내용
	- domain event
	- 다시 도메인 이벤트 domain event...
	- -> DDD reference 참고
- 이벤트 소싱 event sourcing
	- 이벤트 스토어에 모두 다남김
	- 재생하면 애그리케이트
	- event sourcing 책
	- command 모델이 필수여야함.
- 하나의 모델을 두 개의 모델로 분리 CQRS
```mermaid
flowchart TB
    subgraph query["조회를 위한 쿼리 모델 (Query Model)"]
        abcd["ABCD<br/>query"]
    end
    subgraph command["변경을 위한 명령 모델 (Command Model)"]
        a["A<br/>command"] --> b["B<br/>command"]
        a --> c["C<br/>command"]
        a --> d["D<br/>command"]
    end
```

- MSA의 유행
	- 2012
	- 시스템을 각서비스로 나눠서 물리적으로 연동되도록 함.
	- 배포를 따로 나눔.
	- 데이터베이스 분리해야함.
	- 객체의 집합을 나눔.
- 헥사고날 아키텍처의 재조명
	- 2005
	- 연동이 많아지며, 다른 시스템에서 사용자처럼 기능을 요청하게 됨.
	- 대칭적으로 설계하여야 함
	- 유지보수를 잘 하는 것이 목적
- 도메인 주도 설계의 재조명
	- 바운디드 컨텍스트의 개념이 뜨면서 재조명됨
- 구현관점에서 DDD를 보려면 추천 도서
	- 『도메인 주도 설계 패턴, 원칙, 실천방법』 (스콧 밀렛, 2015): 지금의 DDD 관점을 잘 반영한 책
- 『도메인 주도 설계 패턴, 원칙, 실천방법』 목차
	- 파트 1. 도메인 주도 설계의 원칙과 실천방법 (1~10장): 문제 도메인 증류, 핵심 도메인 집중, 모델 주도 설계, 바운디드 컨텍스트, 컨텍스트 맵, 애플리케이션 아키텍처
	- 파트 2. 전략적 패턴: 바운디드 컨텍스트 사이의 통신 (11~13장): 메시징 통합, HTTP를 이용하는 RPC와 REST 통합
	- 파트 3. 전술적 패턴: 효과적인 도메인 모델 만들기 (14~22장): 값 객체, 엔티티, 도메인 서비스, 도메인 이벤트, 애그리게이트, 팩토리, 리파지토리, 이벤트 소싱
	- 파트 4. 효과적인 애플리케이션을 위한 디자인 패턴 (23~26장): UI 아키텍처, CQRS, 명령(애플리케이션 서비스), 쿼리(도메인 리포팅)

```mermaid
timeline
    title 도메인 주도 설계와 사건들 (2003 이후)
    2003 : 『도메인 주도 설계』 (에릭 에반스)
    2004 : Spring Framework 1.0
    2005 : 헥사고날 아키텍처
    2006 : EJB 3.0
    2008 : 어니언 아키텍처 : 이벤트 소싱
    2010 : CQRS
    2012 : 마이크로서비스 아키텍처
    2013 : 『도메인 주도 설계 구현』 (반 버논)
    2014 : 『Domain-Driven Design Reference』
    2015 : 『도메인 주도 설계 패턴, 원칙, 실천방법』
    2017 : 『클린 아키텍처』
```

---
## 질의 응답
- 논리적으로 나누는 것을 어떻게 구현하는가?
	- 패키지를 피처 기반으로 나눠야한다.
	- 멀티모듈로 나누면 최소한 디펜던시는 전제할 수 있다는 뜻.
	- 만약 이것이 계속 안되면 물리적으로 뜯게됨.
- 서버와 앱이 모델을 다르게 가져가도 되는가?
	- DDD 는 조회용이 아님. 수정의 영역이 아님.
- 바운디드 컨텍스트 네이밍이 어려운 경우가 있다.
	- 기본적으로 사람들이 쓰는 용어와 통일하는 것이 좋다.
- msa를 나눌 때 바운디드 컨텍스트로 나뉘는지?
	- 나누는 기준을 이상적으로 잘 나눠가질 수 있는지?
	- 이상적으로 나누는 것이 굉장히 어려움.
	- 조직 팀의 역할을 따라가게 됨.
- DDD는 도메인에 대한 학습을 전제로 한다.
- 개발이 다른 팀의 용어를 가져오는 것은 자연스럽다.
	- 기획의 변경을 빨리 반영하는 것이 개발자들의 일임.
	- 리팩토링을 빨리하기 위해 노력하자.
- 유비쿼터스 랭귀지
	- 자주 쓰는 언어라는 뜻임.
	- 서로의 언어를 쓰자
	- 협업을 자주 하는 상황일 때.
	- 언어를 굳이 정의하지 않아도... 그때그때 통일하자.
	- 실제로는 커뮤니케이션, 협업에 대한 이야기임.
- 도메인의 그루핑
	- 사업적인 관점에서 그루핑이 중요할 수 있으나
	- 리프 도메인이 더 의미있지 않나?
- 컨텍스트 매핑
	- 산출물이라고 생각할 것인가?
	- 팀간의 협업에 대해서 컨텍스트맵이 정해진다면 이것이 전사적인 차원에서 갈것인가? 이건 선택의 문제
	- 현실적으로 팀간의 약속을 하는 것이 나을듯.

---
## Part2. DDD에서의 기능 구현
- 기능 요구사항과 불변식을 Aggregate로 구현한다.

## Entity 와 Value object
### Entity
- 식별이 필요할 경우
- ID가 있음

### Value object
- 값자체가 중요한 경우

### Data
- 불완전함에도 데이터를 만들 수 있다.
- data -> entity | vo

### 불변객체로 만드는 이유
- 프로그램을 이해하기 쉬움

### 값객체로 복잡성 낮추기
- 엔티티의 복잡성을 낮추기 위한 방법
- 값객체를 사용할 경우
	- entity가 짧아지고 간결해진다.
	- entity의 코드를 읽을 때 일부 불변객체 안으로 들어가므로 어디까지 변화하게 될지 예측이 편해진다.
- 리팩토링하며 자연스럽게 값객체가 나온다.
	- 이름을 짓는 것이 매우 중요 -> 그래야 내부에서 어떤 것을 하는지 알기 휘움

## 연관관계와 애그리게이트
- DDD에서는 기능 요구사항은 책임 주도 설계로 구현
- 책임 주도 설계 RDD
	- 기능 요구사항
- 계약에 의한 설계 DBC
	- 불변식
		- 언제나 일관되게 유지되어야 하는 비즈니스 규칙
		- 불변식은 트랜잭션 일관성 Transactional Consistency와 관련
- DDD 에서의 기능 구현
	- 기능 요구사항과 불변식을 애그리게이트로 구현

### 애그리게이트 Aggregate
- 문제는 모델에 경계가 정의되어 있지 않다는 데 있다.
- 모델 내의 참조에 대한 캡슐화를 추상화시킬 필요가 있다.
- DDD에서 애그리게이트 경계는 요구사항을 분석하여 잘 찾아야 합니다. (어렵...)
- Root 캡슐화의 경계 boundary
	- 이는 entity이다.

### 전역 식별성 & 지역 식별성
- 외부에서 접근 가능한 것은 전역 식별 유니크성을 가져야함.
- 지역 식별성은 애그리게이트 내부에서만 식별성을 가지면 됨.

### 설계의 목적
- 유지보수에 용이해야함.
- 뭔가 바뀌었을 때 해당 부분만 테스트하면 전체에 문제가 없어야함.

### 결합도를 낮추고 싶은 이유
- A가 바뀔 때 B를 바꾸고 싶지 않아함.
- 애그리게이트 내부의 경우, 어차피 같이 바뀌어야 하기 때문에 이 내부에서 결합도, 의존성을 굳이 끊을 필요는 없다. 어차피 같이 바뀌니까.
- 물론, 애그리게이트 외부와는 끊어줘야함.

### 경계를 어떻게 잡는가?
- 불변식을 기준으로 애그리게이트 경계 정의

## 리포지토리
- 애그리게이트를 저장하거나 조회하는 단위
- DDD에서 말하는 리포지토리
	- 메모리에 한꺼번에 이 객체가 모두 다 있다고 착각을 불러 일으키는 객체를 만들 것.
	- 데이터 저장소에 데이터를 추가하고 데이터 저장소에서 제거하는 연산을 캡슐화 하게 하라.
- 애그리게이트 단위로 리포지토리 추가
- 리포지토리를 이해하기 위해서는 연관관계의 개념과 활용 방법 이해 필요
- 초반에는 이 경계를 미리 잡기 힘들 수 있음.
	- 도메인이 어느정도 안정된 다음에 이 범주를 정의하는 것이 필요하다.
- 불변식의 경계를 찾는 것은 원래 어려움.
	- 초반부터 이에 대해 집착할 필요는 없다.

## 연관관계
- A객체가 있으면 이를 통해서 B 객체에 접근할 수 있음.
	- 탐색 가능하다.
- 연관관계 단순화하기
	- 탐색 방향 부여 (양방향 / **단방향**)
	- 한정자를 추가하여 다중성 줄이기
	- 중요하지 않은 연관관계 삭제
- 불필요한 연관관계 제거하기
	- lazy loading을 위해서 연관관계를 갖는다고 하면 이를 제거하는 것이 좋다.
	- DDD의 aggregate는 수정 관계이다. 조회와 이를 섞으면 더 복잡해진다.
		- 이게 너무 복잡해지면 CQRS로 가야함.

### 연관관계를 맺는 방식
- 강한 결합도
	- 직접 참조하고 있음.
- 약한 결합도
	- ID를 참조하고 있음.
	- repository
		- 연관관계를 구현하는 용도로도 사용함.
	- aggregate 사이에는 ID를 넣고 repository 를 통해가져옴.
```mermaid
flowchart LR
    subgraph strong["강한 결합: 객체를 직접 참조"]
        a1["애그리게이트 A"] --> b1["애그리게이트 B"]
    end
    subgraph weak["약한 결합: ID로 참조"]
        a2["애그리게이트 A<br/>bId"] -. "repository로 조회" .-> b2["애그리게이트 B"]
    end
```

## Aggregate
- 루트 entity는 전역 식별성을 가지며 궁극적으로 불변식을 검사할 책임이 있다.
- 경계 안의 Entity는 지역식별성을 지닌다. 이러한 지역식별성은 해당 Aggregate안에서만 유니크하면된다.
- aggregate의 경계 밖에서는 루트 entity를 제외한 aggregate 내부 구성 요소를 참조할 수 없다.
- 데이터베이스 질의를 이용하면 aggregate 루트만을 직접적으로 획득할 수 있다.
- 삭제 연산 시 aggregate의 경계안의 모든 요소를 한번에 제거해야 한다.
- aggregate 경계 안의 어떤 객체를 변경하더라도 전체 aggregate의 불변식은 모두 충족되어야 한다.
- 질의응답
	- aggregate 내 외부를 유지하는 방법이 있나?
		- 코드상으로 표현할 것. 외부는 무조건 id를 참조
	- JPA를 기준으로 aggregate를 끊는 방법?
		- DB에는 FK가 있을 수 있으나, 코드 상으로는 FK를 안갖게 할 수 있음.
	- 뎁스와 애그리게이트 경계
		- 애그리게이트 변경 단위는 작을 수록 좋지만 만약 영향을 받는다면 뎁스에 연연할 필요는 없다.
		- 중요한 것은 도메인 룰이 어떻게 되는가가 가장 중요하다.
	- UI를 Aggregate의 경계로 봐서는 안된다.
		- DDD는 command에만 해당된다.
	- 이벤트 소싱
		- 이벤트를 모두 저장해둠. 이벤트를 모두 쌓아서 도메인을 만듬.
		- 이는 조회쪽에서 절대 사용할 수 없음.

## 애그리게이트 경계 정하기
- 기능 구현과 불변식을 함께 고려해서 경계를 정한다.

```mermaid
flowchart LR
    subgraph agg["애그리게이트 경계: 기능 요구사항 + 불변식"]
        e1["Entity"] --> v1["Value Object"]
        e1 --> v2["Value Object"]
        e1 --> e2["Entity"]
        e2 --> v3["Value Object"]
        e2 --> v4["Value Object"]
    end
```

루트는 애그리게이트 전체의 불변식을 보장

- 판매 중인 Menu에는 OptionGroup이 한 개 이상 존재해야 한다
- 판매 중인 Menu에는 가격이 0원 이상인 Option이 한 개 이상 존재해야 한다
- 판매 중인 Menu에는 필수 OptionGroup이 한 개 이상 존재해야 한다
- 판매 중인 Menu에는 필수 OptionGroup이 세 개 이하로 존재해야 한다
- Menu 안에서 OptionGroup의 이름은 중복되지 말아야 한다
- OptionGroup에는 Option이 한 개 이상 존재해야 한다

```mermaid
flowchart LR
    subgraph menuAgg["Menu"]
        menu["메뉴<br/>이름 · 설명 · 판매여부"] -->|"1 : *"| og["옵션그룹<br/>이름 · 필수여부"]
        og -->|"1 : *"| opt["옵션<br/>이름 · 가격"]
    end
    subgraph shopAgg["Shop"]
        shop["가게<br/>가게이름 · 최소주문금액 · 요일별 업무시간"]
    end
    menu ---|"* : 1"| shop
```

- 불변식으로 aggregate 만들기
- 루트 정하기
	- 루트가 모든 로직들을 처리해야합니다.
- entity와 vo 객체 정하기
	- 어차피 외부에서 찾는 루트는 root임.
- 연관 관계 방향 정하기
	- 내부 연관관계 방향
	- 외부 aggregate와 관계 정하기
	- forwarding delegation 에 주의할 것
- 불변식의 변화가 있는경우
	- 도메인 룰이 달라질 경우
	- 달라지는 애그리게이트 경계
	- 도메인 룰을 만족하는 '최소 경계'
	- 룰이 너무 과하다면 묶어서 할 수밖에 없음.. 무방.
		- 실용적인 측면을 잘 고려해야함.
- 암시적인 결합도가 있음

## 애그리게이트 구현하기
- 애그리게이트 루트 베이스 클래스
	- 가급적이면 lazy loading을 하지 말자.

Menu와 Shop Aggregate

```java
public abstract class AggregateRoot<T extends DomainEntity<T, TID>, TID> extends DomainEntity<T, TID> {

}
```

```mermaid
flowchart LR
    subgraph inner["애그리게이트 내부는 객체 참조"]
        menu["«aggregate root»<br/>Menu<br/>id · shopId"] -->|"1 : *"| og["«entity»<br/>OptionGroup<br/>id · name"]
        og -->|"1 : *"| opt["«value»<br/>Option<br/>Name · price"]
    end
    subgraph outer["애그리게이트 외부는 ID로 참조"]
        shop["«aggregate root»<br/>Shop<br/>id · shopId"] -->|"1 : *"| oh["«entity»<br/>OperationHours"]
    end
```

- validation을 aggregate 내부에서 모두 하기 때문에 굉장히 더러워짐.
	- 그래서 잘 뜯어내야한다. (리팩토링)
	- 필요하면 내부 entity에 명령을 요청함.
- entity, vo 구현 방법은 내 맘..!
	- entity의 수정
		- id로 식별 후 수정
	- vo의 수정
		- 삭제 후 다시 삽입 (불변이므로!)
	- 수정보다 삭제가 더 유리할 수도 있으니까 잘 선택하자. 개발하기 편한 방식으로 선택하면 된다.
	- 무언가 entity, vo를 구현하기로 적용하였다면 일관성있게 적용해야한다. (헷갈림...)
- 값 객체 컬렉션 데이터베이스 매핑
	- 1:N 일때는 무조건 다른 데이터 테이블로 분리해야함.
	- PK를 모두 묶어서 해야함.

```mermaid
flowchart LR
    subgraph obj["객체"]
        og["«entity»<br/>OptionGroup<br/>name"] -->|"1 : *"| op["«value»<br/>Option<br/>name · price"]
    end
    subgraph tbl["테이블"]
        t1["OPTION_GROUP<br/>ID(PK)<br/>MENU_ID(FK)<br/>NAME<br/>MANDATORY"] ---|"1 : 0..*"| t2["OPTION<br/>OPTION_GRUP_ID(PK, FK)<br/>NAME(PK)<br/>PRICE(PK)"]
    end
```

- orm 예시
	- (위) JPA entity와 DDD entity를 같게 구현한 예시
	- 침투적인지 구분할때?
		- 단위 테스트를 할 수 있다면 침투적이지 않다고 봐야함.
		- JPA entity의 경우 메모리상에서 실행이 가능하다. 그러나 lazy loading 등이 있다면 DB도 신경써야함. (최대한 쓰지 말자.)
	- (하위) 다르게 구현한 예시
		- ORM entity와 DDD entity가 동시에 바뀌어야 하므로 힘들 수 있음.
		- 선호의 영역임.
		- 만약 여러 조직이 하나의 DB를 쓴다면 원하는 모델을 만들 수 없으므로 아래와 같이 구현하기도 함.

ORM(JPA) 엔티티로 DDD 엔티티 구현 가능

```java
@Entity
@Table(name = "MENUS")
@Getter
public class Menu extends AggregateRoot<Menu, MenuId> {
  @Id
  @GeneratedValue(strategy = IDENTITY)
  @JavaType(MenuIdJavaType.class)
  private MenuId id;

  @Column(name="SHOP_ID")
  @JavaType(ShopIdJavaType.class)
  private ShopId shopId;

  @Column(name="MENU_NAME")
  private String name;

  @Column(name="MENU_DESCRIPTION")
  private String description;

  @Column(name="OPEN")
  private boolean open;

  @OneToMany(fetch = FetchType.EAGER)
  @JoinColumn(name="MENU_ID")
  private Set<OptionGroup> optionGroups = new HashSet<>();
}
```

ORM(JPA) Entity와 DDD Entity: `MenuData`, `OptionGroupData`(JPA)를 `Menu`(DDD)로 매핑

```java
public class Menu extends AggregateRoot<Menu, MenuId> {
  private MenuId id;
  private ShopId shopId;
  private String name;
  private String description;
  private boolean open;
  private Set<OptionGroup> optionGroups = new HashSet<>();
}
```

```java
@Entity
@Table(name = "MENUS")
@Getter
public class MenuData {
  @Id
  @GeneratedValue(strategy = IDENTITY)
  private Long id;

  // 나머지 @Column 필드는 슬라이드에서 OptionGroupData 카드에 가려져 있음
}
```

```java
@Entity
@Table(name = "OPTION_GROUPS")
@Getter
public class OptionGroupData {
  @Id
  @GeneratedValue(strategy = IDENTITY)
  private Long id;

  @Column(name="NAME")
  private String name;

  @Column(name="MANDATORY")
  private boolean mandatory;
  ...
}
```

## 리포지토리 구현하기
-  spring data JPA를 이용한 repository 구현
- 만약 JPA에 의존하는 것이 싫다면?
	- 인터페이스 생성 후, JPA repository 구현
	- 근데 기술적인 메리트가 딱히 없는 거 같음.

커스텀 Repository 구현

```java
public interface Repository<AR extends AggregateRoot<AR, ARID>, ARID> {
  void add(AR root);
  AR find(ARID id);
  void remove(ARID id);
  void remove(AR root);
}
```

```java
public abstract class BaseRepository<AR extends AggregateRoot<AR, ARID>, ARID,
        R extends JpaRepository<AR, ARID>> implements Repository<AR , ARID> {
    protected R repository;

    public BaseRepository(R repository) {
        this.repository = repository;
    }

    protected JpaRepository<AR, ARID> repository;

    public BaseRepository(JpaRepository<AR, ARID> repository) {
        this.repository = repository;
    }

    public void add(AR root) {
        repository.save(root);
    }

    public AR find(ARID id) {
        return repository.findById(id).orElse(null);
    }

    public void remove(ARID id) {
        repository.deleteById(id);
    }

    public void remove(AR root) {
        repository.delete(root);
    }
}
```

## 팩토리와 서비스
### 팩토리
-  어떤 객체나 전체 Aggregate를 생성하는 일이 복잡해 지거나 내부 구조를 너무 많이 드러내는 경우 캡슐화
- 객체를 `new` 하는 것이 결합도가 가장 강하기 때문에 하나의 클래스에 몰빵하는 것이 유리함. -> 스프링 컨테이너, 팩토리...
- 팩토리 사용하지 않을 경우

Cart가 Order의 Factory인 경우

```java
public class Cart extends AggregateRoot<Cart, CartId> {
  public Order placeOrder() {
    return new Order(userId, shopId, toOrderLineItems());
  }

  private List<OrderLineItem> toOrderLineItems() {
    return items.stream().map(CartLineItem::toOrderLineItem).collect(Collectors.toList());
  }
}

public class CartLineItem extends DomainEntity<CartLineItem, CartLineItemId> {
  OrderLineItem toOrderLineItem() {
    return new OrderLineItem(menuId, menuName, menuCount, toOrderOptionGroups());
  }

  private List<OrderOptionGroup> toOrderOptionGroups() {
    return groups.stream().map(CartOptionGroup::toOrderOptionGroup).collect(Collectors.toList());
  }
}

public class CartOptionGroup extends DomainEntity<CartOptionGroup, CartOptionGroupId> {
  OrderOptionGroup toOrderOptionGroup() {
    return new OrderOptionGroup(name, toOrderOptions());
  }

  private List<OrderOption> toOrderOptions() {
    return options.stream().map(CartOption::toOrderOption).collect(Collectors.toList());
  }
}

public class CartOption extends ValueObject<CartOption> {
  OrderOption toOrderOption() {
    return new OrderOption(name, price);
  }
}
```

의존성 문제가 커진다면

```mermaid
flowchart TB
    subgraph cartAgg["Cart 애그리게이트"]
        direction LR
        cart["«aggregate root»<br/>Cart<br/>id · userId · shopId"] -->|"1 : *"| cli["«entity»<br/>CartLineItem<br/>id · menuName · count · menuId"]
        cli -->|"1 : *"| cog["«entity»<br/>CartOptionGroup<br/>name"]
        cog -->|"1 : *"| co["«value»<br/>CartOption<br/>name · price"]
    end
    subgraph orderAgg["Order 애그리게이트"]
        direction LR
        order["«aggregate root»<br/>Order<br/>id · userId · shopId"] -->|"1 : *"| oli["«value»<br/>OrderLineItem<br/>menuName · count · menuId"]
        oli -->|"1 : *"| oog["«entity»<br/>OrderOptionGroup<br/>name"]
        oog -->|"1 : *"| oo["«value»<br/>OrderOption<br/>name · price"]
    end
    cart -.-> order
    cli -.-> oli
    cog -.-> oog
    co -.-> oo
```

- 팩토리를 사용하여 의존성 관리

독립 FACTORY 추가

```mermaid
flowchart TB
    subgraph cartAgg["Cart 애그리게이트"]
        direction LR
        cart["«aggregate root»<br/>Cart<br/>id · userId · shopId"] -->|"1 : *"| cli["«entity»<br/>CartLineItem<br/>id · menuName · count · menuId"]
        cli -->|"1 : *"| cog["«entity»<br/>CartOptionGroup<br/>id · name"]
        cog -->|"1 : *"| co["«value»<br/>CartOption<br/>name · price"]
    end
    factory["«factory»<br/>OrderFactory<br/>placeOrder() : Order"]
    subgraph orderAgg["Order 애그리게이트"]
        direction LR
        order["«aggregate root»<br/>Order<br/>id · userId · shopId"] -->|"1 : *"| oli["«value»<br/>OrderLineItem<br/>menuName · count · menuId"]
        oli -->|"1 : *"| oog["«entity»<br/>OrderOptionGroup<br/>id · name"]
        oog -->|"1 : *"| oo["«value»<br/>OrderOption<br/>name · price"]
    end
    factory -.-> cart & cli & cog & co
    factory -.-> order & oli & oog & oo
```

### 서비스
- 어떠한 객체에도 속하지 않는 연산
- 상태를 갖지 않아야 한다.
- 도메인 모델의 외적 요소의 측면으로 정의된다.
- 연산이 원래부터 도메인 개념과 관련이 있다.
- 도메인 로직
	- 상태가 없는 행위로 모델링할 때 만들어주는 것이 좋음.
	- DB, 컴퓨터 환경 등 벤더를 제외하고 구현하는 것 = 도메인 로직
- 애플리케이션 로직
	- DB에서 뭔가 읽고, 업데이트하거나 메일을 보내거나... = 애플리케이션 로직

레이어 아키텍처

```mermaid
flowchart TD
    UI["User Interface"] --> APP["Application"]
    UI --> DOM["Domain"]
    UI --> INF["Infrastructure"]
    APP --> DOM
    APP --> INF
    DOM --> INF
```

- DDD의 기본 도메인 로직 구현을 격리하는 것.
	- 가끔 외부로 유출되는 경우가 있음. 로직이 누수...
	- domain 서비스를 만들어서 위치하는 경우도 있음.
	- validation, aggregate 상태 전환하고 싶을 때 도메인 서비스를 만들기도함.
	- 계층간의 관계를 조율하고 싶은 경우...
	- 하지만 강박관념을 가질 필요는 없음. 만약 좀 반복되면 그때 같이 수정하는 방법도 있음.

도메인 서비스(Domain Service) 추출: 할인 수량 초과 여부 체크를 애플리케이션 서비스에서 `PromotionDomainService`로 옮긴다.

```java
public class PromotionApplicationService {
  public Optional<BenefitDTO> offer(CartId cartId, PromotionId promotionId) {
    Cart cart = cartRepository.find(cartId);
    Promotion promotion = promotionRepository.find(promotionId);
    PromotionLimit limit = promotionLimitRepository.find(promotionId);

    // 할인 수량 초과 여부 체크
    if (limit.isExceeded(promotionId)) {
      return Optional.empty();
    }

    cart.apply(promotion);
    ...
  }
}
```

도메인 로직 누수 방지

```java
public class PromotionApplicationService {
  public Optional<BenefitDTO> offer(CartId cartId, PromotionId promotionId) {
    Cart cart = cartRepository.find(cartId);
    Promotion promotion = promotionRepository.find(promotionId);
    PromotionLimit limit = promotionLimitRepository.find(promotionId);

    promotionService.offer(cart, promotion, promotionLimit);

    cart.apply(promotion);
    ...
  }
}

public class PromotionDomainService {
  public void offer(Cart cart, Promotion promotion, PromotionLimit promotionLimit) {

    // 할인 수량 초과 여부 체크
    if (limit.isExceeded(promotionId)) {
      return Optional.empty();
    }

    cart.apply(promotion);
    ...
  }
}
```

## 기타
- 여러 애그리게이트를 수정해야 하는 경우
	- 이벤트 처리
	- 배치 처리
	- 혹은 다른 갱신 매커니즘
- 도메인 이벤트

```mermaid
flowchart LR
    start(( )) -->|"order()"| order
    subgraph orderAgg["Order 애그리게이트"]
        order[":Order<br/>orderId = 1<br/>limitPrice = 150,000"]
        li1[":OrderLineItem<br/>quantity = 1"]
        li2[":OrderLineItem<br/>quantity = 2"]
        li3[":OrderLineItem<br/>quantity = 1"]
        order --- li1
        order --- li2
        order --- li3
    end
    orderAgg --> ev["도메인 이벤트<br/>:OrderPlaced<br/>orderId = 1<br/>customerId = 1"]
    ev --> h["이벤트 처리기<br/>:OrderPlaceeHandler"]
    h -->|orderedCount 증가| c[":Customer<br/>customerId = 1<br/>orderedCount = 1"]
```

- 우아한 객체지향
	- https://www.youtube.com/watch?v=dJ5C4qRqAgA
- spring data JDBC
	- https://spring.io/projects/spring-data-jdbc
- 이벤트 스토밍
	- [https://youtu.be/gihxS6eE1DM](https://youtu.be/gihxS6eE1DM)
	- [https://youtu.be/hUcpv5fdCIk](https://youtu.be/hUcpv5fdCIk)

## 질의응답
- **DDD와 테스트코드의 상관관계는?**
	- DDD를 적용하면 테스트 코드를 짜기 편안함.
	- 도메인 이벤트 발생을 assertion 하여 단위 테스트 하기 편안함.
- **왜 불변적으로 구현해야 하는가? 동시성 문제가 발생하지는 않을까?**
	- 발생할 수 있음. 애그리게이트 사용여부와 무관하게 동시성 이슈가 발생할 수 있음.
	- 애그리게이트를 사용하는 이유는 동시성 이슈때문에 데이터가 어그러지는 것을 방지하는 것임.
- **DDD가 이상적인 방법이어서 설득 어떻게 하는 것이 좋을까?**
	- DDD를 적용하는 것이 목적이 아니었으면 좋겠음.
	- "이것을 하고 싶어요" 라고 했을 때, 왜 적용해야하는지 납득이 되면 OK.
	- 우리팀에 적용했을 때 왜 좋은지 설득할 수 있어야함. 다른 팀의 예시는 무의미함.
	- 그리고 설득하고 싶어하는 사람이 잘 알아야 함.
- **VO를 사용할 때 메모리 이슈는 없는가?**
	- cloud 가 잘 되어서 메모리 이슈는 생각보다 크게 신경쓰지 않아도됨.
		- AWS 비용이 늘어나는 것이 VO 비용은 거의 없음.
- **id를 값객체로 매핑하면 좋은 점**
	- 개인적으로 선호함
	- 참조 오류를 막을 수 있음.
	- 변수 이름이 깔끔해지고 표현력이 좋아짐.
- **전시 도메인 서버들에 DDD 를 적용할 수 있나?**
	- 전체적으로 봤을 때는 DDD
	- 기술적으로는 CQRS
	- 내부적으로는 DDD를 적용했다보긴 힘들겠지만 전체적으로 적용되었다고 봐야함.
- **리프 도메인이라고 볼 수 있는 기준이 있는가?**
	- 도메인을 분석하는 것은 코드를 잘 짜기 위한 목적이 있음. 이를 반한다면 중간에 멈추는 것이 낫지 않을까?
- **의존성, 결합도를 강제해야하는 영역과 약화해야하는 영역**
	- 연관관계 방향은 aggregate - aggregate 는 꼭 지키는 것이 좋음.
	- 내부에서는 1:N, 양방향 상관없음. 결합도가 이미 높은 영역이므로.
- **강의를 하기 까지...**
	- 사내 발표를 한다거나 세미나 발표를 한다거나.
	- 경험상 강의를 하거나 발표를 하면 엄청 도움이 많이 됨.
- `Aggregate`를 한번에 조회하고 수정하는지?
	- 기본적으로 `Aggregate` 를 모두 가져오는 것을전제로한다.
	- 메모리에 어디까지 로드되어 있는지 알고 있는 것은 굉장히 다르다.
	- 그러므로 일관되게 읽어버리는 것이 낫다.
		- 트랜젝션 안에서 업데이트를 짧게하는 것이 낫기도 함.
	- 단일된 룰을 가져가는 것이 생산성이나 디버깅에 더 유리하다.
	- 정말 성능 이슈가 나기 전까지는 개발자 생산성이 높음.
		- 프로파일링에서 드러나기 전까지 최적화 하지 말라는 얘기도 있음.
- DB 최대한 정규화 하는 것이 좋은가?
	- 가급적이면 정규화하지만 성능 이슈로 인해 반정규화 하는 경우도 있음.
	- 싱글테이블을 하는 경우가 더 선호되는 경우
		- 관리에 용이함.
		- 서브 클래스를 만들 때마다 테이블 스키마를 만드는 것이 더 용이하지 않을 수 있음.
	- 트레이드 오프를 찾아야한다.
	- 기본적으로 컬럼이 더 추가되면 레이어드 아키텍처에서 버티컬이 모두 변경되므로 고려해야함.
- 

