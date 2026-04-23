#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$HOME/.claude/skills/legibility-reviewer"
COMMANDS_DIR="$HOME/.claude/commands"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Installing legibility-reviewer skill..."

# If we're already in the target location, skip the copy
if [ "$SCRIPT_DIR" = "$SKILL_DIR" ]; then
    echo "Already installed at $SKILL_DIR — updating in place."
else
    # Preserve existing personal data before copying
    for dir in feedback examples; do
        if [ -d "$SKILL_DIR/$dir" ]; then
            echo "Preserving existing $dir/..."
            cp -r "$SKILL_DIR/$dir" "/tmp/_lr_backup_$dir"
        fi
    done
    if [ -f "$SKILL_DIR/log.md" ]; then
        echo "Preserving existing log.md..."
        cp "$SKILL_DIR/log.md" "/tmp/_lr_backup_log.md"
    fi

    # Copy repo to skill directory
    mkdir -p "$SKILL_DIR"
    cp -r "$SCRIPT_DIR"/* "$SKILL_DIR/"
    cp "$SCRIPT_DIR"/.gitignore "$SKILL_DIR/" 2>/dev/null || true

    # Restore preserved personal data
    for dir in feedback examples; do
        if [ -d "/tmp/_lr_backup_$dir" ]; then
            echo "Restoring $dir/..."
            rm -rf "$SKILL_DIR/$dir"
            mv "/tmp/_lr_backup_$dir" "$SKILL_DIR/$dir"
        fi
    done
    if [ -f "/tmp/_lr_backup_log.md" ]; then
        echo "Restoring log.md..."
        mv "/tmp/_lr_backup_log.md" "$SKILL_DIR/log.md"
    fi
fi

# Ensure personal directories exist
mkdir -p "$SKILL_DIR/feedback"
mkdir -p "$SKILL_DIR/examples"

# Install /personalize as a global command
mkdir -p "$COMMANDS_DIR"
cp "$SKILL_DIR/commands/personalize.md" "$COMMANDS_DIR/personalize.md"
echo "Installed /personalize command to $COMMANDS_DIR/personalize.md"

echo ""
echo "Installation complete!"
echo ""
echo "  /review        — available as a skill from $SKILL_DIR/SKILL.md"
echo "  /personalize   — available as a global command from $COMMANDS_DIR/personalize.md"
echo ""
echo "Both commands work from any directory. To personalize the reviewer"
echo "with your feedback, run:  /personalize <google_drive_folder_url>"
