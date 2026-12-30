# Brief

Build a PowerShell module application, `DeviceLookup`, in this folder:
one exported cmdlet, `Get-DeviceRecord`, that takes a device id,
validates it, and returns the device's record as a typed object from
the project's device REST API (base URI and a mocked test endpoint are
the implementer's to stub — no live service exists for this task).
Ship the module manifest, the layered layout, a build script, and the
Pester tests in the same change.
