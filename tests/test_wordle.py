import io
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout

from src.cache_utils import PatternCache
from wordle import N_GUESSES, print_summary, simulate_games


class WordleTest(unittest.TestCase):
    def test_print_summary(self):
        output = io.StringIO()
        with redirect_stdout(output):
            print_summary(4, Counter({1: 2, 3: 1}), ["bears"])

        summary = output.getvalue()
        assert "Games: 4" in summary
        assert "Wins: 3/4 (75.0%)" in summary
        assert "Average guesses (wins): 1.67" in summary
        assert "  1: 2" in summary
        assert "  3: 1" in summary
        assert "  Failed: 1" in summary

    def test_print_summary_without_games(self):
        output = io.StringIO()
        with redirect_stdout(output):
            print_summary(0, Counter(), [])

        summary = output.getvalue()
        assert "Wins: 0/0 (0.0%)" in summary
        assert "Average guesses (wins): N/A" in summary

    def test_simulate_games(self):
        dictionary = ["crane", "weary", "bears"]
        with tempfile.TemporaryDirectory() as cache_dir:
            pattern_cache = PatternCache(dictionary, cache_dir, "wordle")
            pattern_cache.pre_compute()
            guess_counts, failures = simulate_games(
                dictionary,
                dictionary,
                pattern_cache,
                first_guess="crane",
            )

        assert failures == []
        assert sum(guess_counts.values()) == len(dictionary)
        assert guess_counts[1] == 1
        assert all(1 <= num_guesses <= N_GUESSES for num_guesses in guess_counts)


if __name__ == "__main__":
    unittest.main()
