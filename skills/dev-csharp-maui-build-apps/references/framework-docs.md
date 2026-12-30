# .NET MAUI — distilled framework docs

Source: Microsoft Learn, .NET MAUI documentation (learn.microsoft.com/dotnet/maui), including the supported-platforms page.
Version distilled: .NET MAUI in .NET 9 (Microsoft Learn view net-maui-9.0). docs_version: net-maui-9.0

## Build system

- One SDK-style project; the `maui` / `maui-android` workload supplies the targets. SDK pinned by `global.json`; workloads listed by `dotnet workload list`.
- `TargetFrameworks` in the single `.csproj` selects heads: `net9.0-android`, `net9.0-ios`, `net9.0-maccatalyst`, `net9.0-windows10.0.19041.0`. Plain `net9.0` is a library target, not a Linux app head.
- Build verbs: `dotnet build -t:Run -f <tfm>` (deploy + launch), `dotnet publish -f <tfm> -c Release` (release artefact).

## Platform model

- Supported platforms per Microsoft Learn: Android, iOS, macOS via Mac Catalyst, Windows via WinUI 3. **Linux is not a supported platform** — no target framework, no handler set, no packaging route.
- Controls are abstractions over native widgets via handlers: a MAUI Button is the platform's own button. Rendering is native, not WebView (except explicit `WebView` / Blazor Hybrid content).
- Platform code lives under `Platforms/<Platform>/` and in `#if` blocks; `MauiProgram.cs` is the composition root.

## Packaging

- Android: APK for direct install, AAB for store distribution; `AndroidPackageFormat` selects. Minimum API level is set by the target framework and the manifest together.
- Windows: unpackaged exe (self-contained publish) for internal use; MSIX for store/enterprise distribution.
- iOS / Mac Catalyst exist in the framework but are outside this skill's platform matrix; they require a Mac build host.

## Signing

- Android release signing uses a Java keystore: properties `AndroidSigningKeyStore`, `AndroidSigningKeyAlias`, `AndroidSigningKeyPass`, `AndroidSigningStorePass`. Verify with `apksigner verify`. Keystore loss is unrecoverable for store identity.
- Windows MSIX signing for distribution is an user-side act with the user's certificate.

## Traps

- Workload/SDK mismatch across machines produces missing-target errors that look like project errors.
- The Windows head builds only on Windows; the Android head builds on Windows, macOS or Linux hosts.
- No Linux trap has a fix inside MAUI: the fix is a framework change (Avalonia).
