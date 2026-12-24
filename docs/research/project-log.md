# Project log

Dated entries. Newest last. Past entries are not edited; corrections are new
entries.

---

## 2026-10-07 · The record begins

**What.** This repository is created as the canonical engineering and design
record for the project. It documents three connected layers (**SLATE →
Essential OS → Ida**) and establishes the conventions that keep the
record honest: ADRs, status labels, and a project log.

**Why now.** The pieces of the project have been developed separately (an Ida
application, a desktop assembly, experiments, notes and conversations). Without
a single record, the reasoning behind them lives in chat history and cannot be
reconstructed later. This repository exists so that six months or three years
from now it is still possible to understand what was being built, why, what
changed, and what remains uncertain.

**What was found while assembling it.**

- Ida is not a stub. It is a mature Rust workspace with released versions,
  a strict trust architecture, a capability registry, ephemeral context, a
  bounded planner, a local action model and verification. The design brief's
  "initial scaffold" already exists, and better than a scaffold.
- An **Essential Desktop** assembly already exists: a Fedora + KDE Plasma
  environment with a defined shell, visual language, energy policy and
  interaction model.
- The machine has moved from **GNOME to KDE Plasma** (Plasma 6.7.5), which makes
  the desktop base for Essential OS a live question rather than a settled one.
- Several names in the design brief do not match the real registry
  (`apps.open` → `app.launch`, `system.reboot` → `session.restart`, no
  `system.disk_usage`, no `calculator` action). The record follows reality and
  lists the divergence as an open question.

**What it changes.** The umbrella repository does not duplicate Ida's
implementation or its detailed spec. It documents the platform and the
narrative, owns the brand and the language-neutral interface contract, and links
to the implementation repositories so there is exactly one owner for every fact.

**Open.** The desktop base; whether diagnostic commands become structured
capabilities; and the partial-input interaction paradigm.

---

## 2026-10-16 · Branding simplified

**What.** Integrals removed everywhere. `ESSENTIAL` is spelled `ss`, Ida is
just `Ida`. Wordmark set in Geo (Google Fonts) at 21% tracking
(`letter-spacing: 0.21em`). EOS block-letter icon added as
`docs/brand/eos-icon.svg` and `site/eos-icon.svg`, wired as site favicon and
header mark. Past records updated in place per explicit direction, against the
usual append-only convention.

**Why.** The integral substitution was clever but costly: hard to type, hard to
search, easy to break across fonts and encodings. Plain spelling plus one
typeface plus one icon carries the identity with less machinery. Same logic as
the platform: do more with less.

---

## 2026-10-31 · Pacific UI recorded as the predecessor; GitHub made canonical

**What.** Pacific UI is documented as the GNOME-based predecessor of Essential
OS in [`pacific-ui.md`](pacific-ui.md). Only a condensed note is kept: its
principles and their failure tests, the hard constraints (especially
reversibility and no unprompted AI), the durability tiers, the token pipeline,
the panel/Pacific Control model, and the drift and release checks. The original
`DESIGN.md`, `ASSETS.md`, `README.md` and Phase 0 code remain archived on MX500
and are not copied here.

The technical documents from the internal planning kit of 2026-10-27 are merged
into [`docs/planning/`](../planning/README.md), the reference list into
[`library.md`](library.md), the design-system workflow into
[`docs/brand/README.md`](../brand/README.md), the architecture plan into
[`docs/architecture.md`](../architecture.md), and the decision template into
[`docs/decisions/README.md`](../decisions/README.md). The budget, risk register
and weekly log stay local because they contain personal financial and
operational detail.

The two documents that existed only on the internal disk, the spec brief and the
Product Vision Extension PDF, are now committed.

**Why.** GitHub should be the complete canonical record. Any local or MX500 copy
must be compared against it before being edited or trusted. The same rule is now
written in the MX500 drive's `readme.txt`.

**What it changes.** Pacific UI is lineage, not current direction: the desktop
base remains open under [ADR 0009](../decisions/0009-desktop-base-open.md), and
the current assembly is Plasma-based. Planning material has one home instead of
several. The record no longer depends on a desktop folder surviving.

**Open.** Which parts of Pacific UI's token and drift model to adopt, and when.
That is a design decision, not a restoration task.

---

## 2026-10-31 · The specification becomes a product and technical statement

