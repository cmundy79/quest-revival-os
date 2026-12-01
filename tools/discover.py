#!/usr/bin/env python3
"""Read selected Android properties without changing device settings."""
import json
import shutil
import subprocess
import sys

PROPS = ('ro.product.model', 'ro.product.device', 'ro.build.version.release', 'ro.build.version.incremental', 'ro.build.version.security_patch', 'ro.boot.verifiedbootstate', 'ro.boot.flash.locked')

def adb(*args):
    return subprocess.run(['adb', *args], check=True, capture_output=True, text=True, timeout=20).stdout.strip()

def main():
    if not shutil.which('adb'):
        print('Install Android platform tools first.', file=sys.stderr)
        return 1
    try:
        rows = [line.split() for line in adb('devices').splitlines()[1:] if line.strip()]
        if len(rows) != 1 or len(rows[0]) < 2 or rows[0][1] != 'device':
            print('Connect exactly one authorized debugging device.', file=sys.stderr)
            return 1
        serial = rows[0][0]
        report = {prop: adb('-s', serial, 'shell', 'getprop', prop) for prop in PROPS}
        print(json.dumps(report, indent=2))
        return 0
    except (subprocess.SubprocessError, OSError):
        print('ADB discovery failed; check USB and authorization.', file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
