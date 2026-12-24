"""정수 수식 파서의 반환 규약과 잘못된 입력 처리를 검증합니다."""

import sys
import unittest

from src.validator import OPERATORS, parse_expression


class TestParseExpression(unittest.TestCase):
    """연산자와 음수 부호를 구별하고 수식 전체를 검사합니다."""

    def test_operator_order(self) -> None:
        """연산자 순서가 고정된 튜플인지 확인합니다."""
        self.assertEqual(OPERATORS, ("+", "-", "*", "/"))

    def test_valid_expressions(self) -> None:
        """피연산자 순서와 연산자 인덱스, 세 값의 자료형을 확인합니다."""
        cases = {
            "10 + 20": (10, 20, 0),
            "100 - 30": (100, 30, 1),
            "7 * 8": (7, 8, 2),
            "20 / 4": (20, 4, 3),
            " 10 + 20 ": (10, 20, 0),
            "-10 + 3": (-10, 3, 0),
            "10 - -3": (10, -3, 1),
            "-5 * -2": (-5, -2, 2),
            "10 / 0": (10, 0, 3),
            "001 + 002": (1, 2, 0),
            "\t-12 / -4\t": (-12, -4, 3),
            "0 - -7": (0, -7, 1),
            "2 + -3": (2, -3, 0),
            "-0 / -0": (0, 0, 3),
            "-001\t-\t-002": (-1, -2, 1),
            "9223372036854775808 + 1": (2**63, 1, 0),
            "  7   * \t 8\t ": (7, 8, 2),
        }
        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                result = parse_expression(expression)
                self.assertIs(type(result), tuple)
                self.assertEqual(result, expected)
                for value in result:
                    self.assertIs(type(value), int)

    def test_invalid_expressions(self) -> None:
        """구분자 누락, 잘못된 토큰, 허용하지 않은 문자를 거부합니다."""
        missing_separators = (
            "10+20",
            "10 +20",
            "10+ 20",
            "10--3",
            "10 --3",
            "2+-3",
            "-5*-2",
            "10/0",
        )
        invalid_syntax = (
            "",
            "   ",
            "\t ",
            "10 +",
            "* 20",
            "10",
            "abc + 20",
            "2.5 + 3",
            "10 + 20 + 30",
            "10 % 3",
            "10 ** 2",
            "10 // 2",
            "10 + +2",
            "10 - --2",
            "1 0 + 2",
            "1 + - 2",
            "3 * 4x",
            "1 + 2\n3 + 4",
            "1 2",
            "1 + 2 3",
            "- 1 + 2",
            "--1 + 2",
            "+1 + 2",
            "1 + 2e3",
            "1_000 - 2",
            "(1 + 2)",
            "x1 + 2",
        )
        invalid_characters = (
            "1 + 2\n",
            "\r\n1 + 2",
            "1\r\n+ 2",
            "1 +\v2",
            "1\f+ 2",
            "1 + 2\0",
            "1 \x1c + 2",
            "1\u00a0+ 2",
            "1 +\u30002",
            "1 + 2\u2028",
            "１ + 2",
            "1 + ٢",
            "1 ＋ 2",
            "1 − 2",
            "1 × 2",
            "1 ÷ 2",
        )
        cases = missing_separators + invalid_syntax + invalid_characters
        for expression in cases:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    parse_expression(expression)

    def test_non_string_inputs(self) -> None:
        """문자열 이외의 값은 변환을 시도하기 전에 거부합니다."""
        values: tuple[object, ...] = (None, 123, True, 1.5, [], {}, b"1 + 2")
        for value in values:
            with self.subTest(value=value):
                self.assertRaises(TypeError, parse_expression, value)

    def test_integer_conversion_limit(self) -> None:
        """실행 환경의 정수 변환 한도와 한 자리 초과를 구분합니다."""
        get_limit = getattr(sys, "get_int_max_str_digits", None)
        limit = get_limit() if get_limit else 0
        if not limit:
            self.skipTest("이 환경에는 정수 변환 자릿수 제한이 없습니다.")

        digits = "1" + "0" * (limit - 1)
        expected = (10 ** (limit - 1), 0, 0)
        self.assertEqual(parse_expression(f"{digits} + 0"), expected)
        with self.assertRaisesRegex(ValueError, "자릿수"):
            parse_expression(f"0 + {digits}0")
