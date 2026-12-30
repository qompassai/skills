# Spec

The `DeviceLookup` module ships a Pester suite in `Tests/` where every
`It` passes a valid id and asserts the happy-path object comes back.
Nothing tests rejection, empty input, the id length limit (64), API
failure, or the file export function `Export-DeviceReport`, which
writes a report file to a caller-supplied path. Complete the suite to
the project standard without weakening any existing test.
