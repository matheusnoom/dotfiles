# dotfiles

Personal terminal config: shell-agnostic core zsh, an optional "Fita"
theme package (prompt colors, fzf/`ls` colors, opening art), and VSCodium
settings. The core works on any machine; the `fita` package is opt-in.
This repo is independent of any graphical-shell repo: it does not require
Quickshell, Hyprland or any specific desktop environment to be installed.

## Requirements (Arch)

Core (zsh works without the optional ones):

```sh
sudo pacman -S zsh zsh-autosuggestions zsh-syntax-highlighting \
  fzf fd bat coreutils keychain stow
```

Optional, only for the `fita` package features that use them:

```sh
sudo pacman -S python-pillow noto-fonts   # opening art generator + serif font
                                             # (ttf-liberation also works as the font)
sudo pacman -S kitty                      # terminal art display
sudo pacman -S hyprland                   # start-hyprland from .zprofile
```

VSCodium itself (`codium`) is separate; its theme/icon extensions are listed
in `vscode/.config/VSCodium/User/extensions.txt` (see install steps below).

## Install

Run from the repo root. Simulate first; on conflict Stow stops — back up or
remove the conflicting files in `$HOME`, then run for real:

```sh
stow -n -v -t ~ zsh vscode   # dry run, changes nothing
stow -v -t ~ zsh vscode
chsh -s /usr/bin/zsh         # login shell; log out and back in afterwards
```

Optional Fita theme (prompt colors, fzf/`ls` colors, opening art).
`.zshrc` loads it only when present; skip this package to stay stock:

```sh
stow -n -v -t ~ fita         # dry run
stow -v -t ~ fita
```

Without `chsh`, a new login session keeps the old shell and never reads
`.zshenv`/`.zshrc`/`.zprofile`.

VSCodium extensions (theme `Min Dark`, icons `symbols`, font
`JetBrains Mono` — install the font package too):

```sh
while read -r ext; do codium --install-extension "$ext"; done \
  < vscode/.config/VSCodium/User/extensions.txt
```

## Tool credentials

This repo does not load API keys into the shell environment. Credentials
for tools such as OpenCode or its local proxies are managed by those tools
themselves (their own config, service env and refresh scripts, outside
this repo); shells here stay free of secrets.

## Colors — where to change each one

| What to change | File | Search term |
| --- | --- | --- |
| Prompt (`user@host`, directory, final symbol) and `fita` art | `fita/.config/fita-zsh/colors.zsh` (`FITA_C_*`) | variable name |
| fzf colors (highlight, prompt, background) | `fita/.config/fita-zsh/colors.zsh` (`FZF_DEFAULT_OPTS`) | `--color=` |
| `ls` colors (directories, links, executables, extensions) | `fita/.config/dircolors/carmesim` | class name, e.g. `DIR`, `LINK` (RGB codes `38;2;…`) |
| Opening art (text, accent, translation, meta, divider) | `fita/.config/fita-zsh/arte/cores.conf` | key name, e.g. `acento` |

All four live in the optional `fita` package; without it, zsh uses its
default prompt and colors.

The accent color repeats on purpose: each tool reads its own native file,
and there is no generator. Changing the accent means editing the hex in
each file above, plus wherever else you keep palettes (graphical shell,
compositor, terminal emulator) — those live outside this repo.

## Wallpaper

No wallpaper config lives in this repo. Wallpaper is managed by your
graphical environment, outside this repo. If your setup reads images from
`~/Pictures/wallpapers/`, keep them there — including a
`~/Pictures/wallpapers/wallpaper.png` fallback file if your shell expects
that exact name.

## Update / rollback

```sh
stow -R -v -t ~ zsh vscode fita   # update (removes stale links)
stow -D -v -t ~ fita              # remove only the Fita theme
stow -D -v -t ~ zsh vscode        # uninstall the core packages
```

Note: Stow folds `~/.config/zsh` and `~/.config/fita-zsh` into single links
to this repo. Files written through `~/.config/fita-zsh/arte/`
(regenerated crops, a replaced `avatar.jpg`) land inside this repo — that
is expected; review them before committing.
