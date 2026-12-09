#!/usr/bin/env python3
"""File Extension Counter - count files by extension in a directory.

Usage:
    python3 file_extension_counter.py <directory> [--top N] [--recursive]
"""
import argparse
import os
import sys
from collections import Counter


def count_extensions(root, recursive=True):
    """Return (Counter of extensions, total files, total bytes)."""
    counts = Counter()
    sizes = Counter()
    total_files = 0
    total_bytes = 0
    if recursive:
        walker = os.walk(root)
        paths = (os.path.join(d, f) for d, _ds, fs in walker for f in fs)
    else:
        paths = (os.path.join(root, f) for f in os.listdir(root)
                 if os.path.isfile(os.path.join(root, f)))
    for path in paths:
        ext = os.path.splitext(path)[1].lower() or "(no extension)"
        counts[ext] += 1
        try:
            size = os.path.getsize(path)
        except OSError:
            size = 0
        sizes[ext] += size
        total_files += 1
        total_bytes += size
    return counts, sizes, total_files, total_bytes


def human_size(size):
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def main():
    parser = argparse.ArgumentParser(description="Count files by extension in a directory.")
    parser.add_argument("directory", help="Directory to scan")
    parser.add_argument("--top", type=int, default=0,
                        help="Show only the top N extensions (default: all)")
    parser.add_argument("--no-recursive", action="store_true",
                        help="Do not recurse into subdirectories")
    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print(f"Error: '{args.directory}' is not a directory.")
        return 1

    counts, sizes, total_files, total_bytes = count_extensions(
        args.directory, recursive=not args.no_recursive)

    print(f"Directory: {os.path.abspath(args.directory)}")
    print(f"Total files: {total_files}  Total size: {human_size(total_bytes)}")
    print(f"\n{'Extension':<18} {'Files':>6} {'Share':>7} {'Size':>10}")
    print("-" * 45)
    items = counts.most_common(args.top) if args.top else counts.most_common()
    for ext, count in items:
        share = (count / total_files * 100) if total_files else 0
        print(f"{ext:<18} {count:>6} {share:>6.1f}% {human_size(sizes[ext]):>10}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
