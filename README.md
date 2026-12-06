# VAVRA for Akai MPC

Repository: `mpc-tk-vavra`. Choose **VAVRA** in the MPC plugin browser after installing the matching package.

To upgrade a manual SDK installation from sd88me - VST - 0-TK-VAVRA, back up that folder outside VST2 Plugins, install TK - VST - VAVRA, and copy your user data to the corresponding location in the new folder before restarting MPC.

A Waldorf microQ emulation that runs as a plugin instrument on **64-bit Akai MPC standalones** (MPC Live III and other Gen2 MPCs),
with a full touchscreen editor and Q-Link control.

It runs the microQ's original firmware on [gearmulator](https://github.com/dsp56300/gearmulator)'s emulation of the synth's chips (its 68k
controller and DSP56362 voice DSP). "Vavra" is gearmulator's name for its microQ plugin. Version 1.0 has a native MPC screen in the look of the
microQ's yellow front panel.

![MAIN page](docs/screenshots/main.png)

## Features
- **The real microQ engine:** the original OS 2.23 runs on emulated hardware: 3 oscillators, 2 multimode filters, 4 envelopes, 3 LFOs,
  the modulation matrix, both effects and the arpeggiator of the original.
- **All 300 ROM sounds** in banks A, B and C, plus your own **sound-set files** (`.mid` / `.syx`, such as Waldorf's factory sets 2000 and 2001
  or the Forum sets) as extra banks, 100 sounds each.
- **MAIN like the microQ's front:** the keys in a panel over the green LCD (bank and sound with step arrows, status and DSP load), the red data
  dial that steps through the sounds, and eight big performance knobs (filter 1 and amp / modulation) with Volume and Output Gain.
- **Yellow microQ skin** with direct access to the panel controls and preset browser.
- **RANDOM:** a random sound from every loaded bank (MAIN and BANKS).
- **Named favourites in the MPC PRESET menu:** **+FAV** opens an on-screen keyboard with the sound's name; edit it and SAVE. Pick favourites from
  MPC's own preset list; **-FAV** removes the one that is picked. Up to 64, kept across projects.
- **A complete editor on the touchscreen:** 15 pages.
  - **MAIN**, **BANKS** (the bank list and a sound browser, 30 sounds a page)
  - **OSC 1/2**, **OSC 3/MIX:** the three oscillators, pitch modulation, the mixer
  - **FILTERS**, **ENVELOPES**, **AMP & GLIDE**, **LFO**
  - **MOD FAST**, **MOD SLOTS**, **MODIFIERS:** the modulation matrix
  - **FX:** both effects; the knobs take the names of the chosen effect's parameters
  - **ARP**, **ARP STEPS 1-8**, **ARP STEPS 9-16:** the arpeggiator and its 16-step user pattern
  - Choices open as drawn pick-lists; every block of four controls is a Q-Link group.
- **Follows MPC's tempo:** while MPC plays, the arpeggiator and clocked LFOs run at MPC's tempo, in time with the song.
- **Saved with your project:** the current sound and every edit come back when the project is reopened. Projects saved with 0.1.0 still load.
- **Light on CPU:** about 45-50% of one core on an MPC Live III, on the fast cores.


![BANKS page](docs/screenshots/banks.png)

## Requirements
- A 64-bit MPC (Gen2, e.g. MPC Live III) running **MPC OS 3.10.1 or later**. Gen1 devices and the Force aren't supported.
- **Your own microQ ROM.** No ROM is included, and none may be shared. Use a **512 kB flash dump** (`.bin`, OS 2.23, as read from the chip or
  byte-swapped: both work). The OS update file `mq_2_23.mid` also boots, but it holds no factory sounds, so banks A to C are then empty.

## Install
There are two plugin formats. Use one of them, not both: they are the same plugin.

| Plugin format | Zip | How it is installed | Plugin folder |
|---|---|---|---|
| **SDK format** (MPC OS 3.10.1 or later) | `0-TK-VAVRA-<version>-mpc-sdk.zip` | By hand: unzip it, copy the folder `TK - VST - VAVRA` into `VST2 Plugins` at the root of a drive the MPC can see, turn on **Preferences > Enhancements (Beta) > Enable Enhancements** and **External Plugin Support**, and restart the MPC | `VST2 Plugins/TK - VST - VAVRA/` on that drive |
| **OpenMPC package** | `0-TK-VAVRA-<version>-mpc-aarch64.zip` | With the **OpenMPC Plugin Manager**, or over SSH with the zip's `install.sh` and root access. Let the installer select the folder on MPC OS 3.10.1 or later. See the zip's `INSTALL.md` for explicit target options. | `TK - VST - VAVRA/` under the folder selected by the installer, usually `VST2 Plugins` on current firmware |

