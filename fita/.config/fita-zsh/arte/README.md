# Kitty art — layered avatar and text

```sh
# 1. Replace the avatar (the next terminal regenerates it automatically)
cp ~/path/to/photo.jpg ~/.config/fita-zsh/arte/avatar.jpg

# 2. Change one color ('#...' quoted, or the shell eats it as a comment)
python3 ~/.config/fita-zsh/arte/gerar.py --acento '#00e5ff'
# Colors live in cores.conf after this run.

# 3. Restore every default color (ignores cores.conf)
python3 ~/.config/fita-zsh/arte/gerar.py --reset
# Crimson accent default: --acento '#ff1e2e'
```

Requirements: `python-pillow` and a serif font (`noto-fonts` or
`ttf-liberation`). Without arguments the next Kitty terminal regenerates
missing or outdated assets automatically; a failure prints one short warning
and never blocks shell startup. `python3 gerar.py --help` lists all flags.
Colors: keys in `cores.conf` (`texto`, `acento`, `traducao`, `meta`,
`divisor`); defaults are in `gerar.py`. Font priority: Georgia, then Noto
Serif, then Liberation Serif.
