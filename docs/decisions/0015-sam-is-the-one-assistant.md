# 0015. Sam is the one assistant, in two processes

- **Status:** Accepted
- **Date:** 2026-12-23
- **Supersedes:** [0010](0010-sam-separate-os-search-service.md) and
  [0007](0007-ephemeral-context-before-persistent-memory.md)

## Context

[ADR 0010](0010-sam-separate-os-search-service.md) split the intelligence in two:
Sam finds things and knows nothing about the person, and Ida is the assistant.
The reasons were technical and still hold. Search has to be fast, light, offline
and predictable; an assistant needs models, memory and sometimes the network.

It also gave people two names to learn for one job. Nobody should have to know
whether a question is a Sam question or an Ida question before asking it.

Two things have changed since:

- **Sam's prototype outgrew the record.** It has a small router model and an
  offline answer model. ADR 0010 says it has neither.
- **Sixteen apps now hold real data**, behind a fixed list of methods for each app.
  An assistant finally has something worth reading, through a door that already
  checks who is asking.

## Decision

1. **Sam is the only assistant name.** It covers search, chat, memory and actions.
2. **The Ida name is archived, not deleted.** It is not used for anything new and is
   kept in reserve. Her history, code and decisions stay where they are. Where an
   earlier record says Ida, read *Sam's agent*.
3. **One name, two processes:**

   | | Search (`sam`) | Agent (`sam-agent`) |
   |---|---|---|
   | Job | Find, open, calculate, run fixed actions | Converse, summarise, draft, plan, suggest |
   | Models | None needed. An optional small router may propose one typed call | Local or cloud |
   | Memory | None | Yes, in readable files |
   | Network | Never. The speech model is downloaded once, when the person asks for it | Only for a provider the person turned on |
   | Runs | Always ready | Starts when needed, leaves when idle |

   The agent calls search. Search never calls the agent; it returns a typed
   handoff, and the interface offers *Ask Sam*. The offline answer model moves from
   search to the agent.
4. **Each works without the other,** and Essential OS works without either.
5. **The agent has its own small loop.** Hermes is a reference, not a dependency.
6. **The agent uses apps through their methods,** not by clicking. It gets its own
   identity and its own `allow` list in `apps.json`, and each method is marked
   *read*, *write* or *confirm*. The same methods can be offered over MCP. MCP stays
   an adapter, as in [ADR 0004](0004-capability-registry-as-primary-abstraction.md).

### Memory

7. Short-term context stays as ADR 0007 made it: in memory only, bounded, never
   logged, gone when the conversation ends.
8. Long-term memory may now be built. It is plain Markdown files that the person can
   read, edit and delete. Every fact carries its source and date.
9. Deleting a fact removes its text everywhere. Only a mark on the source stays, without
   the fact in it, so Sam does not learn the same thing again.

### Suggestions

10. **Rules decide when to suggest. A model may only word it.** "Invoice due, no reply
    in five days" is a query with a testable answer.
11. Suggestions appear in one daily brief, in Sam. No pop-ups and no sounds. The brief
    is off until the person turns it on, which makes it summoned, not ambient.

### Outside text

12. Mail, invitations, web pages and shared files are **untrusted text**. Once a
    conversation has read any, Sam cannot send, delete, or contact anything but the
    chosen model provider without a click for that one action. A model cannot supply
    the click.

### Cloud

13. Everything is local until the person connects a provider. Before anything is
    sent, Sam shows exactly what will leave the computer.
14. How each provider may connect, checked on 2026-12-23:

    | Provider | Way in |
    |---|---|
    | Fireworks and other APIs | The person's own key, kept in the keyring |
    | Paid ChatGPT plan | OpenAI's own sign-in for open-source apps |
    | Claude plan | Not inside Sam. The person runs the official Claude Code, which connects to Sam's MCP server. Or an API key in Sam |

## Reasoning

- **The split that matters is a process boundary, not a brand.** Speed, memory use and
  "never touches the network" can be tested for a process. A name guarantees nothing.
- **Memory without a file is a claim. Memory in a file can be checked.**
- **Small local models are helpers, not agents, on this hardware.** On the Ryzen 5
  5600U the small models tested invent up to 27% of missing arguments, so none is a safe
  router. The one Sam's guide sets up, Gemma 4 E2B, is off by default, writes 12.9 tokens
  a second and takes 4.2 GB, more than the whole
  [4 GB target for 0.1](../planning/road-to-0.1.md). So the agent loads a model only
  when asked, and work of several steps needs a cloud provider or better hardware.
- **Rules that trigger suggestions can be tested and explained.** A model that decides
  when to interrupt cannot.
- **Most of the code exists.** `sam-core` began as a copy of `ida-core`. What the agent
  needs and Sam lacks is about 4,300 lines in ten files.

## Alternatives

- **Keep two assistants.** Rejected: the technical split is right, and people pay for it
  by learning two names.
- **One name and one process.** Rejected: search would inherit the agent's memory use,
  start-up time and network access.
- **Archive Sam and keep Ida.** Rejected: Sam is the newer code, already does the
  searching in the preview, and has the evaluation tests.
- **Build on Hermes.** Rejected for now: it is larger than the job, and its tools would
  bypass the capability registry.
- **Let a model watch and decide when to speak.** Rejected: it breaks "no unprompted AI"
  and cannot be tested.

## Consequences

- ADRs [0002](0002-ida-runtime-vs-router.md) to
  [0006](0006-intent-plan-action-separation.md) and
  [0008](0008-llm-is-translator-not-executor.md) stand and now describe Sam's agent.
- The [Sam and Ida specification v1.1](../specifications/Essential_OS_Sam_and_Ida_Specification_v1.1.pdf)
  is historical. Its trust boundary survives here; its two products do not.
- "Sam never uses the network" becomes "**search** never uses the network". Every public
  claim has to say which half it means.
- Mail and To-do do not exist yet, so the first agent reads notes, calendar and files.
- The app that opens windows knows an app by its window. The agent has none, so the host
  needs another way to know who is calling.
- Two copies of the policy code have drifted apart. They have to become one before the
  agent can act. Until then it only reads.

**Left open:** where the memory files live, whether Sam may save a fact it worked out for
itself or must ask first, what replaces the Core, Pro and Max tiers, and which rules the
first brief ships with.

## Revisit when

- A local model passes the routing test on the reference laptop without inventing
  arguments.
- People still ask which half they are talking to.
- Anthropic or OpenAI changes how a plan may be used by other apps.
