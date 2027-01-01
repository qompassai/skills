# Brief

An Android shell in LightShow's shape packages a prebuilt Rust cdylib for arm64-v8a, armeabi-v7a, and x86_64. Configure the Gradle build so each ABI's .so lands in the release artefact, with the NDK version pinned.