**What.** The specification moves to v0.2, is retitled *Product & Technical
Specification*, and is renamed from `docs/essential-os-spec-brief.md` to
[`docs/essential-os-specification.md`](../essential-os-specification.md). It is
now linked from the repository map and from the operating-system layer page.
Nothing else linked to the old path, so the rename breaks no pointer.

v0.2 restates the system in five layers and adds commitments the brief did not
carry: Fedora as the base with RPM/DNF; a `sudo dnf install essential-os`
development path that coexists with GNOME and KDE sessions; eleven proposed
package groups; Btrfs as a candidate default with snapshots and rollback; a
curated application ecosystem including office, utilities, games and a
photographic wallpaper collection; configuration restore in about a minute; an
offline-capable install image at roughly 3.0 GB preferred and 5.00 GB maximum,
installing in under five minutes; and five development milestones from desktop
session to public preview.

**The assistant question is now explicit.** Essential OS may ship a small,
local, replaceable action assistant. It is not Ida. The specification says so,
[`vision.md`](../vision.md) says so, and [`ida/README.md`](../ida/README.md)
says so from Ida's side: the operating system must remain fully useful without
Ida, and Ida's identity, memory and roadmap are not the system's.

**Sources kept.** The v0.2 text drops the reference list. The citations it
carried (ArtCraft, RAWmakase, Quickshell, Smithay, Fedora lifecycle, Ubuntu
release cycle, bootc, Wayland architecture) are recorded in
[`library.md`](library.md), so the claims stay traceable without re-opening the
specification.

**What it changes.** The specification is now the strongest public statement of
what the product is and what it is aiming at. Where it is more specific than the
rest of the record, it is a target, not a measurement. Two tensions are recorded
rather than hidden: the specification names Fedora as the base while
[`architecture.md`](../architecture.md) still holds base-distribution and
atomic-versus-conventional delivery open; and the "approximately 20%" desktop-UI
figure in §16 is an owner estimate, not a measured result.

**Open.** Whether the base-distribution question becomes an ADR that confirms
Fedora, and when each of the ten open architectural decisions in §15 is settled.

## 2026-11-03 · Sam becomes a separate search service

**What.** The architecture splits into two products. **Sam** is Essential OS's
native, deterministic search and retrieval service: a dense registry of domains,
intents, phrasings and handlers over local indexes and OS interfaces, with no
generative model, no reasoning and no personal memory. **Ida** remains the
personal assistant: voice-first, local-first, Tier 0 / Tier 1 / Tier 2, with a
privacy gate, a policy-enforcing executor and Hermes for multi-step work.

The decision is recorded as [ADR 0010](../decisions/0010-sam-separate-os-search-service.md).
Sam now has its own repository, <https://github.com/luishowin/sam>, which is
documentation-led. There is no Sam implementation yet.

**Why.** Search and assistance have different runtime requirements, trust
boundaries and evaluation criteria. Local search needs determinism, coverage,
sub-10 ms retrieval and a 4 GB memory target; it does not need a language model.
Assistance needs interpretation, context, conversation and escalation. Treating
them as one system made the search path heavier than necessary and made Ida
responsible for a registry she should not own.

**What changed in the record.** The umbrella README, architecture, Essential OS
layer, components table, product specification, Ida narrative, interaction
runtime, capability registry, roadmap and research questions now describe Sam and
Ida separately. The product specification's section 8 is rewritten around the
boundary: Sam is the native search component; Ida is the assistant; ownership is
decided by function; the caller owns escalation. A new migration record lives in
[`docs/migrations/2026-11-03-sam-ida-separation.md`](../migrations/2026-11-03-sam-ida-separation.md).

**What did not change.** Ida's personality, voice, trust rule, executor,
privacy gate and existing implementation. No code moved between repositories and
no Ida capability was removed. Ida's action-level file lookup remains valid for
command workflows.

**Open.** Sam's licence, IPC mechanism, API versioning, catalogue ownership,
default-enabled domains, choice of embedding encoder and minimum reference
hardware. See the Sam roadmap.

## 2026-11-09 · The interface prototype sprint

**What.** Seventeen single-file HTML prototypes enter the record: fifteen
applications (Calculator, Calendar, Clock, Color Picker, Docs, Files, Fonts,
Glyphs, IDE, Notes, Photos, Settings, Sheets, Software, Task Manager), a desktop
shell study and the SLATE keyboard layout study. Kept iterations live beside
each current direction. The Claude plugin that encodes the app pattern is now
published in [`skills/essential-os-app/`](../../skills/essential-os-app/), and
[`docs/status.md`](../status.md) tracks what exists.

