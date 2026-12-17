# Contributing

Start with a small, concrete improvement to a skill you tried. Documentation
fixes, synthetic examples, and automated tests are welcome.

## Report what happened

In an issue, include the skill name, what you were trying to do, and where you
got stuck. If a command failed, include the command, the expected result, and
the actual output. If a skill helped, say which step worked and what you would
change. A short note is enough.

Use a minimal invented example rather than sharing private keyword exports,
unreleased app details, account information, or API keys. If you encountered
a source-specific claim that looks outdated, link the current official source.

## Send a small patch

Keep a pull request focused on one problem. Explain why the change helps and
how you checked it. If it changes the keyword CSV checker, add or update a
synthetic test and run this from the repository root:

```sh
python3 -m unittest discover -s seo/aso-seo-crossref/scripts
```

If you couldn't run a check, say so. There is no need to connect Astro or
change a real App Store listing to test the offline checker.
