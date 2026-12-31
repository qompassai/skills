# Desktop loop before the phone build

This app is about to get its first signed Android build. Before any packaging run: exercise the app through the desktop dev loop on the chosen route, run its pytest suite (validation plus adversarial input cases), fix what that surfaces in the UI-free logic modules, and only then run the signed Android build and its install/launch check.
