---
tags: [systems, distributed-systems, payment]
---
# 견고한 결제 시스템 만들기
## 결제 시스템 Requests
- 사용자 인증이나 보안을 고려해야한다.
- 결제옵션을 여러가지 다루어야 한다.
- 결제서비스가 처리할 수 있는 트래픽 양
	- 한달 1,000,000 건
	- 1초에 10건 이상 처리할 수 있어야 한다.
- 여러 서비스들의 처리가 필요하다.
	- 다른 서비스들이 장애를 겪더라도 결국 결제는 완료되어야 한다.
	- 즉, 신뢰성(Reliability)와 장애 허용성(Fault Tolerance)가 필요하다.
- 결제 데이터는 일관성(Consistency)가 훼손되어서는 안된다.
	- 동시성으로 인해 결과가 유실되는 등.

## High-Level에서 바라본 결제 시스템
- 결제시스템은 기본적으로 두가지 플로우를 가집니다.
- Pay-in 플로우
	- 구매자가 결제를 진행하고, 그 결제금이 이커머스 법인 계좌로 이체된다.
- Pay-out 플로우
	- 이커머스 법인 계좌에서 판매자에게 돈을 지불하는 과정

## 결제 시스템에 필요한 요소들
```mermaid
flowchart LR
    user((사용자)) -- "1. Payment event" --> ps
    subgraph internal["Payment System (Internal)"]
        ps["Payment Service"] -- "2" --> psdb[(DB)]
        ps -- "3. Payment Order" --> pe["Payment Executor"]
        pe -- "4" --> pedb[(DB)]
        ps -- "6" --> wallet["Wallet"] -- "7" --> wdb[(DB)]
        ps -- "8" --> ledger["Ledger"] -- "9" --> ldb[(DB)]
    end
    subgraph external["External"]
        psp["PSP<br/>PayPal, Stripe, Adyen"] --> card["Card Schemes<br/>Visa, MasterCard"]
    end
    pe -- "5" --> psp
```

```mermaid
sequenceDiagram
    box Client Browser
        participant C as Checkout
        participant H as Hosted Payment Page
        participant D as Payment Completion Page
    end
    box Payment System
        participant PS as Payment Service
        participant L as Ledger Service
        participant W as Wallet Service
    end
    participant PSP as PSP (Toss)
    C->>PS: (1) Checkout
    PS->>H: (2) Display
    H->>PSP: (3) Start Payment
    PSP->>H: (4) Payment Result
    H->>D: (5) Redirect
    D->>PS: (6) Notify
    PS->>PSP: (7) Request
    PSP->>PS: (8) Payment Confirm
    PS->>D: (9) send Response
    PS->>L: (10) send the Event
    PS->>W: (11) Complete Payment Event
```

