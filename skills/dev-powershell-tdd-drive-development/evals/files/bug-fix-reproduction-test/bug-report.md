# Bug report

`Get-DeviceGroupMember` works when a group has many members but
misbehaves when the group has exactly one: callers see a scalar
instead of a collection, the member count is wrong, and indexing the
result returns a character of the member's name. Groups with zero or
2+ members behave correctly. Fix it test-first.
