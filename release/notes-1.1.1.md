# Vavra 1.1.1

- Dropdown borders and option buttons match the original skin. Menu labels retain their original selected and unselected colors. The standard package includes all three themes and restores the original 101 knob frames and 64 data-dial frames.
- The skin shares backgrounds, reuses option button artwork, and stores the static part of the preset dial separately from its animation.

## Measured graphics memory

On MPC One Gen 2, the graphics cache attributable to Vavra fell from **144.60 to 121.13 MiB**, a saving of **23.47 MiB (16.2%)** in the RAM-backed cache. Both runs started from a cold boot with the same 1.1.0 ARM64 binary. The reference was the corrected three-theme skin with shared page backgrounds and full animation frames before the dial and menu texture split. The MPC application measured 390.3 MiB PSS after each run.

Hardware checks covered the two representative menus, center and edge taps, the SHAPE menu in all three themes, the preset dial in both directions, and all four physical Q-Links in MAIN's Filter 1 group. The release build uses the 1.1.0 engine sources with updated version metadata and the skin checked on hardware. [Hardware test record](../tested.json)

## Installation

- `Vavra-1.1.1-mpc-sdk.zip` contains the plugin folder. `Vavra-1.1.1-VST2-Plugins.zip` includes its parent folder. These packages require External Plugin Support on MPC OS 3.10.1 or later.
- `Vavra-1.1.1-mpc-aarch64.zip` is the OpenMPC package for the older `MPC.settings` installation path.

Vavra requires a 64-bit MPC and your own microQ ROM in `vavra/roms/`.
