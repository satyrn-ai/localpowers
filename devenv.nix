{ config, pkgs, lib, inputs, ... }:

let
  # The pinned llama.cpp build keeps native inference reproducible.
  llama-cpp-b9190 = pkgs.callPackage ./nix/llama-cpp-b9190.nix { };
  pi = inputs.llm-agents.packages.${pkgs.stdenv.hostPlatform.system}.pi;
  source = builtins.fromJSON (builtins.readFile ./src/localpowers/SOURCE.json);
  llamaServer = "${llama-cpp-b9190}/bin/llama-server";

  toolchain = pkgs.writeText "localpowers-devenv-toolchain.json" (builtins.toJSON {
    schema_version = 1;
    platform = pkgs.stdenv.hostPlatform.system;
    revisions = {
      pi = source.pi.version;
      nono = source."nono-py".version;
      inference = "${source.llama_cpp.version}+${source.llama_cpp.source_commit}";
    };
    inference_executable = llamaServer;
    toolchain_paths = {
      pi = [ "${pi}/bin/pi" ];
      python = [
        "${config.languages.python.package}/bin/python3.14"
        "${config.languages.python.uv.package}/bin/uv"
      ];
      "llama.cpp" = [
        llamaServer
        "${llama-cpp-b9190}"
      ] ++ pkgs.lib.optionals pkgs.stdenv.hostPlatform.isLinux [ "/run/opengl-driver" ];
      shell = [ "${pkgs.bashInteractive}/bin/bash" ];
      node = [ "${pkgs.nodejs_22}/bin/node" ];
    };
  });
in

{
  cachix.pull = [ "satyrn-evals" ];

  # Apple SDK 27 supplies the current Metal headers for the pinned llama.cpp.
  apple.sdk =
    if pkgs.stdenv.hostPlatform.isDarwin
    then pkgs.apple-sdk_27
    else null;

  languages.python = {
    enable = true;
    package = pkgs.python314;
    uv.enable = true;
  };

  packages = [
    pkgs.git
    llama-cpp-b9190
    pi
  ];

  # uv must use the interpreter that devenv pins.
  env.UV_PYTHON = "${config.languages.python.package}/bin/python3";
  env.UV_PYTHON_DOWNLOADS = "never";
  env.LOCALPOWERS_LLAMA_SERVER = llamaServer;
  env.LOCALPOWERS_DEVENV_TOOLCHAIN = "${toolchain}";
}
