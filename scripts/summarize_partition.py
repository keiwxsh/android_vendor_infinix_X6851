#!/usr/bin/env python3
import fnmatch
import hashlib
import os
import pathlib
import stat
import sys

root = pathlib.Path(sys.argv[1])
part = sys.argv[2]
out = pathlib.Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)

CONFIG_GLOBS = [
    'build.prop',
    '**/build.prop',
    'default.prop',
    '**/default.prop',
    'etc/vintf/**',
    '**/vintf/**',
    'etc/init/**',
    '**/init/*.rc',
    '**/init/hw/*.rc',
    'etc/selinux/**',
    '**/selinux/**',
    'etc/fstab*',
    '**/fstab*',
    'etc/public.libraries.txt',
    '**/public.libraries*.txt',
    'etc/group',
    'etc/passwd',
    '**/group',
    '**/passwd',
    'etc/ueventd.rc',
    '**/ueventd.rc',
    'etc/media_codecs*.xml',
    'etc/audio*.xml',
    'etc/mixer*.xml',
    'etc/*manifest*.xml',
    'etc/*compatibility_matrix*.xml',
    'etc/task_profiles.json',
    'etc/ld.config*.txt',
    'etc/permissions/**',
]


def wanted(rel: str) -> bool:
    return any(fnmatch.fnmatch(rel, pat) for pat in CONFIG_GLOBS)


files_out = out / f'files-{part}.tsv'
cfg_root = out / 'configs' / part
count = 0
total = 0
with files_out.open('w') as f:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for name in filenames:
            p = pathlib.Path(dirpath) / name
            rel = p.relative_to(root).as_posix()
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if stat.S_ISLNK(st.st_mode):
                target = os.readlink(p)
                f.write(f'L\t{rel}\t0\t0\t{target}\n')
                if wanted(rel):
                    dst = cfg_root / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    if not dst.exists() and not dst.is_symlink():
                        try:
                            dst.symlink_to(target)
                        except OSError:
                            pass
                continue
            if not stat.S_ISREG(st.st_mode):
                continue
            h = hashlib.sha256()
            with p.open('rb') as fp:
                for chunk in iter(lambda: fp.read(1 << 20), b''):
                    h.update(chunk)
            f.write(
                f'F\t{rel}\t{st.st_size}\t{stat.S_IMODE(st.st_mode):o}\t{h.hexdigest()}\n'
            )
            count += 1
            total += st.st_size
            if st.st_size <= 1024 * 1024 and wanted(rel):
                dst = cfg_root / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists() and not dst.is_symlink():
                    dst.write_bytes(p.read_bytes())

print(f'{part}: files={count} bytes={total}')
