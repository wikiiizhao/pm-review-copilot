# PM Review Copilot

언어: [中文](../README.md) | [English](README.en.md) | [日本語](README.ja.md) | 한국어

PM Review Copilot은 제품 관리자를 위한, Agent 워크플로에서 사용할 수 있는 프로젝트 메모리, 최신성 점검, 소스 스냅샷 관리, 업무 리뷰, 산출물 리뷰 skill 모음입니다.

프로젝트 memory를 로컬에 지속적으로 저장하고, 중요한 산출물 생성 전에 컨텍스트가 오래되지 않았는지 확인하며, 온라인 문서와 로컬 스냅샷을 관리하고, Agent가 생성한 긴 문서, 여러 차례의 수정본, 라벨링 결과를 구조적으로 검토합니다. 이를 통해 여러 프로젝트와 협업 라운드에서 근거 부족, memory 충돌, 환각 위험, 사람이 확인해야 할 지점을 더 빨리 찾을 수 있게 돕습니다.

이 저장소에는 독립적으로 선택할 수 있는 세 가지 skill이 포함되어 있습니다.

- `skills/pm-review-copilot`: 영어 전체 버전이며 출력도 영어입니다.
- `skills/pm-review-copilot-zh`: 중국어 전체 버전이며 출력도 중국어입니다.
- `skills/pm-review-copilot-lite`: 중국어 전용 Lite 버전으로, 필요한 reference만 불러오고 희소 보고서와 지연 초기화로 Token 사용량을 줄입니다.

각 skill은 서로 독립적입니다. 하나만 설치하거나 여러 버전을 함께 설치한 뒤 작업별로 선택할 수 있습니다.

## Agent 발전 흐름

핵심 판단: Agent의 “산출 능력”은 빠르게 강해지고 있지만, 고품질 작업의 병목은 점점 사람의 검토, 확인, 기억 관리로 이동하고 있습니다.

