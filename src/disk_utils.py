import pickle
from pathlib import Path


def get_pattern_dict_fname(chunk_no=None, cache_dir=".", cache_key=""):
    suffix = f"_{chunk_no}" if chunk_no else ""
    prefix = f"{cache_key}_" if cache_key else ""
    return Path(cache_dir) / f"{prefix}pattern_dict{suffix}.p"


def load_pattern_dict(chunk_no=None, cache_dir=".", cache_key=""):
    """Load the cache."""
    fname = get_pattern_dict_fname(chunk_no, cache_dir, cache_key)
    with fname.open("rb") as file:
        return pickle.load(file)


def save_pattern_dict(pattern_dict, chunk_no=None, cache_dir=".", cache_key=""):
    fname = get_pattern_dict_fname(chunk_no, cache_dir, cache_key)
    fname.parent.mkdir(parents=True, exist_ok=True)
    with fname.open("wb") as file:
        pickle.dump(pattern_dict, file)


def load_word_dictionary(fname, verbose=True):
    with Path(fname).open(encoding="utf8") as ifp:
        dictionary = [x.strip() for x in ifp.readlines()]
    if not is_valid_dictionary(dictionary):
        print("Dictionary contains words of different length.")
        raise AssertionError

    if verbose:
        print(f"Loaded dictionary {fname} with {len(dictionary)} words...")

    return dictionary


def is_valid_dictionary(dictionary):
    num_lengths = len({len(x) for x in dictionary})
    return bool(num_lengths == 1)
