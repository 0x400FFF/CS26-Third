{pkgs ? import <nixpkgs> {}}:
pkgs.mkShell {
  packages = [pkgs.uv pkgs.python3];

  buildInputs = with pkgs; [
    stdenv.cc.cc.lib
    zlib
    glib
    dbus
    fontconfig
    freetype
    libGL
    libxkbcommon
    wayland
    libX11
    libXext
    libXi
    libXrender
    libSM
    libICE
    libxcb
    xcbutilcursor
    xcbutilimage
    xcbutilkeysyms
    xcbutilrenderutil
    xcbutilwm
    zstd
  ];

  # Use Nix's Python; uv-downloaded interpreters don't run on NixOS
  UV_PYTHON_DOWNLOADS = "never";
  UV_PYTHON = "${pkgs.python3}/bin/python";

  shellHook = ''
    export LD_LIBRARY_PATH="${pkgs.lib.makeLibraryPath [
      pkgs.stdenv.cc.cc.lib
      pkgs.zlib
      pkgs.glib
      pkgs.dbus
      pkgs.fontconfig
      pkgs.freetype
      pkgs.libGL
      pkgs.libxkbcommon
      pkgs.wayland
      pkgs.xorg.libX11
      pkgs.xorg.libXext
      pkgs.xorg.libXi
      pkgs.xorg.libXrender
      pkgs.xorg.libSM
      pkgs.xorg.libICE
      pkgs.xorg.libxcb
      pkgs.xorg.xcbutilcursor
      pkgs.xorg.xcbutilimage
      pkgs.xorg.xcbutilkeysyms
      pkgs.xorg.xcbutilrenderutil
      pkgs.xorg.xcbutilwm
      pkgs.zstd
    ]}:$LD_LIBRARY_PATH"
  '';
}
