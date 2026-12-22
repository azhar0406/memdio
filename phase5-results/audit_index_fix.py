#!/usr/bin/env python3
"""
Phase 5 INDEX.md audit fix plan.
Lists:
- Files listed in INDEX.md but missing on disk
- Files present on disk but not listed in INDEX.md
- Stale files marked in INDEX.md but still present
- New files since the audit
"""

import os
import re
from pathlib import Path

PHASE5_RESULTS = Path("/home/node/work/memdio/phase5-results")
INDEX_PATH = PHASE5_RESULTS / "INDEX.md"

def read_index():
    """Read INDEX.md and extract all listed files."""
    if not INDEX_PATH.exists():
        print(f"ERROR: INDEX.md not found at {INDEX_PATH}")
        return set()

    with open(INDEX_PATH, 'r') as f:
        content = f.read()

    # Extract all file paths mentioned in the INDEX
    listed_files = set()

    # Pattern 1: simple filenames like c1-goldens-check.txt
    simple_pattern = r'`([a-z][a-z0-9_-]+\.txt)`'
    for match in re.finditer(simple_pattern, content):
        listed_files.add(match.group(1))

    # Pattern 2: glob patterns like c4-codec-matrix-*.txt
    glob_pattern = r'`([a-z][a-z0-9_-]+-[^`]+\.txt)`'
    for match in re.finditer(glob_pattern, content):
        listed_files.add(match.group(1))

    # Pattern 3: .json files
    json_pattern = r'`([a-z][a-z0-9_-]+\.json)`'
    for match in re.finditer(json_pattern, content):
        listed_files.add(match.group(1))

    # Pattern 4: .md files
    md_pattern = r'`([a-z][a-z0-9_-]+\.md)`'
    for match in re.finditer(md_pattern, content):
        listed_files.add(match.group(1))

    # Pattern 5: directories (ending with /)
    dir_pattern = r'`([a-z][a-z0-9_-]+)/`'
    for match in re.finditer(dir_pattern, content):
        listed_files.add(match.group(1) + '/')

    return listed_files

def get_actual_files():
    """Get all files and directories actually on disk."""
    actual_files = set()

    for entry in PHASE5_RESULTS.iterdir():
        if entry.is_file():
            actual_files.add(entry.name)
        elif entry.is_dir():
            actual_files.add(entry.name + '/')

    return actual_files

def main():
    print("=" * 80)
    print("Phase 5 INDEX.md Audit Fix Plan (s24)")
    print("=" * 80)
    print()

    listed_files = read_index()
    actual_files = get_actual_files()

    # Find missing files (listed but not present)
    missing_files = listed_files - actual_files

    # Find unlisted files (present but not listed)
    unlisted_files = actual_files - listed_files

    # Find stale files (listed as stale but still present)
    stale_files = set()
    for fname in actual_files:
        if fname.endswith('.txt') and fname.startswith('c12-raw-'):
            stale_files.add(fname)

    # Find new files (present but not in INDEX.md listing)
    new_files = unlisted_files - set(['INDEX.md', 'audit_index.py', 'local-evidence.md'])

    # Sort and display results
    print("1. FILES LISTED IN INDEX.MD BUT MISSING ON DISK")
    print("-" * 80)
    if missing_files:
        for fname in sorted(missing_files):
            print(f"  ❌ {fname}")
    else:
        print("  ✓ None")
    print()

    print("2. FILES PRESENT ON DISK BUT NOT LISTED IN INDEX.MD")
    print("-" * 80)
    if unlisted_files:
        for fname in sorted(unlisted_files):
            print(f"  ⚠ {fname}")
    else:
        print("  ✓ None")
    print()

    print("3. STALE FILES MARKED IN INDEX.MD BUT STILL PRESENT")
    print("-" * 80)
    if stale_files:
        for fname in sorted(stale_files):
            print(f"  🗑 {fname}")
    else:
        print("  ✓ None")
    print()

    print("4. NEW FILES SINCE AUDIT (present but not in INDEX.md listing)")
    print("-" * 80)
    if new_files:
        for fname in sorted(new_files):
            print(f"  🆕 {fname}")
    else:
        print("  ✓ None")
    print()

    # Summary
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Files listed in INDEX.md: {len(listed_files)}")
    print(f"Files on disk: {len(actual_files)}")
    print(f"Missing files: {len(missing_files)}")
    print(f"Unlisted files: {len(unlisted_files)}")
    print(f"Stale files still present: {len(stale_files)}")
    print(f"New files since audit: {len(new_files)}")
    print()

    # Check for common patterns
    print("5. COMMON PATTERNS DETECTED")
    print("-" * 80)

    # Check for s24 files
    s24_files = [f for f in actual_files if 's24' in f and f.endswith('.txt')]
    if s24_files:
        print(f"  s24 files on disk: {len(s24_files)}")
        for f in sorted(s24_files):
            print(f"    - {f}")

    # Check for final-s24 files
    final_files = [f for f in actual_files if 'final-s24' in f and f.endswith('.txt')]
    if final_files:
        print(f"  final-s24 files on disk: {len(final_files)}")
        for f in sorted(final_files):
            print(f"    - {f}")

    # Check for fix toolchain files
    fix_files = [f for f in actual_files if 'fix' in f and f.endswith('.txt')]
    if fix_files:
        print(f"  fix-* files on disk: {len(fix_files)}")
        for f in sorted(fix_files):
            print(f"    - {f}")

if __name__ == "__main__":
    main()
