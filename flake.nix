{
  description = "paoc — Advent of Code solutions";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { nixpkgs, ... }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShellNoCC (
          {
            packages = [
              pkgs.python313
              pkgs.uv
            ];
            shellHook = ''
              export UV_PYTHON="${pkgs.python313}/bin/python3.13"
              export UV_PYTHON_DOWNLOADS=never
            '';
          }
          // pkgs.lib.optionalAttrs pkgs.stdenv.hostPlatform.isLinux {
            # manylinux wheels (numpy, ipykernel's zmq) need these outside /usr/lib.
            LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
              pkgs.stdenv.cc.cc.lib
              pkgs.zlib
            ];
          }
        );
      });
    };
}