| 흐름 | 대표 관점 | PM 워크플로에 미치는 영향 |
| --- | --- | --- |
| Agent는 “질문에 답하는 도구”에서 “작업을 수행하는 주체”로 이동하고 있습니다 | OpenAI는 ChatGPT agent를 소개하면서 Agent가 가상 컴퓨터를 사용하고, 추론과 행동을 오가며, 엔드투엔드 복잡한 워크플로를 수행할 수 있다고 설명했습니다. 동시에 중요한 행동에는 사용자 확인이 필요하고, 사용자가 언제든 개입할 수 있으며, Agent가 여전히 실수할 수 있다는 점도 강조했습니다. 참고: [Introducing ChatGPT agent](https://openai.com/index/introducing-chatgpt-agent/). | Agent는 더 많은 PRD, 전략안, 분석 결과, 작업 산출물을 만들게 됩니다. 사람의 검토 대상은 “몇 문단의 답변”에서 “완성된 산출물 전체”로 넓어집니다. |
| 기업은 사람과 Agent의 혼합 팀을 전제로 보기 시작했습니다 | Microsoft 2025 Work Trend Index는 조직이 사람과 Agent로 구성된 “하이브리드 팀”으로 이동하고, Agent가 더 많은 업무 프로세스를 맡으며, 사람은 방향 설정, 예외 처리, 높은 판단력이 필요한 결정을 맡게 된다고 설명합니다. 또한 Agent의 양과 사람의 감독 역량 사이의 균형이 무너지면 비즈니스 위험과 직원 과부하가 생길 수 있다고 경고합니다. 참고: [2025: The year the Frontier Firm is born](https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born). | 사람의 역할은 모든 문장을 직접 쓰는 사람보다 리뷰어, 의사결정자, 컨텍스트 관리자에 가까워집니다. |
| Agent 협업에는 새로운 관리 방식이 필요합니다 | Microsoft 보고서에서 Harvard Business School 교수 Karim R. Lakhani는 기업에 HR이나 IT와 비슷한 Intelligence Resources 기능이 생겨 사람과 AI Agent의 협업 관계를 관리할 수 있다고 말합니다. | Agent 워크플로에는 단일 채팅 스레드에만 의존하지 않고, 저장하고, 인수인계하고, 검토할 수 있는 프로젝트 memory가 필요합니다. |
| 효과적인 Agent는 디버깅 가능하고 조합 가능해야 합니다 | Anthropic은 Agent를 “LLM이 프로세스와 도구 사용 방식을 동적으로 결정하는 시스템”으로 설명하며, 복잡한 프레임워크를 계속 쌓기보다 단순하고 조합 가능하며 디버깅하기 쉬운 패턴에서 시작하라고 권장합니다. 참고: [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). | PM을 위한 Agent 도구도 리뷰 흐름을 memory, 근거, 충돌, 변경점, 사람의 확인 지점으로 나누어 다룰 필요가 있습니다. |

따라서 PM Review Copilot이 집중하는 것은 “Agent가 더 많은 내용을 생성하게 하는 것”이 아니라, Agent 워크플로의 다음 병목을 해결하는 것입니다.

- 프로젝트 컨텍스트를 채팅 기록에 흩어두지 않고 로컬에 지속적으로 저장합니다.
- 긴 문서 검토를 처음부터 끝까지 읽는 방식에서 위험 우선 검토로 바꿉니다.
- 여러 차례 수정 중 발생하는 사실의 흔들림, 제약 삭제, 지표 정의 변경을 더 쉽게 발견합니다.
- 라벨링 일관성 문제를 전적으로 수작업으로 찾는 대신, 샘플링하고 우선순위를 정하고 위치를 찾기 쉽게 만듭니다.

## 이 skill을 만든 이유

제품 관리자로서 저는 일상 업무에서 Agent 제품을 사용해 PRD, 전략안, 라벨링 데이터, 데이터 인사이트 문서를 만듭니다. 사용하면서 느낀 점은, 정말 시간이 드는 일은 Agent에게 무언가를 쓰게 하는 것이 아니라는 것입니다. 어떤 내용을 신뢰할 수 있는지, 어디에 사람의 확인이 필요한지, 어떤 변경이 의사결정에 영향을 주는지, 그리고 여러 프로젝트와 대화 사이에서 안정적인 컨텍스트를 어떻게 유지할지 계속 판단해야 합니다.

자주 겪는 문제는 다음과 같습니다.

- PRD, 전략안, 분석 보고서는 길어지기 쉽습니다. 여러 번 수정하다 보면 모델이 가설을 사실처럼 쓰거나, 근거가 부족한데도 그럴듯한 결론을 만들 수 있습니다.
- Agent 응답이 길어질수록 사람이 문단별로 검토하는 부담이 커집니다. 하루 종일 일한 뒤에는 중요한 위험을 놓치기도 쉽습니다.
- 프로젝트가 많으면 대화가 프로젝트별로 나뉘는 경우가 많습니다. 프로젝트가 서로 겹칠 때 Agent는 과거 memory, 기존 제약, 이미 확인된 의사결정을 대화 간에 재사용하기 어렵습니다.
- 초안을 반복 수정하는 과정에서 기존 제약, 위험, 열린 질문, 출시 기준이 조용히 삭제되거나 다시 쓰일 수 있습니다.
- 지표, 실험 결론, 데이터 인사이트에 분모, 시간 범위, 출처, 정의 설명이 빠질 수 있습니다.
- “TBD”, “확인 필요”, “가능성 있음” 같은 불확실한 정보가 이후 버전에서 확정 사실처럼 바뀔 수 있습니다.
- 모델의 여러 차례 라벨링 결과가 일관되지 않을 수 있습니다. 데이터가 많아지면 사람이 우선 검토해야 할 불일치 샘플과 라벨 경계를 빠르게 찾기 어렵습니다.
- 바쁠 때는 프로젝트 memory를 수동으로 업데이트하는 일을 잊기 쉽고, 이후 Agent의 요약, 계획, 리뷰가 오래된 결론에 기반할 수 있습니다.
- PRD는 Lark, Notion, Google Docs 같은 온라인 문서에 있는 경우가 많습니다. 로컬 Markdown 스냅샷을 다시 내보내지 않으면 Agent가 오래된 내용을 검토할 수 있습니다.
- 근거가 결론만 기록하고 출처를 남기지 않으면 나중에 검증하기 어렵습니다. 신뢰도가 낮은 “근거”를 memory로 승격하면 새로운 환각 위험도 만들 수 있습니다.
- 프로젝트 리뷰 외에도 일간, 주간, 월간 업무 리뷰가 필요합니다. 이를 통해 일상적인 진행 상황을 회고와 보고에 쓰기 쉬운 기록으로 바꿀 수 있습니다.

PM Review Copilot의 목표는 Agent 워크플로에서 “사람의 검토 효율이 낮다”는 병목을 엔지니어링 방식으로 해결하는 것입니다. 안정적인 컨텍스트를 기록하고, 가설을 분리하고, 충돌과 위험을 드러내고, 사람의 의사결정을 축적해 정말 검토할 가치가 있는 부분에 주의를 먼저 쓸 수 있게 합니다.

## 핵심 기능

| 기능 | 설명 |
| --- | --- |
| 프로젝트 memory 초기화 | `project-memory/`를 만들고 현재 사실, 의사결정, 근거, 가설, 리뷰 로그, 라벨링 리뷰, 사용자 선호, 인수인계 기록을 저장합니다. |
| 최신성 점검 | PRD, 전략, 주간 보고서, 월간 보고서, 최종 결론 같은 중요한 산출물 전에 프로젝트 memory, 보류 중인 업데이트, 소스 스냅샷이 오래되지 않았는지 확인합니다. |
| 보류 업데이트 풀 | `PENDING_UPDATES.md`에 변경 후보, 오래되었을 수 있는 컨텍스트, 확인이 필요한 항목을 임시로 보관해 미확인 정보를 현재 사실로 바로 승격하지 않게 합니다. |
| 소스 스냅샷 관리 | `SOURCE_REGISTRY.md`로 온라인 문서, 로컬 스냅샷, 마지막 동기화 시각, 최신성 상태를 추적합니다. 온라인 문서는 사실의 원천으로, 로컬 Markdown은 스냅샷으로 취급합니다. |
| memory 생애주기 관리 | memory를 `pinned`, `active`, `background`, `archived`, `superseded`, `deprecated`, `needs_review` 상태로 관리해 오래된 내용이 기본적으로 Agent 컨텍스트를 차지하지 않게 합니다. |
| 고신뢰 근거와 출처 | `EVIDENCE_LOG.md`에는 고신뢰 근거만 저장합니다. 파일, 온라인 스냅샷, 과거 대화에서 온 근거는 검증 가능한 출처를 남기고, 대화 발췌는 `evidence-sources/`에 저장합니다. |
| 영어/중국어 버전 | 영어 워크플로에는 영어 버전, 중국어 PM 워크플로에는 중국어 버전을 사용할 수 있으며, 중국어 버전은 기본적으로 중국어 템플릿과 보고서를 출력합니다. |
| 리뷰 결론 시각화 | 리뷰 결과 상단에 🟢🟡🔴 를 사용해 통과 여부와 사람의 검토 부담을 보여줍니다. |
| 제품 전략 리뷰 | 사실, 지표, 인과관계, 의사결정, 가설, 제안에 근거가 있는지 또는 프로젝트 memory와 충돌하는지 확인합니다. |
| 버전 차이 리뷰 | 기존 PRD/전략 초안과 새 초안을 비교해 새 주장, 삭제된 제약, 지표 정의 변경, 출시 기준 변경을 강조합니다. |
| 라벨링 일관성 리뷰 | 여러 차례의 모델 라벨링이나 여러 사람의 라벨링 결과를 검토해 고위험 불일치 샘플과 라벨 경계 문제를 찾습니다. |
| 수동 memory 업데이트 | 사용자가 명시적으로 요청할 때만 새 사실, 근거, 의사결정, 가설, 인수인계 정보를 해당 memory 파일에 기록합니다. |
| 업무 리뷰 | 별도의 `work-memory/`에 일간, 주간, 월간 리뷰, 영향 기록, 의사결정 하이라이트, 배운 점을 저장해 프로젝트 사실을 오염시키지 않습니다. |
| 사용자 선호 기록 | 초기화할 때 언어, 출력 길이, 리뷰 스타일, 의사결정 지원 방식에 대한 선호를 기록할 수 있습니다. |

## 설치

Agent 제품마다 skills, 프로젝트 지시문, 지식 베이스, 로컬 스크립트를 불러오는 방식이 다릅니다. 이 저장소의 핵심은 재사용 가능한 skill 디렉터리이며, 사용자 정의 지시문, skills, 프로젝트 지식을 지원하는 Agent 워크플로라면 연결할 수 있습니다.

### 일반 방식

필요한 skill 디렉터리를 선택합니다.

- 중국어 전체 버전: `skills/pm-review-copilot-zh`
- 중국어 Lite 버전: `skills/pm-review-copilot-lite`
- 영어 워크플로: `skills/pm-review-copilot`

사용 중인 Agent 제품에 맞게 해당 디렉터리의 `SKILL.md`를 skill 또는 프로젝트 지시문으로 불러오세요. 같은 디렉터리의 `scripts/`와 `references/`도 유지해 Agent가 설명을 읽고, 로컬 스크립트를 호출하고, 템플릿을 참조할 수 있게 합니다.

### Codex 예시

Codex를 사용하는 경우 필요한 skill 디렉터리를 로컬 Codex skills 디렉터리로 복사합니다.

```bash
# 중국어 버전
cp -R skills/pm-review-copilot-zh ~/.codex/skills/

# 중국어 Lite 버전
cp -R skills/pm-review-copilot-lite ~/.codex/skills/

# 영어 버전
cp -R skills/pm-review-copilot ~/.codex/skills/
```

Codex에 설치한 뒤에는 다음처럼 호출할 수 있습니다.

```text
Use $pm-review-copilot to initialize project-memory for this project.
```

```text
使用 $pm-review-copilot-zh 初始化这个项目的 PM memory。
```

```text
使用 $pm-review-copilot-lite 以最小充分流程审查这份 PRD，只展开高风险、冲突或影响决策的内容。
```

## 빠른 시작

### 1. 프로젝트 memory 초기화

영어:

```text
Use $pm-review-copilot to initialize project-memory for this project and ask only the necessary preference questions.
```

중국어:

```text
使用 $pm-review-copilot-zh 为这个项目初始化 project-memory，并询问我必要的偏好设置。
```

스크립트를 직접 실행할 수도 있습니다.

```bash
python3 skills/pm-review-copilot/scripts/init_pm_memory.py --path . --project-name "My Project"
```

초기화 스크립트는 다음을 만듭니다.

- `project-memory/`: 프로젝트 사실, 의사결정, 근거, 가설, 보류 업데이트, 소스 등록, 리뷰 기록.
- `work-memory/`: 별도의 일간, 주간, 월간 리뷰와 영향 기록.

### 2. PRD 또는 전략 문서 리뷰

```text
Use $pm-review-copilot to review this PRD. Focus on unsupported assertions, metric-definition issues, conflicts with project-memory, and items that require my confirmation.
```

출력에는 다음이 포함됩니다.

- 상단의 시각적 결론. 예: `🟡 Verdict: needs local confirmation · Human review load: 🟡 medium`
- 반드시 확인해야 할 항목
- 제품 전략 리뷰
- memory 충돌
- 이전 버전과의 변화
- 무시해도 되는 내용

### 3. memory 수동 업데이트

```text
Use $pm-review-copilot to update project-memory with today's new decisions, evidence, and open questions.
```

이 skill은 자동으로 실행되지 않으며 백그라운드에서 동기화되지 않습니다. 사용자가 명시적으로 요청할 때만 memory를 업데이트합니다.

### 4. 중요한 산출물 전에 최신성 점검

```text
Use $pm-review-copilot to check whether project-memory, pending updates, and source snapshots are stale before generating the final summary for this PRD.
```

최신성 점검은 기본적으로 `HUMAN_BRIEF.md`, `PENDING_UPDATES.md`, `SOURCE_REGISTRY.md`, 최신 `MEMORY_UPDATE_LOG.md` 같은 적은 수의 라우팅 파일만 읽습니다. 점검 결과 더 깊은 확인이 필요할 때를 제외하고 모든 과거 memory 파일을 읽지는 않습니다.

### 5. 온라인 문서 소스 등록

```text
Use $pm-review-copilot to register this Lark PRD in SOURCE_REGISTRY.md, including the local Markdown snapshot path and last sync time.
```

이후 Agent가 로컬 스냅샷을 리뷰하거나 요약할 때 먼저 소스 상태가 `current`, `unknown`, `stale` 중 무엇인지 표시해야 합니다.

### 6. 업무 리뷰 생성

```text
Use $pm-review-copilot to generate a weekly work review based on this week's project-memory updates, review logs, and my notes.
```

업무 리뷰는 `work-memory/`에 기록되며 기본적으로 프로젝트 사실로 읽히지 않습니다.

### 7. 라벨링 일관성 리뷰

```bash
python3 skills/pm-review-copilot/scripts/label_consistency_audit.py labels.csv \
  --id-column id \
  --label-columns label_run_1,label_run_2,label_run_3 \
  --output label_audit.md
```

## 디렉터리 구조

```text
.
├── skills/
│   ├── pm-review-copilot/
│   ├── pm-review-copilot-zh/
│   └── pm-review-copilot-lite/
├── docs/
│   ├── README.en.md
│   ├── README.ja.md
│   └── README.ko.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 설계 원칙

- 넓게 수집하고, 선별해 축적하며, 예외를 검토합니다.
- 장기적으로 유지해야 할 사실은 채팅 memory에 의존하지 않고 파일에 저장합니다.
- 기본적으로 적게 읽습니다. 먼저 어디를 읽어야 하는지 판단하고, 필요한 memory 파일만 확장해 읽습니다.
- 중요한 산출물 전에 memory와 소스의 최신성을 확인합니다. 하지만 최신성 점검을 자동 업데이트로 취급하지 않습니다.
- 바뀌었을 수 있는 내용은 먼저 보류 업데이트 풀에 둡니다. 확인되었고, 신뢰도가 높으며, 추적 가능한 정보만 현재 사실로 승격합니다.
- `EVIDENCE_LOG.md`에는 고신뢰 근거만 저장합니다. 신뢰도가 낮은 내용은 보류 업데이트나 가설에 둡니다.
- 온라인 문서는 사실의 원천으로, 로컬 Markdown은 스냅샷으로 취급합니다. 스냅샷을 검토하기 전에 소스 등록을 확인합니다.
- 근거, 출처, 사용자 의사결정이 없으면 가설을 사실로 승격하지 않습니다.
- 리뷰 보고서는 Agent가 얼마나 많은 일을 했는지 보여주기보다 사람의 주의를 돕도록 최적화합니다.
- 이것은 수동으로 호출하는 skill이며, 자동 리뷰나 백그라운드 동기화 시스템이 아님을 명확히 합니다.

## 라이선스

이 저장소는 MIT License를 사용합니다. 설계 출처는 각 skill의 `references/source-attribution.md`를 참고하세요.
