#!/usr/bin/env python3
"""Entry point for the news-image-20261125 bounty (b125-numbers).

What this script does
---------------------
It copies the pre-rendered front page ``entry.png`` that ships in this
repository into the grader's output directory. That is the whole job.

Why the work is split this way
------------------------------
The bounty grader runs entries in a standard-library-only environment:
no third-party packages are installed there, so nothing here may import
Pillow, numpy, requests, or any other external library. The front page
itself is rendered at build time by ``gen.py`` (which does use Pillow,
on the builder machine, where Pillow is available) and the finished
``entry.png`` is committed to this repository next to this script.

This script therefore only needs the standard library -- ``os`` for
paths and environment handling, ``shutil`` for the copy, ``hashlib``
for the integrity check, and ``sys`` for a clean failure exit -- and
it works no matter which directory the grader invokes it from, because
every path is resolved relative to this file, never relative to the
current working directory.

Output location
---------------
The destination is ``os.path.join(os.environ.get(
'MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')``. When the grader sets
``MAKEFUN_OUTPUT_DIR`` the image lands exactly there; when the
variable is absent (for example a local smoke run) the image lands in
an ``out`` directory next to this repository. The destination folder
is created when it does not already exist, so the copy never fails
just because the grader handed us a fresh, empty output directory.

Integrity check
---------------
Before copying, the script verifies that ``entry.png`` exists next
to it and is a real PNG file by reading its eight-byte magic header
(``89 50 4E 47 0D 0A 1A 0A``). After copying, it compares the SHA-256
digest of the source and the destination byte for byte, and refuses
to report success unless the two digests match exactly. A truncated
or corrupted copy can therefore never pass silently.

Failure behaviour
-----------------
Every expected failure -- missing source file, a source file that is
not a PNG, an unreadable destination directory, or a digest mismatch
after the copy -- prints a short ``error: ...`` line to stderr and
exits with a non-zero status code. There are no silent fallbacks and
no writes anywhere except the single destination file.

Notes for reviewers
-------------------
* Only ``hashlib``, ``os``, ``shutil`` and ``sys`` are imported.
* The image is 1024x1024 pixels and under 1 MiB, as the bounty
  requires. The script never resizes or re-encodes it.
* All copy work happens through ``shutil.copyfile`` in binary mode,
  so the bytes that reach the grader are exactly the bytes that
  were committed to this repository.
"""
import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def source_path():
    """Absolute path of the entry image shipped in this repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_path():
    """Absolute path of the destination file in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not os.path.isabs(out_dir):
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, out_dir)
    return os.path.join(out_dir, SOURCE_NAME)


def sha256_of(path):
    """SHA-256 hex digest of a file, read in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: %s" % message, file=sys.stderr)
    return 1


def main():
    """Copy entry.png to the output directory and verify the copy."""
    src = source_path()
    if not os.path.isfile(src):
        return fail("source image not found: %s" % src)
    with open(src, "rb") as handle:
        header = handle.read(len(PNG_MAGIC))
    if header != PNG_MAGIC:
        return fail("source file is not a PNG image: %s" % src)
    dst = output_path()
    out_dir = os.path.dirname(dst)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %s: %s" % (out_dir, exc))
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        return fail("copy failed from %s to %s: %s" % (src, dst, exc))
    if not os.path.isfile(dst):
        return fail("destination file missing after copy: %s" % dst)
    if sha256_of(src) != sha256_of(dst):
        return fail("digest mismatch after copy")
    print("copied %s -> %s" % (src, dst))
    print("sha256: %s" % sha256_of(dst))
    print("bytes: %d" % os.path.getsize(dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
