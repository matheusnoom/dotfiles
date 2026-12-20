# dotfiles

Personal terminal config: core `zsh`, VSCodium settings, and an
optional `fita` theme package (prompt/fzf/`ls` colors, opening art).
The core works without `fita`.

## Requirements (Arch)

```sh
sudo pacman -S zsh zsh-completions zsh-autosuggestions \
  zsh-syntax-highlighting fzf fd bat keychain stow
```

## Install

```sh
stow -n -v -t ~ zsh vscode   # dry run first
stow -v -t ~ zsh vscode
```

Optional `fita` theme:

```sh
stow -v -t ~ fita
```

VSCodium extensions:

```sh
while read -r ext; do codium --install-extension "$ext"; done \
  < vscode/.config/VSCodium/User/extensions.txt
```

## Update / rollback

```sh
stow -R -t ~ zsh vscode fita   # re-link
stow -D -t ~ zsh vscode fita   # remove
```
