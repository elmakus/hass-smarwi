# SMARWI 0.5.1

Maintenance release of the independently maintained MQTT-only fork.

## Changes

- Apply consistent nearest-integer settings rounding, with half values rounded away from zero (#42).
- Simplify device state access and typing without changing the existing tilt-only interface or readback contract (#43, #44).
- Align native CI with Home Assistant Core 2026.12.0 and Python 3.14.10 (#45).
- Improve diagnostics when runtime state is not initialized, identify the multi-device integration as a hub, and clarify the documentation (#46).

The installer minimum remains Home Assistant 2026.11.0. The native test target is Core 2026.12.0 only. The domain, stable registry identifiers, MQTT transport, tilt-only actions, existing settings recovery, calibration restrictions and physical safety warnings remain unchanged.

The previously intermittent discovery-test issue did not recur in repeated software tests; its cause is unconfirmed and is not claimed fixed. No new firmware, live broker or physical-device testing or mechanical safety certification is claimed.

## Installation

Install the exact published smarwi.zip through native Marketplace and restart Home Assistant as required. Preserve the existing configuration entry and the previous stable release for rollback. Verify identity, availability and diagnostics without issuing movement, Stop, Fix, calibration or settings commands.
