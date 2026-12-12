#!/usr/bin/env bash
# Sourced by the Bash installers only when results-to-docx is selected.

check_office_author_path() {
    local path="$OFFICE_AUTHOR_FILE"
    [[ ! -e "$path" || -f "$path" ]] || die "unsafe --office-author file"
    while [[ -n "$path" ]]; do
        # macOS maps these system paths into /private.
        if [[ "$OSTYPE" == darwin* && ( "$path" == /tmp || "$path" == /var ) ]]; then
            break
        fi
        [[ ! -L "$path" ]] || die "refusing a symlink in the --office-author file path"
        [[ "$path" == */* ]] || break
        path="${path%/*}"
    done
}

valid_local_office_author() {
    # Check bytes before any shell expansion can strip NULs or extra newlines.
    # Keep the identity out of shell variables, command arguments and logs.
    command -v python3 >/dev/null 2>&1 || return 1
    python3 -IS - "$OFFICE_AUTHOR_FILE" <<'PY'
import os
import stat
import sys
import unicodedata
from pathlib import Path

try:
    # Open each component relative to the previous descriptor. A link swapped
    # in between a path check and the read must not redirect the read.
    path = Path(sys.argv[1]).absolute()
    if sys.platform == "darwin" and str(path).startswith(("/tmp/", "/var/")):
        path = Path("/private") / path.relative_to("/")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(path.anchor, flags)
    for part in path.parts[1:-1]:
        child = os.open(part, flags, dir_fd=directory)
        os.close(directory)
        directory = child
    fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
    os.close(directory)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            sys.exit(1)
        # Up to 200 UTF-8 characters and one optional LF or CRLF.
        limit = 4 * 200 + 2
        raw = stream.read(limit + 1)
    if len(raw) > limit:
        sys.exit(1)
    if raw.endswith(b"\n"):
        raw = raw[:-2] if raw.endswith(b"\r\n") else raw[:-1]
    author = raw.decode("utf-8")
    if not 1 <= len(author.strip()) <= 200:
        sys.exit(1)
    if any(unicodedata.category(c) in {"Cc", "Zl", "Zp"} for c in author):
        sys.exit(1)
except (OSError, UnicodeError, AttributeError, NotImplementedError):
    sys.exit(1)
PY
}

require_office_author() {
    if [[ -z "$OFFICE_AUTHOR" ]]; then
        # Use this installer's previous manifest, never a pre-existing link,
        # another platform's manifest, or the proposed selection alone.
        [[ ! -L "$MANIFEST_PATH" && "$(manifest_kind_of "$MANIFEST_DATA" results-to-docx)" == skill &&
           "$(manifest_lookup_target "$MANIFEST_DATA" results-to-docx)" == "$SKILLS_REL/results-to-docx" ]] \
            || die "--office-author NAME is required when first installing results-to-docx"
        [[ ! -L "$OFFICE_AUTHOR_FILE" && -f "$OFFICE_AUTHOR_FILE" ]] && valid_local_office_author \
            || die "--office-author NAME is required because the local Office author is missing or invalid"
        return 0
    fi

    check_office_author_path
    [[ -n "${OFFICE_AUTHOR//[[:space:]]/}" ]] || die "--office-author NAME is required"
    [[ ! "$OFFICE_AUTHOR" =~ [[:cntrl:]] ]] || die "--office-author must not contain control characters"
    OFFICE_AUTHOR="$(printf '%s' "$OFFICE_AUTHOR" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')"
    [[ ${#OFFICE_AUTHOR} -le 200 ]] || die "--office-author must be 200 characters or fewer"
    WRITE_OFFICE_AUTHOR=true
    log "Office author: explicitly supplied (value not printed)"
}

write_office_author_config() {
    local config_dir tmp
    check_office_author_path
    config_dir="$(dirname "$OFFICE_AUTHOR_FILE")"
    mkdir -p "$config_dir"
    tmp="$(mktemp "$OFFICE_AUTHOR_FILE.tmp.XXXXXXXX")"
    (umask 077; printf '%s\n' "$OFFICE_AUTHOR" > "$tmp")
    mv -f "$tmp" "$OFFICE_AUTHOR_FILE"
    log "  ✓ configured user-local Office author"
}
