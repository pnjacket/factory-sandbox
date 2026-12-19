# Spec: a greeting command-line tool

Today `greet.py` only offers functions. Make it usable from the command line.

## Requirements

1. `python3 -m greet NAME` prints `greet(NAME)`. With no NAME it prints usage to stderr and exits 2.
2. Options:
   - `--shout` prints the shouted form (see `shout()`), and
   - `--lang LANG` chooses the greeting language: `en` (default, "Hello"), `es` ("Hola"), `fr` ("Bonjour").
     An unknown language exits 2 with a clear message.
3. `greet(name, lang="en")` gains the `lang` parameter, so the library and the CLI agree.
4. Every behaviour above has unit tests, and the README documents the command.

Keep it standard-library only (argparse). Do not change CI or project configuration.
