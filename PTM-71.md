# PTM 7.1 custom build

This branch is a custom PTM build, not an official upstream branch.

## Provenance

- Base: `Biscuit-Labs/openpilot` `Honda-ATM-Angle-Testing` @ `38b6a32`
  (StarPilot 7.1.0, openpilot baseline `ad4c9cdf`).
- PTM source: `Biscuit-Labs/openpilot` `Honda-PTM-Testing` @ `52bae87`
  (StarPilot 7.0 “Dom” + NRDR/VFN torque PTM).

The PTM torque controller and Honda car layer were ported onto the 7.1
tree:

- `latcontrol_honda_eps.py`, the EPS firmware feedforward/calibration,
  rack map, spec plant and shared Honda lateral helpers
- `latcontrol_honda_modified_pid.py` and controller-factory selection
- Honda `interface`, `carcontroller`, `carstate`, `hondacan`,
  `modified_eps`, `fingerprints`, `values`, `stock_aol`,
  `nidec_interceptor` and Bosch layers
- PTM Night Star settings page and settings migration

## Native files

The StarPilot 7.1 prebuilt native binaries are kept. Only
`openpilot/common/libparams_c.so` was rebuilt, with a merged parameter
registry containing both the PTM torque keys and the 7.1 angle/UI keys.
It is aarch64 and requires only `libc.so.6`; the original 7.1 library
already required GLIBC 2.38.

## Validation

- 230 Honda/PTM unit tests pass on the laptop.
- `ruff` and `compileall` pass.
- Not validated on a car or against a live EPS. Treat it as an
  experimental build and keep the wheel ready.

## Install

Factory-reset the device first when crossing from another fork.
Then use:

```
installer.comma.ai/dyl10s/ptm-71
```

This branch is a standalone snapshot (root commit), so it does not carry
the upstream git history. Rebuild/snapshot again to take a newer
upstream.
