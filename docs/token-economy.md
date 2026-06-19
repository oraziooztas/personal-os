# Token economy

Running an agent all day is only sustainable if it stays cheap. This is the part
most setups skip. It is also, oddly, a differentiator: knowing how to get most of a
strong model's performance at a fraction of the cost is a real skill.

## Model routing

Match the model tier to the task instead of defaulting to the strongest one for
everything.

| Tier | Use for |
|------|---------|
| Light | lookups, file edits on known files, formatting, simple Q&A, planning |
| Standard (default) | coding, content, study help, orchestration |
| Strong (opt-in) | mysterious debugging, architecture, high-cost-of-error one-shots |

Two rules keep this honest:

- **Switch at the start of a session, not in the middle.** Changing models mid-session
  invalidates the prompt cache, which costs more than it saves.
- **Keep the synthesis on the strong tier even when the sub-tasks are cheap.** A weak
  model that returns a wrong answer makes you redo the work, which is more expensive
  than the model you saved on.

## Subagent routing

When delegating to subagents, route each one by task, not by reflex. A targeted
read-only search can run on the cheap tier; a security-sensitive or
ambiguous-domain task should not. Over a session with many subagents, correct
routing is most of the cost.

Delegate when there is real parallelism, or when a noisy search would pollute the
main context. Do not delegate what you can do in one to three tool calls yourself.

## Caching hygiene

The prompt cache has a short time-to-live. Two habits protect it:

- Do not toggle models or add/remove tools mid-session.
- Batch independent tool calls into one step so the agent does not stall.

## Command rewriting

A pre-tool hook can transparently rewrite a verbose command to a cheaper equivalent
(for example, swapping a raw file dump for a filtered one). The agent does not need
to know it happened. This is where a "token killer" proxy lives. See
[`../hooks/`](../hooks/).

## The point

None of this is glamorous. But the gap between "I can use the tool" and "I can run
the tool all day without it costing a fortune" is exactly the gap that separates a
power user from someone an organization pays to operate agents at scale.
