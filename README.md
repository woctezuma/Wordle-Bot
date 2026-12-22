> [!Note]
> I recommend to use the code at [`woctezuma/3b1b-wordle-solver`][wordle-3b1b-solver], which is much faster!

# Wordle Bot [![Code Quality][codacy-image]][codacy]

This repository contains Python code to solve Wordle puzzles by maximizing entropy.

## Requirements

- Install the latest version of [Python 3.X][python-download-url].
- Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

To compute the optimal first guess, choose the game with `--game-name`:

```bash
python wordle.py --game-name wordle
```

```bash
python wordle.py --game-name dungleon
```

A pre-computed first guess can be specified with `--first-guess`:

```bash
python wordle.py --game-name wordle --first-guess soare
```

```bash
python wordle.py --game-name dungleon --first-guess ZOCFS
```

NB: the `"ZOCFS"` guess in Dungleon corresponds to 🧟👹💰🐸💀.

The command prints a summary of wins, average guesses, and the guess distribution. Add `--verbose` to print individual guesses and entropy calculations:

```bash
python wordle.py --game-name wordle --verbose
```

Pattern caches are stored in `.cache/` and separated by game and dictionary contents. Delete this folder to rebuild them.

Alternatively, run [`wordle-bot.ipynb`][colab-notebook]
[![Open In Colab][colab-badge]][colab-notebook]

## Tests

```bash
python -m unittest discover -s tests -v
python -m doctest src/pattern_utils.py
```

## Results

Using 3Blue1Brown's code with `priors=get_true_wordle_prior()`, suggested first guesses for Dungleon are:

- `ZOCFS`🧟👹💰🐸💀 (`purely_maximize_information`)
- `CEBSF` 💰🟡🦇💀🐸 (`optimize_for_uniform_distribution`)
- `ZOCFS`🧟👹💰🐸💀 (`look_two_ahead=False`)
- `ZBCFS` 🧟🦇💰🐸💀 (`look_two_ahead=True`)
- `AWOCS`🏹🤺👹💰💀 (if only seen solutions are considered)

My adaptation of GillesVandewiele's code would suggest:

- `VZCFS`👨‍🌾🧟💰🐸💀 (guesses constrained to the set of solutions)
- `ZOCFS`🧟👹💰🐸💀 (unconstrained guesses)

For reference, TylerGlaiel's code would suggest:

- `MGCFS`🧙‍♀️👺💰🐸💀 (guesses constrained to the set of solutions)
- `ZOCFS`🧟👹💰🐸💀 (unconstrained guesses)

## References

- 3Blue1Brown, [*Solving Wordle using information theory*][youtube-video], posted on Youtube on February 6, 2022,
- [`3b1b/videos`][youtube-supplementary-code]: supplementary code (in Python) accompanying the aforementioned video,
- [`GillesVandewiele/Wordle-Bot`][wordle-bot-python]: a solver (in Python) inspired by the video,
- [`TylerGlaiel/wordlebot`][wordle-bot-cpp]: a solver (in C++) which uses other approaches,
- [`woctezuma/dungleon-bot`][dungleon-bot]: the application of different solvers to [Dungleon][dungleon-rules].

<!-- Definitions -->

[codacy]: <https://www.codacy.com/gh/woctezuma/Wordle-Bot>
[codacy-image]: <https://api.codacy.com/project/badge/Grade/db464b0064aa4bde8ea084bc80f09dcf>

[python-download-url]: <https://www.python.org/downloads/>
[colab-notebook]: <https://colab.research.google.com/github/woctezuma/Wordle-Bot/blob/colab/wordle-bot.ipynb>
[colab-badge]: <https://colab.research.google.com/assets/colab-badge.svg>

[youtube-video]: <https://www.youtube.com/watch?v=v68zYyaEmEA>
[youtube-supplementary-code]: <https://github.com/3b1b/videos/tree/master/_2022/wordle>
[wordle-3b1b-solver]: <https://github.com/woctezuma/3b1b-wordle-solver>
[wordle-bot-python]: <https://github.com/GillesVandewiele/Wordle-Bot>
[wordle-bot-cpp]: <https://github.com/TylerGlaiel/wordlebot>
[dungleon-bot]: <https://github.com/woctezuma/dungleon-bot>
[dungleon-rules]: <https://github.com/woctezuma/dungleon/wiki/Rules>
