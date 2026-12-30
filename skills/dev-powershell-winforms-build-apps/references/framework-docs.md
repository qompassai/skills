# Framework docs distilled — PowerShell + Windows Forms

Source: Microsoft Learn — Windows Forms documentation and
PowerShell documentation (Add-Type, apartment state, PowerShell
7 on modern .NET); MScholtes/PS2EXE repository README.
Version distilled: Windows Forms in .NET Framework (Windows
PowerShell 5.1) and in modern .NET on Windows (PowerShell 7);
PS2EXE 1.0.x module docs.
Distilled: 2026-12-30. Work from this file with the network down.

## Build system

- There is no compiler in the base route: the artefact is a
  `.ps1` script. It loads the framework at runtime with
  `Add-Type -AssemblyName System.Windows.Forms` (and
  `System.Drawing` for drawing types), builds controls in code,
  and enters the message loop with
  `[System.Windows.Forms.Application]::Run($form)` after
  `EnableVisualStyles()`.
- Events are script blocks: `$button.Add_Click({ ... })`.

## Platform model

- Windows Forms is a Windows-only .NET desktop API. Windows
  PowerShell 5.1 hosts it on .NET Framework (present on
  supported Windows). PowerShell 7 hosts it on modern .NET,
  where WinForms exists only on Windows builds — PowerShell's
  own cross-platform reach does not extend the Forms API.
- WinForms requires a single-threaded apartment (STA) thread.
  Windows PowerShell's console is STA by default in 5.1;
  PowerShell 7's default apartment behaviour has varied by
  version and host, so launchers pass `-STA` explicitly rather
  than relying on a default. Runspaces default to MTA and must
  not create controls.

## Packaging

- Script + launcher (`.cmd` or shortcut naming the runtime,
  `-STA`, and the script path) is the complete package.
- PS2EXE (community module, free): wraps a script into an exe
  that embeds the script and hosts PowerShell at runtime. Per
  its README it compiles only PowerShell 5.1-compatible
  scripts and generates .NET Framework binaries even when run
  from PowerShell Core, because modern .NET ships no compiler
  it can use. The target still needs PowerShell/.NET. It is a
  launcher convenience, not a compilation to native code.
  Route: `Install-Module -Name ps2exe -Scope CurrentUser`,
  then `Invoke-PS2EXE -inputFile .\Tool.ps1 -outputFile
  .\Tool.exe -STA -noConsole` — `-STA` sets the exe's own
  apartment, `-noConsole` suppresses the console window.
  The script is stored in the exe in clear text and can be
  extracted (`Tool.exe -extract:Tool.ps1`): wrapping is not
  source protection, and no secret may be embedded.

## Signing

- Scripts and wrapped exes can be Authenticode-signed;
  distribution signing is user-side. Execution policy is set
  per process (`-ExecutionPolicy Bypass -File <script>`), not
  by changing machine policy.

## Traps

- Apartment state: forms created off an MTA thread fail or hang.
- Long work on the UI thread freezes the message loop; use
  runspaces/jobs and marshal results back to the STA thread.
- .NET Framework vs modern .NET API differences: a script is
  proven only on the runtime it was tested on.
- Wrapped exes draw antivirus false positives; the plain script
  form does not.
