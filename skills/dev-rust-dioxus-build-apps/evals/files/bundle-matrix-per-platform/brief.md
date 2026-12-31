# One bundle pass per platform, no redundant rebuilds

This Dioxus app ships three platforms: Linux desktop, web, and Android. Run the release bundle matrix the skill prescribes — dx bundle --release per platform with the host and target recorded beside each artefact — reusing the one scaffold and its platform-free logic modules instead of re-scaffolding or re-testing per platform. Sign and verify the Android APK. Report each platform's result from its own run, with the honesty labels attached, and name any platform whose bundle did not actually run.
