# Start graphical session only after interactive TTY1 login.
if (( $+commands[start-hyprland] )) && [[ -z $DISPLAY && -z $WAYLAND_DISPLAY && $XDG_VTNR == 1 ]]; then
  exec start-hyprland
fi
