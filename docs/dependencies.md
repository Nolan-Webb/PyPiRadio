# Dependency and redistribution notes

The authoritative resolved versions and hashes are in `uv.lock`. Runtime packages:
PySide6-Essentials 6.11.3 and matching shiboken6. Development uses pytest, Ruff, mypy
and their locked dependencies; Hatchling builds the wheel.

PySide6 offers LGPLv3/GPL and commercial licensing options. Qt modules and bundled
third-party code require their own notices and review. This project imports only
QtCore, QtGui, QtQml, QtQuick, QtQuickControls2 and (in testing) QtTest. No receiver
implementation is bundled. [Qt for Python licensing](https://doc.qt.io/qtforpython-6/gettingstarted.html).

Before distribution, choose the project's own license, select the applicable Qt
license route, inventory wheel LICENSES/third-party notices and confirm relinking,
source and notice obligations as applicable. This repository does not establish a
redistribution clearance. Developer tools' licenses should be inventoried if those
tools are shipped; they are not part of the application runtime bundle.

All icons and geometric artwork are QML vector primitives created for this project.
Fonts use the operating system's installed Segoe UI or DejaVu Sans; no font binaries
or commercial music/artwork are bundled. Track names are fictional demo metadata.

Installed metadata declares LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only for both
runtime packages. Development metadata declares MIT for pytest, Ruff, mypy, mypy
extensions, iniconfig, pluggy and librt; BSD-2-Clause for Pygments; Apache-2.0 OR
BSD-2-Clause for packaging; PSF-2.0 for typing_extensions. Colorama and pathspec
require inspection of their bundled license files rather than relying on the empty
metadata fields observed here. This list is an initial inventory, not a clearance.
