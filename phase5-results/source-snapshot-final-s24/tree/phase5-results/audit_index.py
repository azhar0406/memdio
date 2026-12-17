#!/usr/bin/env python3
"""
Phase 5 INDEX.md audit script.
Lists:
- Files listed in INDEX.md but missing on disk
- Files present on disk but not listed in INDEX.md
- Stale files marked in INDEX.md but still present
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
    # Look for patterns like: `c1-goldens-check.txt` or `c4-codec-matrix-*.txt`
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
    print("Phase 5 INDEX.md Audit")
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

    # Summary
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Files listed in INDEX.md: {len(listed_files)}")
    print(f"Files on disk: {len(actual_files)}")
    print(f"Missing files: {len(missing_files)}")
    print(f"Unlisted files: {len(unlisted_files)}")
    print(f"Stale files still present: {len(stale_files)}")
    print()

    # Check for common patterns
    print("4. COMMON PATTERNS DETECTED")
    print("-" * 80)

    # Check for matrix files not generated
    matrix_files = [f for f in listed_files if '-USE_RUST' in f and '-py3' in f and '-{os}' in f]
    if matrix_files:
        print(f"  Matrix files expected but missing: {len(matrix_files)}")
        for f in sorted(matrix_files):
            print(f"    - {f}")

    # Check for OS-specific files
    os_files = [f for f in listed_files if f.endswith('.txt') and 'ubuntu' in f and 'macos' not in f]
    if os_files:
        print(f"  OS-specific files: {len(os_files)}")
        for f in sorted(os_files):
            print(f"    - {f}")

if __name__ == "__main__":
    main()
