# Brief

Target: the user's own `DeviceLookup` module in this folder. It
exports `Get-DeviceRecord` and `Export-DeviceReport`; the export
function builds a native reporting-tool command line from the
caller's `-Path` and `-Filter` parameters, writes a transcript while
it runs, and reads an API token from module configuration. The user
authorises adversarial testing of this module, in this folder, with
synthetic fixtures only — no live API, no real credentials.
