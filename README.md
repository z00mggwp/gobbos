> **Note:** This project is no longer actively developed. The code and releases stay available.

# GobbOS

A Linux desktop run by a goblin next to a leaking reactor. Everything is green. It also opens Windows programs with a double click.

![The desktop of GobbOS: a goblin with welding goggles grins over a hill, behind it a glowing nuclear plant in a swamp](docs/desktop.png)

> **Status: beta, for virtual machines.** It has **not** been tried on a real computer. **Do not install it on a computer with files you need.** "Erase disk" in the installer deletes everything on that disk.

## What is in it

- **Radioactive look:** goblin logo, reactor wallpaper, green windows, folders, terminal, start screen and installer. "GobbOS Light" is the same in daylight
- **A real system below the joke:** Debian 13 with its security updates, KDE Plasma 6, Firefox, backups and Flathub apps
- **Windows programs:** `.exe` and `.msi` files open with [Wine](https://www.winehq.org/), after a question
- **Goblin Workshop** in the dock: tick OBS, Kdenlive, Blender, FreeCAD, PrusaSlicer, KiCad, Arduino IDE and more, and it installs them
- **Boards just work:** Arduino, ESP32 and 3D printers on USB need no extra rights
- **A reactor clock** on the desktop, which checks the reactor every minute
- **The firewall is on**, and no program listens to the network
- `gobb` in the terminal:

```text
  |\      ____      /|
  | \   .'    '.   / |    GobbOS 0.1
   \ '-/ \    / \-' /     Linux 6.12
    '-.| (o)(o) |.-'      Up      0 h 13 min
       |   ^^   |         Memory  1.9 of 3.8 GB
        \ vVVv /          Disk    7.1 of 40G
         '----'           "Is not a bug. Is a mutation."
```

![The Goblin Workshop: a list of tools to install](docs/workshop.png)

![A Windows program on GobbOS](docs/windows-program.png)

## Try it

1. Download both parts of the ISO from the [beta release](https://github.com/z00mggwp/gobbos/releases/tag/v0.1.0-beta.2) and join them. The commands for Windows, Linux and macOS are on that page.
2. Start `gobbos.iso` in a virtual machine such as VirtualBox: type Debian (64-bit), 4 GB of memory or more.
3. The desktop opens by itself. Nothing is installed until you open "Install GobbOS" in the dock.

| Shortcut | |
| --- | --- |
| `Meta`+`Space` | Search and open anything |
| `Meta`+`Tab`, `Meta`+`Up` | Switch between windows, see all |
| `Meta`+`Q`, `Meta`+`M` | Close, minimize |
| `Meta`+`Shift`+`3`, `4` | Screenshot of the screen, of a part |

Many Windows programs do not work, above all online games with anti-cheat, drivers and Adobe Creative Cloud. Windows malware can run too, so only open what you trust.

## Build it

You need Docker, or Debian 13 and `./build.sh`:

```sh
docker run --rm --privileged -v "$PWD:/gobbos" -w /gobbos debian:trixie sh -c \
  'apt-get update && apt-get install -y live-build apt-utils ca-certificates && ./build.sh'
```

Every build is started, used and installed on an empty virtual disk by a test, with BIOS and UEFI. The base is shared with [MekOS](https://github.com/z00mggwp/mekos), the calm one.

## Licenses

Code: MIT. Artwork: CC0, the goblin and the wallpaper were made with an image generator. Not made by or connected with Debian, KDE or Microsoft. The humor and the workshop are a bow to the maker videos of [Goblinhan Yıkan](https://www.youtube.com/@GoblinhanYikan), who has nothing to do with this project. No goblins were irradiated.
