# Your ROMs

EmulationStation-DE, RetroArch and RetroDECK are installed by default, and all
three look here.

- Put each system's games in its own folder, named the way EmulationStation-DE
  names the system: `nes`, `snes`, `n64`, `gb`, `gbc`, `gba`, `genesis`,
  `dreamcast`, `psx`, `ps2`, `psp`, `saturn`, `arcade`, `mame`, ... This is also
  the default `~/ROMs` location RetroDECK uses.
- EmulationStation-DE only lists a system once its folder has a game in it.
- Saves and save states stay in the emulator's own directory (RetroArch keeps
  them under `~/.var/app/org.libretro.RetroArch/` when it runs as a Flatpak).
- BIOS files, where an emulator needs them, go in RetroArch's `system`
  directory, not here.
- On a machine with no Vulkan driver, RetroArch is pointed at OpenGL for you on
  first login. RetroDECK needs Vulkan; use RetroArch or EmulationStation-DE
  there.

Nothing in this image downloads games. Use your own dumps of discs and
cartridges; the emulators are legal, the ROMs are your business.
