# Framework docs distilled — PySide6 (Qt for Python)

- Source: Qt for Python documentation, doc.qt.io/qtforpython-6 (deployment pages for pyside6-deploy and pyside6-android-deploy)
- docs_version: Qt for Python 6 documentation (6.x release line, consulted 2026-12-30)
- Distilled: 2026-12-30. Project-authored condensation; work from this offline, consult the source for depth.

## Build system / project model

- PySide6 is the official Python binding for Qt 6. `pyside6-project` scaffolds; `pyside6-uic` compiles `.ui` files, `pyside6-rcc` compiles `.qrc` resources, `pyside6-lupdate`/`lrelease` handle translations.
- Deployment config lives in `pysidedeploy.spec`, shared by the desktop and Android deploy tools.

## Platform model

- Desktop: Windows, Linux, macOS — native Qt widgets or Qt Quick/QML rendering, no browser or WebView involved (Qt WebEngine is a separate, optional module).
- Android: the app runs as a native Android activity hosting a bundled CPython interpreter and cross-compiled PySide6/shiboken6 wheels; the UI is real Qt. Supported modules are a subset (QtCore, QtGui, QtWidgets, QtNetwork, QtOpenGL, QtQml, QtQuick, QtQuickControls2 and others per the docs list for the version).

## Packaging

- Desktop: `pyside6-deploy` freezes the app with Nuitka into a standalone executable/app folder for the host platform. Build on the target platform (and, on Linux, on the oldest glibc to be supported). Trap: the tool shells out to `python -m pip freeze`, so a uv-managed venv needs pip installed as a dev dependency first (`uv add --dev pip`) or the deploy dies at that step.
- Android: `pyside6-android-deploy` — Unix (Linux/macOS) host only; drives buildozer/python-for-android with a Qt bootstrap; output is an `.apk` or `.aab` in the project tree. Entry point must be named `main.py`. Full step sequence: fetch the Android wheels from the Qt for Python downloads page (`download.qt.io/official_releases/QtForPython/` — the `pyside6/` and `shiboken6/` listings carry the `*android_aarch64.whl` / `*android_x86_64.whl` wheels per version; this is the open-source route) and note both wheel paths (PySide6 and shiboken6, same version), then verify both files exist on disk. Do NOT use `qtpip download` for this fetch on an open-source install: qtpip is the commercial-license wheel installer, it stops with `Commercial License NOT found`, downloads nothing, and still exits 0 — an exit-code check passes a failed fetch, so the gate is wheel-file existence — then install the deploy tool's own dependencies (`jinja2`, `pkginfo`, `tqdm`), then run `pyside6-android-deploy --name main --wheel-pyside <wheel> --wheel-shiboken <wheel> --ndk-path <ndk> --sdk-path <sdk>` — both wheel arguments are required; the bare `--name main` form is rejected.

## Signing

- Android release builds are signed with the developer's keystore (standard Android signing; debug builds use the auto-generated debug key and are not releasable).
- Desktop: Windows code signing and macOS notarisation are distribution steps outside the deploy tool.

## Traps

- NDK pin moves per release line (the current docs pin NDK r28c, 28.2.13676358, the first whose Clang defaults to 16 KB page-aligned segments required by newer Android devices) — always read the pin for your exact PySide6 version; JDK 17+ required.
- Qt plugin set (platforms/imageformats/sqldrivers) must travel with the artefact; failures appear only on machines without Qt installed.
- Linux aarch64 PySide6 wheel availability varies by release — check before planning an aarch64 desktop build.
- Widgets may only be touched from the GUI thread; use worker objects + signals.
- A root-level `app/` package needs `[tool.pytest.ini_options] pythonpath = ["."]` in `pyproject.toml` to be importable by pytest in a `uv init` project.
