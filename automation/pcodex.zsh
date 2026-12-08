#!/usr/bin/env zsh

# Project-aware Codex launcher.
#
# Source this file from ~/.zshrc.
#
# Run pcodex from the root of a Build Specs workspace
# containing a .codex-source pointer file.
#
# The pointer must contain the absolute path to the
# associated application source repository.
#
# Codex retains the Build Specs workspace as its
# working directory and receives the source repository
# as an additional writable directory.

pcodex() {
    local pointer=".codex-source"
    local source_dir

    # Confirm that the Codex CLI is available.
    if ! command -v codex >/dev/null 2>&1; then
        printf '%s\n' \
            "Error: Codex CLI is not available in PATH." >&2
        return 1
    fi

    # Confirm that the source pointer exists.
    if [[ ! -f "$pointer" ]]; then
        printf '%s\n' \
            "Error: .codex-source was not found." \
            "Run pcodex from the Build Specs workspace root." >&2
        return 1
    fi

    if [[ ! -r "$pointer" ]]; then
        printf '%s\n' \
            "Error: .codex-source is not readable." >&2
        return 1
    fi

    # Read the first line of the pointer.
    # Remove a trailing carriage return to support
    # pointer files created on Windows.
    IFS= read -r source_dir < "$pointer"
    source_dir="${source_dir%$'\r'}"

    # Reject empty or whitespace-only configuration.
    if [[ -z "${source_dir//[[:space:]]/}" ]]; then
        printf '%s\n' \
            "Error: .codex-source is empty." >&2
        return 1
    fi

    # Require an explicit absolute path.
    if [[ "$source_dir" != /* ]]; then
        printf '%s\n' \
            "Error: .codex-source must contain an absolute path." >&2
        return 1
    fi

    # Confirm that the configured source directory exists.
    if [[ ! -d "$source_dir" ]]; then
        printf 'Error: Source directory does not exist:\n%s\n' \
            "$source_dir" >&2
        return 1
    fi

    # Resolve the physical directory path.
    # Command substitution preserves the caller's
    # current working directory.
    source_dir="$(
        cd -- "$source_dir" && pwd -P
    )" || {
        printf '%s\n' \
            "Error: Unable to resolve the source directory." >&2
        return 1
    }

    # Display the resolved engineering boundaries.
    printf '\n'
    printf 'Project-aware Codex launcher\n'
    printf '%s\n' '----------------------------'
    printf 'Workspace : %s\n' "$PWD"
    printf 'Source    : %s\n' "$source_dir"
    printf 'Sandbox   : workspace-write\n'
    printf '\n'

    # Launch Codex without changing the working directory.
    # The application source repository is registered
    # as an additional writable directory.
    command codex \
        --sandbox workspace-write \
        --add-dir "$source_dir"
}
