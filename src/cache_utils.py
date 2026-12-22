from hashlib import sha256
from pathlib import Path

from src.chunk_utils import chunks, get_num_chunks
from src.disk_utils import (
    get_pattern_dict_fname,
    load_pattern_dict,
    save_pattern_dict,
)
from src.pattern_utils import generate_pattern_dict


class PatternCache:
    def __init__(self, all_dictionary, cache_dir=".", game_name=""):
        self.all_dictionary = list(all_dictionary)
        self.cache_dir = Path(cache_dir)
        self.num_chunks = get_num_chunks(self.all_dictionary)
        dictionary_hash = sha256(
            "\n".join(self.all_dictionary).encode("utf8"),
        ).hexdigest()
        self.cache_key = f"{game_name}_{dictionary_hash}" if game_name else ""
        self._chunk_by_word = {
            word: chunk_no
            for chunk_no, dictionary_chunk in enumerate(
                chunks(self.all_dictionary),
                start=1,
            )
            for word in dictionary_chunk
        }
        self._loaded_chunk_no = None
        self._loaded_pattern_dict = None

    def get_fname(self, chunk_no):
        return get_pattern_dict_fname(chunk_no, self.cache_dir, self.cache_key)

    def pre_compute(self):
        all_words = set(self.all_dictionary)
        for chunk_no, dictionary_chunk in enumerate(
            chunks(self.all_dictionary),
            start=1,
        ):
            fname = self.get_fname(chunk_no)
            print(f"[{chunk_no}/{self.num_chunks}] Processing {fname}")
            if not fname.exists():
                pattern_dict = generate_pattern_dict(dictionary_chunk, all_words)
                save_pattern_dict(
                    pattern_dict,
                    chunk_no,
                    self.cache_dir,
                    self.cache_key,
                )

    def load_chunk(self, chunk_no):
        if chunk_no != self._loaded_chunk_no:
            self._loaded_pattern_dict = load_pattern_dict(
                chunk_no,
                self.cache_dir,
                self.cache_key,
            )
            self._loaded_chunk_no = chunk_no
        return self._loaded_pattern_dict

    def get_pattern(self, guess_word):
        chunk_no = self._chunk_by_word[guess_word]
        return self.load_chunk(chunk_no)[guess_word]


def pre_compute_patterns(all_dictionary, cache_dir=".", game_name=""):
    pattern_cache = PatternCache(all_dictionary, cache_dir, game_name)
    pattern_cache.pre_compute()
    return pattern_cache.num_chunks
