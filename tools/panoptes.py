"""Regenerate snippet blocks on change and run `hugo server`.

    python tools/panoptes.py [--fresh] [hugo server arguments...]

The site opens in the default browser once the server is up.

Snippet sources (tools/hugo_preprocessor.toml) and content/**/*.md are polled;
a changed source regenerates only the pages including it, a changed page is
regenerated alone. Run results are stored in tools/.run_cache.json, so an
unchanged example is not compiled again, even after a restart. --fresh
ignores the stored results and runs every example again.

The ARGOS section of chapters 1-11 (tools/argos_sections.py) is regenerated at
start and whenever its inputs change: tools/argos_chapters.json, the
ARGOS-Profs catalogue, or origin/main of the ARGOS clone (after 'git fetch').
Missing ARGOS clones only skip this step.
"""
import shutil
import subprocess
import sys
import time
from pathlib import Path

import argos_sections
import hugo_preprocessor as hp

POLL_SECONDS = 0.5
SETTLE_SECONDS = 0.3
SOURCE_EXTENSIONS = (".c", ".h", ".cpp")


def log(message):
    print(f"[panoptes] {message}", flush=True)


def snapshot(source_roots, content_root):
    files = {}
    for root in source_roots:
        for path in root.rglob("*"):
            if path.is_file() and path.suffix.lower() in SOURCE_EXTENSIONS:
                files[path] = path.stat().st_mtime_ns
    for path in content_root.rglob("*.md"):
        files[path] = path.stat().st_mtime_ns
    return files


def changed_paths(before, after):
    return {path for path in before.keys() | after.keys() if before.get(path) != after.get(path)}


def settled_snapshot(source_roots, content_root, current):
    """Wait until no file has changed for SETTLE_SECONDS (editors write in bursts)."""
    while True:
        time.sleep(SETTLE_SECONDS)
        again = snapshot(source_roots, content_root)
        if again == current:
            return current
        current = again


def regenerate(repo_root, content_root, run_cache, changed=None):
    """Regenerate the pages affected by `changed` (every page when None)."""
    try:
        includes, snippets, snippet_files, invalid = hp.scan_and_load(repo_root, content_root, strict=False)
    except Exception as e:
        log(f"error: {e}")
        return []

    if changed is None:
        affected = list(dict.fromkeys(inc["md_file"] for inc in includes))
    else:
        changed_sources = {path.name for path in changed if path.suffix.lower() in SOURCE_EXTENSIONS}
        affected = list(dict.fromkeys(
            inc["md_file"] for inc in includes
            if inc["md_file"] in changed or inc["source_file"] in changed_sources
        ))

    written = []
    for md in affected:
        if md in invalid:
            continue
        try:
            if hp.replace_includes_in_markdown(md, snippets, snippet_files, run_cache):
                written.append(md)
                log(f"updated {md.relative_to(repo_root)}")
        except Exception as e:
            log(f"error: {md.relative_to(repo_root)}: {e}")
    run_cache.save()
    return written


def argos_snapshot():
    """mtimes of the ARGOS inputs (None when a file is missing)."""
    snap = {}
    for path in argos_sections.watched_paths():
        try:
            snap[path] = path.stat().st_mtime_ns
        except OSError:
            snap[path] = None
    return snap


def regenerate_argos(repo_root):
    """Rewrite the ARGOS section of the chapters; return the pages written."""
    try:
        written = argos_sections.update(log=lambda _: None)
    except argos_sections.ArgosError as e:
        log(f"ARGOS: skipped ({e})")
        return []
    for md in written:
        log(f"updated {md.relative_to(repo_root)} (ARGOS)")
    return written


def main():
    hugo = shutil.which("hugo")
    if hugo is None:
        log("hugo not found in PATH")
        return 1

    repo_root, content_root = hp.repo_paths()
    source_roots = hp.configured_snippet_paths(repo_root)
    hugo_arguments = [argument for argument in sys.argv[1:] if argument != "--fresh"]
    fresh = len(hugo_arguments) != len(sys.argv[1:])
    run_cache = hp.RunCache(hp.run_cache_path(repo_root), fresh=fresh)

    log("initial pass")
    regenerate(repo_root, content_root, run_cache)
    regenerate_argos(repo_root)
    baseline = snapshot(source_roots, content_root)
    argos_baseline = argos_snapshot()
    for root in source_roots:
        log(f"watching {root}")
    log(f"watching {content_root}")
    log("watching ARGOS inputs")

    server = subprocess.Popen([hugo, "server", "--openBrowser", *hugo_arguments], cwd=repo_root)
    try:
        while server.poll() is None:
            time.sleep(POLL_SECONDS)

            argos_current = argos_snapshot()
            if argos_current != argos_baseline:
                time.sleep(SETTLE_SECONDS)
                argos_current = argos_snapshot()
                log("changed ARGOS inputs")
                for md in regenerate_argos(repo_root):
                    baseline[md] = md.stat().st_mtime_ns
                argos_baseline = argos_current

            current = snapshot(source_roots, content_root)
            changed = changed_paths(baseline, current)
            if not changed:
                continue

            current = settled_snapshot(source_roots, content_root, current)
            changed = changed_paths(baseline, current)
            for path in sorted(changed):
                log(f"changed {path.name}")

            written = regenerate(repo_root, content_root, run_cache, changed)
            baseline = current
            for md in written:
                baseline[md] = md.stat().st_mtime_ns
    except KeyboardInterrupt:
        pass
    finally:
        if server.poll() is None:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
    return server.returncode or 0


if __name__ == "__main__":
    raise SystemExit(main())
