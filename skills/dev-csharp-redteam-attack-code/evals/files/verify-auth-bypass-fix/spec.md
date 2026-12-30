# Spec
Finding: an authorisation check present on the read route was missing on the corresponding write route (IDOR by route enumeration). The fix adds the check to the write route. The original harness that demonstrated the bypass is checked in and must not be modified for the verification run.