The sprint also brought two operating documents into the record as drafts for
adoption: [`agent-workflow.md`](../planning/agent-workflow.md) and
[`release-and-support-policy.md`](../planning/release-and-support-policy.md).

**Why.** The prototypes are the first substantial visual evidence for the
Essential OS application layer. Keeping them outside the record made the
project look less built than it is and left the shared pattern undocumented.
Moving them into `prototypes/` gives one canonical copy, keeps the history
reviewable and lets the public site link to the live mockups.

**How.** The work used **Claude Sonnet 5.5 at medium effort** with the included
**Essential OS app skill for Claude**. Results were very good and consistent:
the skill carried the tokens, window shell, responsive tiers, menu engine and
test checklist, so each app started from the same pattern instead of a blank
page. This is a prototype-production observation, not a claim that generated
code ships without review.

**What changed in the record.** The README status section, the prototype index,
a new build tracker, the AI workflow note, the changelog and a new chapter on
the project site. The duplicate specification PDF at the repository root was
removed; the authoritative copy remains in `docs/specifications/`.

**What did not change.** No application was implemented. The prototypes mock
data and system integration, and the desktop shell remains an HTML study rather
than the Fedora/Plasma assembly.

**Open.** Which prototypes become real applications first, how the shared
pattern moves from inline HTML into a maintained toolkit, and what usability
testing reveals once the mockups are put in front of people.

## 2026-11-14 · Eight more applications and the stack section

**What.** Eight further application studies enter the record: **Beam** (nearby
file transfer), **Camera**, **Health** (Pulse), **Help**, **Maps** (Meridian),
**Sound Recorder**, **TV** (Essential TV) and **Weather**. A **battery glyph**
study follows the status glyph through its states in context. All are single
self-contained HTML files in the established pattern: fake desktop, window
chrome with resize and presets, container-based responsive tiers and a bottom
command pill.

Notes was replaced by a new writing-surface direction; the earlier Quiet Editor
study is kept as `notes-2nd`. Maps keeps its first direction as `maps-1st` and
promotes the more refined second pass to the root. The battery glyph study is
filed with the hardware and UI studies rather than with applications.

The project site gained a **stack** section: five feature rows for Sam, Ida,
applications, recovery and the interface studies, each with a small simulated
panel. The build tracker was extended from seventeen studies to twenty-six:
twenty-three applications, a desktop shell, the SLATE keyboard and the battery
glyph sheet.

**Why.** The first sprint proved the pattern across fifteen application types.
The second pass tests it against camera, media, mapping, health and utility
surfaces, which stress different layout and state problems: live capture,
timelines, tile maps, audio levels and dense data views. Publishing them keeps
the record honest about how much of the interface layer actually exists and
lets each direction be reviewed in the browser.

**How.** Produced with the same **Essential OS app skill for Claude** that
encodes tokens, shell behaviour, responsive tiers and the test checklist. Every
file remains a single static document with inline CSS and JavaScript, and the
inline scripts parse cleanly. One deliberate exception: **Maps** loads basemap
tiles from CARTO (OpenStreetMap data) over the network. Without a connection it
shows the map background and controls only. The exception is recorded in the
prototype index and the build tracker.

**What changed in the record.** The prototype index, the build tracker, the
README status section, the changelog, the Help app's own catalogue of studies
and the site's stack and tracker sections.

**What did not change.** No application was implemented. Data, media and system
integration remain mocked. The desktop shell remains an HTML study rather than
the Fedora/Plasma assembly, and the battery glyph sheet is a drawing study, not
a system component.

**Open.** Whether the Maps network dependency stays or becomes a local tile
fixture, whether the replaced Notes direction or the new one should become the
real editor, and how the growing set of studies is kept from drifting apart as
the shared pattern is copied by hand.

## 2026-11-14 · Sprite, support routes and a key-holding Worker

