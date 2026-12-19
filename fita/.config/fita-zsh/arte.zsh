# Guards: never break shell/script/SSH startup because of the art.

[[ -o interactive ]] || return 0
[[ -t 1 ]] || return 0
[[ ${TERM:-} == xterm-kitty* ]] || return 0
[[ -n ${KITTY_WINDOW_ID:-} ]] || return 0
(( $+commands[kitten] )) || return 0

() {
  emulate -L zsh

  local arte_dir=${${(%):-%x}:A:h}/arte
  local -i cols=${COLUMNS:-0}
  (( cols > 0 )) || cols=$(tput cols 2>/dev/null) || return 0
  (( cols > 0 )) || return 0

  local avatar=$arte_dir/avatar.jpg
  local coluna=$arte_dir/avatar-coluna.jpg
  local banner=$arte_dir/avatar-banner.jpg

  # Regenerate when any expected asset is missing or older than a source
  # (avatar, cores.conf, gerar.py). Failure never blocks startup, but it
  # prints one short warning instead of failing in silence.
  local -a expected=(
    "$coluna" "$banner"
    "$arte_dir/texto-grande.png" "$arte_dir/texto-media.png"
    "$arte_dir/texto-pequena.png" "$arte_dir/texto-minuscula.png"
    "$arte_dir/rodape.png" "$arte_dir/rodape-media.png"
    "$arte_dir/rodape-pequena.png" "$arte_dir/rodape-direita.png"
  )
  local stale=0 f
  for f in "${expected[@]}"; do
    [[ -f $f ]] || stale=1
    [[ $arte_dir/gerar.py -nt $f || $arte_dir/cores.conf -nt $f || $avatar -nt $f ]] && stale=1
  done
  if (( stale )) && [[ -f $avatar ]] && (( $+commands[python3] )); then
    if ! python3 "$arte_dir/gerar.py" >/dev/null 2>&1; then
      print -u2 -- "[fita] opening art regeneration failed; see ~/.config/fita-zsh/arte/README.md"
    fi
  fi

  # Measure cell in px via kitten; fallback 10x23 px.
  local -i cell_w=10 cell_h=23
  local dims
  dims=$(kitten icat --print-window-size 2>/dev/null)
  if [[ $dims == <->x<-> ]]; then
    local -i pxw=${dims%x*} pxh=${dims#*x} lines=${LINES:-0}
    (( lines > 0 )) || lines=$(tput lines 2>/dev/null)
    if (( pxw > 0 && pxh > 0 && lines > 0 )); then
      local -i mw=$(( pxw / cols )) mh=$(( pxh / lines ))
      if (( mw > 0 && mh > 0 )); then
        cell_w=$mw
        cell_h=$mh
      fi
    fi
  fi

  # Layers: file|cols|rows|offset_x|offset_y (cells, 0-based).
  local -a layers
  local -i used_rows=0
  local -a need

  if (( cols >= 80 )); then
    local -i W=$(( cols - 2 ))
    (( W > 92 )) && W=92
    (( W < 1 )) && W=1

    local -i tc=$(( (560 * W + 1760 - 1) / 1760 ))
    local -i tr=$(( (562 * W * cell_w + 1760 * cell_h - 1) / (1760 * cell_h) ))
    local -i fr=$(( (81 * W * cell_w + 1760 * cell_h - 1) / (1760 * cell_h) ))
    (( tc < 1 )) && tc=1; (( tr < 1 )) && tr=1; (( fr < 1 )) && fr=1

    need=( "$coluna" "$arte_dir/texto-grande.png" "$arte_dir/rodape.png" )
    layers=(
      "$coluna|30|15|0|0"
      "$arte_dir/texto-grande.png|${tc}|${tr}|33|0"
      "$arte_dir/rodape.png|${W}|${fr}|0|15"
    )
    used_rows=$(( 15 + fr ))
    (( tr > used_rows )) && used_rows=$tr

  elif (( cols >= 55 )); then
    local -i W=$(( cols - 2 ))
    (( W > 68 )) && W=68
    (( W < 1 )) && W=1

    local -i tc=$(( (344 * W + 1280 - 1) / 1280 ))
    local -i tr=$(( (374 * W * cell_w + 1280 * cell_h - 1) / (1280 * cell_h) ))
    local -i fr=$(( (61 * W * cell_w + 1280 * cell_h - 1) / (1280 * cell_h) ))
    (( tc < 1 )) && tc=1; (( tr < 1 )) && tr=1; (( fr < 1 )) && fr=1
    local -i frow=$(( (459 * W * cell_w + (1280 * cell_h) / 2) / (1280 * cell_h) ))
    local -i photo_rows=$(( (20 * cell_w + cell_h - 1) / cell_h ))
    (( frow < photo_rows )) && frow=$photo_rows

    need=( "$coluna" "$arte_dir/texto-media.png" "$arte_dir/rodape-media.png" )
    layers=(
      "$coluna|20|12|0|0"
      "$arte_dir/texto-media.png|${tc}|${tr}|22|0"
      "$arte_dir/rodape-media.png|${W}|${fr}|0|${frow}"
    )
    used_rows=$(( frow + fr ))
    (( 12 > used_rows )) && used_rows=12
    (( tr > used_rows )) && used_rows=$tr

  elif (( cols >= 32 )); then
    local -i W=$(( cols - 2 ))
    (( W > 54 )) && W=54
    (( W < 1 )) && W=1

    local -i br=$(( (240 * W * cell_w + 880 * cell_h - 1) / (880 * cell_h) ))
    (( br < 1 )) && br=1
    local -i tc=$(( W - 2 ))
    (( tc < 1 )) && tc=1
    local -i tr=$(( (54 * tc * cell_w + 843 * cell_h - 1) / (843 * cell_h) ))
    (( tr < 1 )) && tr=1
    local -i tx=$(( (W - tc) / 2 ))
    local -i fr=$(( (73 * W * cell_w + 880 * cell_h - 1) / (880 * cell_h) ))
    (( fr < 1 )) && fr=1
    local -i frow=$(( (407 * W * cell_w + (880 * cell_h) / 2) / (880 * cell_h) ))
    local -i min_row=$(( br + tr ))
    (( frow < min_row )) && frow=$min_row

    need=( "$banner" "$arte_dir/texto-pequena.png" "$arte_dir/rodape-pequena.png" )
    layers=(
      "$banner|${W}|${br}|0|0"
      "$arte_dir/texto-pequena.png|${tc}|${tr}|${tx}|${br}"
      "$arte_dir/rodape-pequena.png|${W}|${fr}|0|${frow}"
    )
    used_rows=$(( frow + fr ))

  else
    local -i W=$(( cols - 2 ))
    (( W > 32 )) && W=32
    (( W < 1 )) && W=1

    local -i tc=$(( (208 * W + 600 - 1) / 600 ))
    local -i tr=$(( (167 * W * cell_w + 600 * cell_h - 1) / (600 * cell_h) ))
    (( tc < 1 )) && tc=1; (( tr < 1 )) && tr=1
    local -i tx=$(( (W - tc) / 2 ))
    local -i fr=$(( (73 * W * cell_w + 600 * cell_h - 1) / (600 * cell_h) ))
    (( fr < 1 )) && fr=1
    local -i frow=$(( (287 * W * cell_w + (600 * cell_h) / 2) / (600 * cell_h) ))
    local -i min_row=$(( 1 + tr ))
    (( frow < min_row )) && frow=$min_row

    need=( "$arte_dir/texto-minuscula.png" "$arte_dir/rodape-direita.png" )
    layers=(
      "$arte_dir/texto-minuscula.png|${tc}|${tr}|${tx}|1"
      "$arte_dir/rodape-direita.png|${W}|${fr}|0|${frow}"
    )
    used_rows=$(( frow + fr ))
  fi

  local f
  for f in "${need[@]}"; do
    [[ -r $f ]] || return 0
  done

  # Clear prior output (prompt/keychain) so art does not draw over it.
  printf '\e[2J\e[H'

  local layer file
  local -i lw lh lx ly
  for layer in "${layers[@]}"; do
    IFS='|' read -r file lw lh lx ly <<< "$layer"
    kitten icat --align left --place "${lw}x${lh}@${lx}x${ly}" "$file" 2>/dev/null || true
  done

  local e=$'\e'
  # Cursor ends below art; the shell draws the prompt after .zshrc finishes.
  printf '%s[%d;1H%s[0m%s[?25h' "$e" $(( used_rows + 1 )) "$e" "$e"
}

return 0
