# Prompt and fita banner. Part of the optional Fita theme.
# Colors come from colors.zsh, which the loader in .zshrc sources first.

# Host shown in the prompt. "%m" = real short hostname (default).
# Set FITA_HOST_LABEL=sec9 before sourcing to force a fixed label.
FITA_HOST_LABEL=${FITA_HOST_LABEL:-%m}

PS1="%F{$FITA_C_USER}%n@${FITA_HOST_LABEL}%f %F{$FITA_C_DIR}%~%f %F{$FITA_C_SYMBOL}\$%f "

fita() {
  local user=${USER:-$(id -un)}
  local host=$FITA_HOST_LABEL
  [[ $host == '%m' ]] && host=${(%):-%m}
  local os wm sh
  os=$(. /etc/os-release 2>/dev/null; print -r -- "${PRETTY_NAME:-Linux}")
  wm=$(hyprctl version 2>/dev/null | awk '$1 == "Hyprland" { print $2; exit }')
  sh=${SHELL:t}

  # Hex color to truecolor escape: fg('#ff1e2e') -> ESC[38;2;255;30;46m
  fg() {
    local hex=${1#'#'}
    print -n -- $'\033[38;2;'$((16#${hex[1,2]}))';'$((16#${hex[3,4]}))';'$((16#${hex[5,6]}))'m'
  }
  local A=$(fg "$FITA_C_SYMBOL")   # crimson (art and rules)
  local D=$(fg "$FITA_C_DIM")      # values
  local F=$(fg "$FITA_C_MUTED")    # labels
  local T=$(fg "$FITA_C_TEXT")     # user@host title
  local N=$'\033[0m'

  print -r -- "${A}   .---.      ${N}${T}${user}@${host}${N}"
  print -r -- "${A}  /     \\     ${N}${F}------------${N}"
  print -r -- "${A} |  (o)  |    ${N}${F}OS    ${N} ${D}${os}${N}"
  print -r -- "${A}  \\     /     ${N}${F}WM    ${N} ${D}Hyprland${wm:+ $wm}${N}"
  print -r -- "${A}   '---'      ${N}${F}Shell ${N} ${D}${sh}${N}"
  print -r -- "              ${F}Barra ${N} ${D}44px · mono · sem blur${N}"
  print -r -- "              ${F}Tema  ${N} ${D}carmesim · aço${N}"
}
