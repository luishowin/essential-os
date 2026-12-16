# 0013. Essential OS has its own shell

- **Status:** Accepted
- **Date:** 2026-12-16
- **Supersedes:** [0009](0009-desktop-base-open.md)

## Context

[ADR 0009](0009-desktop-base-open.md) left the desktop base open between KDE
Plasma and GNOME, to be settled by a comparison. The specification named a third
path: an independent shell on selected existing infrastructure.
[ADR 0012](0012-bootable-preview-spike.md) built that third path as an
experiment, and it installs, logs in and runs the apps in a virtual machine.

Work towards a Stable 0.1 needs one answer. Keeping three paths open would mean
building the same session, settings and tests more than once.

## Decision

Essential OS uses its own shell: the Wayfire compositor, an Essential shell
written in Quickshell (QML), and `essential-host` for app windows, on Fedora
packages. The canonical desktop is neither Plasma nor GNOME.

## Reasoning

- The design has its own window chrome, menu bar, dock and launcher. The preview
  shows that they can be built without writing a compositor.
- Fedora packages every large part, so the project maintains a shell and an app
  host, not a graphics stack.
- The project owner chose this direction after using the preview.

**The comparison ADR 0009 asked for did not happen.** Plasma and GNOME were not
given the same test. This is a choice of direction backed by one working
experiment, not proof that the other two are worse.

## Alternatives

- **KDE Plasma or GNOME with themes and extensions.** More mature, with
  accessibility and hardware support already in place. Further from the design, and
  shaped by another project's releases.
- **A custom compositor.** Still a non-goal.
- **Stay open.** Rejected: every stage of the road to 0.1 depends on the answer.

## Consequences

- Things Plasma and GNOME provide become this project's work: screen reader
  support, display arrangement, Bluetooth pairing, printing, input methods and
  more. Accessibility is the largest of these and is untested.
- The project depends on Wayfire and Quickshell staying healthy and packaged.
- The Plasma assembly and Ida's port to Plasma remain experiments. Ida's interface
  contract does not depend on the shell.
- Apps stay usable on other Fedora desktops, so they do not depend on this choice.

## Revisit when

- Wayfire or Quickshell stops being maintained or leaves Fedora.
- Basic accessibility cannot be reached on this shell before 0.1.
- The full working day in stage 2 of the [road to 0.1](../planning/road-to-0.1.md)
  fails for reasons that belong to the shell.
