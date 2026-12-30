# ASP.NET Core — distilled framework docs

Source: Microsoft Learn, ASP.NET Core documentation (learn.microsoft.com/aspnet/core): fundamentals, host and deploy, Linux/nginx and Windows/IIS hosting, publish and runtime identifiers.
Version distilled: ASP.NET Core in .NET 9 (view aspnetcore-9.0). docs_version: aspnetcore-9.0

## Build system

- Templates: `webapi` (minimal APIs by default — endpoints mapped in `Program.cs`, no `Controllers/` directory; `--use-controllers` selects the controller shape), `mvc`, `web` (empty), `razor`, `blazor`. SDK-style projects; `dotnet publish -c Release -r <rid> --self-contained` produces the deployable folder including the apphost.
- Integration testing via `WebApplicationFactory<Program>` (Microsoft.AspNetCore.Mvc.Testing) runs the real pipeline in-process.

## Platform model

- A server framework: Kestrel is the built-in server; production hosting is Kestrel behind a reverse proxy, IIS on Windows, or a Windows service.
- Runtime identifiers cover Windows and Linux on x64 and ARM64 (and macOS, outside this matrix). **There is no Android RID, runtime pack or project type** — mobile clients are separate apps consuming the API.

## Packaging

- Self-contained publish per RID is the project default; framework-dependent publish only where the runtime is managed on the target.
- Linux deployment: systemd unit, publish folder as WorkingDirectory, proxy (nginx/Caddy-class) terminating TLS and setting forwarded headers.
- Windows deployment: IIS + Hosting Bundle, or Windows service via `UseWindowsService`.

## Signing

- No artefact signing for server publishes. Trust comes from transport (TLS at the proxy/host) and from how the artefact is delivered; Windows installer/service packaging signing, if a brief adds it, is user-side.

## Traps

- Middleware order changes behaviour (forwarded headers before auth/routing behind a proxy).
- `appsettings.json` is a committed file — configuration shape only, secrets via environment / secret providers.
- Native dependencies make a RID claim false until a store-touching smoke test runs on that architecture.
