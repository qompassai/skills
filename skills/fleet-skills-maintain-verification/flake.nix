# fleet-skills-maintain-verification: no runtime dependencies. The skill names no program, so this is the minimal shell.
{
  description = "fleet-skills-maintain-verification: the environment this skill runs in";

  # One nixpkgs revision for every estate skill.
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/efdebbee251d09c87c475cbae68acb32e5dee5ec";

  outputs =
    { nixpkgs, ... }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      shell = pkgs.mkShellNoCC {
        packages = [ ];
      };
    in
    {
      devShells.${system}.default = shell;

      # Fails unless every program above resolves.
      checks.${system}.default =
        pkgs.runCommandLocal "local-maintain-verification-skill-tools"
          { inherit (shell) nativeBuildInputs; }
          ''
            touch "$out"
          '';
    };
}
