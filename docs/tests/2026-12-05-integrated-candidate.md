# Vavra integrated ARM64 candidate

The candidate combines the preset and pad changes with the resource optimizations at commit `7d04c389a422ea49e06768add9b2bf62d01546d9`. The build uses MPC Plugin SDK 1.1 and Gearmulator 2.2.28. It targets Cortex-A76 with standard 4,096-frame DSP rings and version code 10101. Its ELF has SHA-256 `945a42432a6d4f1e6caf3032fa183a9d06da50f7f89bd65fd5f6ef5937216c51`. The ARM64 engine, RAM, performance and bounce harness targets compiled.

## Local results

| Case | Result |
| --- | --- |
| PAR-02 | Pass for isolated Windows MIDI routing. All 64 slots on 16 MIDI channels resolved to the expected indices. The test also covered release messages, ordinary notes, and bypass during playback. |
| UI-01 | Pass for the full and reduced three-theme comparison. All 21 animations matched the retained frames pixel for pixel. Remaining artwork, tabs and Q-Link definitions matched. Calculated surface data fell from 142.39 MiB to 104.55 MiB. |
| BLD-02 | Pass with existing warnings. The ELF is AArch64 and exports `VSTPluginMain`, with `libc.so.6` and `libm.so.6` dependencies. SDK validation returned zero errors and 50 Q-Link geometry warnings for each three-theme build, and zero errors and 48 warnings for microQ alone. |
| BLD-03 | Pass locally. All five ZIPs passed archive integrity, module SHA-256, and private-content checks. The OpenMPC catalog validator passed with its installer-template warning. The executable installer lines match the archived 1.1.1 package. |

Build evidence is under `build/vavra-integrated-qa/`. The five ZIPs and `candidate-SHA256SUMS.txt` are under `build/vavra-integrated-qa/packaging/dist/`. These are local qualification artifacts using the existing 1.1.1 version code.

## Shared MPC queue

- **Ticket 20 · PAR-02.** Physical pads on the existing Pad Favourites QA package. The previous [ticket 14 results](2026-12-04-pad-favourites.md#verification) cover touchscreen recall and legacy project loading.
- **Ticket 23 · AUD-05 / LIF-02 / STA-04 / REL-01 / PAR-02.** The ticket uses the new microQ package (ZIP SHA-256 `b85f86d74a5d7453d9cfa774c8d4f507b26f4032b785a708129754ad9dafe550`) and the four-bar, two-track project fixture. It covers the install and rollback, physical pad routing on the integrated binary, cold-load cache, project save/reopen with playback and Q-Links or automation, and the Arranger bounce after reopening with the source tracks muted.

The application cases were pending when this candidate was packaged. The earlier [CPU and three-theme cache results](2026-12-04-resource-optimization.md) identify a different binary. The [1.1.1 release validation](2026-12-04-release-1.1.1.md) likewise applies to its own module.
