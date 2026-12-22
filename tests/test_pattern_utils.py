import unittest

from src.pattern_utils import calculate_pattern, generate_pattern_dict


class PatternUtilsTest(unittest.TestCase):
    def test_calculate_pattern(self):
        assert calculate_pattern("weary", "crane") == (0, 1, 2, 1, 0)
        assert calculate_pattern("meets", "weary") == (0, 2, 0, 0, 0)

    def test_calculate_pattern_with_repeated_letters(self):
        assert calculate_pattern("eerie", "erase") == (2, 0, 1, 0, 2)

    def test_generate_pattern_dict(self):
        pattern_dict = generate_pattern_dict(["weary", "bears", "crane"])

        assert pattern_dict["crane"][(2, 2, 2, 2, 2)] == {"crane"}
        assert pattern_dict["crane"][(0, 1, 2, 0, 1)] == {"bears", "weary"}


if __name__ == "__main__":
    unittest.main()
