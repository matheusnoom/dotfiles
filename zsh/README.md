# zsh

Core `zsh` config of this dotfiles repo. The `fita` theme package is
optional and separate; the core works without it.

## Structure

| File | Role |
|---|---|
| `.zshenv` | Sets `ZDOTDIR`; must stay in `$HOME`. |
| `.config/zsh/.zshrc` | History, `PATH`, `compinit`, load order. |
| `.config/zsh/.zprofile` | Login shell settings. |
| `.config/zsh/env.zsh` | `EDITOR`, `VISUAL`, optional local secrets file. |
| `.config/zsh/aliases.zsh` | Aliases for `ls`, `grep`, `bat`, `fzf`, git and processes. |
| `.config/zsh/keychain.zsh` | Loads the SSH agent with `keychain`. |
| `.config/zsh/plugins.zsh` | `zsh-autosuggestions`, `fzf`, `zsh-syntax-highlighting` (last). |

Load order in `.zshrc`: `env.zsh` → `aliases.zsh` → `keychain.zsh` →
`plugins.zsh` → optional `fita` block (only when stowed).

## Install

```sh
stow -n -v -t ~ zsh   # dry run first
stow -v -t ~ zsh
```

Optional `fita` theme:

```sh
stow -v -t ~ fita
```
