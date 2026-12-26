# 0016. The name is KN0001

- **Status:** Accepted
- **Date:** 2026-12-26

## Context

The project was called Essential OS from its first day. A name is cheap to change while
one person uses the system, and expensive once others have installed it: it is in program
names, app ids, packages and the folders that hold people's settings.

## Decision

1. **The operating system is KN0001 by Howin**, said "K-N-One". KN0001 alone in running
   text.
2. All capitals, zeros and not the letter O, no hyphen, no "OS" after it. It is the
   product's name for good, not a version.
3. **The inside changes too:** programs and packages are `kn0001-*`, app ids
   `org.kn0001.*`, settings `~/.config/kn0001`. An update moves existing settings over
   once and leaves the old folders alone.
4. **These keep the old name:**
   - Records of the past: earlier decisions, migrations, the project log, changelog
     entries and the specification PDFs.
   - The repository, the website address and file paths in it.
   - The prefix `eos` in code, and the internal address `essential://` of app pages. The
     web engine files each app's saved data under that address.

## Reasoning

A half rename would leave two names to explain. Doing the inside now means that nobody but
the owner ever has to move settings. Records keep their words because they say what was
decided at the time.

## Alternatives

- **Change only what people see.** Less work now, and the old name would stay in every
  file path and app id for good.
- **Rename the repository as well.** Links to the website would break. It can follow when
  the project has an address of its own.

## Consequences

- Programs that open our apps by id need the new id.
- The old settings folders stay on the owner's computer until they are deleted by hand.
- Anyone reading older records needs the note in the [index](README.md).
