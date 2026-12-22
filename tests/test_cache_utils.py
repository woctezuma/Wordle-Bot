import tempfile
import unittest
from unittest.mock import patch

from src.cache_utils import PatternCache, pre_compute_patterns
from src.disk_utils import load_pattern_dict
from src.pattern_utils import generate_pattern_dict


class PatternCacheTest(unittest.TestCase):
    def setUp(self):
        self.dictionary = ["crane", "weary", "bears"]

    def test_pre_compute_patterns_creates_missing_cache(self):
        with tempfile.TemporaryDirectory() as cache_dir:
            num_chunks = pre_compute_patterns(
                self.dictionary,
                cache_dir,
                "wordle",
            )
            pattern_cache = PatternCache(self.dictionary, cache_dir, "wordle")

            assert num_chunks == 1
            assert pattern_cache.get_fname(1).is_file()
            assert pattern_cache.get_pattern("crane")[(2, 2, 2, 2, 2)] == {
                "crane",
            }

    def test_pre_compute_reuses_existing_cache(self):
        with tempfile.TemporaryDirectory() as cache_dir:
            pattern_cache = PatternCache(self.dictionary, cache_dir, "wordle")
            with patch(
                "src.cache_utils.generate_pattern_dict",
                wraps=generate_pattern_dict,
            ) as generate:
                pattern_cache.pre_compute()
                pattern_cache.pre_compute()

            assert generate.call_count == 1

    def test_cache_is_specific_to_game_and_dictionary(self):
        wordle_cache = PatternCache(self.dictionary, "cache", "wordle")
        dungleon_cache = PatternCache(self.dictionary, "cache", "dungleon")
        changed_dictionary_cache = PatternCache(
            [*self.dictionary, "apple"],
            "cache",
            "wordle",
        )

        assert wordle_cache.get_fname(1) != dungleon_cache.get_fname(1)
        assert wordle_cache.get_fname(1) != changed_dictionary_cache.get_fname(1)

    def test_loaded_chunk_is_reused(self):
        with tempfile.TemporaryDirectory() as cache_dir:
            pattern_cache = PatternCache(self.dictionary, cache_dir, "wordle")
            pattern_cache.pre_compute()

            with patch(
                "src.cache_utils.load_pattern_dict",
                wraps=load_pattern_dict,
            ) as load:
                pattern_cache.get_pattern("crane")
                pattern_cache.get_pattern("weary")

            assert load.call_count == 1


if __name__ == "__main__":
    unittest.main()
