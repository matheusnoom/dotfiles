# zsh

Minimal, functional zsh configuration. This file is the core `zsh` package
of this dotfiles repo; it is shell-agnostic (no dependency on any graphical
shell). The Fita theme — prompt colors, fzf/`ls` colors, opening
art — lives in the separate optional `fita` package; see the top-level
README.

## Structure

| File | Role |
|---|---|
| `.zshenv` | Sets `ZDOTDIR` and moves the rest of the config to `~/.config/zsh`. Must stay in `$HOME`. |
| `.config/zsh/.zshrc` | History, `PATH`, `compinit`, load order, and the optional Fita loader block. |
| `.config/zsh/.zprofile` | After TTY1 login, starts Hyprland with `start-hyprland` (only if installed). |
| `.config/zsh/env.zsh` | `EDITOR`, `VISUAL`, optional local secrets file. |
| `.config/zsh/aliases.zsh` | Aliases for `ls`, `grep`, `bat`, `fzf`, git (`ga`/`gp`/`gl`) and processes. |
| `.config/zsh/keychain.zsh` | Loads the SSH agent with `keychain`. |
| `.config/zsh/plugins.zsh` | `zsh-autosuggestions`, `fzf` and `zsh-syntax-highlighting` (last plugin). |

Load order in `.zshrc`: `env.zsh` → `aliases.zsh` → `keychain.zsh` →
`plugins.zsh` → optional Fita block (`~/.config/fita-zsh/`, only when the
`fita` package is stowed).

## Packages

Required for the core config:

```bash
sudo pacman -S --needed \
  zsh zsh-completions zsh-autosuggestions zsh-syntax-highlighting \
  fzf fd bat keychain stow
```

Optional, per feature:

| Package | Use |
|---|---|
| `vim` | Default `EDITOR`/`VISUAL` set in `env.zsh`. |
| `hyprland` | Provides `start-hyprland` for `.zprofile`. |
| `python-pillow`, `noto-fonts` (or `ttf-liberation`), `kitty` | Only used by the optional `fita` package (opening art). |

> `zsh-completions` installs into `/usr/share/zsh/site-functions`, which is already part of the default `fpath`. No `fpath` setup is needed.

## Installation

From the dotfiles repo root, wherever you cloned it:

```bash
stow -n -v -t ~ zsh   # dry run; back up conflicting $HOME files first
stow -v -t ~ zsh
chsh -s /usr/bin/zsh  # once, so new logins use zsh; then log out/in
exec zsh              # or open a new terminal
```

Optional Fita theme:

```bash
stow -v -t ~ fita
```

Check:

```bash
echo "$ZDOTDIR"   # ~/.config/zsh
echo "$EDITOR"    # vim
command -v fzf fd bat keychain
```

## Hyprland session

`.zprofile` runs `start-hyprland` only after TTY1 login, with no previous
graphical session and no autologin, and only when the command exists. SSH
and other TTYs remain text. To start manually, run `start-hyprland` on TTY1.

When `greetd` is enabled, the graphical login screen is configured outside
this repo (display-manager setup). `.zprofile` still covers the text
recovery login on TTY2.

## What is included

- Shared history, without duplicates, with `HIST_IGNORE_SPACE` and `HIST_VERIFY`.
- `PATH` without duplicates (`typeset -U path PATH`).
- Case-insensitive completion with selection menu.
- `↑`/`↓` search history by the typed prefix.
- `Ctrl+R` (history), `Ctrl+T` (files) and `Alt+C` (directories) via `fzf`.
- Aliases `ff` (fd + fzf + preview), `ffa` (fzf + preview), `ga`/`gp`/`gl` (git), `psg`.
- `cat` uses `bat` with `--style=plain`.
- `reload` reloads the shell with `exec zsh`.
- `keychain` loads `~/.ssh/id_ed25519`.
- Tool credentials (API keys etc.) are not loaded into the shell; each
  tool manages its own (see the top-level README).

## Out of scope

- No general framework (oh-my-zsh etc.).
- No Fita theme in the core package; install the `fita` package for it.

## Customization

| What | File |
|---|---|
| Editor | `env.zsh` (`EDITOR`/`VISUAL`) |
| Aliases | `aliases.zsh` |
| SSH key | `keychain.zsh` |
| Plugins | `plugins.zsh` (keep `zsh-syntax-highlighting` last) |
| Fita theme (optional) | `fita` package: prompt/fzf colors, `ls` colors, opening art |

## Rollback

```bash
stow -D -v -t ~ fita zsh
```

## Troubleshooting

Check the symlinks:

```bash
ls -l ~/.zshenv ~/.config/zsh
```

Test loading:

```bash
zsh -i -c 'echo ok'
```

If `keychain` does not load, check the key:

```bash
ls ~/.ssh/id_ed25519
```
