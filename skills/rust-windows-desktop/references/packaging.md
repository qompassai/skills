# Identity, installer, release, verification

Facts below were checked against the dioxus-cli **v0.7.10** source (`packages/cli/src/config/bundle.rs`,
`config/app.rs`, `build/windows.rs`, `bundler/windows.rs`). If the project uses another dx version,
re-check the parts marked (dx) - the bundler changes between minor versions.

## Contents
- Product name: decide it before the first release
- Icons
- Version information
- The installer (NSIS via dx)
- WebView2
- Bundling extra files
- Signing and SmartScreen
- Release workflow
- Verifying the shipped installer
- Troubleshooting

## Product name: decide it before the first release

Three different names show up on a user's PC:

| Where | Comes from (dx) |
| --- | --- |
| Install folder `%LOCALAPPDATA%\Programs\<Name>`, Start menu shortcut, Add/Remove Programs entry, installer file `<Name>_<ver>_x64-setup.exe` | the binary name converted to PascalCase (`contoso-ledger` -> `ContosoLedger`, `ledger` -> `Ledger`). No Dioxus.toml key changes it; `[bundle.windows.nsis] start_menu_folder` changes only the Start menu folder |
| The exe's ProductName (Explorer > Properties > Details, Task Manager) | `[application] name` in Dioxus.toml, else the PascalCase bin name |
| Window title and taskbar label | `WindowBuilder::with_title` |

So: give the crate (or `[[bin]] name`) the product's single-word name, set `[application] name`
to the display name, and use the same name in the title. If the product name has spaces
("Contoso Ledger") and it must appear exactly that way in the install folder and Add/Remove
Programs, copy dx's NSIS template (from the dx tag you use: `packages/cli/src/bundler/windows.rs`,
the `NSIS_TEMPLATE` constant) to `installer/nsis.nsi`, replace `{{product_name}}` with the display
name, and set `[bundle.windows.nsis] template = "installer/nsis.nsi"`. Re-copy it when upgrading dx.

Renaming after release changes the install folder, so users would end up with two installs. Pick
the name first.

The bundle `identifier` (`com.company.product`) keys the uninstall registry entry and upgrade
detection; never change it after release. Different identifier + different product name = a build
that installs side by side (useful for a "Dev" or "Beta" channel).

## Icons

- Draw one master at 1024x1024 with transparent corners. Windows 11 icons are usually a rounded
  square or a free shape with a subtle depth; keep detail low enough to read at 16 px.
- `python3 scripts/make_icons.py master.png assets/` writes `assets/icon.ico` (16, 20, 24, 32, 40,
  48, 64, 128, 256, 32-bit RGBA, 256 stored as PNG) and `assets/icon.png` (256). Small sizes get a
  mild sharpen; if 16 px still looks muddy, draw a simplified 16/24/32 px version by hand and
  rebuild the .ico from those.
- `--demo assets/` draws a placeholder mark so a new project never ships the default icon.
- Dioxus.toml: `[bundle] icon = ["assets/icon.png", "assets/icon.ico"]`. (dx) The **first .ico**
  in that list (or `[bundle.windows] icon_path`) becomes the exe icon; with no .ico the exe gets
  the default Dioxus icon. The PNG is for other platforms.
