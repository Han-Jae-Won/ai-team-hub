# 02 · 크몽 · 외주 개발 제안 자동화 — TASKS

실행 중인 작업 목록 · 트랙: 💼 크몽 · 외주 개발 제안 자동화 ([PLAN.md](PLAN.md))

**상태**: `TODO` → `IN_PROGRESS` → `REVIEW` → `WAIT_APPROVAL` → `DONE`

| ID | 담당 AI | 상태 | 작업 | 입력 | 산출물 | 완료 기준 | 기한 (KST) |
|---|---|---|---|---|---|---|---|
| T-01 | Gemini | REVIEW | 크몽·외주 개발 발주 트렌드·단가 밴드 리서치 (재택 · Java/Spring Boot/React 기준) | `PLAN.md` | [조사 메모](research/T-01-gemini.md) · [H-004](../../HANDOFF.md#h-004--2026-12-31) | 최근 발주 10건 이상 분석(기술스택·단가·기간·경쟁 제안 수), 단가 밴드 3구간, 추천 포지셔닝 1개, 근거 링크·확인 날짜 | 2027-01-04 |
| T-02 | Claude Code | REVIEW | 제안서/포트폴리오 템플릿 · 제안 자동 점검 스크립트 | `PLAN.md` · T-01 결과 | [정리·테스트 결과](dev/T-02-claude-code.md) · [템플릿](dev/proposal-template.md) · [예시](dev/proposal-example.md) · [점검 스크립트](dev/check_proposal.py) · [테스트](dev/test_check_proposal.py) · [패치](dev/02-T-02.patch) · [H-006](../../HANDOFF.md#h-006--2026-12-31) | 제안서 템플릿(문제 이해→해결→일정→단가→질문)과 점검 스크립트(금지표현·누락 항목·개인정보 포함 여부) 실행 결과 | 2027-01-05 |
| T-03 | Meta Muse | REVIEW | 크몽 서비스 소개 카피 · 썸네일 기획 | `PLAN.md` · T-01 결과 | [T-03-meta-muse.md](content/T-03-meta-muse.md) · [H-005](../../HANDOFF.md#h-005--2026-12-31) | 서비스 3개 이내, 각 카피 3안·썸네일 문구·이미지 프롬프트, 과장 표현 없음, 단가·기간은 `[미정]` 자리표시자 | 2027-01-05 |
| T-04 | Pickle | TODO | 신규 공고 감시 세팅 · 지원 후보 요약 · 제안 초안 준비 · 승인 후 제출 | `PLAN.md` · T-02·T-03 산출물 · `APPROVAL.md` | 감시 목록 · 후보 요약 · 승인 요청 `WAIT` · 제출 기록(승인 후) | 매일 신규 공고 확인 루틴 등록, 후보 5건 요약(링크·예산·재택 여부), 외부 제출·메시지 발송은 **`APPROVAL.md` 승인 후에만** 실행 | 2027-01-06 |

## 상태 규칙
- 담당 AI는 자기 행(과 상태 칸)만 바꾼다. 루트 `TASKS.md`의 같은 ID 행 상태도 맞춘다.
- `WAIT_APPROVAL`은 루트 `APPROVAL.md`에 같은 트랙·TASK ID를 적은 `WAIT` 항목이 있어야 한다.
- `DONE`은 완료 기준을 모두 충족하고 산출물 링크가 있을 때만.
- 특정 의뢰인·건의 이름·연락처는 이 표에도 적지 않는다.

## 새 행 복사용

```
| T-05 |  | TODO |  |  |  |  | YYYY-MM-DD |
```
