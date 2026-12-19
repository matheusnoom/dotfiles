_ZSH_AUTOSUGGESTIONS="/usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh"
_ZSH_SYNTAX="/usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh"
_FZF_KEYBINDINGS="/usr/share/fzf/key-bindings.zsh"
_FZF_COMPLETION="/usr/share/fzf/completion.zsh"

[[ -f "$_ZSH_AUTOSUGGESTIONS" ]] && source "$_ZSH_AUTOSUGGESTIONS"

[[ -f "$_FZF_KEYBINDINGS" ]] && source "$_FZF_KEYBINDINGS"
[[ -f "$_FZF_COMPLETION" ]] && source "$_FZF_COMPLETION"

# zsh-syntax-highlighting must be loaded last.
[[ -f "$_ZSH_SYNTAX" ]] && source "$_ZSH_SYNTAX"

# Up/down search history by typed prefix.
autoload -Uz up-line-or-beginning-search down-line-or-beginning-search
zle -N up-line-or-beginning-search
zle -N down-line-or-beginning-search
bindkey '^[[A' up-line-or-beginning-search
bindkey '^[[B' down-line-or-beginning-search

unset _ZSH_AUTOSUGGESTIONS _ZSH_SYNTAX _FZF_KEYBINDINGS _FZF_COMPLETION