- The window/taskbar icon at runtime is separate: decode `assets/icon.png` with the `png` crate and
  pass it to `WindowBuilder::with_window_icon(Icon::from_rgba(..))` (the starter's `brand.rs`).
  Without it the running window shows a generic icon even though the exe has the right one.
- Optional: `[bundle.windows.nsis] installer_icon` for the setup exe; defaults are fine.

## Version information

(dx) The exe's VERSIONINFO is written from: `[bundle] version` (else Cargo.toml `version`) ->
ProductVersion; `[bundle] file_version` (else the same) -> FileVersion; `[application] name` ->
ProductName; `short_description` (else `long_description`, else Cargo description) ->
FileDescription; `publisher` -> CompanyName; `copyright`; `original_file_name`; `trademark`;
`[bundle.windows] comments`, `internal_name`.

Bump Cargo.toml `version` for every release; the release workflow uses it for the tag and checks
the built exe's FileVersion against it.

## The installer (NSIS via dx)

```
dx bundle --platform desktop --release --package-types nsis
```

Produces `<Name>_<ver>_x64-setup.exe` under `target/dx/<bin>/bundle/windows/bundle/nsis/` (the path
varies by version; find it with `find target/dx -name '*-setup.exe'`). It must run on Windows (CI
`windows-latest` or a Windows PC); dx downloads NSIS itself.

What users get: a normal setup wizard; per-user install to `%LOCALAPPDATA%\Programs\<Name>`
without an admin prompt (`install_mode = "CurrentUser"`, the default (dx) - set it explicitly
anyway so it is a visible decision); Start menu shortcut; an uninstaller registered in Settings >
Apps; upgrades in place when the identifier matches and the version is newer
(`allow_downgrades = false`).

Choose `PerMachine` only if IT departments deploy the app for all users; it requires admin and
installs to Program Files. MSI (`--package-types msi`, WiX) is the format IT tools prefer; NSIS is
the friendlier default for downloads.

Useful `[bundle.windows.nsis]` keys (dx): `license` (shows a licence page), `header_image`,
`sidebar_image`, `installer_icon`, `languages`, `display_language_selector`,
`start_menu_folder`, `installer_hooks` (an .nsh with `NSIS_HOOK_PREINSTALL` etc. macros, for
things like closing a running instance), `minimum_webview2_version`, `template`.

The app must not need anything next to the exe that the installer doesn't ship, and must write
data to `%LOCALAPPDATA%\<Name>` or `%APPDATA%\<Name>` (use the `directories` or `dirs` crate), never
next to the exe.

## WebView2

`[bundle.windows] webview_install_mode` (dx): `OfflineInstaller { silent }` is the **default** and
embeds a ~170 MB runtime installer. Windows 10 (current builds) and 11 already have WebView2, so
use `DownloadBootstrapper { silent = true }`: the installer stays small and fetches the runtime
only on the rare PC that lacks it. `EmbedBootstrapper` adds ~2 MB for offline-ish installs;
`FixedRuntime` ships a pinned runtime (large; only for locked-down environments); `Skip` assumes it
exists.

## Bundling extra files

`[bundle] resources = ["tool.exe", "THIRD-PARTY-NOTICES.txt"]` copies files next to the exe in the
install folder. Find them at runtime relative to `std::env::current_exe()`. If you ship third-party
binaries, ship their licences too (and for GPL tools, a notice with the source location), and list
everything in a `THIRD-PARTY-NOTICES.txt`. Download such binaries in CI with a pinned version and a
checked SHA-256; don't commit them.

`external_bin` is for sidecar binaries that must be named per target triple; most apps want
`resources`.

## Signing and SmartScreen

An unsigned installer downloaded from the internet shows "Windows protected your PC" (SmartScreen)
until it has built reputation, and some antivirus tools treat unsigned new exes with suspicion.
Tell the user this plainly; don't promise it away.

Options: Azure Trusted Signing (cheapest for individuals/small companies in supported countries),
or an OV/EV code-signing certificate on a hardware token/cloud HSM. (dx) Signing hooks:
`[bundle.windows] certificate_thumbprint` + `digest_algorithm` + `timestamp_url` (signtool with a
cert in the Windows store), or `sign_command = { cmd = "...", args = [...] }` for any external
signer (dx replaces `%1` in `args` with the path of the file to sign). Never commit
certificates or passwords; use CI secrets, and sign only in the release job.

## Release workflow

`assets/release.yml` (copy to `.github/workflows/release.yml`, set the env block):
1. **plan** (ubuntu): read the version from Cargo.toml; release only if the tag `v<version>`
   doesn't exist yet, so ordinary pushes build an artifact but don't publish.
2. **build** (windows-latest): Rust stable + cache, dioxus-cli via `cargo binstall` pinned to the
   project's Dioxus version (fallback `cargo install --locked`), download pinned resources,
   `dx bundle ... --package-types nsis`.
3. **collect**: copy the setup to `<Product>-Setup-<ver>.exe` and a fixed `<Product>-Setup.exe`,
   write `SHA256SUMS`. The fixed name makes
   `https://github.com/<owner>/<repo>/releases/latest/download/<Product>-Setup.exe` a permanent
   download link for a website or README.
4. **verify** (below), upload the artifact.
5. **publish** with `softprops/action-gh-release` (`make_latest: true`) only when plan says so.

Use `7z` on the runner to unpack zips and installers - `unzip` is missing on some windows-latest
images.

`assets/ci.yml` runs fmt, clippy `-D warnings` and tests on windows-latest (the real target; code
behind `cfg(windows)` only compiles there) and builds the preview harness on ubuntu.

## Verifying the shipped installer

Configuration is a claim; the downloaded file is the truth. After a release (or on the CI
artifact):

```
mkdir -p /tmp/verify && cd /tmp/verify
curl -fLO https://github.com/<owner>/<repo>/releases/latest/download/<Product>-Setup.exe
curl -fLO https://github.com/<owner>/<repo>/releases/latest/download/SHA256SUMS
sha256sum -c SHA256SUMS --ignore-missing
7z x -y -oinst <Product>-Setup.exe        # NSIS installers unpack with 7-Zip
python3 <skill>/scripts/inspect_exe.py inst/<bin>.exe --ico <repo>/assets/icon.ico \
    --expect-version <ver> --forbid localhost --forbid "http://localhost:3000"
```

Forbid what *your* app must not ship: dev server URLs, test API keys' prefixes, staging hosts.
Don't forbid a bare `127.0.0.1`: a Dioxus 0.7 release exe already contains it once (framework
code, verified on the starter app built by CI), so the check would always fail.

