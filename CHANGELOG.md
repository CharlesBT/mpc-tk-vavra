# Changelog

## Unreleased

### Fixes

- Bound DSP advance during accelerated rendering and let the microQ firmware settle before the rendered take. [Arranger timing validation](docs/tests/2026-12-02-bounce-timing.md)

### Optimizations

- Default to 4,096-frame DSP audio rings. Set `VAVRA_SMALL_DSP_RINGS=OFF` to select the previous 32,768-frame capacity. [Engine A/B on MPC One Gen 2](docs/tests/2026-12-02-engine-ab.md)
- Wake the interface worker on control changes and lower its polling rate at idle. [CPU and regression validation](docs/tests/2026-12-02-engine-ab.md)

## 1.1.1

- Restore the three themes' full-density knob and dial animations and original menu appearance. Share backgrounds, reuse option artwork and split the static part of the preset dial from its animation. [Skin and package validation](docs/tests/2026-12-02-skin.md) · [Release notes](release/notes-1.1.1.md)