Build the TK archives locally with `./release.sh`.

### Adding your ROM
Your ROM goes in the plugin folder's `vavra/roms/` (the zip already has the folder), for example
`VST2 Plugins/TK - VST - VAVRA/vavra/roms/`. Sound sets go in `vavra/banks/` (optional).

| Plugin format | How to add your ROM |
|---|---|
| SDK format | By hand: over USB, or with the MPC's file browser. |
| OpenMPC Plugin Manager | Use its **Your ROMs and files** step: it checks each file and copies it into the right folder. Or copy them by hand. |
| OpenMPC package, with `install.sh` | By hand: with `scp`, over USB, or with the MPC's file browser. |

### Upgrading

For a manual SDK upgrade, back up the installed folder outside `VST2 Plugins`. Replace the old `Plugin Skins` directory with the one from the new package so retired artwork is removed. Remove the obsolete skin preference file from the active installation.

- **SDK format:** merge the new package into the backed-up installation to keep your ROM, sound sets and favourites.
- **OpenMPC package:** the OpenMPC Plugin Manager and `install.sh` upgrade in place and keep your ROM and your sound sets and favourites.

The firmware boots in about 2 seconds. **The first time**, Vavra then reads the names and data of the 300 ROM sounds in the background, which
takes about a minute (the status line shows "reading sound names"); they are kept in `vavra/sounds.dat`, so later loads have them at once.

## Backing up your favourites and sounds

Your favourites and your own files are kept in the plugin folder on the MPC, not in your projects (a project keeps only the sound its
track uses). Back them up before you update the plugin or MPC OS, reset the device, or move to another MPC. These are the files to keep,
inside the plugin folder `TK - VST - VAVRA`:

| File or folder | What it holds |
|---|---|
| `vavra/favourites.dat` | your favourites (+FAV) |
| `vavra/banks/` | your sound sets |
| `vavra/roms/` | your ROM |

Your ROMs are yours to keep with your backup, but don't share them.

### Where the plugin folder is
It is in `VST2 Plugins` on one of the MPC's drives, or in a Synths folder (`/sdcard/Synths`, or `/nvme/Synths` on a Live III),
depending on how Vavra was installed. Over SSH (root access), this prints its path:

```bash
ssh root@<device-ip> 'find /sdcard /nvme /media -maxdepth 3 -type d -name "TK - VST - VAVRA" 2>/dev/null'
```

### Backing up
- **The plugin folder is on an SD card or USB drive:** plug the drive into a computer and copy the files above to it.
- **Over SSH**, from a computer: this copies the whole plugin folder into one file, `vavra-backup.tar`. Put the folder that holds the
  plugin folder (the path above without its last part) in place of `<parent folder>`:

  ```bash
  ssh root@<device-ip> 'cd "<parent folder>" && tar cf - "TK - VST - VAVRA"' > vavra-backup.tar
  ```

### Restoring
Install Vavra first (on the new device, or after the reset or update), then put back only the files above. Don't copy the whole
old folder over the new one: that would put the old version of the plugin back too.

- **From a drive:** copy the files back to the same places in the new plugin folder.
- **Over SSH:** unpack the backup on your computer and send the files back. List only the ones your backup has, and put the new
  plugin folder's path (found as above) in place of `<plugin folder>`:

  ```bash
  mkdir vavra-backup && tar xf vavra-backup.tar -C vavra-backup
  tar cf - -C "vavra-backup/TK - VST - VAVRA" "vavra/favourites.dat" "vavra/banks" "vavra/roms" | ssh root@<device-ip> 'cd "<plugin folder>" && tar xf -'
  ```

Then remove Vavra from its tracks and add it again (or reopen the project), so it reads the restored files.

## Tips
- Notes from the MPC play the microQ on MIDI channel 1 (it listens on all channels).
- A MIDI program change picks a sound from the current bank; bank select (CC 0) picks the bank.
- **RELOAD** reverts the edits to the stored sound. **PANIC** stops stuck notes.
- When MPC is stopped, the arpeggiator runs at the sound's own tempo (ARP page).
- The FX knobs show "-" where the chosen effect has no parameter.
- A hot sound can drive the microQ's own output into clipping (as the patch's Volume nears 127); turn the sound's Volume (AMP & GLIDE) down a little.

