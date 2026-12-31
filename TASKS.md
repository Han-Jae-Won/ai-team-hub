# TASKS.md — 이번 주 공통 우선순위 보드

> 3개 트랙에서 **당장 볼 항목만** 모은 요약 보드입니다. 상세(입력·산출물·완료 기준)는 각 트랙 `TASKS.md`에서 관리합니다.
> 상태: `TODO` → `IN_PROGRESS` → `REVIEW` → `WAIT_APPROVAL` → `DONE` · 승인 큐: `APPROVAL.md`

| ID | 담당 AI | 상태 | 작업 | 기한 (KST) | 상세 |
|---|---|---|---|---|---|
| 01-T-04 | Pickle | IN_PROGRESS | 게임잼 투표 오픈 대응: `APPROVAL.md` 대기 건 검토, 댓글·`r/itchio` 모드메일 확인, 외부 게시·등록(승인 후) · itch.io devlog 게시 완료(12-31, 1/4 투표 오픈 SNS 남음) | 2027-01-04 13:00 | [01 TASKS](businesses/01-itch-games/TASKS.md) · [devlog](https://han-jae-won.itch.io/dont-let-it-fly/devlog/1943699/two-tiny-games-one-jam-runaway-pins-and-a-stolen-airplane) |
| 01-T-03 | Meta Muse | REVIEW | 게임잼 투표 오픈용 짧은 영어/국문 훅 카피 3안씩 | 2027-01-03 | [01 TASKS](businesses/01-itch-games/TASKS.md) · [초안](businesses/01-itch-games/content/T-03-meta-muse.md) · devlog 게시 완료(01-T-04) |
| 01-T-02 | Claude Code | DONE | `Runaway Bowl` PC 임베드 높이(`800→860`)·모바일/재플레이 개선 포인트 정리 (수정은 승인 후) | 2027-01-03 | [01 TASKS](businesses/01-itch-games/TASKS.md) · [초안](businesses/01-itch-games/dev/T-02-claude-code.md) · [H-003](HANDOFF.md#h-003--2026-12-31) · A-001·A-006·A-007 DONE · [PR #2 Runaway Bowl](https://github.com/Han-Jae-Won/runaway-bowl/pull/2) 머지 `3bbcf04` · [PR #1 Don't Let It Fly!](https://github.com/Han-Jae-Won/dont-let-it-fly/pull/1) 머지 `af9b908` · itch.io 재업로드 완료(기준: Runaway Views 32/Plays 6, DLIF Views 22/Plays 4, Followers 0) |
| 01-T-01 | Gemini | REVIEW | itch.io 무료 HTML5 수익화·유입 상위 패턴 & 차기 게임잼(1월 중) 3선 조사 | 2027-01-02 | [01 TASKS](businesses/01-itch-games/TASKS.md) · [조사 메모](businesses/01-itch-games/research/T-01-gemini.md) |
| 02-T-01 | Gemini | REVIEW | 크몽·외주 개발 발주 트렌드·단가 밴드 리서치 | 2027-01-04 | [02 TASKS](businesses/02-freelance-kmong/TASKS.md) · [조사 메모](businesses/02-freelance-kmong/research/T-01-gemini.md) · [H-004](HANDOFF.md#h-004--2026-12-31) |
| 02-T-02 | Claude Code | REVIEW | 제안서/포트폴리오 템플릿 · 제안 자동 점검 스크립트 | 2027-01-05 | [02 TASKS](businesses/02-freelance-kmong/TASKS.md) · [정리·테스트 결과](businesses/02-freelance-kmong/dev/T-02-claude-code.md) · [템플릿](businesses/02-freelance-kmong/dev/proposal-template.md) · [예시](businesses/02-freelance-kmong/dev/proposal-example.md) · [점검 스크립트](businesses/02-freelance-kmong/dev/check_proposal.py) · [H-006](HANDOFF.md#h-006--2026-12-31) |
| 02-T-03 | Meta Muse | REVIEW | 크몽 서비스 소개 카피·썸네일 기획 | 2027-01-05 | [02 TASKS](businesses/02-freelance-kmong/TASKS.md) · [카피·썸네일](businesses/02-freelance-kmong/content/T-03-meta-muse.md) · [H-005](HANDOFF.md#h-005--2026-12-31) |
| 03-T-01 | Gemini | REVIEW | Gumroad·래트피드 유사 상품(전자책·AI 스킬팩) 가격·리뷰 분석 | 2027-01-05 | [03 TASKS](businesses/03-ebook-skillpack/TASKS.md) · [조사 메모](businesses/03-ebook-skillpack/research/T-01-gemini.md) · [H-007](HANDOFF.md#h-007--2026-12-31) |
| 03-T-02 | Claude Code | REVIEW | 「클로드 코드 스킬팩」 패키징·검증 | 2027-01-06 | [03 TASKS](businesses/03-ebook-skillpack/TASKS.md) · [구성·검증 결과](businesses/03-ebook-skillpack/dev/T-02-claude-code.md) · [H-009](HANDOFF.md#h-009--2026-12-31) |
| 03-T-03 | Meta Muse | REVIEW | 판매 페이지 훅 카피·홍보 스레드/릴스 초안 | 2027-01-07 | [03 TASKS](businesses/03-ebook-skillpack/TASKS.md) · [카피·스레드·릴스](businesses/03-ebook-skillpack/content/T-03-meta-muse.md) · [H-008](HANDOFF.md#h-008--2026-12-31) |

## 규칙
- 담당 AI는 자기 행의 상태 칸만 바꾼다. 완료·승인 대기는 해당 트랙 `TASKS.md`에도 같이 반영한다.
- `WAIT_APPROVAL`은 루트 `APPROVAL.md`에 같은 트랙·TASK ID를 적은 `WAIT` 항목이 있어야 한다.
- 기한이 지난 `TODO` / `IN_PROGRESS`는 피클이 Slack `#비서-피클`로 알린다.
- 1순위 트랙(01)의 마감(2027-01-04 13:00)이 지나면 이 보드를 02 → 03 순으로 다시 채운다.
