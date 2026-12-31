#!/usr/bin/env python3
"""외주 제안서를 제출하기 전에 점검한다. (Python 3.9+, 추가 설치 없음)

사용법:
    python3 check_proposal.py 제안서.md [다른제안서.md ...]
    python3 check_proposal.py - < 제안서.md      # 표준 입력
    python3 check_proposal.py --json 제안서.md   # 자동화용 출력

종료 코드: 0 통과(경고는 있을 수 있음) / 1 고칠 것 있음 / 2 파일을 읽지 못함
개인정보는 결과에도 가려서 출력한다.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import date

ERROR, WARN = "오류", "경고"


def spaced(word):
    """글자 사이에 공백을 넣어 피한 표현도 찾는다."""
    return r"\s*".join(re.escape(ch) for ch in word)


# (이름, 정규식)
BANNED = [
    ("100% 장담", r"(?:1\s*0\s*0\s*(?:%|퍼센트|프로)|백\s*(?:퍼센트|프로))[^\n.]{0,10}?"
                r"(?:보장|만족|완벽|완료|성공|해결|환불|책임|가능)"
                r"|(?:만족|성공|해결|환불)(?:도|률|율)?\s*(?:1\s*0\s*0\s*(?:%|퍼센트|프로)|백\s*(?:퍼센트|프로))"),
    ("보장", r"보\s*장"),
    ("무조건", spaced("무조건") + r"(?!부)"),
    ("최저가", r"최\s*저\s*(?:가|단\s*가|금\s*액|비\s*용)|업\s*계\s*최\s*저"),
    ("최고·유일", r"(?:업계|국내|크몽)\s*(?:1\s*위|최고|유일|최초)|최고의|유일한\s*(?:전문가|개발자|업체)"),
    ("완벽", r"완벽(?:하게|한|히|\s*(?:보장|구현|해결|대응|지원))"),
    ("무결점", r"무결점|(?:버그|오류|장애)\s*(?:제로|0\s*%)"),
    ("무제한", r"(?:무제한|무한)\s*(?:수정|A/?S|지원)|(?:수정|A/?S|지원)[은는도이가]?\s*(?:무제한|무한)"),
    ("평생", r"평생\s*(?:무상|무료|A/?S|보증|지원|책임)"),
    ("절대·반드시 장담", r"절대로?\s*(?:오류|문제|장애|실패|버그)|반드시\s*(?:성공|해결)"),
]
# "보장하지 않습니다"처럼 약속하지 않는다는 문장은 경고로 낮춘다
NOT_PROMISED = re.compile(
    r"^[은는을를이가도]?\s*(?:(?:하|드리|해\s*드리)지\s*(?:않|못)|(?:할|드릴|해\s*드릴)\s*수\s*(?:는\s*)?없|어렵|못\s*합)")

# 기능·기술 설명으로 흔히 쓰는 문장도 경고로 낮춘다 (쇼핑몰 '최저가 비교', DB '정합성 보장')
FEATURE_AFTER = re.compile(r"^격?\s*(?:비교|검색|조회|정렬|표시|알림|입력|필터|노출|API|수집)")
TECH_BEFORE = re.compile(r"(?:정합성|무결성|일관성|원자성|멱등성|순서|동시성|트랜잭션|격리)[을를]?\s*$")

PHONE = re.compile(
    r"(?<![\d.\-])(?:\+?82[\s.\-]*\(?0?\)?|0)"
    r"(?:1[016789]|2|[3-6][1-5]|70|50\d?)[\s./\-)]{0,3}\d{3,4}[\s./\-]{0,3}\d{4}(?!\d)")
PHONE_KO = re.compile(r"(?<!\d)(?=[\d\s]*[공일])[공0]\s*[일1]\s*[공0][\s\-]*[공영일이삼사오육칠팔구\d][공영일이삼사오육칠팔구\d\s\-]{5,}")
EMAIL = re.compile(
    r"[A-Za-z0-9._%+\-]+\s*(?:@|\(at\)|\[at\]|골뱅이)\s*[A-Za-z0-9\-]+"
    r"(?:\s*(?:\.|\(dot\)|\[dot\])\s*[A-Za-z0-9\-]+)+", re.I)
RRN = re.compile(r"(?<!\d)(\d{2})(\d{2})(\d{2})\s*-?\s*([1-8])[\d*]{6}(?![\d*])")
CONTACT = re.compile(r"open\.kakao\.com/\S+|(?:카카오톡|카톡|텔레그램|라인)\s*(?:ID|아이디)", re.I)

TECH = re.compile(
    r"(?<![A-Za-z])(?:Java(?:Script)?|TypeScript|Kotlin|Python|PHP|Spring(?:\s*Boot)?|JSP|MyBatis|JPA|"
    r"React|Next\.?js|Vue(?:\.js)?|Angular|Node(?:\.js)?|Express|Django|Flask|FastAPI|Laravel|"
    r"MySQL|MariaDB|Oracle|PostgreSQL|MSSQL|MongoDB|Redis|AWS|GCP|Azure|Docker|Flutter)(?![A-Za-z])"
    r"|자바|스프링|리액트|오라클", re.I)
DURATION = re.compile(
    r"\d+\s*(?:~\s*\d+\s*)?(?:영업일|일|주|개월|달|시간)(?![가-힣]*차)|\d{1,2}\s*월\s*\d{1,2}\s*일|\d{4}-\d{2}-\d{2}")
QUESTION = re.compile(r"\?|(?:나요|까요|가요|습니까|주세요)\s*[.]?\s*$", re.M)
PLACEHOLDER = re.compile(r"\{\{.*?\}\}|\[\s*미정\s*\]")

SECTIONS = {
    "문제 이해": ("문제", "이해", "현황", "배경"),
    "해결 방향": ("해결", "접근", "방안"),
    "일정": ("일정", "기간", "납기"),
    "단가": ("단가", "금액", "견적", "비용"),
    "범위": ("범위",),
    "질문": ("질문", "확인 사항", "확인사항", "문의"),
}


def normalize(line):
    line = unicodedata.normalize("NFKC", line)
    line = re.sub(r"[\u2010-\u2015\u2212]", "-", line)
    return re.sub(r"[\u200b-\u200d\u2060\ufeff]", "", line)


def mask(text):
    """첫 글자만 남기고 숫자와 글자를 가린다."""
    return text[:1] + re.sub(r"[^\s@.\-]", "*", text[1:])


def is_birth(yy, mm, dd, code):
    century = 1900 if code in "1256" else 2000
    try:
        return date(century + int(yy), int(mm), int(dd)) is not None
    except ValueError:
        return False


def split_sections(lines):
    """제목 또는 '일정: 2주' 같은 줄을 기준으로 항목별 내용을 모은다."""
    found, current = {}, []
    for line in lines:
        body = re.sub(r"^[\s#>*■●▶◆\-\[【\d.)]+", "", line).strip()
        label, sep, rest = body.partition(":")
        label = label.strip(" *]】")
        md_heading = bool(re.match(r"\s*#{1,6}\s", line))
        names = [n for n, keys in SECTIONS.items() if any(k in label for k in keys)]
        sentence = re.search(r"(?:\?|다\.?|요\.?)$", label) or "|" in label
        styled = bool(re.match(r"\s*(?:\*\*|[■●▶◆\[【]|\d+[.)]\s)", line))
        if names and len(label) <= 20 and not sentence and (md_heading or sep or styled or label == body and len(label) <= 8):
            if not md_heading and sep and current and not styled:
                # 섹션 안의 '- 금액: ...' 같은 줄: 바깥 섹션을 유지하면서 추가로 기록
                for n in names:
                    found.setdefault(n, []).append(rest)
                for n in current:
                    found[n].append(line)
                continue
            current = names
            for n in current:
                found.setdefault(n, []).append(rest)
        elif md_heading:
            current = []
        else:
            for n in current:
                found[n].append(line)
    return {n: "\n".join(v).strip() for n, v in found.items()}


def check(text):
    """문제 목록을 돌려준다. 각 항목: level, kind, line(없으면 0), message"""
    issues = []

    def add(level, kind, line, message):
        issues.append({"level": level, "kind": kind, "line": line, "message": message})

    lines = [normalize(l) for l in text.splitlines()]
    for no, line in enumerate(lines, 1):
        taken = []
        for name, pattern in BANNED:
            for m in re.finditer(pattern, line, re.I):
                if any(m.start() < e and s < m.end() for s, e in taken):
                    continue
                taken.append(m.span())
                before, after = line[:m.start()], line[m.end():]
                soft = ""
                if m.group().endswith("장") and NOT_PROMISED.match(after):
                    soft = " (약속하지 않는 문장으로 보임, 확인 필요)"
                elif (name == "최저가" and FEATURE_AFTER.match(after)) or (name == "보장" and TECH_BEFORE.search(before)):
                    soft = " (기능·기술 설명으로 보임, 확인 필요)"
                add(WARN if soft else ERROR, "금지표현", no, f"{name}: “{m.group()}”{soft}")
        rrn_spans = []
        for m in RRN.finditer(line):
            if is_birth(*m.groups()):
                rrn_spans.append(m.span())
                add(ERROR, "개인정보", no, f"주민등록번호: {mask(m.group())}")
        for name, pattern in (("전화번호", PHONE), ("전화번호", PHONE_KO), ("이메일", EMAIL)):
            for m in pattern.finditer(line):
                if not any(m.start() < e and s < m.end() for s, e in rrn_spans):
                    add(ERROR, "개인정보", no, f"{name}: {mask(m.group())}")
        if CONTACT.search(line):
            add(WARN, "개인정보", no, "메신저 연락처로 보이는 내용")
        for m in PLACEHOLDER.finditer(line):
            add(ERROR, "미작성", no, f"채우지 않은 자리: {m.group()[:40]}")

    # 채우지 않은 자리는 내용으로 치지 않는다
    filled = [PLACEHOLDER.sub("", l) for l in lines]
    sections = split_sections(filled)

    def content(name):
        return re.sub(r"[\s|\-:*]", "", sections.get(name, ""))

    if not TECH.search("\n".join(filled)):
        add(ERROR, "누락", 0, "기술스택: 사용할 기술 이름이 없음")
    if not content("범위"):
        add(ERROR, "누락", 0, "범위: ‘범위’ 항목이나 내용이 없음")
    elif not re.search(r"제외|미포함|포함하지\s*않|별도", sections["범위"]):
        add(WARN, "누락", 0, "범위: 제외 항목이 없음 (추가 요청 분쟁 예방)")
    if not DURATION.search(sections.get("일정", "")):
        add(ERROR, "누락", 0, "일정: ‘일정’ 항목에 기간이나 날짜가 없음")
    if not QUESTION.search(sections.get("질문", "")):
        add(ERROR, "누락", 0, "질문: ‘질문’ 항목에 물어보는 문장이 없음")
    if not content("문제 이해"):
        add(WARN, "누락", 0, "문제 이해 항목이 없음")
    if not re.search(r"\d[\d,]*\s*(?:천|만|백만)?\s*원", sections.get("단가", "")):
        add(WARN, "누락", 0, "단가: 금액이 없음")
    return issues


def read(path):
    raw = sys.stdin.buffer.read() if path == "-" else open(path, "rb").read()
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    raise ValueError("UTF-8 또는 CP949 텍스트가 아닙니다")


def main(argv=None):
    ap = argparse.ArgumentParser(description="외주 제안서 점검: 금지표현, 누락 항목, 개인정보")
    ap.add_argument("files", nargs="+", help="점검할 텍스트·마크다운 파일 (- 는 표준 입력)")
    ap.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = ap.parse_args(argv)

    code, report = 0, []
    for path in args.files:
        try:
            issues = check(read(path))
        except (OSError, ValueError) as e:
            print(f"{path}: 읽지 못함 ({e})", file=sys.stderr)
            code = 2
            continue
        errors = sum(i["level"] == ERROR for i in issues)
        if errors and code == 0:
            code = 1
        report.append({"file": path, "passed": errors == 0, "issues": issues})
        if not args.json:
            print(f"{'통과' if not errors else '수정 필요'}: {path} (오류 {errors}, 경고 {len(issues) - errors})")
            for i in issues:
                where = f"{i['line']}번째 줄" if i["line"] else "문서 전체"
                print(f"  [{i['level']}] {i['kind']} · {where} · {i['message']}")
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
