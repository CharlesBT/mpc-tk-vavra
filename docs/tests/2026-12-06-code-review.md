# Vavra code review and rebuild

The candidate applies local fixes to Vavra 1.2.0 at `21a401175b6f7f72b373ca118ce8f59fa5a7936d`. It keeps VST identity `VavQ` and uses the bundled MPC Plugin SDK 1.1.

## Review passes

1. Followed bank selection, project state serialization and the engine's restore paths. A state containing an edited sound bypassed normal preset selection and left the BANKS page on its previous value. The restore path now calculates the page from the restored bank. The engine harness checks the selected tile on page 2 when the fixture contains at least 11 banks.
2. Reviewed shared state in preset selection and checked the build and package entry points. RANDOM used a mutable process-wide generator that concurrent calls on distinct instances could access at the same time. Its state now belongs to the calling thread.

## Local checks

| Check | Result |
| --- | --- |
| Source | Pass. `git diff --check` and the C++17 syntax check of the updated engine harness succeeded. |
| CNT-02 | Pass in an isolated Windows check of `restore_state`. With engine calls stubbed and 11 banks available, restoring an edited sound in bank index 10 left the base revision on page 1. The corrected function selected page 2 and preserved the preset, gain and queued sound dump. |
| UI-01 | Pass for generated assets. All 3,633 skin files matched the preceding full three-theme build by SHA-256. |
| BLD-02 | Pass. Zig 0.15.2 compiled the ARM64 VST and four harnesses for Cortex-A76 with glibc 2.36 as the target and the standard 4,096-frame DSP rings. The VST exports `VSTPluginMain` and uses symbols through GLIBC 2.34. |
| BLD-03 | Pass. The full three-theme SDK ZIP passed its CRC and extraction checks, and the extracted VST matched the compiled module. The SDK validator reported zero errors and the 50 existing Q-Link geometry warnings. The package contains only the release placeholders under the user data directory. |

| SHA-256 | Value |
| --- | --- |
| SDK ZIP | `e18cbf28b9f8d00eec19157a9e299ad990f73a604e254074663055524a01904e` |
| ARM64 VST | `1f728c0e228e3ffd28c29bbdc3e4e8d14c75167dd83164a14b7078d4358dc31a` |

## MPC One Gen 2

Ticket 110 completed on MPC OS 3.10.1.12. The corrected Vavra 1.2.0 build remains installed through `VST2 Plugins`. The previous installation is available at `/storage/.vavra-review-02.XXkvYStG/previous`. Local evidence is under `build/.tmp/runs/vavra-mpc-deploy/2026-12-06-review-02/`.

| Case | Result |
| --- | --- |
| REL-01 | Pass. All 3,641 staged files matched their package checksums. The module mapped by the MPC application after a cold boot matched the ARM64 VST SHA-256 above. The 14 user files retained their checksums after installation and testing. Evidence is in `logs/mpc-staging.log`, `logs/mpc-loaded.log` and `logs/mpc-finish.log`. |
| AUD-01 | Pass. The track and master meters showed stereo signal during playback of the reopened 36-bar test project. The ARM64 engine, RAM and bounce harnesses also completed successfully. Evidence is in `screenshots/mpc-cold-playback.png` and `logs/mpc-harness.log`. |
| CNT-02 | Pass. The ARM64 engine harness reported successful restoration of an edited sound and selection of the bank tile on page 2. In the application, the first bank on page 2 loaded and RANDOM selected a different sound. Evidence is in `logs/mpc-harness.log`, `screenshots/mpc-bank-page-2.png` and `screenshots/mpc-random.png`. |
| STA-04 | Pass. The QA project reopened after a full reboot with its 36-bar sequence, Volume 110, Cutoff 99 and the ROM ready. Evidence is in `screenshots/mpc-fixture-reopened.png` and `screenshots/mpc-cold-main.png`. |
| UI-02 | Pass for touch navigation in the microQ skin after a full reboot. The black rectangles seen after restarting only the MPC application cleared after the full reboot. Evidence is in `screenshots/mpc-editor-main.png`, `screenshots/mpc-cold-main.png` and `screenshots/mpc-cold-banks.png`. |

The application smoke test exercised one RANDOM selection. A concurrent RANDOM stress test and physical Q-Link checks were outside this run. The changes made to the QA copy during testing were discarded, and the MPC returned to the project selector.
