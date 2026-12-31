"""실행: python3 -m unittest -v test_check_proposal   (개인정보는 모두 가짜 값)"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_proposal import ERROR, WARN, check

HERE = Path(__file__).parent
GOOD = (HERE / "proposal-example.md").read_text(encoding="utf-8")


def found(text, kind, level=ERROR):
    return [i["message"] for i in check(text) if i["kind"] == kind and i["level"] == level]


class Banned(unittest.TestCase):
    def test_detects(self):
        for s in ("100% 보장합니다", "100 % 완벽 해결", "백프로 만족", "1００％ 보장", "무조건 해결", "무 조건 됩니다",
                  "최저가로 진행", "업계 최저", "업계 1위", "수익 보장", "완벽하게 처리", "수정 무제한", "평생 무상 A/S",
                  "절대 오류 없습니다", "반드시 성공", "버그 제로", "무\u200b조건",
                  "만족도 100%", "무한 수정", "완벽 구현", "최저 가격 제안"):
            with self.subTest(s):
                self.assertTrue(found(GOOD + "\n" + s, "금지표현"))

    def test_ignores_normal_text(self):
        for s in ("CPU 사용률이 100%까지 오릅니다", "무조건부 분기 코드", "테스트 커버리지 100%", "최저 사양은 4GB입니다",
                  "반드시 백업 후 작업합니다"):
            with self.subTest(s):
                self.assertFalse(found(GOOD + "\n" + s, "금지표현"))

    def test_refusal_and_feature_text_is_warning(self):
        for s in ("최저가 비교 화면 개발", "데이터 정합성 보장", "검색 순위는 보장하지 않습니다", "매출은 보장할 수 없습니다", "결과를 100% 보장은 어렵습니다"):
            with self.subTest(s):
                self.assertFalse(found(GOOD + "\n" + s, "금지표현"))
                self.assertTrue(found(GOOD + "\n" + s, "금지표현", WARN))


class Missing(unittest.TestCase):
    def drop(self, start, end=None):
        a = GOOD.index(start)
        return GOOD[:a] + (GOOD[GOOD.index(end):] if end else "")

    def test_each_required_item(self):
        cases = {
            "일정": self.drop("## 3.", "## 4."),
            "범위": self.drop("## 4.", "## 5."),
            "질문": self.drop("## 5."),
            "기술스택": GOOD.replace("Spring Boot", "프레임워크").replace("Java, ", "").replace("MySQL", "DB"),
        }
        for name, text in cases.items():
            with self.subTest(name):
                msgs = found(text, "누락")
                self.assertEqual(len(msgs), 1, msgs)
                self.assertTrue(msgs[0].startswith(name))

    def test_heading_without_content(self):
        text = "Java\n## 일정\n협의\n## 범위\n\n## 질문\n없음\n"
        self.assertEqual({m.split(":")[0] for m in found(text, "누락")}, {"일정", "범위", "질문"})

    def test_plain_text_labels(self):
        text = "문제 이해: 조회가 느림\n기술: Java\n일정: 2주\n금액: 50만원\n범위: API 1개, 디자인 제외\n질문: 버전이 무엇인가요?"
        self.assertEqual(check(text), [])

    def test_empty(self):
        self.assertEqual(len(found("", "누락")), 4)

    def test_other_formats(self):
        text = ("[프로젝트 이해]\n입고 오류\n[작업 범위]\n- 입고 API\n- 앱은 제외\n[작업 일정]\n1. 분석 2일\n2. 수정 1주\n"
                "[견적]\n120만원\n[문의 사항]\n1. 자바 버전이 어떻게 되나요?\n2. 작업 일정에 제한이 있나요?")
        self.assertEqual(check(text), [])


class Privacy(unittest.TestCase):
    def test_detects(self):
        for s in ("010-0000-1234", "01000001234", "010 0000 1234", "010.0000.1234", "+82 10-0000-1234", "02-000-1234",
                  "031-000-1234", "070-0000-1234", "공일공 일이삼사 오육칠팔", "０１０-0000-1234",
                  "test@example.com", "test (at) example.com", "test골뱅이example.com",
                  "900101-1234567", "9001011234567", "900101-1******", "050101-3234567",
                  "010\u20130000\u20131234", "010/0000/1234", "공1공-0000-1234", "연락처:01000001234입니다"):
            with self.subTest(s):
                self.assertTrue(found(GOOD + "\n연락 " + s, "개인정보"))

    def test_ignores_normal_numbers(self):
        for s in ("2027-01-05", "490,000원", "1,200,000 ~ 3,500,000원", "버전 3.2.10", "주문번호 1735600000000",
                  "10.0.10.1234", "@Transactional 적용", "991332-1234567", "0.10 0000 1234",
                  "공일과 평일 모두 가능", "2026/12/31 2027/01/05"):
            with self.subTest(s):
                self.assertFalse(found(GOOD + "\n" + s, "개인정보"))

    def test_output_is_masked(self):
        out = json.dumps(check("무조건 010-0000-1234 test@example.com 900101-1234567"), ensure_ascii=False)
        for secret in ("0000-1234", "example", "1234567"):
            self.assertNotIn(secret, out)


class Files(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, str(HERE / "check_proposal.py"), *args], input=stdin, capture_output=True)

    def test_example_passes_clean(self):
        self.assertEqual(check(GOOD), [])
        self.assertEqual(self.run_cli(str(HERE / "proposal-example.md")).returncode, 0)

    def test_blank_template_fails(self):
        text = (HERE / "proposal-template.md").read_text(encoding="utf-8")
        self.assertTrue(found(text, "미작성"))
        self.assertFalse(found(text, "금지표현"))
        self.assertEqual(self.run_cli(str(HERE / "proposal-template.md")).returncode, 1)

    def test_missing_file_stdin_json_cp949(self):
        self.assertEqual(self.run_cli("없는파일.md").returncode, 2)
        r = self.run_cli("--json", "-", stdin=GOOD.encode("utf-8"))
        self.assertTrue(json.loads(r.stdout)[0]["passed"])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.txt"
            p.write_bytes(GOOD.encode("cp949"))
            self.assertEqual(self.run_cli(str(p)).returncode, 0)


if __name__ == "__main__":
    unittest.main()
