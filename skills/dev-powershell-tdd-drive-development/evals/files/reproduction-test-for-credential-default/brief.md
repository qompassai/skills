# Reproduction test for a credential default

A cmdlet in this module carries a credential as a parameter default, so the secret sits in source and in every transcript. Fix it test-first: one failing reproduction test that names the leak, the minimum change (credential via PSCredential / SecretManagement, no default), and a re-run proving the test passes and no default remains.