![FX page](docs/screenshots/fx.png)

## Building from source
The ARM64 build uses the bundled [MPC Plugin SDK 1.1](vendor/mpc-plugin-builder-sdk/VERSION). It needs Docker, Python 3 with Pillow and a checkout
of [mpc-vst-plugins](https://github.com/sd88me/mpc-vst-plugins) for `wrapper/engine.h` and the OpenMPC release tools. Set `MPC_VST` to that checkout
(default `~/mpc-vst-plugins`). Set `MPC_SDK` to try another SDK checkout or `MPC_TOOLCHAIN` to an absolute path to a local AArch64 Linux CMake
toolchain to build with CMake and Ninja directly.
```
./build.sh                     # build/sdk/"TK - VST - VAVRA"
./build.sh test                # Linux host tests (ASan/UBSan and host_sim); set VAVRA_ROMS or use ./data/roms
./build.sh beta                # "Vavra 2 Beta" (VavB), for side-by-side testing
./release.sh                   # both installation formats in dist/ and their SHA256SUMS
SKIP_BUILD=1 ./release.sh      # package an existing validated SDK build
python3 tools/make_tui.py --preview   # the skins, and drawings of every page in docs/skin-preview/
```

### Engine performance comparisons

Set `VAVRA_DEMAND_REFILL=1` when launching a test host to compare demand-driven live refill with
the default polling cadence in the same module. `VAVRA_RINGLOG=1` reports live
queue depth and underruns. The default is 4,096-frame DSP rings with standard frame storage.
For memory comparisons, `VAVRA_COMPACT_DSP_FRAMES=ON` keeps the first two audio slots together
and reserves separate storage for wider frames. `VAVRA_DSP_RING_FRAMES=2048` tests a smaller
ring. `VAVRA_DSP_SLOT_LOG=1` reports the observed RX and TX slot counts at shutdown.
See the [application reopen retest](docs/tests/2026-12-03-compact4096-hdi.md#reopen-retest-on-december-4)
for the reason compact storage is opt-in.

Build the `vavra_perf_test` CMake target on Linux and point `MPC_PLUGIN_FOLDER` at a test plugin
folder containing the manifest and your ROM. For example, `vavra_perf_test /path/to/vavra.so held 2 12 44100 128`
measures process and worker CPU, context switches, callback timing, onset and underruns. Use
`paused`, `idle` or `patches` for the other workloads. To sample the JIT and microcontroller,
run a separate capture with `DSP56K_PERF_JIT=1` and Linux `perf record`. Disable profiling and
diagnostic logging for comparable timing runs.

Both installation formats package the same SDK binary with release UID `VavQ`. The project chunk loader still accepts chunks
from version 0.1.0, and the original parameter indices are defined in `params.lock`. The old wrapper can be built with
`./build.sh legacy` and tested with `./build.sh legacy-test`.

`src/dsp/vavra_engine.cpp` drives gearmulator's microQ on a thread of MPC's own process. `src/VavraPlugin.cpp` is the plugin: the parameter table
(`tools/gen_sdk_params.py` from `params.lock`, whose order is frozen and only ever appended to), the saved state, favourites, the naming keyboard
and the native microQ skin. `tools/make_tui.py` draws each page into one `TUI.json`.

## Credits
Vavra for MPC is built on other people's work. See [CREDITS.md](CREDITS.md) for the details.
- **[gearmulator](https://github.com/dsp56300/gearmulator)** by dsp56300 and contributors: the microQ emulation and the Vavra plugin it comes from.
- **The "mqDefault" skin** by theusualsuspects: the "Vavra" script on MAIN.
- **Akai's MPC Plugin SDK** (MIT): the plugin framework; **[mpc-vst-plugins](https://github.com/sd88me/mpc-vst-plugins):** the release tools.
- **Titillium Web** (SIL OFL 1.1): the fonts of the screen.

## Licence
**GPL-3.0**: see [LICENSE](LICENSE). The bundled components keep their own licences (GPL-3.0, zlib, BSD/LGPL, SIL OFL 1.1), as listed in CREDITS.md.

*Vavra for MPC is an independent project, not affiliated with or endorsed by Waldorf. "microQ" is the name of the instrument it emulates.
Waldorf and microQ are trademarks of their owners.*
