# Blazor — distilled framework docs

Source: Microsoft Learn, ASP.NET Core Blazor documentation (learn.microsoft.com/aspnet/core/blazor), Blazor Hybrid and supported-platforms pages.
Version distilled: ASP.NET Core Blazor in .NET 9 (view aspnetcore-9.0). docs_version: aspnetcore-blazor-9.0

## Build system

- Templates: `blazor` (Blazor Web App — the DEFAULT scaffold is InteractiveServer only, a single project with no `.Client` project; `dotnet new blazor -int Auto` adds the WebAssembly client project `MyApp.Client/` and the Auto render mode; `-int` also accepts `Server`, `WebAssembly` and `None`), `blazorwasm` (standalone WebAssembly), `maui-blazor` (Hybrid shell, owned by the MAUI template set).
- The web artefact is an ASP.NET Core publish: `dotnet publish -c Release -r <rid> --self-contained`. The `.Client` project's output is static files under `wwwroot/_framework`.
- bUnit is the component test library; Playwright covers browser end-to-end.

## Platform model

- Render modes: Interactive Server (SignalR circuit), Interactive WebAssembly (client runtime), Interactive Auto (server first, WASM after download), and static server rendering. Mode is per component / per page.
- Server platforms are the ASP.NET Core platforms: Windows and Linux, x64 and ARM64 RIDs.
- Blazor Hybrid: Razor components run in a `BlazorWebView` hosted by MAUI, WPF or WinForms. On Android the host is MAUI — Blazor itself has no Android target, project type or publish route. Hybrid apps on Android require Android API 24+ per the MAUI Blazor platform requirements.

## Packaging

- Server artefact: self-contained folder per RID; host under a reverse proxy / IIS / systemd service.
- Standalone WASM: static site files, hostable by any static host; no server artefact.
- Hybrid Android: the MAUI packaging route — APK/AAB from the MAUI publish.

## Signing

- Web artefacts: no artefact signing; transport security is the host's TLS configuration.
- Hybrid Android: MAUI keystore signing, verified with `apksigner verify`; secrets from the store, never the repo.

## Traps

- Client project code and assets are public — no secrets, no trust.
- Prerendering executes component initialisation before the interactive phase.
- Server render mode holds a circuit per connected client — a scaling and reconnect-policy decision, not a default.
