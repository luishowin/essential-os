# 0012. A bootable preview, built as a spike

- **Status:** Proposed
- **Date:** 2026-12-16

## Context

Until now Essential OS has been a design record and a set of HTML studies. The
studies show how the system should look. They cannot show whether it can be
installed, how quickly it starts, or what happens when a design meets real
files, processes and a package source.

[ADR 0009](0009-desktop-base-open.md) leaves the desktop base open between KDE
Plasma and GNOME, and the specification names a third path: a more independent
shell built on selected existing infrastructure. Nothing had been tried on that
third path, so there was no evidence to compare.

## Decision

1. **Build a bootable preview to learn from**, not to ship. It installs from an
   ISO into a virtual machine and runs the interface studies as real windows.
2. **Take the third path for this spike:** Fedora 45 packages, the Wayfire
   compositor and an Essential shell written in Quickshell (QML). This is
   evidence for ADR 0009. It does not close it.
3. **Keep the code out of this repository**, as [ADR 0001](0001-project-scope.md)
   requires. It lives in a separate working tree, `essential-os-preview`, which
   is not published.
4. **Keep the studies as the source.** The app studies are copied in at build
   time and adapted by a small injected layer. Files, Settings, Task Manager,
   Software and Notes are forks that use real data. Calculator needed no fork.
   Everything else is labelled Preview inside the system.
5. **Give apps a typed bridge, not a shell.** Each app has a manifest naming the
   methods it may call. There is no general "run a command" method, in line with
   [ADR 0005](0005-no-unrestricted-shell.md).
6. **Install by copying a finished image.** The disc holds one compressed btrfs
   image, which is also what the live session runs from. No packages are
   installed during setup and no network is needed.

## Reasoning

- A running system answers questions a mockup cannot, and the answers were
  needed before more design work was added.
- The studies define their own window chrome, menu bar, dock and launcher.
  Reproducing that on Plasma or GNOME means working against a finished shell.
  Testing the independent path first shows what that freedom costs.
- Wayfire, Quickshell, WebKitGTK, greetd and systemd-boot are all packaged by
  Fedora, so the spike maintains a shell and an app host, not a distribution.
- Copying an image is the reason setup takes seconds, and it leaves room for the
  image-based updates and snapshots in the specification.

## What was measured

On a Ryzen 5 5600U laptop, in a QEMU virtual machine with 4 cores and 4 GB:

| Measure | Target | Result |
|---|---|---|
| Erase confirmed to installed | under 30 s | 7 to 11 s, 17 s once |
| Power-on to login screen | under 12 s | 6.5 to 7 s |
| Password entered to desktop | under 2 s | 1.3 s |
| Memory in use after login | under 900 MB | about 730 MB |
| App visible after a key press | under 200 ms | Files 130 ms; Terminal 200 to 220 ms, **missed** |
| App fully open, animation included | under 200 ms | 290 to 340 ms, **missed** |
| Install disc | under 2 GB | 1.84 GB |

These are virtual machine results. They say nothing about real hardware.

## Alternatives

- **Plasma or GNOME with themes and extensions.** Still open under ADR 0009.
  Faster to reach daily use, further from the studies.
- **Rewrite the apps natively first.** Rejected for a spike: months of work
  before the first useful answer.
- **A remastered Fedora live image.** Rejected: a slower install and another
  project's first-run experience.

## Consequences

- There is now something to run and criticise, and ADR 0009 has evidence for one
  of three paths. A fair comparison still needs the same test on the others.
- Each app is its own process. WebKitGTK 2.54.3 gives a size only to the first
  view in a process, so the planned single shared process did not work. This
  costs memory per open app and means one crash closes one app.
- In a virtual machine WebKit has to paint on the CPU, because pictures go
  missing with the virtual graphics driver. Real hardware is untested.
- Pulling the plug turned out to matter: closing a virtual machine's window is a
  power cut. Notes and settings are now written through to the disk at once.
- The preview carries forks of five studies. If a study changes, its fork has to
  be brought along or the two drift apart.
- Not attempted: disk encryption, dual boot, BIOS boot, updates and rollback,
  hardware drivers, Bluetooth, accessibility testing and Ida.

## Revisit when

- The same journey has been tried on Plasma or GNOME, so ADR 0009 can be settled.
- The preview is to be published or run on a real computer.
