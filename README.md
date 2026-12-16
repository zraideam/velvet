<div align="center">

<img src="Bloxstrap/Resources/BootstrapperStyles/Velvet/Logo.png" width="140" alt="Velvet logo" />

# Velvet

A clean Roblox bootstrapper — overlay, macros, anti-AFK, auto-rejoin, Discord RPC, multi-instance, FPS limiter. No accounts, no telemetry, no phone remote, no webhooks, no IP lookups, no upstream auto-update.

[![Download](https://img.shields.io/github/v/release/zraideam/velvet?label=download&color=A855F7)](https://github.com/zraideam/velvet/releases/latest)
[![License](https://img.shields.io/badge/license-MIT-06B6D4)](LICENSE)

**[Download](https://github.com/zraideam/velvet/releases/latest)** | **[Wiki](https://github.com/zraideam/velvet/wiki)**

</div>

## What it does

- **Overlay** — FPS, CPS, RAM, session time, clock, server player count, playtime. Press Insert in-game for menu with FPS cap, potato mode, "join smallest server".
- **Multi-instance** — run multiple Roblox windows. Manager window to lower priority, trim RAM, tile windows.
- **Macros** — F6 record, F7 play. SendInput-based (no memory injection).
- **Smart macros** — watch screen for color/image/text → trigger action (e.g. auto-rejoin on disconnect). F8 to run.
- **Turn taking** — cycle smart macros across instances fast.
- **Auto-rejoin** — reconnect on disconnect, crash, freeze, stuck join, internet drop.
- **Anti-AFK** — keep session alive.
- **FPS limiter** — per-game cap + live dynamic limit via Job Objects.
- **Discord Rich Presence** — server region, player count, hide games, custom app ID.
- **Potato mode** — lowest graphics one-click.
- **Custom skybox** — presets or your own images.
- **Key remaps** — keyboard + side mouse buttons.
- **Playtime tracking** — per-game session stats.
- **Game profiles** — per-game settings (FPS cap, potato, mods, macros).
- **Fast flags** — editor with ignored-flag cleanup, profiles, import from Bloxstrap/Fishstrap, backups.
- **Mods** — cursor, sounds, fonts, skybox.
- **Bootstrapper themes** — 4 styles (Velvet, Velvet 2.0, Velvet 3.0, Velvet Orb) matching the gradient orb icon.
- **Themes** — Dark (default) + 4 Velvet variants (green/gold, amethyst/cyberpunk, gradient orb legacy, glassmorphism/neon).
- **Localization** — Italian / English.
- **Localization** — Italian / English.

It doesn't inject into Roblox or touch its memory. Only changes Roblox's settings files and sends normal keyboard/mouse input.

## Themes

| Theme | Palette |
|-------|---------|
| **Velvet** | Green star / gold crown (original) |
| **Velvet 2.0** | Amethyst / electric cyan / magenta (cyberpunk) |
| **Velvet 3.0** | Radial amethyst→cyan gradient, glassmorphism |
| **Velvet Orb** | 100% new — radial gradient orb, glassmorphism, neon |

## Bootstrapper Styles

4 built-in loading screens matching the icon aesthetic.

## Safety

- **No account handling** — no saved logins, no tokens
- **No telemetry** — `AnalyticsEnabled = false`
- **No phone remote** — removed
- **No webhooks / Discord messages** — removed
- **No IP info lookups** — removed
- **No upstream auto-update** — `ProjectRepository` points to this fork only
- **DPAPI encryption** (CurrentUser + entropy) for any local session storage
- **SendInput macros** — no DLL injection, no memory writes

## Build

```bash
dotnet publish Bloxstrap/Bloxstrap.csproj -c Release -r win-x64 --self-contained true -p:PublishSingleFile=true -p:IncludeNativeLibrariesForSelfExtract=true
```

Requires .NET 6 SDK. Output: `Bloxstrap/bin/Release/net6.0-windows10.0.19041.0/win-x64/publish/Velvet.exe` (~189 KB single-file).

## License

MIT — based on Bloxstrap.