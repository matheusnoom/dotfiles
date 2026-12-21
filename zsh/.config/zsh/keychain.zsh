if command -v keychain >/dev/null 2>&1; then
  local -a keys=()
  for k in "$HOME"/.ssh/id_ed25519_*(N); do
    [[ -f $k && $k != *.pub ]] && keys+=("$k")
  done
  (( $#keys )) && eval "$(keychain --eval --quiet "${keys[@]}")"
fi
