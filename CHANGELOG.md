# Changelog

## v0.1.2 (2026-12-28)

- Floors: audiodsp 0.7.0 (#43)
- CI: a Release pull request runs the release check, not the full suite (#41)

## v0.1.2rc2 (2026-12-16)

- audioairwindows: import and render with audiodsp 0.6.21rc8 (#39)

## v0.1.2rc1 (2026-12-16)

- Bench: compare per-block pulls with the audiodev pump (#36)
- Release workflows: move to publishing-v33 (#35)

## v0.1.1 (2026-12-02)

- Releases: an sdist on PyPI beside the wheels (#33)
- examples: galactic_tail licence line and layout; CONTRIBUTING gains the example style (#31)

## v0.1.1.dev0 (2026-11-22)

- ROADMAP: the PyPI release has shipped (#29)
- Install: audiodsp 0.6.16 from PyPI, no pre-release flag (#28)

## v0.1.0 (2026-11-17)

- Install: pip install omnipython-airwindows, from PyPI (#26)

## v0.1.0.dev4 (2026-11-17)

- Publishing: pre-releases reach PyPI as well as finals (#24)
- Release workflows: pinned to publishing-v28 (#23)

## v0.1.0.dev3 (2026-11-17)

- audioairwindows: the wheel carries its type stub, so mypy and editors see every plug-in's knobs (#21)

## v0.1.0.dev1 (2026-11-13)

- Depend on omnipython-audiodsp; build against audiodsp v0.6.16.dev2 (#13)
- Roadmap: the wheels exist; the PyPI release is what's left (#12)

## v0.1.0.dev0 (2026-11-10)

- On the ESP32-S3, Galactic runs a kernel written for it, with its delay
  lines laid out for the S3, which takes its cost from 25.7 to 22.8 % of a
  core and meets the same bar.
- On the ESP32-S3, PurestDrive runs a kernel written for it, in fixed
  point, which takes its cost from 3.5 to 2.9 % of a core. It meets the
  same bar against upstream; `audioairwindows.TUNED` says whether a build
  runs the S3's tuned kernels, and `AW_TUNED=1` builds a desktop that
  renders the S3's bytes.
- On the ESP32-S3, every plug-in's fast path reads and writes its int16
  samples in one instruction each, which takes about a tenth off Galactic,
  PurestDrive and ButterComp2 and renders the same bytes.
- `tools/bench.py` also times each effect pulled from C, as an audio output
  pulls it, which leaves out the garbage collection that pulling from
  Python costs.

- Every node describes its knobs: `parameters()` gives each one's keyword,
  upstream's display name and its default, and `get(name)` reads where a
  knob is ([the node](docs/reference/effects.md)).
- The desktop wheel builds with MSVC on Windows.

- Every Airwindows plug-in but one, 528 in all, each a class of its own
  name: [the list](docs/reference/plugins.md), by category. They are
  generated from upstream's source by `tools/awgen`, Galactic, PurestDrive
  and ButterComp2 included, and each is checked against upstream's own C++
  at four sample rates ([accuracy](docs/reference/accuracy.md)).
- A board build carries upstream's Basic and Recommended collections, 140
  plug-ins; `AIRWINDOWS_PLUGINS` chooses others
  ([Install](docs/get-started/install.md#choose-the-plug-ins)).
- Galactic's and ButterComp2's renders changed by a step here and there:
  the generated code follows upstream's arithmetic more closely than the
  hand ports did.

- ESP32-S3 firmware runs a fast path that spends no time in software
  doubles, divides or libm calls, so all three effects chained fit on one
  core with room to spare. It meets the same accuracy bar against upstream
  as the reference port; `audioairwindows.FAST` says which one a build runs.
  [The port](docs/how-it-works/the-port.md#the-fast-path-on-the-esp32-s3)
  has the figures.
- `tools/bench.py` also times all three chained.

- `audioairwindows.__revision__` names the commit a build came from, on
  MicroPython and CPython.
- A `manifest.py`, so a MicroPython 1.29 firmware manifest can include the
  module, and `audioairwindows.pyi`, a type stub for editors.
- `examples/audioairwindows_simpletest.py`, the smallest program that shows
  the module working.
- Pins live in `DEPENDENCIES.lock`. The tests are renamed: the hash check is
  `tests/test_audioairwindows.py` and runs on MicroPython in CI, and the
  check against Airwindows' own code is `tests/check_reference.py`.

- Releases: prebuilt wheels and a tag-driven publish workflow (#10)
- Roadmap: single-precision bullet in three lines (#9)
- Style check: fail a pull request on the mechanical style rules (#8)
- LICENSE: copyright Brad Barnett, as the file headers say (#7)
- Licence headers on every Python file (#6)
- S3: Galactic's tuned kernel, its delay lines laid out for the S3 (#5)
- S3: a kernel written for it where it measures cheaper; PurestDrive's in fixed point (#4)
- S3: int16 in and out in one instruction each; the bench also pulls from C (#2)
- CI: run each job only for the changes it covers (#1)
- LICENSE: copyright PyDevices, as in the other PyDevices repositories
- Name PyDevices/airwindows and omnipython-airwindows in the README, the docs, the workflow and the package
- airwindows, imported from bdbarnett/airwindows-py at 3e387c04dede9e3aebd08922a52ae3fbf5066cf2. The repository's tree at that commit, without its history.

## 0.1.0

The first release: Airwindows Galactic, PurestDrive and ButterComp2 as
audiodsp audio nodes, for CPython and for MicroPython firmware built with
audiodsp 0.6.10 or later.
