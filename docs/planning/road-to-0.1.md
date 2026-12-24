# The road to Stable 0.1

**Status:** Active · **Date:** 2026-12-16

The route from the [bootable preview](../decisions/0012-bootable-preview-spike.md)
to a Stable 0.1 that runs on ten real computers. Each stage ends with something
to enjoy, and finishes when its test passes, not on a date.

## Targets

| Measure | Target for 0.1 | Preview, in a virtual machine | How it is counted |
|---|---|---|---|
| Install | 90 s | 8 s | Erase confirmed to finished, from a USB 3 stick |
| Start-up to login | 10 s | 7 s | From when the firmware hands over |
| Password to desktop | 1 s | 1.3 s, missed | Enter key to a usable desktop |
| Memory | 4 GB at most | 730 MB, idle only | Files, Notes, Settings and Firefox with five tabs open |
| OS size | 5.00 GB at most | 1.84 GB | The ISO, and a fresh install before anything is added |
| Starts every time | 0 failures | not measured | 100 cold starts on the reference laptop, 20 on each other computer |

Two notes on fairness:

- **Firmware is counted separately.** The reference laptop, an HP ProBook 635
  Aero G8, spent 12.7 s in its own firmware at one start, before any system
  loads. No operating system can remove that. Results give both the time from the
  hand-over and the full time from the power button.
- **The stick matters.** 90 s needs about 20 MB/s at the preview's size, and
  56 MB/s at 5 GB.

The memory target replaces nothing: idle memory is still measured and reported.

## Stages

| Stage | Something to enjoy | Done when |
|---|---|---|
| **0. Real photos** | A desktop with real photography | No generated pictures are left in the preview |
| **1. Apps on Fedora** | Essential apps in an ordinary Fedora menu, used daily | RPMs install and remove cleanly; every app chosen for 0.1 uses real data |
| **2. Second desktop** | Essential OS as a choice on Fedora's login screen, on real graphics | A full working day in it, with an external display, and the other desktop untouched |
| **3. First light** | A real laptop starting Essential OS from USB | Wi-Fi, Bluetooth, sound, camera, brightness and sleep work, and nothing is written to its disk |
| **4. Safe to live in** | Breaking an update on purpose, then undoing it | Updates, rollback and disk encryption are tested; a failed start falls back by itself |
| **5. Moving day** | The first user | Installed on an external disk, then on the reference laptop after a tested backup. 30 days as the only system without data loss or a failed start |
| **6. Ten computers** | Watching someone else log in | Ten computers pass one checklist, including Intel, AMD, a desktop and two displays |
| **7. Stable 0.1** | Release day. The project owner installs the first final disc | Every target met on the reference laptop, no open S0 or S1 defects, known issues published |
| **8. Road to 1.0** | Version 1, the first LTS | The [release policy](release-and-support-policy.md#6-lts-qualification) is met, including 120 days without a newly confirmed bug |

## What is in 0.1

**No app that runs on sample data ships in Stable.**

- **In:** Files, Settings, Task Manager, Software, Notes, Calculator, Terminal and
  Firefox, which already work; and Photos, Camera, Sound Recorder, Clock, Calendar,
  Weather, Color Picker and Help, once they use real data.
- **Later, in test builds only:** Docs, Sheets, Maps, Code, Fonts, Glyphs, Beam,
  Health and TV. Existing applications from Software cover documents and video
  until then.

On 2026-12-18 Clock and Weather began to use real data. So did Health, ahead of
this list, and Bible, which is new to it. Whether those two join 0.1 is not decided.

On 2026-12-21 Sound Recorder, Calendar, Color Picker and Help began to use real data,
and on 2026-12-23 Camera did. Every app chosen for 0.1 now uses real data.

Glyphs and Fonts, on the list for later, began to use real data on 2026-12-23 as
well, and Docs and Code on 2026-12-24. Whether they join 0.1 is not decided.

Sam's search is in 0.1, in the launcher. Sam's agent
([ADR 0015](../decisions/0015-sam-is-the-one-assistant.md)) comes later and is not.

If a stage is at risk, an app leaves 0.1 before a test does.

## Risks

- **The installer erases a whole disk.** Stage 3 needs a mode that runs from USB
  and cannot install. Stage 5 starts on an external disk.
- **Nine of the ten computers are still to be found.** Offers are welcome through
  the [hardware form](https://github.com/luishowin/essential-os/issues/new?template=hardware_report.yml).
- **Fedora 45 stops getting updates around late 2027.** Moving an installed system
  to a newer Fedora has to work before 0.1, and about once a year after 1.0.
- **Secure Boot.** The preview's disc is not signed, and most computers check.
  Stage 4 tests Fedora's signed start-up files.

## How this fits the other plans

The stages here are the near-term order of work. The [phased roadmap](roadmap.md)
still holds the exit gates, and [quality and release](quality-and-release.md) the
release checklist. Test builds are numbered `0.0.N` until 0.1.
