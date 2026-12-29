# Python loop exercise generator

A command-line program that generates fill-in-the-blank exercises about Python loops. It varies the
code each time, tracks how you do on each concept, and recommends a difficulty level.

<img src="docs/preview.png" width="600" alt="A terminal session: choosing an exercise and getting a fill-in-the-blank loop">

I built it in March and April 2025 to explore procedural content generation for programming practice.

## Run

You need Python 3. There are no packages to install.

```bash
python3 main.py
```

Enter a username, then pick a pattern: basic `for` loops, accumulation, nested loops, or random. You
get code with blanks to fill in, for example:

```python
for i in range(_____, _____):
    print(i)
```

The answers are printed below the exercise, and you tell the program whether you got it right. Your
progress is saved in `<username>_profile.json`.

## Limitations

- The program doesn't check your answers. It relies on what you tell it.
- The recommended difficulty is only shown. It doesn't change which exercise you get.

## Structure

| Path | What it does |
|---|---|
| `main.py` | The menu and the exercise loop |
| `content_generator/` | Chooses and formats exercises |
| `helper_functions/template_generator.py` | The templates, their variations and the blanks |
| `data_structures/user_profile.py` | Saves progress and recommends a difficulty |
| `simple_construct_pcg.py` | The first version, in a single file |

## Branches

`main` is the simplest working version. `update_parser` and `diff_analyzer` hold later experiments that
build exercises from example Python files and estimate their difficulty from the code.
