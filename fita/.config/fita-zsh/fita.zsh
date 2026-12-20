# Prompt. Part of the optional Fita theme.
# Colors come from colors.zsh, which the loader in .zshrc sources first.

# Host shown in the prompt. "%m" = real short hostname (default).
# Set FITA_HOST_LABEL=sec9 before sourcing to force a fixed label.
FITA_HOST_LABEL=${FITA_HOST_LABEL:-%m}

PS1="%F{$FITA_C_USER}%n@${FITA_HOST_LABEL}%f %F{$FITA_C_DIR}%~%f %F{$FITA_C_SYMBOL}\$%f "
