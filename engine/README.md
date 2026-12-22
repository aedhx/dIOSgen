# dIOSgen engine

The engine that [dIOSgen](https://diosgen.adx.cool) bundles to read and write an iPhone's Home Screen. This folder
is its corresponding source: dIOSgen ships it inside the app, and pymobiledevice3 is under the GPL-3.0.

- **What it is:** [ios-homescreen](https://github.com/YakupEmreYerli/ios-homescreen) (MIT), pinned in
  `requirements.txt`, its dependencies pinned with hashes in `requirements.lock` (including
  [pymobiledevice3](https://github.com/doronz88/pymobiledevice3), GPL-3.0-or-later), and the patches in `patches/`.
- **Python:** CPython 3.13.18 from [python-build-standalone](https://github.com/astral-sh/python-build-standalone),
  release 20261215, aarch64-apple-darwin, install_only.
- **How the app runs it:** `launchers/engine.py` starts `ios_homescreen editor` and stops it when the app goes;
  `launchers/uninstall.py` deletes the apps the owner ticked, over USB.
- **Build it yourself:** `PYTHON_BIN=/path/to/python3.13 bash install.sh`, then run the tests with
  `.venv/bin/python -m pytest tests`.

Notices and licenses: `THIRD_PARTY_NOTICES.md`. The patches and launchers here are under the GPL-3.0 (`LICENSE`),
which covers this folder only.
The dIOSgen app is a separate program that talks to this engine; its code is not published.
