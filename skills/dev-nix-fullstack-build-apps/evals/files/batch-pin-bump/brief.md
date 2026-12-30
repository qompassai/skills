# Brief — project pin move

The project's nixpkgs pin is moving to a new full revision as a batch act. This repo's flake is a consumer: it takes nixpkgs directly and one library input that brings its own nixpkgs. Bring this flake onto the new revision in the correct wave order, prove the lock diff is exactly the named move, and leave pushing to a human.
