# 01 · itch.io · 웹 미니앱 — TASKS

실행 중인 작업 목록 (샘플 아님) · 실험: 🎮 itch.io · 웹 미니앱 ([PLAN.md](PLAN.md))

**상태**: `TODO` → `IN_PROGRESS` → `REVIEW` → `WAIT_APPROVAL` → `DONE`

| ID | 담당 AI | 상태 | 작업 | 입력 | 산출물 | 완료 기준 | 기한 (KST) |
|---|---|---|---|---|---|---|---|
| T-01 | Gemini | REVIEW | itch.io 무료 HTML5 미니게임 수익화·유입 상위 패턴 & 차기 게임잼(1월 중) 3선 조사 | `PLAN.md` · itch.io 게임 2종 링크 | [T-01-gemini.md](research/T-01-gemini.md) · [HANDOFF H-001](../../HANDOFF.md#h-001--2026-12-31) | 상위 패턴 5개 이상(근거 링크·확인 날짜) + 차기 잼 3선(마감·상금·참가 조건·링크) | 2027-01-02 |
| T-02 | Claude Code | DONE | `Runaway Bowl` PC 임베드 높이(`800→860`) 및 모바일/재플레이 전환 개선 포인트 정리 (**코드 수정은 사용자 확인 후**) | `PLAN.md` · `Runaway Bowl` 소스 | [T-02-claude-code.md](dev/T-02-claude-code.md) · [HANDOFF H-003](../../HANDOFF.md#h-003--2026-12-31) · 개선 포인트 목록 · [PR #2 Runaway Bowl](https://github.com/Han-Jae-Won/runaway-bowl/pull/2) 머지 `3bbcf04` · [PR #1 Don't Let It Fly!](https://github.com/Han-Jae-Won/dont-let-it-fly/pull/1) 머지 `af9b908` · A-001·A-006·A-007 DONE | 높이 860안 + 모바일/재시작 개선안을 우선순위·예상 난이도와 함께 정리. 실제 코드 수정·재업로드는 `APPROVAL.md` A-001 승인 후 | 2027-01-03 |
| T-03 | Meta Muse | REVIEW | 2027-01-04 13:00 게임잼 투표 오픈용 짧은 영어/국문 훅 카피 3안씩 제작 | `PLAN.md` · 게임 2종 링크 | [T-03-meta-muse.md](content/T-03-meta-muse.md) · [HANDOFF H-002](../../HANDOFF.md#h-002--2026-12-31) · devlog 게시 완료(01-T-04): [devlog](https://han-jae-won.itch.io/dont-let-it-fly/devlog/1943699/two-tiny-games-one-jam-runaway-pins-and-a-stolen-airplane) | 각 안에 훅 1줄·본문·CTA·해시태그, 두 게임 모두 커버, 채널별(Instagram·Threads·X·Reddit) 변형 포함 | 2027-01-03 |
| T-04 | Pickle | IN_PROGRESS | `APPROVAL.md` 대기 건 검토, 투표 오픈 알림/커뮤니티 반응(댓글·`r/itchio` 모드메일 회신) 확인 및 외부 게시·등록 실행 | `APPROVAL.md` · T-03 카피 · `PLAN.md` | 반응 요약 · 승인 요청 `WAIT` 항목 · 게시 링크(승인 후) · [itch.io devlog 게시 완료(2026-12-31)](https://han-jae-won.itch.io/dont-let-it-fly/devlog/1943699/two-tiny-games-one-jam-runaway-pins-and-a-stolen-airplane) | ① `APPROVAL.md` 대기 건 상태 정리 ② 댓글·`r/itchio` 모드메일 회신 확인·기록 ③ 투표 오픈(01-04 13:00) 알림 준비 ④ 외부 게시·등록은 **승인 후에만** 실행 | 2027-01-04 13:00 |

## 진행 메모
- **2026-12-31 · 01-T-02 완료(DONE)**: 사용자 승인으로 PR 2건 머지 + itch.io 새 ZIP 재업로드 완료. Runaway Bowl PR #2 머지 커밋 `3bbcf0462d7400f300d2009f2aa919af480d59df`(`runaway-bowl-t02.zip`, 1.1MB, 브라우저 실행 1개·1280×860·Portrait·Public 유지, `P / R` 줄·`KeyR` 수정 라이브 확인, `downloads/itch-runaway-bowl-t02-live.png`), Don't Let It Fly! PR #1 머지 커밋 `af9b9087861e8b3c1a5f2f75fcae4f2f75f2c41b`(`dont-let-it-fly-t02.zip`, 45KB, 브라우저 실행 1개·1280×720·Portrait·Public 유지, 엔딩 CTA 라이브 확인, `downloads/itch-dont-let-it-fly-t02-live.png`). 기존 zip 2개는 itch.io에서 삭제, 로컬 롤백용 `work/itch-submit/*.zip`은 보존. **업로드 전 기준 수치(2026-12-31 19:20 KST)**: Runaway Bowl Views 32 / Browser plays 6 / Downloads 0 / Followers 0(계정) · Don't Let It Fly! Views 22 / Browser plays 4 / Downloads 0 / Followers 0(계정).
- **2026-12-31 · 01-T-02**: **A-001 DONE** — Runaway Bowl itch.io 임베드 Height 800 → 860 반영, 공개 페이지에서 `P / R — Pause / Quick Restart` 줄까지 잘림 없음 확인(`downloads/itch-runaway-bowl-h860.png`). PR 2건 오픈·머지 가능(MERGEABLE), 머지·재업로드는 승인 대기(`APPROVAL.md` A-006·A-007 `WAIT`): [Runaway Bowl PR #2](https://github.com/Han-Jae-Won/runaway-bowl/pull/2) (`4294ae5`, `npm run verify` 23/23 통과), [Don't Let It Fly! PR #1](https://github.com/Han-Jae-Won/dont-let-it-fly/pull/1) (`0faec7e`).
- **2026-12-31 · 01-T-02**: Claude Code 변경 초안 저장 — 임베드 높이 1280×860 권장(A-001), Runaway Bowl 재시작·모바일 수정 4건(A-007), Don't Let It Fly! 엔딩 CTA·교차 링크·팔로우(A-006). `APPROVAL.md`에 A-006·A-007을 `WAIT`로 올리고 A-001을 정리했다. diff 파일 2개(`T-02-runaway-bowl.patch`, `T-02-dont-let-it-fly.patch`)는 `dev/`에 첨부·저장 완료.
- **2026-12-31 · 01-T-04**: 사용자 승인(`"Meta Muse가 만든 itch.io devlog 지금 올려 줘"`)으로 T-03 devlog 초안을 Don't Let It Fly! devlog에 **Published**로 게시 완료 — [Two tiny games, one jam: runaway pins and a stolen airplane](https://han-jae-won.itch.io/dont-let-it-fly/devlog/1943699/two-tiny-games-one-jam-runaway-pins-and-a-stolen-airplane) (Post type `General Update or Announcement`, 태그 `AIGameJam`). 스크린샷 `downloads/itch-devlog-t04-posted.png`. `IN_PROGRESS` 유지 — 2027-01-04 13:00 투표 오픈 SNS 게시(승인 후)가 남음.

## 상태 규칙
- 담당 AI는 자기 행(과 상태 칸)만 바꾼다. 루트 `TASKS.md`의 같은 ID 행 상태도 맞춘다.
- `WAIT_APPROVAL`은 루트 `APPROVAL.md`에 같은 트랙·TASK ID를 적은 `WAIT` 항목이 있어야 한다.
- `DONE`은 완료 기준을 모두 충족하고 산출물 링크가 있을 때만.
- 기한이 지난 작업은 피클이 Slack `#비서-피클`로 알린다.

## 새 행 복사용

```
| T-05 |  | TODO |  |  |  |  | YYYY-MM-DD |
```
