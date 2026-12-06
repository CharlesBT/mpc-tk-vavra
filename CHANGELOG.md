# Changelog

## Unreleased

### Gearmulator

- Update to Gearmulator 2.2.30 and carry forward the MPC DSP ring configuration and firmware MIDI drain used by accelerated bounce. [Local migration checks](docs/tests/2026-12-06-gearmulator-2.2.30.md)

- Keep the yellow microQ skin and remove the SKIN command, Dark Blue, Phoenix and their resources. Reserve the retired parameter slots. [Single-skin checks](docs/tests/2026-12-06-tk-single-skin.md)

### MPC installation folder

- Use TK - VST - VAVRA for the SDK package. The MPC browser displays VAVRA by TK. The VST identifier stays the same.

### Plugin name

- Set the MPC browser name to `0-TK-VAVRA` in the `mpc-tk-vavra` copy. [Name and package metadata checks](docs/tests/2026-12-06-tk-plugin-name.md)

### Fixes

- Restore the BANKS page that contains the saved bank when loading a project with an edited sound. [Regression checks](docs/tests/2026-12-06-code-review.md)
- Keep random preset selection safe when multiple plugin instances invoke RANDOM on different threads. [Review and validation](docs/tests/2026-12-06-code-review.md)

## 1.2.0

### Presets

- Recall the plugin's favourites from physical pads with the optional Pad Favourites control on BANKS. [Setup and compatibility checks](docs/tests/2026-12-04-pad-favourites.md)

- Add INIT and scan bank subfolders after the existing root banks. Refresh renamed favourites without moving slots, restore the active favourite with RELOAD, and defer MIDI Bank Select until a valid Program Change. [Preset compatibility checks](docs/tests/2026-12-04-preset-compatibility.md)

### Optimizations

- Add three-theme packages with 51 knob frames and 22 preset dial frames through `VAVRA_SKIN_ANIMATION=reduced`. The single-theme packages keep their full animations by default. [Resource optimization tests](docs/tests/2026-12-04-resource-optimization.md)
- Use one paired load for the ARM64 JIT peripheral interrupt check and inline the microcontroller's empty HDI receive path. [Resource optimization tests](docs/tests/2026-12-04-resource-optimization.md)

[Release candidate validation](docs/tests/2026-12-05-release-1.2.0.md)

## 1.1.1

### Fixes

- Bound DSP advance during accelerated rendering and let the microQ firmware settle before the rendered take. [Arranger timing validation](docs/tests/2026-12-02-bounce-timing.md)
- Restore the three themes' full-density knob and dial animations and original menu appearance. [Skin and package validation](docs/tests/2026-12-02-skin.md)

### Optimizations

- Default to 4,096-frame DSP audio rings. Set `VAVRA_SMALL_DSP_RINGS=OFF` to select the previous 32,768-frame capacity. [Engine A/B on MPC One Gen 2](docs/tests/2026-12-02-engine-ab.md)
- Wake the interface worker on control changes and lower its polling rate at idle. [CPU and regression validation](docs/tests/2026-12-02-engine-ab.md)
- Add a repeatable CPU workload, opt-in demand-driven live refill, and build options for smaller DSP rings and compact DSP frames. [Optimization validation](docs/tests/2026-12-03-optimization.md) · [Compact frame reopen retest](docs/tests/2026-12-03-compact4096-hdi.md#reopen-retest-on-december-4)
- Use cropped 101-frame knob animations when they save decoded pixels. [MPC hardware validation](docs/tests/2026-12-03-optimization-follow-up.md#application-graphics)
- Inline the unchanged microcontroller host-flag check to reduce CPU use during preset changes. [MPC One Gen 2 A/B](docs/tests/2026-12-03-compact4096-hdi.md#on-device-vst-cpu-comparison)
- Share backgrounds, reuse option artwork and split the static part of the preset dial from its animation. [Release notes](release/notes-1.1.1.md)
