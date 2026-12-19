# History
HISTFILE="$HOME/.zsh_history"
HISTSIZE=10000
SAVEHIST=10000
setopt HIST_IGNORE_ALL_DUPS
setopt HIST_IGNORE_SPACE
setopt HIST_VERIFY
setopt SHARE_HISTORY
setopt HIST_REDUCE_BLANKS

# PATH without duplicates
typeset -U path PATH
path=(
  "$HOME/.local/bin"
  "$HOME/bin"
  $path
)

# Environment variables
source "$ZDOTDIR/env.zsh"

# Completion
autoload -Uz compinit && compinit -d "$HOME/.zcompdump"
zstyle ':completion:*' matcher-list 'm:{a-zA-Z}={A-Za-z}' 'r:|=*' 'l:|=* r:|=*'
zstyle ':completion:*' menu select

# Aliases and SSH agent
source "$ZDOTDIR/aliases.zsh"
source "$ZDOTDIR/keychain.zsh"

# Plugins (zsh-syntax-highlighting must be last)
source "$ZDOTDIR/plugins.zsh"

# Optional "Fita" theme: prompt colors, fzf/ls colors and opening art.
# Present only when the `fita` stow package is installed. The core zsh
# config above works without it; see the top-level README.
if [[ -f "$HOME/.config/fita-zsh/colors.zsh" ]]; then
  source "$HOME/.config/fita-zsh/colors.zsh"
  command -v dircolors >/dev/null 2>&1 && eval "$(dircolors -b "$HOME/.config/dircolors/carmesim")"
  [[ -f "$HOME/.config/fita-zsh/arte.zsh" ]] && source "$HOME/.config/fita-zsh/arte.zsh"
  [[ -f "$HOME/.config/fita-zsh/fita.zsh" ]] && source "$HOME/.config/fita-zsh/fita.zsh"
fi
