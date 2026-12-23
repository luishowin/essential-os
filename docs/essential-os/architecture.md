# Essential OS: architecture

**Status:** Vision + research · **Date:** 2026-10-07

The system is best understood as five interacting layers, from the kernel to
the way a person interacts with the machine.

---

## The five layers

### 1. Foundation

Kernel, firmware, drivers, init, filesystem, power management. Chosen, not
written. The goal is hardware compatibility that is boring and predictable,
especially for the eventual SLATE hardware.

### 2. System services

Networking, audio, graphics, display server, security, packaging and updates.
Again chosen from proven components, then configured and constrained to behave
as one system rather than a collection of unrelated daemons.

### 3. Desktop infrastructure

The shell, window management, session management, settings, notifications and
the app-presentation model. This is where assembly starts to become design:
which apps exist, what they are called, how they are themed, and how they feel
like one environment.

### 4. Experience

The visual language, typography, motion, keyboard model and the app family. This
is the layer the user actually lives in, and it is where most of the project's
own design work belongs.

### 5. Intelligence

One assistant, **Sam**, in two processes:

- **Search** answers questions about the computer itself (files, applications,
  settings, hardware, devices, networking, processes and local documentation) from a
  versioned registry and predefined handlers. It keeps no memory and never uses the
  network.
- **The agent** understands natural-language requests, resolves context, selects
  capabilities, executes approved actions, verifies results, remembers and
  suggests. It calls search for local knowledge.

Both reach the system only through structured capabilities, and both are optional.

| Layer | Responsibility |
|---|---|
| 1. Foundation | Kernel, firmware, drivers, init, storage and power |
| 2. System services | Networking, audio, graphics, security, packaging and updates |
| 3. Desktop infrastructure | Shell, session, window management and settings |
| 4. Experience | UX, visual language, interaction and application family |
| 5. Intelligence | Sam: search, and an optional agent, through structured interfaces |

Intelligence crosses the other layers through approved interfaces; it does not
sit below the kernel.

## The intelligence layer

Two processes, one name. Ownership is decided by function:

| Question or task | Owner |
|---|---|
| Find a file, application, setting, local document or device | Search; the agent asks it for the same lookup |
| Read live system state (RAM, disk, battery, network) | Search, from approved sources |
| Open a file, launch an app, set the volume, start a timer | Search, as fixed registered actions |
| Read or change something in an app (notes, calendar) | The agent, through the app's approved methods |
| Move or delete files, power off, send anything | The agent proposes; the person confirms |
| Explain, write, plan or reason | The agent, with a local model or a chosen provider |
| Remember and suggest | The agent: readable files, and rules that decide when |

Search never chooses or invokes a cloud model or a web search. It returns a typed
handoff and the interface offers to ask the agent. See
[ADR 0015](../decisions/0015-sam-is-the-one-assistant.md).

**Status:** search is a Fedora prototype on one workstation. The agent is planned;
Ida Core, which holds most of its parts, is released.

## The desktop base

Essential OS has its own shell, written in Quickshell on the Wayfire compositor,
as decided in ADR [0013](../decisions/0013-independent-shell.md). Two earlier
paths stay documented as experiments:

- **KDE Plasma**: the Essential Desktop prototype assembly.
- **GNOME**: where Ida Core and Sam's prototype were built.

They were not given the same test as the independent shell, and the ADR says so.

## Relationship to Sam

Essential OS does not depend on Sam to function. The dependency runs the other way:
the agent depends on the system exposing **structured capabilities**. The richer and
more consistent that surface is, the more the agent can do, safely.

Search is expected to be part of every installation. The agent can be removed without
affecting search.

## Status

| Layer | Status |
|---|---|
| Foundation | Chosen implicitly (Fedora base) · **Prototype** |
| System services | Configured · **Prototype** |
| Desktop infrastructure | Assembled on Plasma, and separately as an independent shell in the [bootable preview](../decisions/0012-bootable-preview-spike.md) · **Prototype** |
| Experience | Designed and applied · **Prototype** |
| Intelligence, Sam's agent | **Planned**, from the released Ida Core (see [`../ida/`](../ida/README.md)) |
| Intelligence, Sam's search | Fedora prototype; its core does the searching in the bootable preview · **Prototype** (see [`luishowin/sam`](https://github.com/luishowin/sam)) |

The bootable preview has an installer and an image, for a virtual machine only.
There is no release and no distribution. **Essential OS is a research project with
working prototypes, not a shipping OS.**
