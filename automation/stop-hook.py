#!/usr/bin/env python3

"""
Codex Stop Hook — Engineering Evidence Preservation

Preserves a Codex execution transcript at the destination
configured by the project's .codex-log-target pointer.

Responsibilities:
    - Consume the Stop event payload.
    - Discover the project workspace.
    - Resolve the configured transcript destination.
    - Validate source and destination paths.
    - Preserve the transcript through staged replacement.
    - Report success or failure.

This script preserves cumulative session snapshots.
It does not segment transcripts by individual Request.

Requires Python 3.9 or later.
"""

import json
import os
import shutil
import sys
import tempfile

from pathlib import Path


WORKSPACE_MARKER = ".codex-agents"
LOG_TARGET_MARKER = ".codex-log-target"
LOG_FILENAME_SUFFIX = "_Log.jsonl"


class HookError(Exception):
    """An expected hook configuration or execution failure."""


def read_event():
    """Read and validate the hook event from standard input."""

    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError) as exc:
        raise HookError(
            f"Unable to read hook event: {exc}"
        ) from exc

    if not isinstance(event, dict):
        raise HookError("Hook event must be a JSON object.")

    return event


def find_workspace(cwd):
    """
    Locate the nearest ancestor containing the
    authoritative project workspace marker.
    """

    current = Path(cwd).expanduser().resolve()

    if not current.is_dir():
        raise HookError(
            f"Working directory does not exist: {current}"
        )

    for candidate in (current, *current.parents):
        marker = candidate / WORKSPACE_MARKER

        if marker.is_file():
            return candidate

    raise HookError(
        f"No {WORKSPACE_MARKER} found in workspace ancestors."
    )


def resolve_transcript(event):
    """Resolve the transcript supplied by the hook event."""

    raw_path = event.get("transcript_path")

    if not isinstance(raw_path, str) or not raw_path.strip():
        raise HookError(
            "Hook event does not contain a valid transcript_path."
        )

    path = Path(raw_path).expanduser()

    if not path.is_absolute():
        raise HookError(
            "Transcript path must be absolute."
        )

    transcript = path.resolve()

    if not transcript.is_file():
        raise HookError(
            f"Transcript does not exist: {transcript}"
        )

    return transcript


def resolve_log_target(workspace):
    """
    Resolve the configured destination relative to
    the discovered project workspace.

    Absolute paths and paths escaping the workspace
    are rejected.
    """

    marker = workspace / LOG_TARGET_MARKER

    if not marker.is_file():
        raise HookError(
            f"Log target marker not found: {marker}"
        )

    try:
        raw_target = marker.read_text(
            encoding="utf-8-sig"
        ).strip()
    except (OSError, UnicodeError) as exc:
        raise HookError(
            f"Unable to read log target marker: {exc}"
        ) from exc

    if not raw_target:
        raise HookError(
            "Log target marker is empty."
        )

    if len(raw_target.splitlines()) != 1:
        raise HookError(
            "Log target marker must contain one path."
        )

    relative_target = Path(raw_target)

    if relative_target.is_absolute():
        raise HookError(
            "Log target must be relative to the workspace."
        )

    if not relative_target.name.endswith(LOG_FILENAME_SUFFIX):
        raise HookError(
            f"Log target must end with {LOG_FILENAME_SUFFIX}."
        )

    destination = (
        workspace / relative_target
    ).resolve()

    if not destination.is_relative_to(workspace):
        raise HookError(
            "Log target resolves outside the project workspace."
        )

    if not destination.name.endswith(LOG_FILENAME_SUFFIX):
        raise HookError(
            "Resolved destination has an invalid filename."
        )

    if not destination.parent.is_dir():
        raise HookError(
            f"Destination directory does not exist: "
            f"{destination.parent}"
        )

    if destination.exists() and not destination.is_file():
        raise HookError(
            "Log destination is not a regular file."
        )

    return destination


def preserve_transcript(source, destination):
    """
    Copy the transcript to a temporary file in the
    destination directory, then replace the destination.

    Staging prevents an interrupted copy from directly
    truncating an existing preserved transcript.
    """

    if source == destination:
        raise HookError(
            "Transcript source and destination are identical."
        )

    if destination.exists() and source.samefile(destination):
        raise HookError(
            "Transcript source and destination refer to "
            "the same file."
        )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            prefix=".codex-transcript-",
            suffix=".tmp",
            dir=destination.parent,
            delete=False,
        ) as temporary_file:

            temporary_path = Path(temporary_file.name)

            with source.open("rb") as source_file:
                shutil.copyfileobj(
                    source_file,
                    temporary_file
                )

            temporary_file.flush()
            os.fsync(temporary_file.fileno())

        # Replace only after the copy completes.
        os.replace(
            temporary_path,
            destination
        )

        temporary_path = None

    except OSError as exc:
        raise HookError(
            f"Unable to preserve transcript: {exc}"
        ) from exc

    finally:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass


def main():
    """Process the Stop event."""

    try:
        event = read_event()

        # Ignore events outside this hook's responsibility.
        if event.get("hook_event_name") != "Stop":
            print("{}")
            return 0

        cwd = event.get("cwd")

        if not isinstance(cwd, str) or not cwd.strip():
            raise HookError(
                "Hook event does not contain a valid cwd."
            )

        workspace = find_workspace(cwd)

        transcript = resolve_transcript(event)

        destination = resolve_log_target(workspace)

        preserve_transcript(
            transcript,
            destination
        )

        # Diagnostics belong on stderr.
        print(
            f"Engineering transcript preserved: {destination}",
            file=sys.stderr
        )

        # Return a minimal successful hook response.
        print("{}")

        return 0

    except (HookError, OSError, ValueError, RuntimeError) as exc:
        print(
            f"Engineering transcript preservation failed: {exc}",
            file=sys.stderr
        )

        return 1


if __name__ == "__main__":
    sys.exit(main())
