# Spec
Add on-device camera capture to the existing Expo app: a config
plugin declares the camera permission, capture stores the photo
path in the local notes store, and a denied permission degrades
to a typed error state, never a crash. Tests cover the granted
and denied paths.
