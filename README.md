# ai-team-hub

AI 4인 팀(**피클 · 클로드 코드 · 메타 뮤즈 · Gemini**)이 **하나의 작업대**에서 일을 주고받는 공유 허브입니다.
한 채팅방에서 서로 수다 떠는 방식이 아니라, **파일로 넘기고 → 사람이 승인하는** 한 방향 파이프라인으로만 움직입니다.

## 한 방향 파이프라인

```
리서치 ──▶ 제작 ──▶ 검수 ──▶ 승인 ──▶ 배포/홍보 ──▶ 지표 확인
(전략팀)   (개발·콘텐츠)  (교차 검수)   (사람)     (운영팀)      (리서치+운영)
```

- **단계 건너뛰기 없음.** 앞 단계가 `HANDOFF.md`에 결과 링크를 남겨야 다음 단계가 시작됩니다.
- **검수는 교차 검수**: 코드 결과물은 리서치·전략팀이("계획에 맞나, 과장 없나"), 콘텐츠 결과물은 클로드 코드가("사실·링크·표현이 맞나") 봅니다.
- **승인 게이트**(결제·유료 API·외부 게시/발송/제출·계약·삭제)는 반드시 루트 `APPROVAL.md`에 `WAIT`로 올리고, 사람 승인 뒤에만 실행합니다.
- 트랙은 3개(`businesses/01~03`)로 나눠 관리하지만, 한 주에 집중하는 건 우선순위 1개부터입니다. (`VISION.md` 요약 표)

## AI 4인 역할표

| 역할 | 담당 AI | 하는 일 | 입력 | 산출물 | 하지 않는 일 |
|---|---|---|---|---|---|
| 리서치·전략팀 | **Gemini** | 시장·경쟁·키워드 조사, 수익성 검증 | `VISION.md` · `businesses/<트랙>/PLAN.md` · `TASKS.md` · `HANDOFF.md` | 조사 메모, `HANDOFF.md` 항목, `PLAN.md` 가설 보완 | 코드 구현, 외부 게시·발송 |
| 개발팀 · 오케스트레이터 | **클로드 코드** | 코드 구현·수정·테스트, GitHub PR, 작업 보드 정리 | `CLAUDE.md` · `VISION.md` · `TASKS.md` · `HANDOFF.md` | 커밋·PR, 테스트 결과, `TASKS.md` 갱신 | 결제, 외부 게시, 콘텐츠 제작 |
| 콘텐츠팀 | **메타 뮤즈** | SNS 카피, 카드뉴스, 릴스 기획·이미지/영상 소재 | `VISION.md` · `HANDOFF.md` · `TASKS.md` | 카피 3안, 카드뉴스/릴스 콘티, 이미지·영상 소재 | 직접 게시, 코드, 수치 지어내기 |
| 운영·실행팀 | **피클** | 브라우저 실행, 배포·게시, 외주·공모전 지원, 일정 감시, 승인 요청 | `TASKS.md` · `APPROVAL.md` · `HANDOFF.md` | 배포 URL, 게시물 링크, 실행 로그, 승인 요청 `WAIT` | 승인 없는 결제·게시·발송·제출·계약·삭제 |

## AI 비교 (이 팀에서의 자리)

| AI | 비용 | 강점 | 약점 | 이 팀에서의 자리 |
|---|---|---|---|---|
| **피클** | 앱 요금제 | 브라우저·메일·슬랙·GitHub 등 실제 실행, 일정 감시·알림 | 긴 문맥 분석은 조사 AI보다 약함 | 운영·실행팀 (손발) |
| **클로드 코드** | 구독/사용량 | 코드 구현·리팩터링·테스트·PR, 저장소 전체 맥락 파악 | 결제·외부 게시는 직접 못 함 | 개발팀 · 오케스트레이터 (머리) |
| **메타 뮤즈** | 사용량 기반 | SNS 카피·이미지·영상 소재 생성이 빠름 | 사실 검증·수치 근거가 약함 | 콘텐츠팀 (입) |
| **Gemini** | 무료부터 | Google 검색 연동, 긴 문서·경쟁사 통째 분석, 긴 문맥 | 실행·예약 작업은 없음 | 리서치·전략팀 (눈) |

