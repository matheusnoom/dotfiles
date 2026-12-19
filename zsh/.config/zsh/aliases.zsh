alias reload='exec zsh'

alias ls='ls --color=auto'
alias grep='grep --color=auto'

if command -v bat >/dev/null; then
  alias cat='bat --paging=never --style=plain'
fi

if command -v fzf >/dev/null; then
  if command -v fd >/dev/null && command -v bat >/dev/null; then
    alias ff='fd --type f --hidden --exclude .git | fzf --preview "bat --style=numbers --color=always {}"'
  fi
  if command -v bat >/dev/null; then
    alias ffa='fzf --preview "bat --style=numbers --color=always {}"'
  fi
fi

alias ga='git add'
alias gp='git push'
alias gl='git pull'

alias psg='ps aux | grep -v grep | grep'
