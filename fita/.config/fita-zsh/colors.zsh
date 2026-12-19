# Optional Fita theme colors: prompt (fita.zsh) and fzf. Change colors here.
# ls colors are separate: ~/.config/dircolors/carmesim (dircolors format).
# Opening-art colors are separate: arte/cores.conf (next to this file).

# Prompt colors (hex).
FITA_C_USER='#f3dcc0'
FITA_C_DIR='#8ca6c4'
FITA_C_SYMBOL='#ff1e2e'
FITA_C_TEXT='#f0ece4'
FITA_C_MUTED='#7d8290'
FITA_C_DIM='#a3a8b3'

# fzf colors. Same palette, fzf syntax.
if command -v fd >/dev/null; then
  export FZF_DEFAULT_COMMAND='fd --type f --hidden --follow --exclude .git'
  export FZF_DEFAULT_OPTS="--color=fg:#f0ece4,bg:#070708,hl:#ff1e2e,fg+:#f0ece4,bg+:#15151a,hl+:#ff1e2e,info:#8ca6c4,prompt:#ff1e2e,pointer:#ff1e2e,marker:#8ca6c4,spinner:#ff1e2e,header:#7d8290"
  export FZF_CTRL_T_COMMAND="$FZF_DEFAULT_COMMAND"
  export FZF_ALT_C_COMMAND='fd --type d --hidden --follow --exclude .git'
fi