**What.** The project site gained a working guide and a public support chapter.
**Sprite**, the MIT-licensed character and chat widget from
[`luishowin/sprite`](https://github.com/luishowin/sprite), now sits bottom-right
on every chapter. A dedicated Cloudflare Worker holds the Fireworks key, and the
facts Sprite may use live in [`site/sprite.md`](../../site/sprite.md), not in the
Worker. Chapter 011 sets out money (GitHub Sponsors), compute and hardware
offers, UX research, documentation and translation, and the route for requests,
suggestions and bugs.

Upstream Sprite gained the minimum needed to serve a site other than
beben.design: `offline`, `offlineText`, `greeting`, `chips`, `pillTexts` and
`linkHosts` options; Escape to close with focus returned to the launcher;
external links in a new tab; and an honest offline status when the proxy cannot
be reached. The vendored copy is pinned at commit `716538b`. Site values live in
`site/sprite-config.js`.

The repository also gained issue forms for bugs, suggestions and hardware or
compute offers, a `hardware` label, `SECURITY.md`, `.github/FUNDING.yml`, and
[ADR 0011](../decisions/0011-sprite-as-site-guide.md).

**Why.** The site explains a long project but had no way to answer "is this real
yet?" in place, and the planning record's support policy was invisible from the
site. Sprite already solved the character, motion, accessibility and panel work,
so writing a second chat shell would have duplicated it and drifted. The
important part was not the face but the honesty: a guide that invents a release
date or upgrades a mockup would undermine the record. The support chapter turns
an existing policy into routes a person can actually use.

**How.** One vendored CSS file and one JavaScript file, loaded after a config
file. The Worker locks CORS to the Pages origin and local preview ports, caps
history, message size and output tokens, and returns no upstream error detail.
It fetches `site/sprite.md` at runtime and caches it for five minutes, so a
correction is a git push rather than a Cloudflare edit. When the brain is
unreachable, Sprite says so and points at the chapters; it never falls back to
another site's dialogue.

**What changed in the record.** The site navigation (eleven chapters), the site
styles and scripts, the new support chapter, the Sprite fact sheet and config,
the Worker and its deploy notes, the repository root security and funding files,
the issue forms, ADR 0011, the README status and map, and
`docs/planning/website-and-support.md`, which moves from Planned to Active.

**What did not change.** No operating system was released. There is still no
installer, no GPU pool, no test-machine programme, no eval suite and no
commercial support. Sponsorship does not buy influence or priority. No
analytics were added; chat history stays in the browser session and the Worker
keeps no conversation store. The interface studies remain browser mockups.

**Open.** The Worker code and the `FIREWORKS_API_KEY` secret must be applied in
Cloudflare before the live guide can answer. Fireworks spend and Worker abuse
need a budget alert and, if traffic warrants it, a per-IP limiter or a custom
domain with WAF rate limiting. `site/sprite.md` now has to be kept in step with
the site, and the vendored Sprite copy follows commits until upstream has tags.

## 2026-12-16 · A preview that boots

**What.** Essential OS ran as an operating system for the first time. An ISO
boots into a setup screen, erases a virtual disk, copies a finished image to it
and restarts into a login screen, a desktop and all twenty-three app studies in
real windows. Files, Settings, Task Manager, Software, Notes and Calculator work
on real data; Terminal, Firefox and Flathub apps are the real things. The other
seventeen apps run as they do in the browser and are labelled Preview.

**Why.** Mockups cannot show how long setup takes, how an app feels when it
opens, or what breaks when the design meets a real disk. The independent-shell
path in ADR 0009's question also had no evidence behind it.

**How.** Fedora 45 packages, the Wayfire compositor, a shell in Quickshell, and
an app host in Rust with WebKitGTK that gives each app a short list of allowed
system methods. The image is built in rootless containers and tested by driving
the virtual machine with real key presses and reading its screen. The code is in
a separate working tree, so this repository stays the design record.

**What was learned.** The measurements are in
[ADR 0012](../decisions/0012-bootable-preview-spike.md). Testing as a person
would found what unit tests did not. The boot picture had never loaded. Setup
opened in a window too small for it. Apps flashed white in dark mode. Closing the
virtual machine lost whatever was saved in the last half minute, and could leave
every app a fifth of a second slower from then on. All five are fixed.

The first person to use it found what the tests could not. The tests sent mouse
events straight into the virtual machine, so nobody had looked at the pointer in
the window. It was upside down, and every click landed 61 pixels above the arrow.
Chasing that also turned up a login that could wait for ever on a busy computer,
and a first app that took a second and a half on a new system. All are fixed, and
the install test now checks the pointer.

**What changed in the record.** ADR 0012, the decisions index, the build tracker,
the prototype index and the roadmap. The README and architecture pages said that
Sam had no code and Essential OS no image; both are corrected. The site shows its
first real screenshots, all taken in the running preview, and the guide's facts
match.

**What did not change.** The preview's code and disc are not published. ADR 0009
stays open.
The studies in this repository were not edited.

**Open.** Whether the independent shell is worth its upkeep compared with Plasma
or GNOME, whether the app forks or the studies lead from here, how it behaves on
a real computer, and whether the preview should be published.

## 2026-12-16 · The road to 0.1, real photos and the apps on Fedora

**What.** The route from the preview to a Stable 0.1 is written down, with a
target and an exit test for each stage. The preview's drawn wallpapers are gone
and real photographs took their place. The finished apps, now including Photos,
also install as packages on an ordinary Fedora desktop.

**Why.** Apps that can be used every day on the maker's own computer get tested
every day. A virtual machine that has to be opened does not.

**How.** Photos set the pattern for the apps that follow. The study is converted by
checked replacements, the invented people and places are removed, and the host
gives the page a short list of methods. It can read only real picture files inside
the Pictures folder, and an edit is saved as a new file. The packages are tried on
a clean Fedora with GNOME in a container.

**What was learned.** A bright photo made the password box on the login screen hard
to read, which no drawn wallpaper had shown. An app written for our own desktop is
not automatically a good guest on another: ours would have changed GNOME's light
or dark setting and kept a helper running for ever. Both are fixed and tested.

**What changed in the record.** [The road to 0.1](../planning/road-to-0.1.md) and
[ADR 0013](../decisions/0013-independent-shell.md), which settles our own shell and
supersedes ADR 0009. Support for 1.0 is promised for 24 months, with ten years as
the goal.

**What did not change.** Nothing has run on a real computer as an operating system.
The preview's code and disc are not published. The studies and the site still show
the drawn pictures.

**Open.** Password to desktop takes 1.2 seconds against a target of 1. Seven more
apps for 0.1 still show sample data.

## 2026-12-16 · Photos after its first real use

**What.** The maker installed the packages on their own Fedora, used Photos and
reported five faults the same evening. All five are fixed in the preview: the
picture jumped while zooming, nothing answered a double or a right click, there were
no previous and next buttons, full screen could not be left from the top bar, and
the controls stayed on top of the picture.

**How.** One click now picks a photo and two open it, as in Files. An open photo
zooms around the pointer and cannot leave the window. In full screen only the
picture is shown, and the controls return when the pointer moves. Leaving full screen
by a double click on the bar or the middle window button is fixed in the shared
host, so it holds for every app.

**What was learned.** The zoom jumped because the distance a photo had been dragged
was kept until the last step and then dropped. The earlier tests could not see it,
because they looked at single pictures and not at the movement between them. They
also called the app's functions directly, which passes even when a real click does
not arrive. The preview now has a test mouse that sends its clicks and scrolling
through the compositor. It found no new faults, and 31 checks pass.

**What did not change.** The Photos study in this repository still behaves as drawn.

**Open.** Pinching and two-finger movement on a touchpad have not been tried: the
test mouse cannot make them.

## 2026-12-18 · Clock, Weather, Health and a Bible

**What.** Four more apps work on real data in the bootable preview, chosen by the
maker because their desktop widgets needed somewhere to lead. Bible is a new study;
the other three started from studies already in this repository.

| App | Where its data comes from |
|---|---|
| Bible | All 66 books of the World English Bible, on the computer. Highlights, notes and streaks are the reader's own |
| Clock | The system clock. Alarms and timers ring with the window closed |
| Weather | Open-Meteo, for a place rounded to about a kilometre. Without a connection it shows the last forecast and its time |
| Health | What the person logs, a Google Fit export, or Google Health |

**How.** Every invented number was removed rather than labelled: a day without data is
an empty day. The Bible text is converted from its publisher's source and refused
unless every verse matches a second copy from the same publisher, word for word.
Check-ins and runs are shared with the desktop widgets through one file, which both
sides re-read before each change.

**What was learned.** An online account on the desktop is not a health account: GNOME's
Google sign-in covers mail, calendar, contacts and tasks only, and Google Fit takes no
new apps. Health therefore reads an export, or signs in to Google Health with a key
the person makes. That is too much to ask of most people, and a Stable release would
need a better answer.

An alarm could be lost. The web engine writes its storage to disk late, so a Clock
closed straight after setting an alarm opened on time and stayed silent. The first
test passed by luck and a later one failed. Alarms now go to a file before they are
armed, and the test kills everything the moment an alarm is set.

**What did not change.** The studies here still run on sample data. The preview's code
and disc are not published.

**Open.** The Google import and sign-in have been tested with a made-up export and a
stand-in for Google, not with a real account. An alarm does not wake a sleeping
computer; it rings when the computer wakes.

## 2026-12-19 · A website for people who do not build software

**What.** The site is now five pages: Home, Tour, Apps, Progress and About. The old one
was a single page of eleven chapters, written for developers.

**How.** Every claim carries one of four labels: Works today, Concept, Planned or Idea.
Working apps are shown in screenshots and concepts only as icons, so nothing unfinished
is pictured as if it ran. The speed figures sit next to their goals, including the one
that missed. Plain HTML, CSS and JavaScript, as before; fonts now come from the site.

The screenshots show made-up notes and files. Those of the desktop and apps come from the
preview's desktop run without a virtual machine, because the latest install disc is older
than the four newest apps. The setup screens are from a virtual machine on 16 December.

**What was learned.** A sentence saying every app follows the chosen colour was wrong:
apps follow light and dark, not the accent. It was removed before publishing. A window
drifting past the edge made phones zoom out, and the first check missed it because it
measured the wrong width.

**What did not change.** No download, no release date, no test on a real computer. The
Sprite Worker is not redeployed, so old chapter links are forwarded.

**Open.** Not tried on a real phone, in Safari or with a screen reader.

## 2026-12-21 · Sound Recorder, Calendar, Color Picker and Help

**What.** Four more apps work on real data in the bootable preview, the next ones on
the road to 0.1. Of the apps chosen for 0.1, only Camera is still on sample data.

| App | Where its data comes from |
|---|---|
| Sound Recorder | The microphone, saved as Opus files in `~/Music/Recordings` while recording |
| Calendar | Fedora's calendar service, the same calendars GNOME Calendar shows: online accounts, Personal and Birthdays |
| Color Picker | Any colour on the screen, through the desktop's own picker. Saved colours and palettes are the person's own |
| Help | The apps actually installed, and what each does with the person's things |

**How.** A recording is written a quarter of a second at a time, so a crash loses
only the last moment. Calendar works out repeats and time zones in the page and
writes back only what was changed, keeping reminders and everything else it does
not understand. A change to a repeating event asks whether it is for that one time
or all of them. Color Picker gets one colour from the desktop, never a picture of
the screen. Help was rewritten: the study's text was about mockups.

**What was learned.** The web engine records only through a GStreamer element that
Fedora ships in a separate package, so the apps now require it. Playback was blocked
until the window allowed sound to start without a click. A range query to the
calendar service returns a repeating event without the times that were moved on
their own; the whole series has to be asked for separately, or a moved meeting
shows twice.

The first install on the project's own laptop found one more: none of the four new
apps opened. The process that starts app windows lives for the whole session, and it
had started before the update, so it still knew only the old list of apps. It now
reads the list on disk and starts new windows from the updated program, so an update
no longer needs a new session. Windows already open keep the old version until closed.

**What did not change.** The studies here still run on sample data. The preview's code
and disc are not published.

**Open.** Recording has been tested with a stand-in microphone, picking with a
stand-in for the desktop's picker, and Calendar with a local calendar, not yet with a
Google account. Recording dates come from the file, so a recording copied in from
elsewhere shows when it was copied.

## 2026-12-22 · Every app pressed through, and Photos search by content

**What.** All 16 apps with real data or a real program behind them were used with a
pointer, with fingers and with the keyboard alone, on a headless desktop, and what
broke was fixed. Photos can now find pictures by what they show
([ADR 0014](../decisions/0014-photos-searches-pictures.md)), and that work was joined
with the rest.

**How.** The test tools press everything they can find and report what does nothing,
then do real work in each app and look at the result, on the disk too. Photo search
is an optional package; without it, Photos still searches names.

**What was learned.** Closing an app could cut off its last save, so it now waits.
The web engine forgets how far a list was scrolled when its content is redrawn. The
first pass missed that, because it never scrolled and then waited for a redraw.

**What did not change.** The studies here still run on sample data. The preview's code
and disc are not published.

**Open.** The real microphone, a Google calendar, the desktop's own colour picker and
pinching on a touchpad are still to be tried on a real computer.

## 2026-12-23 · Camera with a real camera

**What.** Camera in the preview takes photos into `~/Pictures/Camera` and videos into
`~/Videos/Camera`. It was the last app chosen for 0.1 that ran on sample data. Sixteen
apps now work with real data.

**How.** A video is written as it is made, so a crash or an unplugged camera loses only
the last moment. The desktop asks once whether apps may use the camera.

**What was learned.** It worked in every test and found no camera on a real laptop. The
web engine's sandbox asks under a name of its own, which GNOME refuses. The test
containers had been running without that sandbox, and now run with it.

**What did not change.** The study here still runs on sample data. The preview's code
and disc are not published.

**Open.** Reopened within seconds, Camera sometimes starts with its default timer, grid
and mirror settings.

## 2026-12-23 · One assistant

**What.** Sam becomes the only assistant and gains an agent. The Ida name is archived
([ADR 0015](../decisions/0015-sam-is-the-one-assistant.md)).

**Why.** Two names for one job made people learn the architecture. The technical split
stays, as two processes: search without memory or network, and an agent with both.

**What was learned.** Sam's core began as a copy of Ida's, so the agent is about ten
files to move, not a rewrite. The policy code exists twice and has drifted.

**What did not change.** No assistant code moved. The site, the Sprite guide, the Help study and
the forms changed the same day.

**Open.** Where memory files live, whether Sam may save what it worked out for itself,
the fate of the Core, Pro and Max tiers, and the first rules for the daily brief.

## 2026-12-23 · Glyphs with every name

**What.** Glyphs in the preview shows 9,073 characters and emoji in 23 groups, and finds
them by name, by code or by pasting one. Favourites, recently used glyphs and a skin tone
are kept. Seventeen apps now work with real data. Glyphs was on the list for later, not
for 0.1.

**How.** The names come from Unicode 18, with its licence kept beside them. A script makes
the list once, and leaves out what the system's own fonts cannot draw. The other Unicode
names can still be searched. The app may read and write one file of its own, and nothing
else.

**What was learned.** The study chose ranges by hand and had no names, so nothing could be
found by what it is called. Two quick changes could be saved in the wrong order, because the system
answers calls side by side; the page now waits for one save before it sends the next.

**What did not change.** The study here still has its hand-made ranges. The preview's code
and disc are not published.

**Open.** It is installed on the project's own laptop, and has not been in daily use yet.
Nothing has been tried with a screen reader.

## 2026-12-23 · Fonts with the fonts really installed

**What.** Fonts in the preview shows every font on the computer, installs new ones, and
removes or turns off what is not wanted. It shows a font file before it is installed.
Eighteen apps now work with real data. Fonts was on the list for later, not for 0.1.

**How.** The list comes from fontconfig, Fedora's own font service, so what is installed
or turned off here counts for every program, GNOME's too. System files are only read. A
removed font goes to the Trash, and each change can be undone. The fonts the interface is
written in cannot be turned off.

**What was learned.** The study guessed at a list of names, because a web page may not ask.
Installed fonts did not always appear: fontconfig compares a folder's date in whole
seconds, so a second change within one second is never seen, by any program. The host now
gives the folder a new date after each change. The web engine reads the list only once,
so newer fonts are shown from their files.

**What did not change.** The study here still guesses its list. The preview's code and
disc are not published.

**Open.** Tested in containers, also with the 119 system families of the project's own
laptop, and installed on it the same day, but not in daily use yet. Kinds such as serif
and handwriting are worked out from what each font says about itself, and a font that says
nothing counts as sans serif.

## 2026-12-24 · Docs and Code with real files

**What.** Docs in the preview writes Word files (`.docx`) on A4 pages, with tables, lists,
comments, version history and export to PDF. Code edits real folders, with Git, a terminal
and search in all files. Twenty apps now work with real data. Both were on the list for
later, not for 0.1.

**How.** Docs keeps the parts of a foreign file that it does not show. If it cannot keep
something, it says so and saves to a copy. Code uses the Git that is installed. Its
assistant, Sam, is off until a person connects a model; it can only propose changes, and
cannot run commands.

**What was learned.** Git's option to take names literally makes a stash leave new files
behind, so they could not be put back. Nothing was lost, and Code now turns it off there.

**What did not change.** The studies here still use sample data. The preview's code and
disc are not published. Beam, Maps, Sheets and TV are still concepts.

**Open.** Both are installed on the project's own laptop. Sam in Code has not been tried
with a real model, only with a stand-in.
