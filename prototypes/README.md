# Prototypes

**Status:** Index and hosted mockups · **Date:** 2026-12-16

Where the interface experiments live. The single-file HTML mockups in this
directory are part of the record: they are the current visual evidence for how
Essential OS applications should look, feel and respond. They are **mockups, not
shipped software**.

Each mockup is one self-contained `.html` file: CSS and JavaScript inline, no
build step, no external dependencies. Open the file directly in a browser.

The status of every prototype is tracked in
[`docs/status.md`](../docs/status.md) and on the
[project site](https://luishowin.github.io/essential-os/apps/).

---

## Hosted mockups

| Prototype | What it explores | Where |
|---|---|---|
| **Beam** | File transfer between nearby devices, with a send and receive queue. | [`apps/beam/`](apps/beam/) |
| **Bible** | Reading, search, highlights, and a daily verse with streaks. The study carries eight sample chapters. | [`apps/bible/`](apps/bible/) |
| **Calculator** | A quiet utility with keyboard-first entry and a compact window. | [`apps/calculator/`](apps/calculator/) |
| **Calendar** | Month and day views, event sheets and a restrained toolbar. | [`apps/calendar/`](apps/calendar/) |
| **Camera** | Photo and video capture, gallery, ring light and exposure controls. | [`apps/camera/`](apps/camera/) |
| **Clock** | World clock, timers and the desktop-widget treatment. | [`apps/clock/`](apps/clock/) |
| **Color Picker** | Palette, sliders and live preview in a small window. | [`apps/color-picker/`](apps/color-picker/) |
| **Docs** | A document editor with a menu bar and a bottom command pill. | [`apps/docs/`](apps/docs/) |
| **Files** | Browser, sidebar and list/grid views. | [`apps/files/`](apps/files/) |
| **Fonts** | Type specimen browsing and font management. | [`apps/fonts/`](apps/fonts/) |
| **Glyphs** | Character and glyph inspection. | [`apps/glyphs/`](apps/glyphs/) |
| **Health** | Pulse: today, training, trends and profile views. | [`apps/health/`](apps/health/) |
| **Help** | In-system help, the status legend and a catalogue of the mockups. | [`apps/help/`](apps/help/) |
| **IDE** | A code editor shell for the platform. | [`apps/ide/`](apps/ide/) |
| **Maps** | Meridian: map browsing, layers, places and live coordinates. | [`apps/maps/`](apps/maps/) |
| **Notes** | A writing surface with a note list, formatting bar and zoom. | [`apps/notes/`](apps/notes/) |
| **Photos** | Library, albums and a full-window viewer. | [`apps/photos/`](apps/photos/) |
| **Settings** | System settings navigation and panels. | [`apps/settings/`](apps/settings/) |
| **Sheets** | A spreadsheet grid with formula bar and sheets. | [`apps/sheets/`](apps/sheets/) |
| **Software** | The application store and update surface. | [`apps/software/`](apps/software/) |
| **Sound Recorder** | Single-file recording, live level and a recordings list. | [`apps/sound-recorder/`](apps/sound-recorder/) |
| **Task Manager** | Processes, resource graphs and per-app detail. | [`apps/task-manager/`](apps/task-manager/) |
| **TV** | Essential TV: library, live channels and a channel studio. | [`apps/tv/`](apps/tv/) |
| **Weather** | Current conditions, hourly and daily forecast. | [`apps/weather/`](apps/weather/) |
| **Desktop shell** | Window chrome, taskbar, presets, drag and resize behaviour. | [`desktop/`](desktop/) |
| **Keyboard** | The SLATE laptop keyboard layout study. | [`hardware/keyboard/`](hardware/keyboard/) |
| **Battery glyphs** | Battery states in context, from empty to charging. | [`hardware/battery-glyphs/`](hardware/battery-glyphs/) |

Iterations worth keeping are under `iterations/` inside each prototype. The
file at the prototype root is the current direction.

One exception to self-containment: **Maps** loads its basemap tiles from CARTO
(OpenStreetMap data) over the network. The interface itself is still one file
with no build step; without a connection it shows the map background and
controls only.

---

## Other prototypes

| Prototype | What it is | Where |
|---|---|---|
| **Bootable preview** | A spike that installs from an ISO in a virtual machine and runs the studies in this directory as real windows on an independent shell. Asked whether that path is workable and fast. It is, in a virtual machine; see [ADR 0012](../docs/decisions/0012-bootable-preview-spike.md). Alive. | `essential-os-preview` (working tree, not published) |
| **Sam** | The assistant. Its search is a Rust workspace (`sam-core`, `sam-linux`, `sam`, `sam-voice`). | [`luishowin/sam`](https://github.com/luishowin/sam) |
| **Ida Core** (archived name) | The released launcher whose code will become Sam's agent. | [`luishowin/ida`](https://github.com/luishowin/ida) |
| **Essential Desktop** | The Fedora + KDE Plasma assembly: shell, app presentation, visual language, energy policy, interaction model. | `Labs/essential-desktop` (private working tree); the HTML shell study lives in [`desktop/`](desktop/) |
| **jev-routing-test** | An early TypeScript intent-router experiment. | `Labs/jev-routing-test` |
| **essential-watch** | A custom watch emulation; separate from this platform, but part of the same design language. | [`luishowin/essential-watch`](https://github.com/luishowin/essential-watch) |

## How this directory should be used

Add an entry when an experiment is worth remembering. Each entry should say:

- what question it was trying to answer;
- what was built, and how far it got;
- what was learned;
- where it lives now, and whether it is alive or archived.

Keep mockups as single self-contained files so they stay reviewable and
publishable. Do not turn this directory into a build system.

## Archived ideas

When an experiment is abandoned, keep its entry and mark it **Archived**, with
the reason. A record of what failed is as valuable as a record of what worked.
