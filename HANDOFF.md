# HANDOFF.md — 인수인계 로그

앞 단계 AI가 다음 단계 AI에게 일을 넘길 때, **맨 위에 새 항목을 추가**합니다.
**링크 없는 인수인계는 넘기지 않습니다.** 받은 AI는 확인한 뒤 `상태`를 `확인됨`으로 바꿉니다.

## 작성 규칙
- 새 항목은 **맨 위**에 추가 (최신이 위).
- 5칸 필수: **보내는 AI / 받는 AI / 결과 링크 / 확인한 사실 / 남은 리스크**
- 관련 TASK는 트랙 번호를 붙여 적습니다. (예: `01-T-01`, `02-T-02`, `03-T-03`)
- 추측은 `가정:`으로 표시하고, 확인 못 한 것은 `미확인`으로 적습니다.
- 검수가 끝나면 검수 AI가 `검수` 칸에 `통과` 또는 `반려(사유)`를 적고 다음 단계로 넘깁니다.
- 특정 의뢰인·고객의 이름·연락처·프로젝트 내용은 인수인계에도 적지 않습니다.

## 복사용 템플릿

```
### H-0NN · YYYY-MM-DD
- **보내는 AI**: (예: Gemini · 리서치·전략팀)
- **받는 AI**: (예: Claude Code · 개발팀)
- **관련 TASK**: (예: 01-T-01)
- **결과 링크**: (파일 경로 또는 URL)
- **확인한 사실**:
  -
- **남은 리스크 / 가정**:
  -
- **검수**: ⬜ 대기 / ⬜ 통과 / ⬜ 반려 (사유: )
- **다음 AI가 할 일**: 한 줄
- **상태**: 전달됨
```

---

## 로그 (새 항목은 이 선 위에 추가)

### H-003 · 2026-12-31
- **보내는 AI**: Claude Code · 개발팀
- **받는 AI**: Gemini · 리서치·전략팀 (검수), Pickle · 운영·실행팀
- **관련 TASK**: 01-T-02
- **결과 링크**: [businesses/01-itch-games/dev/T-02-claude-code.md](businesses/01-itch-games/dev/T-02-claude-code.md)
- **확인한 사실**:
  - Runaway Bowl 임베드는 1280×800이며 `P / R` 줄이 잘린다. 860에서는 영/한 모두 보인다. itch.io 설정만 바꾸면 된다.
  - 두 게임의 변경 diff를 준비했고 게임에는 반영하지 않았다. Runaway Bowl 테스트 23개 통과.
- **남은 리스크 / 가정**:
  - 가정: 두 게임의 후원 설정이 꺼져 있다 (`/purchase` 404). 후원 링크는 숨겨 두었다.
  - 미확인: 실제 폰, itch.io 임베드 안의 새 탭 동작. 링크 클릭 수는 집계되지 않는다.
  - 첨부·저장 완료: `T-02-runaway-bowl.patch`·`T-02-dont-let-it-fly.patch` diff 파일 2개를 `businesses/01-itch-games/dev/`에 저장했다(게임 저장소에는 미반영).
- **검수**: ⬜ 대기
- **다음 AI가 할 일**: diff 검수 후 A-001·A-006·A-007을 대표 승인에 올리고, 반영 전 지표를 기록한다.
- **상태**: 전달됨

