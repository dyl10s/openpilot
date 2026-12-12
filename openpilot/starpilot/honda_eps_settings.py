"""Honda angle-mode settings that carry across StarPilot 7.0's first start.

7.0's first start (state_migration.prepare_manager_start) archives every saved setting outside OPERATIONAL_KEYS and
starts fresh. The Honda EPS tuning below is kept instead: it is per-car calibration, not a StarPilot preference.
DisableSeatbeltCheck rides along: it is the driver's standing choice, and losing it silently would bring the check back.
Settings saved under vfn's older names are renamed first, as vfn's manager does, so they are not lost as unknown
keys.
"""
from pathlib import Path

# old name -> current name, as vfn's manager renamed them. The old names are the literal keys still saved on cars, so
# they stay spelled exactly as they were.
HONDA_EPS_KEY_RENAMES = {
  "HondaTorqueLowPassFilter": "HondaTorqueOutputLowPassFilter",
  "HondaLpfTauLowSpeed": "HondaTorqueOutputLpfTauLowSpeed",
  "HondaLpfTauStandard": "HondaTorqueOutputLpfTauStandard",
  "HondaLpfTauHighway": "HondaTorqueOutputLpfTauHighway",
  "NrdrLatUseFirmwareVgr": "HondaEpsFirmwareVgr",
  "NrdrLatAngleRateLimit": "HondaEpsAngleRateLimit",
  "NrdrDriverOverrideThreshold": "HondaDriverOverrideThreshold",
  "NrdrMinSteerSpeed": "HondaMinSteerSpeed",
  "HondaClarityAngleMode": "HondaMepsAngleMode",   # 2026-11-28: the setting serves every angle-mode EPS, not only the Clarity
}

# Truly dead settings only. The PTM torque settings are live on this branch and must not be deleted here.
RETIRED_HONDA_EPS_KEYS = (
  # angle-only settings the ATM line retired; this branch keeps the torque controller
  "HondaClarityAngleCap3", "HondaClarityAngleHoldOverride", "HondaAngleDefaultsReset",
  # 2026-11-28: old modified-EPS torque settings that the PTM controller no longer reads
  "HondaOverrideStartTorque", "HondaOverrideEndTorque",
  # 2026-12-03: reprojectd (the 3X -> virtual comma 4 camera path) and modeld's lateral-source param are gone
  "ReprojectRotation", "ReprojectSessionActive", "ModelLateralSource",
)

HONDA_EPS_PRESERVED_KEYS = frozenset({
  "HondaEpsAngleRateLimit", "HondaEpsFirmwareVgr", "HondaOverrideFadeUpSecs",
  "HondaTorqueOutputLowPassFilter", "HondaTorqueOutputLpfTauLowSpeed", "HondaTorqueOutputLpfTauStandard",
  "HondaTorqueOutputLpfTauHighway",
  "LatPScaleLowSpeed", "LatPScaleStandard", "LatPScaleHighway",
  "LatIScaleLowSpeed", "LatIScaleStandard", "LatIScaleHighway",
  "LatFScaleLowSpeed", "LatFScaleStandard", "LatFScaleHighway",
  "HondaDriverOverrideThreshold", "HondaMinSteerSpeed", "HondaOverrideFadeDownSecs", "HondaOverrideTorqueScale",
  "HondaDriverAssistDuringOverride", "HondaSteerDeltaLimiter", "HondaSteerDeltaUp", "HondaSteerDeltaDown",
  "HondaMepsAngleMode", "HondaAccordT2FAngleEps",
  "DisableSeatbeltCheck",
})


def migrate_honda_eps_param_names(params) -> list[str]:
  """Move each old-name value to its current name unless that is already set, then remove the old file."""
  renamed = []
  for old_key, new_key in HONDA_EPS_KEY_RENAMES.items():
    old_path = Path(params.get_param_path(old_key))
    try:
      raw = old_path.read_bytes()
    except OSError:
      continue
    if raw and params.get(new_key) is None:
      try:
        params.put(new_key, params.cpp2python(new_key, raw), block=True)
        renamed.append(f"{old_key}->{new_key}")
      except (TypeError, ValueError, UnicodeError):
        pass
    try:
      old_path.unlink()
    except OSError:
      pass
  for key in RETIRED_HONDA_EPS_KEYS:
    try:
      Path(params.get_param_path(key)).unlink()
    except OSError:
      pass
  return renamed
