# Vision

> A personal computing system, built toward 2030, that is coherent, owned and
> intelligent: where the computer itself is the interface to intelligence.

**Status:** Vision · **Date:** 2026-10-07

---

## The shape of the thing

This project is three layers maturing together, not one feature:

```text
        SLATE            the hardware
          ↓
     Essential OS        the operating system
       ├── Sam           the search and retrieval service
       └── Ida           the personal assistant
```

The layers reinforce one another but remain independently useful. Ida is interesting because she
lives *inside* the system rather than inside an app. Essential OS is interesting
because it has an intelligence layer that can act on it safely. SLATE is
interesting because it is designed around the idea that a machine can be simple
at rest and powerful on demand, and around an agent that knows how to exploit
that.

Essential OS also has a native search and retrieval component, **Sam**. Sam is
not Ida. It is a deterministic, non-generative service over a dense registry of
domains, intents and predefined handlers: it knows the computer and its permitted
local information, keeps no personal memory and makes no decisions about what to
do next. Ida is the personal layer — identity, memory, context and work across
machines — and she may call Sam for local information. The operating system must
remain fully useful without Ida, and Sam must work without Ida. Essential OS must also work without Sam. Sam and
Ida share low-level OS data services where that avoids duplicate indexes; they do not
share registries, product identity or roadmaps.

The target horizon is **2030**. That is deliberate. The project is not one
feature that can be rushed into being "the next Copilot." It is several layers
maturing at once, and the builder matures with them.

## Why 2030

By 2030 this project will have more Linux knowledge, more systems engineering,
more AI experience, more UI and product design, more hardware understanding, and
more resources than it has today. The asset is not only the software being
built: **the builder is also being upgraded.** Rushing the vision into today's
skill set would produce a worse version of it.

The project therefore favours **reality over preserving old plans**. If a plan
stops making sense, it changes, and the change is recorded.

## The trajectory

```text
2026
Foundation
  ├── Ida architecture, capability system
  ├── local AI research
  ├── Essential OS research
  └── repository + record

2027–28
Agent
  ├── natural language, real-time intent
  ├── voice, context, memory
  └── real OS control

2028–29
Computing fabric
  ├── model routing
  ├── personal servers
  └── distributed workloads

2030
SLATE
  ├── hardware
  ├── Essential OS
  └── Ida
```

This is an **intended trajectory, not a promise.** See the site's roadmap
section for the same timeline presented to the public.

## What "done" would mean

Not a product launch. The measure is whether, at some point, the machine in
front of me is:

- **mine**: the software can be inspected, changed and kept working without a
  vendor's permission;
- **coherent**: one system rather than a pile of unrelated apps;
- **intelligent in the right places**: fast and deterministic where it can be,
  reasoning only where it must;
- **safe to hand an operating system to**: the intelligence proposes, the
  system disposes;
- **sustainable**: maintainable by one person over years, not a weekend demo.

## What this is not

- It is not a chatbot.
- It is not a Linux distribution written from scratch.
- It is not a company, and it is not designed around resentment of other
  companies. The principle is **build what you can own**, not "kill Adobe."
- It is not a promise that every part will be built. Some parts are hypotheses,
  and they are labelled as such.
