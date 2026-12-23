# Website, support and public communication

**Status:** Active · **Date:** 2026-10-27 · **Updated:** 2026-12-19

## Website job

The early website's job is to explain the project honestly, show the direction,
recruit informed testers/contributors and direct people to the source. It does
not need to be a large marketing site or a backend application.

The live site is published from [`site/`](../../site/) at
<https://luishowin.github.io/essential-os/>.

## Suggested site structure

### Before there is a downloadable build
- Home: clear product statement, current status and a small number of visuals.
- Vision / principles: what Essential is trying to improve.
- Progress: phases, recent changes and a public roadmap link.
- Development: source repository, design notes and contribution expectations.
- Privacy and security: what is and is not collected; how to report a
  vulnerability.
- Contact / updates: one sustainable route to follow the project.

### The five pages (2026-12-19)

The site is for someone who has never used Linux. Each page has one job:

| Page | Job |
|---|---|
| Home | What it is, in one look |
| Tour | The system running, from setup to dark mode, then Sam and recovery |
| Apps | All 24 apps, filtered by what works. Each opens its browser demo |
| Progress | What works, what is missing, measurements, stages, the path to 2030 |
| About | Why, SLATE, common questions, how to help, reporting a problem, links for builders |

Rules that keep it honest:

- Four labels, one meaning each: **Works today** (real data in the preview),
  **Concept** (an interface study), **Planned** and **Idea**.
- A screenshot means the software ran. A concept gets an icon, not a screenshot.
- Photographs are the maker's own, or a named collaborator's with permission and
  credit. Landscapes and plants only, also inside screenshots. Names, notes and files in screenshots are made up.
- Architecture, Rust and the trust model are links to this repository, not chapters.
- No fonts, scripts or trackers from other companies. The one exception is the
  Sprite chat, which the About page explains.
- Links to the old one-page chapters, such as `#010-built`, are forwarded by
  `site/theme.js`. Keep the list: the deployed Sprite Worker still sends them.

When a status changes, update Home, Apps, Progress, `site/sprite.md` and
[the build tracker](../status.md) together.

### When a preview exists
**2026-12-16:** a preview exists but is not published, so the site shows it, its
measurements and its limits, and says there is nothing to download. The list below
applies once there is.

Add a Download page with version, date, maturity, checksum, supported hardware,
VM instructions, installation cautions, known issues and recovery steps. Add
release notes and a feedback link.

## Website non-goals for early stages

- No account system, dynamic dashboard, community platform, newsletter backend
  or telemetry until there is a demonstrated need.
- No polished feature promises that are not present in the downloadable build.
- No "coming soon" page for every idea in the backlog.
- No custom download server before traffic or artefact limits require it.

## Publishing checklist

- [ ] Static build and links work on mobile and desktop.
- [ ] Page is accessible by keyboard and supports readable zoom.
- [ ] Text is clear about the current maturity (concept, developer preview,
  alpha, beta or stable).
- [x] Screenshots match a real build or are clearly marked conceptual. (2026-12-19:
  all are from the running preview, in `site/img/`.)
- [ ] External fonts/assets have redistribution licences; tracking scripts are
  avoided unless necessary and disclosed.
- [ ] Domain renewal, DNS, HTTPS and account recovery details are recorded
  securely.
- [ ] Website has an obvious source link and one feedback route.

## Support policy for a solo maintainer

Early on, do not promise customer support in a commercial-product sense. Publish
a support boundary: supported release versions, reference hardware, how to
report bugs, what information to include, what will not receive priority
(unsupported devices, local modifications, third-party app bugs) and an
approximate response expectation without guaranteeing turnaround.

Use one intake route. GitHub Issues may be appropriate for public, reproducible
bugs; security reports must not be posted publicly before a fix is available. Do
not ask users to post private files, logs containing personal data, passwords or
secret keys.

## Bug report minimum fields

- Essential OS version and image build.
- Hardware / VM details and installation method.
- Expected result and actual result.
- Steps to reproduce.
- Frequency and severity / work impact.
- Relevant redacted logs or screenshots.
- Whether the issue started after a change.

## Support triage

- P0: security, data loss, broken boot/update, widespread critical failure. Stop
  release work and investigate.
- P1: blocks a core workflow on supported hardware. Fix before expanding the
  cohort.
- P2: secondary workflow / documented workaround available.
- P3: cosmetic or low-impact issue.

Acknowledge when practical, link to the issue, state what is known and do not
speculate. If the issue is upstream, identify the upstream project and avoid
silently owning maintenance that another team controls.

## What the site publishes today

Chapter [011, Support the project](../../site/index.html), is the public version
of this policy. It links to:

| Need | Route |
| --- | --- |
| Money | [GitHub Sponsors](https://github.com/sponsors/luishowin) |
| Bug | [`bug_report.yml`](../../.github/ISSUE_TEMPLATE/bug_report.yml) |
| Suggestion or request | [`suggestion.yml`](../../.github/ISSUE_TEMPLATE/suggestion.yml) |
| Hardware, VM or compute offer | [`hardware_report.yml`](../../.github/ISSUE_TEMPLATE/hardware_report.yml) |
| Security | [private advisory](https://github.com/luishowin/essential-os/security/advisories/new), never a public issue |

**.github/FUNDING.yml** points at the same Sponsors account. The [security
policy](../../SECURITY.md) states scope, the private route and the best-effort
response expectation.

Money is the only route with a boundary written into the page: sponsorship funds
time and inference credits, in that order. It does not buy roadmap priority,
influence, a support contract, a guaranteed reply, or a say in decisions.

Non-money offers published as real today: build or run Ida Core (archived name) and report
results; lend a Fedora or KDE test machine or VM; GPU time for model evaluations
once the suite exists; donated inference credits; UX critique using the
twenty-seven interface studies; documentation, translations and issue triage.

## Sprite, the site guide

The site loads a vendored copy of [Sprite](https://github.com/luishowin/sprite)
at `site/sprite/`. Its answers come from a Cloudflare Worker
(`worker/sprite-proxy.js`) that holds the Fireworks key and reads
`site/sprite.md` for facts. The reasoning, limits and alternatives are recorded
in [ADR 0011](../decisions/0011-sprite-as-site-guide.md).

Operational rules that belong to this policy:

- Sprite must not invent status, dates, prices, specifications or releases. When
  `site/sprite.md` does not cover a question, it says so.
- The offline state says the brain is unreachable. It does not fall back to
  another site's dialogue.
- Chat history stays in `sessionStorage`; the Worker keeps no conversation
  store.
- The Worker is a public key-bearing endpoint. Set a Fireworks spend alert. If
  abuse appears, add a per-IP limiter or a custom domain with WAF rate limiting.
- `site/sprite.md` must be updated whenever a status claim on the site changes.

## Private vulnerability reporting

Private vulnerability reporting is **enabled** on the repository (2026-11-14),
so the advisory link in `SECURITY.md` and on the About page works. Keep it
enabled. If it is ever disabled, both documents fall back to a public issue
titled `Private security contact request` with no technical detail.