`inspect_exe.py` checks: GUI subsystem (a CONSOLE subsystem means `windows_subsystem` is missing
and a console window will open), FileVersion/ProductName/CompanyName, every icon size present and
byte-identical to `assets/icon.ico`, no dev URLs or other forbidden strings (ASCII and UTF-16),
signature present or not. Also look at the file list: expected resources present, nothing
unexpected (debug files, `.env`, test data).

If `7z` isn't installed locally: `pip install --user py7zr` can't read NSIS; use the CI verify step
instead, or install p7zip (`sudo apt install p7zip-full`, ask first).

Finally, if the user has a Windows PC: install it, check the Start menu entry and icon, launch,
check there is no console window, uninstall from Settings > Apps. That five-minute manual test
catches what static checks can't.

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Console window opens with the app | missing `#![windows_subsystem = "windows"]` (or it's gated to debug) | add it to `main.rs`, gated on `not(debug_assertions)` |
| Exe has the Dioxus logo | no `.ico` in `[bundle] icon` | add `assets/icon.ico` first in the list |
| Taskbar shows a generic icon while running | no runtime window icon | `with_window_icon` from `icon.png` |
| Install folder / Start menu named `MyAppRs` | crate name | rename the crate or `[[bin]] name`, or custom NSIS template |
| Installer is ~170 MB | default `OfflineInstaller` WebView2 mode | `DownloadBootstrapper { silent = true }` |
| App can't write its data after install | writing next to the exe | use `%LOCALAPPDATA%\<Name>` |
| White flash before the UI appears | WebView default background | `Config::with_background_color` = your `--bg` |
| "Window / Edit / Help" menu bar | Dioxus default menu on Windows | `Config::with_menu(None)` |
| SmartScreen warning | unsigned | sign (see above); explain until then |
| `unzip: command not found` in CI | runner image | use `7z x` |