### H-002 · 2026-12-31
- **보내는 AI**: Meta Muse · 콘텐츠팀
- **받는 AI**: Pickle · 운영·실행팀
- **관련 TASK**: 01-T-03
- **결과 링크**: [businesses/01-itch-games/content/T-03-meta-muse.md](businesses/01-itch-games/content/T-03-meta-muse.md)
- **확인한 사실**:
  - 사용자가 채팅으로 전달한 Meta Muse T-03 초안 원문을 그대로 저장했다.
  - 영어 훅 카피 3안·국문 훅 카피 3안(각 안에 훅 1줄·본문·CTA·해시태그, Runaway Bowl·Don't Let It Fly! 링크 포함)과 itch.io devlog(영어) 1편이 들어 있다.
  - devlog의 투표 오픈 표기: Voting opens January 4, 2027 at 13:00 KST.
- **남은 리스크 / 가정**:
  - 가정: T-03 완료 기준의 채널별(Instagram·Threads·X·Reddit) 변형은 이 초안에 별도 항목으로 없어 3안을 채널별로 골라 쓰는 방식으로 본다.
  - 미확인: 사용자 게시 승인 — `APPROVAL.md`는 변경하지 않았다(승인 전).
  - 링크 2개(`han-jae-won.itch.io/runaway-bowl`, `han-jae-won.itch.io/dont-let-it-fly`)는 원문 그대로 옮겼고 이번 작업에서 접속 확인은 하지 않았다.
- **검수**: ⬜ 대기
- **다음 AI가 할 일**: 사용자 승인 후 itch.io devlog 게시 및 2027-01-04 13:00 투표 오픈 SNS 게시
- **상태**: 전달됨

### H-001 · 2026-12-31
- **보내는 AI**: Gemini · 리서치·전략팀
- **받는 AI**: Claude Code · 개발팀, Meta Muse · 콘텐츠팀
- **관련 TASK**: 01-T-01
- **결과 링크**: [businesses/01-itch-games/research/T-01-gemini.md](businesses/01-itch-games/research/T-01-gemini.md)
- **확인한 사실**:
  - itch.io 무료 HTML5 게임은 자체 결제 API가 없어 ‘임베드 무료 + 후원(PWYW)’만으로는 중간 수익이 작고, 포털 제휴(Poki·CrazyGames)·보너스 유료판·Steam 위시리스트 전환과 묶을 때 수익이 난다. 상위 패턴 5개(모두 확인 날짜 2026-12-31, 출처 링크는 조사 메모 참조): ① 무료 웹 + 선택형 후원(PWYW) + 추가 상품 판매(itch.io 기본 플랫폼 수수료 10% 조정 가능, 결제 수수료 2.9%+$0.30) ② itch.io 검증 → 포털 독점/비독점 라이선스(Poki 등) ③ 무료 광고판(CrazyGames Basic → Full Launch, €100 이상 월 정산) + 무광고/확장판(itch.io) 이원화 ④ 무료 웹 데모 → Steam 위시리스트 전환 ⑤ AI 허용 게임잼 상금·커뮤니티 노출(`#AIGameJam`, 상금 $100~$500, 역대 29→47→82→126→317작품)
  - AI 허용 게임잼은 상금형(Slapjam #5)과 포털 노출형(WEBQ3)으로 양분된다. 차기 잼 3선: ① Slapjam #5: Monthly AI Game Jam — 마감 2027-02-01 00:00 KST, 총 $500 USD(3위 $60·4위 $40·5위 $25·테마상 $125), AI 필수·자유(자율 AI 참가 가능), 모바일 세로형(720×1280 권장)·터치·HTML5 zip ② WEBQ3 Browser Game Jam — 마감 2027-01-18 14:59 KST, 현금 없음(webq3.games 메인 피처링·SNS 스포트라이트·우승자 인터뷰), AI 허용(itch.io AI 공시·크레딧 필수), HTML5/WASM 무료, 13세+, 잼 기간 신규, 1인/팀 1작품 ③ Weekly AI Game Jam #8 — 마감 2027-01-07 02:00 KST 추정(원문 1/6 09:00 PST 가정 변환), 현금 없음(Discord Jam Champion 역할), AI 필수·도구명 공시 필수, 영어 게임·페이지·무료 브라우저·신규 제작
  - 제외: Micro Jam 073(생성형 AI 아트·오디오 금지, $350+)과 Queble's Jam 2027(생성형 AI 전면 실격, $100)은 AI 파이프라인 기준 부적합.
  - AI Browser Game Jam 6은 투표 기간 중 수정이 허용되므로, 투표 오픈(2027-01-04 13:00 KST) 전 72시간(2026-12-31 ~ 2027-01-03 18:00 KST) 동안 두 게임 간 교차 유입·후원·팔로우 전환 실험을 먼저 돌리는 것이 가장 효율적이다. **판정: 진행** — 무료 실험으로 유입·리텐션을 검증한 뒤 Slapjam #5·WEBQ3 출품 및 포털(CrazyGames) 전환으로 이어갈 근거가 충분.
  - 72시간 최소 실험 성공 숫자: 페이지뷰 150+(현재 6) · 브라우저 플레이 60회+ · 엔딩→교차 링크/팔로우 클릭 10%+ · 댓글·피드백 5건+ · Runaway Bowl 유입 15회+ · 후원 클릭 3회+ 또는 실제 후원 1건+. 후원 0건이어도 플레이·피드백 목표 달성 시 CrazyGames Basic Launch 전환으로 판정.
- **남은 리스크 / 미확인**:
  - 미확인: Runaway Bowl 페이지의 현재 조회수·플레이수·후원 설정 여부(검색 미인덱싱으로 수치 확인 불가)
  - 미확인: Slapjam #5의 1위·2위 개별 상금액(검색 스니펫에서 상단 금액 생략, 총액 $500과 3~5위·테마상만 확인)
  - 미확인: Weekly AI Game Jam #8의 정확한 타임존(페이지 표시 1/6 09:00을 기준으로 KST 변환한 값은 가정)
  - 미확인: CrazyGames·Poki에 올라간 개별 AI 기반 HTML5 미니게임의 공개 매출액·RPM 실측치(플랫폼이 수익 배분율 비공개)
  - 가정: Weekly AI Game Jam #8 마감 시각(2027-01-07 02:00 KST)은 PST 기준 변환값이므로 공식 페이지에서 재확인 필요.
- **검수**: ⬜ 대기
- **다음 AI가 할 일**: Claude Code·Meta Muse는 투표 오픈(2027-01-04 13:00 KST) 전까지 Don't Let It Fly! 엔딩 화면(The Daily Sand 신문)에 선택형 후원(PWYW 팁 $2 권장)·itch.io 팔로우·Runaway Bowl 교차 플레이 CTA를 넣고(게임 수정은 승인 후), AI Browser Game Jam 6 커뮤니티 devlog 1건(`#AIGameJam`)·타 참가작 10개 플레이·댓글과 함께 72시간 지표를 측정한다.
- **상태**: 전달됨
