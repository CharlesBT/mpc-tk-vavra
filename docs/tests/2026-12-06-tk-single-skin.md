# VAVRA single-skin checks

## Windows ARM64 build and SDK package

- Version 1.2.0, VST UID VavQ. The Release link rebuilt the plugin entry point against the existing engine libraries for AArch64 GNU/Linux.
- Package TK-VAVRA-1.2.0-mpc-sdk-arm64.zip, SHA-256 6b88e6ee433582c9e191189ff292670f99c90bdc233554641dea0760585041ad.
- Module VST/vavra-arm64.so, SHA-256 d92013620952aef5d1e17f9c5a3a2a2c6dd83254590d8237cafa9e03cadd3e19.
- ARM64 package validation passed with 0 errors, 48 warnings. ZIP integrity, binary identity, ELF architecture and exported VST entry point passed.

## UI-01

Pass. Yellow microQ. 20 tabs, 1,213 PNG files, and identical Q-Link maps. The generated editor matched the former microQ-only generation byte for byte. Slots 628 and 629 remain reserved. Every referenced PNG was present.

## MPC One Gen 2

Ticket 155. Replacement passed installed binary SHA-256, active skin inventory and preservation of 12 user files. 1,215 skin files matched the SDK archive. Firmware 3.10.1.12. Previous installation backed up at /storage/.vavra-tk.XXGVQaAe/previous.

- AUD-01 Pass. ARM64 harness measured -19.33 dBFS after ROM startup at 512 frames. The first rendering pass was silent during startup.
- REL-01 Blocked. Replacement, binary hash, and file preservation passed. Application project playback remains unverified.
- UI-02 Blocked. Application touch targets and editor pages were not exercised in this installation session.
- PAR-02 Blocked. Physical Q-Links were not exercised.
- STA-04 Blocked. Existing project recall in the application was not exercised. All 632 parameters passed the ARM64 host state round-trip.
