# Hooks

Hooks are deterministic scripts the harness runs around tool calls and prompts. They
are not the model. A preference written in a context file is a suggestion the model
can ignore; a hook is code that always runs. Use hooks when you need a behavior to be
guaranteed, not merely encouraged.

## Common patterns

| Hook point | Example use |
|------------|-------------|
| Before a command runs | rewrite a verbose command to a cheaper equivalent |
| Before a file is read | redirect a heavy file through a converter first |
| On prompt submit | inject a one-line nudge when the prompt matches a known pattern |
| On a schedule | tidy downloads or screenshots, no tokens involved |

## Worked example

[`skill_suggester.py`](skill_suggester.py) is a sanitized prompt-submit hook. It
matches the incoming prompt against an index of available skills and, when the match
is confident enough, prints a single conservative hint such as "this looks like a job
for `<skill>`". It stays quiet most of the time on purpose: a hook that fires on
every prompt gets ignored.

The lesson encoded here: automation earns trust by being rare and right, not loud.

## Design rules

- **Fail open.** If the hook errors, it must not block the user. Catch everything,
  print nothing on failure.
- **Be cheap.** Hooks run often. No network calls on the hot path.
- **Be quiet.** Output only when you add real signal. Deduplicate so the same hint
  does not repeat.
