"""파서와 연산 함수의 연결 및 터미널 입출력을 검증합니다."""

import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from src.calculator import calculate, main


def _run_cli(*inputs: str | type[BaseException]) -> str:
    """한 번의 실행에 입력할 수식이나 예외를 순서대로 전달합니다."""
    output = StringIO()
    with patch("builtins.input", side_effect=inputs), redirect_stdout(output):
        main()
    return output.getvalue()


class TestCalculate(unittest.TestCase):
    """수식에 맞는 연산 함수의 결과와 예외를 확인합니다."""

    def test_operations(self) -> None:
        """연산자별 결과와 자료형, 피연산자 순서를 확인합니다."""
        cases = {
            "10 + 20": 30,
            "100 - 30": 70,
            "7 * 8": 56,
            "10 / 4": 2.5,
            "10 / 2": 5.0,
            "-10 + 3": -7,
            "10 - -3": 13,
            "\t001  +\t2 ": 3,
        }
        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                result = calculate(expression)
                self.assertEqual(result, expected)
                self.assertIs(type(result), type(expected))

    def test_invalid_expressions(self) -> None:
        """공백 누락, 미지원 연산자, 실수, 복합 수식을 거부합니다."""
        for expression in ("10+20", "10 % 3", "2.5 + 1", "1 + 2 + 3"):
            with self.subTest(expression=expression):
                self.assertRaises(ValueError, calculate, expression)

    def test_division_by_zero(self) -> None:
        """0과 -0으로 나눌 때 연산 함수의 예외를 전달합니다."""
        for expression in ("10 / 0", "5 / -0"):
            with self.subTest(expression=expression):
                self.assertRaises(ZeroDivisionError, calculate, expression)


class TestCalculatorCLI(unittest.TestCase):
    """오류 후 재입력과 프로그램 종료를 확인합니다."""

    def test_quit(self) -> None:
        """여러 수식을 처리한 뒤 quit에서 입력을 멈춥니다."""
        output = _run_cli("10 + 20", "10 / 4", "quit", "10 / 0")
        self.assertIn("quit", output)
        self.assertIn("= 30\n= 2.5\n", output)
        self.assertNotIn("[오류]", output)

    def test_retry_after_error(self) -> None:
        """오류 원인을 안내하고 같은 실행에서 다음 수식을 계산합니다."""
        cases = {
            "10+20": "공백",
            "10 % 3": "연산자",
            "10 / 0": "0으로 나눌 수 없습니다",
            "9" * 310 + " / 1": "실수 범위",
            "\u300010 + 20": "ASCII",
        }
        for expression, message in cases.items():
            with self.subTest(expression=expression):
                output = _run_cli(expression, "10 - -3", "quit")
                self.assertRegex(output, rf"\[오류\] .*{message}")
                self.assertIn("= 13\n", output)

    def test_integer_limits(self) -> None:
        """입력값과 계산 결과의 정수 자릿수 초과를 구분합니다."""
        get_limit = getattr(sys, "get_int_max_str_digits", None)
        limit = get_limit() if get_limit else 0
        if not limit:
            self.skipTest("이 환경에는 정수 변환 자릿수 제한이 없습니다.")

        digits = "9" * limit
        output = _run_cli(f"{digits}0 + 1", f"{digits} + 1", "7 * 8", "quit")
        self.assertIn("정수 변환 자릿수", output)
        self.assertIn("정수 출력 자릿수", output)
        self.assertIn("= 56\n", output)

    def test_end_of_input(self) -> None:
        """EOF와 Ctrl+C를 받으면 추가 입력 없이 정상 종료합니다."""
        for signal in (EOFError, KeyboardInterrupt):
            with self.subTest(signal=signal):
                output = _run_cli("10 / 4", signal)
                self.assertIn("= 2.5\n", output)
                self.assertNotIn("[오류]", output)