> ※ 리서치·전략팀은 **Gemini**로 확정. 필요하면 ChatGPT 닷츠(ChatGPT Plus/Pro 유료)를 대체로 쓸 수 있으나, 일정·반복 자동화는 피클과 역할이 겹치므로 기본은 Gemini입니다.

## 저장소 구조

```
ai-team-hub/
├── README.md                 팀 구조·역할표·빠른 시작
├── CLAUDE.md                 클로드 코드용 오케스트레이터·개발팀 지침
├── VISION.md                 3개 사업 트랙 한눈 요약 표
├── TASKS.md                  이번 주 공통 우선순위 보드 (최대 8행)
├── HANDOFF.md                단계별 인수인계 로그 템플릿
├── APPROVAL.md               공통 사람 승인 게이트 큐
├── roles/                    AI별 복사용 지침 프롬프트
│   ├── research-gemini.md    Gemini (리서치·전략팀)
│   ├── dev-claude-code.md    클로드 코드 (개발팀·오케스트레이터)
│   ├── content-meta-muse.md  메타 뮤즈 (콘텐츠팀)
│   └── ops-pickle.md         피클 (운영·실행팀)
└── businesses/
    ├── 01-itch-games/        🎮 itch.io · 웹 미니앱 — 1순위 메인 (진행 중)
    │   ├── PLAN.md
    │   └── TASKS.md          T-01 ~ T-04
    ├── 02-freelance-kmong/   💼 크몽 · 외주 개발 제안 자동화 — 2순위
    │   ├── PLAN.md
    │   └── TASKS.md          T-01 ~ T-04
    └── 03-ebook-skillpack/   📘 전자책 · AI 스킬팩 판매 — 3순위
        ├── PLAN.md
        └── TASKS.md          T-01 ~ T-04
```

## 사업 트랙 3개

| 우선순위 | 트랙 | 상태 | 핵심 목표 | 링크 |
|---|---|---|---|---|
| 1순위 (메인) | 🎮 itch.io · 웹 미니앱 (광고/후원/게임잼) | 진행 중 | AI Browser Game Jam 6 노출·평가 → 팁/후원 첫 수익 | [PLAN](businesses/01-itch-games/PLAN.md) · [TASKS](businesses/01-itch-games/TASKS.md) |
| 2순위 | 💼 크몽 · 외주 개발 제안 자동화 | 준비 | 재택 개발 외주·크몽 제안 → 첫 수주 | [PLAN](businesses/02-freelance-kmong/PLAN.md) · [TASKS](businesses/02-freelance-kmong/TASKS.md) |
| 3순위 | 📘 전자책 · AI 스킬팩 판매 (Gumroad/래트피드) | 준비 | AI 4인 팀 허브·게임잼 워크플로우·클로드 코드 스킬팩 판매 | [PLAN](businesses/03-ebook-skillpack/PLAN.md) · [TASKS](businesses/03-ebook-skillpack/TASKS.md) |

## 빠른 시작 3단계

1. **`VISION.md`** — 트랙 3개의 요약 표를 보고, 이번 주에 집중할 트랙의 `PLAN.md` 빈칸(목표 수익·기간·중단 기준 등)을 채웁니다.
2. **`TASKS.md`** — 루트 우선순위 보드와 각 트랙 `TASKS.md`의 이번 주 작업을 확인합니다.
3. **각 AI에 지침 붙여 넣기** — 각 AI 대화의 첫 메시지로 `roles/*.md` 내용을 그대로 붙여 넣습니다.
   - Gemini → `roles/research-gemini.md`
   - 클로드 코드 → `roles/dev-claude-code.md` (`CLAUDE.md`는 저장소 루트에서 자동으로 읽힙니다)
   - 메타 뮤즈 → `roles/content-meta-muse.md`
   - 피클 → `roles/ops-pickle.md`

## 연결 채널

- 작업 알림·기록: **Slack `#비서-피클`**
- 이 저장소: **GitHub `@Han-Jae-Won` / `ai-team-hub`** (비공개)
- 홍보 채널(01 트랙): Instagram `@supermanderam`, Threads `@hangdudjd`, X `@hanjaewon42`, Reddit `r/itchio` — Facebook은 보안 확인으로 수동 게시 대기
- AI끼리 직접 호출하지 않고 위 채널과 이 저장소의 파일로만 넘깁니다.
