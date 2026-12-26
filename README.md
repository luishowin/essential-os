# KN0001 by Howin

**A personal computing system I'm building toward 2030.**

> **EXPLORATION. CREATION. PLAY.**

**Project site:** <https://luishowin.github.io/essential-os/>

KN0001 (say "K-N-One") is not an AI app and not a Linux distribution written from
scratch. It is a long-term personal computing platform: a coherent operating
system **assembled from proven open-source components**, with its own UX,
orchestration and system-level software layered on top.

**Sam** is its assistant. One half finds things on the computer, instantly and
offline. The other half is an agent that remembers, suggests and acts through
approved tools. They are one name for the person and two processes underneath.

Until December 2026 the project was called Essential OS. This repository keeps
that name in its address, its file paths and its older documents.

This repository is the **canonical engineering and design record** for the
project. It holds the vision, the decisions, the roadmap, the brand and the
public site. The code lives in dedicated repositories, linked below.

---

## The three layers

```text
        SLATE
          ↓
        KN0001
         └── Sam   (the assistant: search and agent)
```

| Layer | What it is | State |
|---|---|---|
| **SLATE** | The eventual hardware: an extremely light, thin, modular ultrabook (999 g, ≤13″, Framework-style modularity). *Simple at rest, powerful on demand.* | **Speculative**, a hardware concept, not a product |
| **KN0001** | A Linux-based operating system assembled from excellent existing components (kernel, drivers, desktop, networking, audio, graphics, packaging, security), with our own UX and system services on top. | **Prototype**: a preview installs and runs in a virtual machine. Not released |
| **Sam** | The assistant, in two processes. **Search** is deterministic, offline and always ready. **The agent** converses, remembers in readable files, suggests and acts through approved tools, locally or with a provider the person chose. | Search: **Prototype** on one Fedora workstation, and it does the searching in the preview. Agent: **Planned**, from code released as Ida Core |

The relationship should feel like parts of one universe:

```text
KN0001
  └── Sam

SLATE
```

Until December 2026 the agent was a separate assistant called Ida. That name is
archived. See [ADR 0015](docs/decisions/0015-sam-is-the-one-assistant.md).

---

## What this actually is

The long-term goal is a **personal computing platform**, not merely an AI
application. The defining philosophy is:

**Build what can be owned.**
Use existing technology intelligently.
Keep the architecture understandable.
Let AI accelerate the builder, not replace the builder.

The project was inspired partly by watching modern platform companies move
toward **system-level** AI: an orchestrator that reasons over a request,
retrieves context, selects structured OS/app actions, and lets the operating
system execute them, rather than putting a chatbot inside an application.

The question underneath it:

> What happens when the computer itself becomes the interface to intelligence?

The response is not "build everything from scratch." The response is to build
what can reasonably be owned, and to assemble the rest from components that
are already excellent.

---

## Honest status

This section is deliberately blunt. Nothing here is presented as finished
unless it is.

### Exists now

