# Changelog

All notable changes to the **KN0001 project record** are documented here.

This file tracks the umbrella repository: the vision, decisions, docs, brand
and site. It does **not** track software releases. Sam's live in
[`luishowin/sam`](https://github.com/luishowin/sam). Those of Ida, an archived name,
are in [`luishowin/ida`](https://github.com/luishowin/ida).

The format is based on [Keep a Changelog](https://keepachangelog.com/).

---

## [Unreleased]

### Added

- The final name is **KN0001 by Howin**, with three zeros, said "K-N-One"
  ([ADR 0016](docs/decisions/0016-the-name-is-kn0001.md)). The site, the README, the
  studies and the living documents all use it. New wordmark files. Records of the past
  keep the name of their time, and addresses are unchanged.
- The site was renamed, first as KN001 by Howin, said "K-N-One", with a new icon, a simpler
  opening, a translucent menu, and Sprite holding the "How far along is it?"
  question. All five pages have the new wordmark and new type: Jersey 15 for the
  name and the figures, Libertinus Serif Display for headlines. Sprite's window
  unfolds from its launcher. The README, the issue forms and the security policy
  use the new name too. Addresses and repository names are unchanged.
- The repository itself: vision, philosophy and umbrella architecture.
- `docs/ida/`: the intelligent-layer narrative: roadmap, interaction runtime,
  capability registry, context and entities, model routing, security and
  permissions, execution and verification, memory, and the defining interaction
  principle.
- `docs/essential-os/`: the operating-system layer: architecture, components
  and design principles.
- `docs/slate/`: the hardware layer: vision and requirements.
- `docs/decisions/`: the ADR convention and the first nine decisions.
- `docs/migrations/`: dated records of architectural changes.
- ADR 0010 and the Sam migration record: Sam is a separate, deterministic OS
  search service with its own repository, registry and roadmap.
- The authoritative Sam/Ida v1.1 specification under `docs/specifications/`,
  and an MIT licence for the Sam project.
- `docs/research/`: the project log, Ida's real history, prior art, the
  Pacific UI lineage note, and the reference library.
- `docs/planning/`: roadmap, first-release scope, success measures, project
  tracking, quality gates, website/support, AI workflow, first 30 days and the
  seed backlog.
- `docs/brand/`: the ESSENTIAL OS wordmark, the Ida name, and the SLATE
  relationship, with a real SVG wordmark and EOS icon.
- `contract/`: language-neutral JSON Schemas for Intent, Capability and
  ExecutionResult, plus conformance fixtures and a zero-dependency validator.
- `site/`: the one-page project site.
- `prototypes/`: twenty-six single-file UI mockups (twenty-three applications,
  a desktop shell, the SLATE keyboard study and the battery glyph study), with
  kept iterations.
- Eight further application studies in the same pattern: Beam, Camera, Health
  (Pulse), Help, Maps (Meridian), Sound Recorder, TV and Weather.
- `skills/essential-os-app/`: the Claude plugin and skill that encode the
  Essential OS app pattern.
- `docs/status.md`: the build tracker, listing every prototype with its status,
  date and link.
- `docs/planning/agent-workflow.md` and
  `docs/planning/release-and-support-policy.md`: the agent workflow and
  release/support policy documents.
- `site/sprite/`, `site/sprite-config.js` and `site/sprite.md`: the vendored
  Sprite guide, its Essential OS configuration and its fact sheet.
- `worker/sprite-proxy.js` and `worker/README.md`: the Cloudflare proxy that
  holds the Fireworks key, locks CORS, caps cost and fetches the fact sheet.
- Chapter 011, "Support the project": GitHub Sponsors, compute and hardware
  offers, UX research, documentation and translation, issue routes and the
  security boundary.
- `.github/ISSUE_TEMPLATE/`: bug, suggestion and hardware/compute forms plus
  contact links, and a `hardware` label.
- `SECURITY.md` and `.github/FUNDING.yml`.
- ADR 0011: Sprite is the site guide, with a Worker-held brain.
- ADR 0012: a bootable preview, built as an experiment. Essential OS installs and
  runs in a virtual machine for the first time.
- `site/preview/` and a preview section on the site: the first real screenshots,
  with what was measured and what does not work.

- ADR 0013: Essential OS has its own shell. It supersedes ADR 0009 and says that
  Plasma and GNOME were not given the same test.
- ADR 0014: Photos finds pictures by what they show, with an optional model that
  runs on the computer. Sam stays free of models.
- `docs/planning/road-to-0.1.md`: targets, stages and the app list for the first
  Stable release.
- `prototypes/apps/bible/`: a Bible study, the twenty-fourth app. It carries eight
  sample chapters of the World English Bible, which is in the public domain.

### Changed

- 2026-12-23: the preview's desktop also installs beside GNOME on an ordinary Fedora, and
  is in everyday use on one laptop. From that use came drag and drop, undo and tabs in
  Files, tabs and find in Terminal, a dock that makes way for windows and shows them, and
  menus for sound, Wi-Fi and battery. The build tracker and the README say so.
- 2026-12-23: Camera uses the real camera in the bootable preview, so sixteen apps
  work on real data, among them every app chosen for 0.1.
- 2026-12-23: Glyphs finds every character and emoji by its Unicode name in the bootable
  preview, the seventeenth app with real data. The build tracker, the README and the site
  say so.
- 2026-12-23: Fonts shows and manages the fonts really installed in the bootable preview,
  the eighteenth app with real data.
- 2026-12-24: Docs writes real Word files and Code edits real projects in the bootable
  preview, the nineteenth and twentieth apps with real data. The build tracker, the README
  and the site say so. Four studies still use sample data: Beam, Maps, Sheets and TV.
- 2026-12-23: Sam is the one assistant, in two processes: a search that never uses the
  network, and an agent with memory, suggestions and optional cloud providers. The Ida
  name is archived. ADR 0015 supersedes 0010 and 0007.
- 2026-12-21: Sprite answers from a script in the page instead of through the
  Worker, which is disconnected. No chat message leaves the browser. The script
  lives in `site/sprite-config.js` and uses Sprite's new `dialogues` option
  (`luishowin/sprite`, branch `site-script`).
- 2026-12-19: the site is five pages for the public instead of one page of eleven
  chapters: Home, Tour, Apps, Progress and About. New screenshots, the maker's own
  landscape photographs, plain words, and fonts served from the site. Old chapter
  links are forwarded. Sprite is updated to version 3 (`559a856`).
- 2026-12-16: the release policy gives 0.1 to the first Stable release and 1.0 to
  the first LTS, with 24 months promised and ten years as the goal. The
  specification's install time target is 90 seconds, down from 5 minutes.
- 2026-12-16: ADR 0012, the bootable preview, is accepted.
- 2026-12-16: the README, architecture pages, build tracker, roadmap, site and
  guide say that a preview exists, and that Sam is a prototype rather than only
  specified. The v0.3 specification and documentation guide say the same.
- 2026-11-26: reconciled the canonical specification as v0.3 with the Product
  Vision Extension and the accepted Sam/Ida boundary. Added source authority,
  Store and offline delivery requirements, sample media, expanded utilities,
  accessibility and safe customization; clarified preview scope and corrected
  the five-layer diagram and prototype tracker metadata. See issue #1.
- Notes is replaced by a new writing-surface direction; the earlier Quiet
  Editor study is kept as `prototypes/apps/notes/iterations/notes-2nd.html`.
  Maps keeps its first direction as `iterations/maps-1st.html`.
- The repository is declared the canonical record. Upstream repositories,
  working copies and backups are mirrors to compare against it.
- The product and technical specification is revised to v0.2 and renamed from
  `docs/essential-os-spec-brief.md` to
  `docs/essential-os-specification.md`. It now covers the Fedora/RPM/DNF
  installation path, package groups, application ecosystem, configuration and
  recovery, ISO size targets, five development milestones and the optional
  bundled action assistant, which is explicitly separate from Ida.
- The vision and Ida documents state the same separation: Essential OS may ship
  a generic, replaceable action assistant; Ida is the personal layer and the OS
  must work without it.
- The intelligence layer is now described as two separate systems. **Sam** is
  the native, deterministic search and retrieval service; **Ida** is the
  personal assistant. Sam is not a tier of Ida, and Ida no longer owns the
  operating system's search architecture. The specification, umbrella
  architecture and Ida narrative were reconciled accordingly.
- Pacific UI is recorded as the condensed GNOME predecessor in
  `docs/research/pacific-ui.md`; its originals stay archived on MX500.
- Branding simplified: integrals removed everywhere (`ss` is `ss`, Ida is `Ida`); wordmark set in Geo at 21% tracking; EOS block-letter icon added as `docs/brand/eos-icon.svg` and `site/eos-icon.svg` and used as site favicon / header.
- Replaced em-dashes throughout with commas and colons, for a plainer
  typographic style.
- The one-page site is deployed to GitHub Pages at
  <https://luishowin.github.io/essential-os/>.
- The README status and repository map now record the UI prototypes and link the
  build tracker.
- The AI workflow records the November 2026 prototype sprint: Claude Sonnet 5.5
  at medium effort, used with the Essential OS app skill for Claude, produced
  very good and consistent prototype results.
- The site adds chapter 010, "Built so far", and the Pages workflow publishes
  the prototype files so the tracker links resolve.
- The duplicate specification PDF at the repository root was removed; the
  authoritative copy remains in `docs/specifications/`.
- The site gains an eleventh chapter and a fixed guide. The Sprite launcher is
  lifted above the chapter pill below 920 px; the open panel stays anchored to
  the viewport. Vendored Sprite CSS loads before site CSS so site overrides win.
- `docs/planning/website-and-support.md` moves from Planned to Active and records
  the published support routes and the Sprite boundary.
- Private vulnerability reporting is enabled on the repository, so the published
  advisory form is a working private route.
- The Sprite Worker normalises non-breaking hyphens and narrow no-break spaces
  in replies, and the prompt and fact sheet now ask for a linked chapter name
  rather than an unlinked reference.
- Sound Recorder, Calendar, Color Picker and Help work on real data in the
  preview, so fifteen apps do. The site's Apps page shows them with screenshots
  taken in the running preview, with made-up recordings, events and colours.
