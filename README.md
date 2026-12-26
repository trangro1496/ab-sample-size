# A/B test sample size calculator

![A/B test sample size calculator](assets/cover.gif)

How many visitors does your A/B test need, and how many days must it run? One command, no installs.

```
$ python3 ab_sample_size.py 2 3 --per-day 600
Per arm: ~3,901 (rule of thumb) · 3,826 (full formula, 1 variant(s))
Needs 14 days -> run 14 days (whole weeks)
```

Baseline 2%, you want to detect 3%, and the test gets 600 visitors a day in total.

## Why it matters
Most "winning" tests on small traffic are noise. A page converting at 2% needs about 3,900 visitors **per arm** to tell 2% from 3%, and about 17,000 per arm to tell 1.6% from 2.0%:

```
$ python3 ab_sample_size.py 1.6 2.0 --per-day 860
Per arm: ~17,676 (rule of thumb) · 17,341 (full formula, 1 variant(s))
Needs 42 days -> run 42 days (whole weeks) -> too long: measure one step earlier, or test a bigger change
```

## Use
- Python 3.8 or later. Nothing to install.
- `baseline` and `target` are percentages. `--per-day` is visitors across all arms. `--variants 2` for two variants against one control.
- The rule of thumb is `16 × p × (1 − p) ÷ d²`. The full formula uses 95% confidence and 80% power, with a Bonferroni correction when there is more than one variant.
- The run time is rounded up to whole weeks, with a minimum of 7 days.

## With Claude
Give Claude the file and ask: *"My page converts at 2% and gets 600 visitors a day. I want to test a new headline. How long do I need to run it?"*

## The full kit
This script plans a test. The [A/B Test Kit](https://misatrangro.gumroad.com/l/ab-test-kit) also reads one: a Claude skill that walks through setup in six steps, a six-line brief, 34 testing mistakes, and a script that gives the confidence interval, an exact p-value and a split check for your result.

MIT licence.