- **Ida Core** (archived name), a keyboard-first *find / launch / ask* panel for Linux, written
  in Rust. It is a real, released application with three tagged releases
  (`v0.0.1`, `v0.0.2`, `v0.0.3`) and a fourth line in progress.
  → [`luishowin/ida`](https://github.com/luishowin/ida)
- A strict trust architecture: intelligence emits inert `Intent` values; only a
  policy layer mints approval; only an executor touches the OS. Enforced in
  types and by tests, not by convention.
- A capability registry, an ephemeral context engine, a bounded planner, a
  local action model (Ollama + FunctionGemma), and verification, implemented
  as the `0.0.6` foundation.
- **A bootable preview**, built as an experiment. It installs from an ISO into a
  virtual machine, then logs in to a KN0001 desktop and runs all twenty-four
  app studies in real windows. Twenty of them work on real data. It is not a release,
  and its code is not published yet. The full system has never been installed on a real
  computer; its desktop runs beside GNOME on one Fedora laptop, in everyday use.
  → [ADR 0012](docs/decisions/0012-bootable-preview-spike.md) and
  [screenshots](https://luishowin.github.io/essential-os/tour/)
- **Essential Desktop**, a real Fedora + KDE Plasma assembly: shell, app
  presentation, visual language, energy policy and interaction model.
  → `Labs/essential-desktop` (private working tree)
- **Twenty-seven single-file UI prototypes**: twenty-four applications, a desktop
  shell, the SLATE keyboard study and the battery glyph study. They are browser
  mockups, not shipped software.
  → [`prototypes/`](prototypes/) and the
  [build tracker](docs/status.md)
- A **public site guide** (Sprite), answering from a script in the page. The
  Worker that gave it a model to talk through is disconnected for now. It is a
  guide to the record, not a product assistant.
  → [`site/`](site/) and [ADR 0011](docs/decisions/0011-sprite-as-site-guide.md)

### Being explored

- **Sam's search half**, now a Fedora prototype in its own repository. → [`luishowin/sam`](https://github.com/luishowin/sam)
- Local AI infrastructure: small action models, embeddings and semantic
  retrieval, model quantisation, and the split between local and external
  inference.
- What the independent shell needs before daily use, above all accessibility. The
  choice of shell is [ADR 0013](docs/decisions/0013-independent-shell.md), and the
  stages are in [the road to 0.1](docs/planning/road-to-0.1.md).
- How a launcher becomes an interaction runtime, and how partial input can be
  actualised safely as it is typed.

### Planned

- Sam's agent: memory in readable files, a daily brief, app methods, multi-step
  planning and verification.
- A provider-agnostic model router that decides where computation belongs.

### Speculative

- **SLATE**, the 999 g modular ultrabook.
- The personal **computing fabric**: a laptop, a home server and external
  compute, with Sam deciding where work happens.
- Distributed workloads and a personal semantic OS layer.

If a thing is speculative, it says so. If a thing is documented but not built,
it says so. See the status legend in
[`docs/research/README.md`](docs/research/README.md).

---

## How this repository is organised

- **This repository** is the canonical engineering and design record.
- **`luishowin/sam`** owns Sam's architecture, registry design and roadmap.
- **`luishowin/ida`** holds the archived name's code until the agent has moved into Sam.
- **The design tool** owns visual exploration; decisions and token values are
  recorded here.
- **GitHub Issues** own work that needs doing.
- **Local notes** are temporary; triage them into the record or delete them.

Upstream repositories, working copies and backups are mirrors. Before editing or
restoring one, fetch the GitHub repository and compare. The same rule is written
on the MX500 drive's `readme.txt`.

## Repository map

The consolidated product and technical statement is
[`docs/essential-os-specification.md`](docs/essential-os-specification.md)
(v0.3). It describes the whole system in one place; the documents below hold the
reasoning, the layer detail and the open questions.

The [documentation guide](docs/README.md) defines source authority and scope.
The consolidated spec incorporates the Product Vision Extension, including the
Store, offline delivery, sample media, accessibility and safe customization.
These are planned requirements, not claims of shipped functionality.

The intelligence layer is decided in
[ADR 0015](docs/decisions/0015-sam-is-the-one-assistant.md). The earlier
Sam and Ida specification is kept as history:
[`docs/specifications/Essential_OS_Sam_and_Ida_Specification_v1.1.pdf`](docs/specifications/Essential_OS_Sam_and_Ida_Specification_v1.1.pdf)
(3 November 2026).

```text
docs/          the record: vision, architecture, decisions, research
  essential-os-specification.md  the product and technical specification (v0.3)
  specifications/  authoritative standalone specifications
  ida/           Sam's agent, written under its archived name, Ida
  essential-os/  the operating system layer
  slate/         the hardware layer
  decisions/     architecture decision records (ADRs)
  migrations/    dated records of architectural changes
  research/      the project log, history, prior art and source library
  planning/      roadmap, first-release scope, quality gates and working process
  brand/         the visual language and wordmark
  status.md    what has been built, with status and links
prototypes/    hosted single-file application, desktop, hardware and UI studies
skills/        the KN0001 app skill for Claude
contract/      language-neutral interface schemas and conformance fixtures
site/          the five-page project site, the Sprite guide and its fact sheet
worker/        the Cloudflare proxy for Sprite, disconnected for now
src/           why there is no implementation here
```

**Implementation repositories:**

- Sam: <https://github.com/luishowin/sam> (Rust, Fedora prototype)
- Ida, archived name: <https://github.com/luishowin/ida> (Rust: `ida-core`,
  `ida-linux`, `ida`, `ida-voice`), the source for Sam's agent
- Bootable preview: `essential-os-preview` (working tree, not published yet)
- Essential Desktop: the Fedora/Plasma assembly (working tree, private)
- Early intent-router experiments: `Labs/jev-routing-test` (TypeScript)

---

## Support and feedback

- **Money:** [GitHub Sponsors](https://github.com/sponsors/luishowin). It funds
  time and inference credits. It does not buy roadmap priority, influence, a
  support contract or a reply.
- **Bugs, requests and hardware offers:** [GitHub
  Issues](https://github.com/luishowin/essential-os/issues/new/choose), using the
  forms. Best effort, no service-level agreement.
- **Security:** a [private
  advisory](https://github.com/luishowin/essential-os/security/advisories/new),
  never a public issue. See [`SECURITY.md`](SECURITY.md).
- **Compute, testing, critique, documentation and translation:** listed in
  [the About page](https://luishowin.github.io/essential-os/about/#help).

---

## Community collaborators

- **Samuel Kasusya**, photography. Four of his photographs are wallpapers in the
  preview: Stone Arch, Garden Bridge, Turquoise Stream and Waterfall. A fifth, a
  dark bay between cliffs, closes every page of the website.

---

## Documentation principles

Every important architectural decision is recorded in
[`docs/decisions/`](docs/decisions/README.md) as an ADR with **Context,
Decision, Reasoning, Alternatives, Consequences, Status and Date**.

Every claim carries one of five labels:

**Implemented** · **Prototype** · **Planned** · **Hypothesis** · **Open question**

Speculation is never presented as fact. Past decisions are not edited; they are
superseded by new entries. The point of this repository is that six months or
three years from now, it is still possible to understand what we were trying to
build, why, what we believed, what changed, what failed, and what should happen
next.

---

## Licence

MIT. See [`LICENSE`](LICENSE). Components assembled into the platform keep
their own licences.
