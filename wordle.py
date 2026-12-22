import argparse
from collections import Counter
from pathlib import Path

from tqdm import tqdm

from src.cache_utils import PatternCache
from src.disk_utils import load_word_dictionary
from src.entropy_utils import divide_and_conquer
from src.utils import update_possible_words_with_cache

N_GUESSES = 6
PROJECT_FOLDER = Path(__file__).resolve().parent
DATA_FOLDER = PROJECT_FOLDER / "data"
CACHE_FOLDER = PROJECT_FOLDER / ".cache"
GAME_NAMES = ["wordle", "dungleon"]
DICT_FILE_ALL = "guesses.txt"
DICT_FILE = "solutions.txt"


def simulate_games(
    dictionary,
    all_dictionary,
    pattern_cache,
    first_guess=None,
    verbose=False,
):
    guess_counts = Counter()
    failures = []
    all_candidate_words = set(all_dictionary)
    all_solutions = set(dictionary)
    precomputed_first_guess = first_guess

    for word_to_guess in tqdm(dictionary):
        remaining_candidate_words = all_candidate_words

        for n_round in range(N_GUESSES):
            if n_round == 0 and precomputed_first_guess is not None:
                guess_word = precomputed_first_guess
            else:
                remaining_solutions = remaining_candidate_words.intersection(
                    all_solutions,
                )

                guess_word, _ = divide_and_conquer(
                    remaining_candidate_words,
                    remaining_solutions,
                    pattern_cache.num_chunks,
                    verbose=verbose,
                    pattern_cache=pattern_cache,
                )
                if n_round == 0:
                    precomputed_first_guess = guess_word

            if guess_word == word_to_guess:
                guess_counts[n_round + 1] += 1
                if verbose:
                    print(f"WIN IN {n_round + 1} GUESSES!")
                break

            remaining_candidate_words = update_possible_words_with_cache(
                remaining_candidate_words,
                pattern_cache,
                guess_word,
                word_to_guess,
                verbose=verbose,
            )
        else:
            failures.append(word_to_guess)
            if verbose:
                print(f"NO WIN FOR {word_to_guess} IN {N_GUESSES} GUESSES!")

    return guess_counts, failures


def print_summary(total_games, guess_counts, failures):
    wins = sum(guess_counts.values())
    win_rate = wins / total_games if total_games else 0
    print(f"Games: {total_games}")
    print(f"Wins: {wins}/{total_games} ({win_rate:.1%})")

    if wins:
        average_guesses = sum(
            num_guesses * count for num_guesses, count in guess_counts.items()
        )
        average_guesses /= wins
        print(f"Average guesses (wins): {average_guesses:.2f}")
    else:
        print("Average guesses (wins): N/A")

    print("Guess distribution:")
    for num_guesses in range(1, N_GUESSES + 1):
        print(f"  {num_guesses}: {guess_counts[num_guesses]}")
    print(f"  Failed: {len(failures)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--game-name",
        type=str,
        choices=GAME_NAMES,
        default="wordle",
        help="Game name",
    )
    parser.add_argument(
        "--first-guess",
        type=str,
        default=None,
        help="Pre-computed first guess",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print individual guesses and entropy calculations",
    )
    args = parser.parse_args()

    game_folder = DATA_FOLDER / args.game_name
    fname_all_words = game_folder / DICT_FILE_ALL
    fname_solutions = game_folder / DICT_FILE

    all_dictionary = load_word_dictionary(fname_all_words)
    dictionary = load_word_dictionary(fname_solutions)

    pattern_cache = PatternCache(
        all_dictionary,
        cache_dir=CACHE_FOLDER,
        game_name=args.game_name,
    )
    pattern_cache.pre_compute()

    guess_counts, failures = simulate_games(
        dictionary,
        all_dictionary,
        pattern_cache,
        first_guess=args.first_guess,
        verbose=args.verbose,
    )
    print_summary(len(dictionary), guess_counts, failures)


if __name__ == "__main__":
    main()
