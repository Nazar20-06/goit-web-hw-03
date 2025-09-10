#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import concurrent.futures as cf
import os
import shutil
from pathlib import Path

def safe_makedirs(path: Path):
    path.mkdir(parents=True, exist_ok=True)

def compute_target(dest_root: Path, file_path: Path) -> Path:
    ext = file_path.suffix[1:].lower() if file_path.suffix else "noext"
    return dest_root / ext / file_path.name

def copy_file(src: Path, dest_root: Path):
    try:
        target = compute_target(dest_root, src)
        safe_makedirs(target.parent)
        shutil.copy2(src, target)
    except Exception as e:
        print(f"Помилка копіювання {src}: {e}")

def walk_directory(dir_path: Path, dest_root: Path, copy_pool: cf.ThreadPoolExecutor):
    try:
        with os.scandir(dir_path) as it:
            for entry in it:
                if entry.is_dir(follow_symlinks=False):
                    walk_directory(Path(entry.path), dest_root, copy_pool)
                elif entry.is_file(follow_symlinks=False):
                    copy_pool.submit(copy_file, Path(entry.path), dest_root)
    except Exception as e:
        print(f"Помилка сканування {dir_path}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Сортування файлів за розширеннями (багатопотоково)")
    parser.add_argument("src", type=Path, help="Шлях до директорії-джерела")
    parser.add_argument("dest", type=Path, nargs="?", default=Path("dist"), help='Шлях до директорії-цілі (дефолт: "dist")')
    args = parser.parse_args()

    src = args.src.resolve()
    dest = args.dest.resolve()

    if not src.exists() or not src.is_dir():
        print(f'Джерело "{src}" не існує або це не директорія.')
        return

    safe_makedirs(dest)

    with cf.ThreadPoolExecutor(max_workers=8) as copy_pool:
        walk_directory(src, dest, copy_pool)

if __name__ == "__main__":
    main()
