# File Extension Counter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that scans a directory and reports how many files there are of each extension, with each type's share and total size — a quick way to see what a folder is really made of.

## Features

- Counts files by extension, recursively by default
- Shows each extension's share of files and its total size
- `--top N` to show only the most common extensions
- `--no-recursive` to scan only the top-level folder
- Files with no extension are grouped under `(no extension)`

## How to Run

```bash
python3 file_extension_counter.py /path/to/folder
python3 file_extension_counter.py /path/to/folder --top 5
python3 file_extension_counter.py /path/to/folder --no-recursive
```

## Example Output

```
Directory: /home/user/projects
Total files: 48  Total size: 2.4 MB

Extension             Files   Share       Size
---------------------------------------------
.py                      25   52.1%     1.1 MB
.md                      12   25.0%   128.0 KB
.txt                     11   22.9%     96.0 KB
```

## Author

**Shabd Vyas** — [github.com/shabdvyas](https://github.com/shabdvyas)
