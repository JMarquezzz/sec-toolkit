#!/usr/bin/env python3

import os, stat

for root, dirs, files in os.walk('testdata'):
    for name in files:
        path = os.path.join(root, name)
        mode = os.stat(path).st_mode
        perm = stat.filemode(mode)
        if perm[8] == 'w':
            print("[!] world-writable:", path, perm)
