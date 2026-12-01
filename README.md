# Quest Revival OS

Independent homebrew and preservation project for the original 2019 Oculus Quest (Quest 1). This is an early research project, not a working replacement OS.

## Goals
- Read-only hardware and firmware discovery; verified recovery and backup procedures.
- Evaluate root and bootloader unlock methods, including reported QuestStack tooling (not yet verified).
- Preserve tracking, controllers, guardian and thermal/battery protections while reducing Meta dependencies.
- Build a custom VR launcher, homebrew support, ALVR/SteamVR streaming, NAS media, Home Assistant and local AI integration.
- Investigate Windows/Linux management tools, custom Android firmware, OpenXR/Monado and experimental display modes.

## Getting started (CachyOS)
```sh
sudo pacman -S --needed android-tools android-udev python
python3 tools/discover.py
```
Enable USB debugging if available and approve the host on the headset. The discovery tool reads selected properties only; it does not unlock, flash, install or change settings. Keep reports local.

See ROADMAP.md and AGENTS.md. No hardware modifications or compatibility claims have been validated yet. Do not factory reset or flash the headset until recovery is established.
