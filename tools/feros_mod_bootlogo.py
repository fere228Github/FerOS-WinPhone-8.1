r"""Apply the FerOS boot-screen override to a mounted MainOS image.

Run inside WSL (needs python3-hivex):
    python3 tools/feros_mod_bootlogo.py /mnt/feros-v3-mnt

It copies assets/bootlogo/FerOSBoot.bmp to Windows/system32/FerOSBoot.bmp and
sets:
    HKLM\SYSTEM\Shell\OEM\BootScreens\WPBootScreenOverride
      = "\Windows\System32\FerOSBoot.bmp"

On WP8.1 this replaces the second (blue Windows) boot logo. The first logo is
PLAT\logo1.png and is changed separately in the PLAT partition.
"""

import os
import shutil
import sys
import hivex

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_BMP = os.path.join(REPO, 'assets', 'bootlogo', 'FerOSBoot.bmp')
MOUNT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('FEROS_MOUNT', '/mnt/feros-v3-mnt')
SYSTEM_HIVE = os.path.join(MOUNT, 'Windows/system32/config/SYSTEM')
DST_REL = 'Windows/system32/FerOSBoot.bmp'
DST_BMP = os.path.join(MOUNT, DST_REL)
BOOT_PATH = '\\Windows\\System32\\FerOSBoot.bmp'


def child(h, node, name):
    for n in h.node_children(node):
        nm = h.node_name(n)
        if isinstance(nm, bytes):
            nm = nm.decode('utf-8', 'replace')
        if nm.lower() == name.lower():
            return n
    return None


def get_node(h, path, create=False):
    n = h.root()
    for part in path:
        c = child(h, n, part)
        if c is None:
            if not create:
                return None
            c = h.node_add_child(n, part)
        n = c
    return n


def main():
    if not os.path.exists(SRC_BMP):
        raise SystemExit('missing source BMP: ' + SRC_BMP)
    if not os.path.exists(SYSTEM_HIVE):
        raise SystemExit('MainOS image is not mounted? missing ' + SYSTEM_HIVE)

    shutil.copyfile(SRC_BMP, DST_BMP)
    print('copied:', DST_REL, os.path.getsize(DST_BMP), 'bytes')

    h = hivex.Hivex(SYSTEM_HIVE, write=True)
    node = get_node(h, ['Shell', 'OEM', 'BootScreens'], create=True)
    data = (BOOT_PATH + '\0').encode('utf-16le')
    h.node_set_value(node, {'key': 'WPBootScreenOverride', 't': 1, 'value': data})
    h.commit(None)
    print('set: HKLM\\SYSTEM\\Shell\\OEM\\BootScreens\\WPBootScreenOverride =', BOOT_PATH)


if __name__ == '__main__':
    main()
