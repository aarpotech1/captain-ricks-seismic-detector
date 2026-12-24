"""CAPTAIN RICK'S SEISMIC DETECTOR — the house installer.

Copies the program from this folder into the owner's chosen home
(default: ~/CaptainRicksSeismicDetector, or the folder named on the
command line), verifies every copied file's SHA-256 against its
source, and writes the install record (.seismic-manifest.json +
INSTALL-REPORT.txt) into the installed copy. The uninstaller reads
that same record and removes exactly what the installer placed —
nothing else.

Run:  python3 install.py [target-folder]
"""

import hashlib
import json
import os
import shutil
import sys
import time

# Every file the program needs, at its program-relative path. The
# package carries all of its assets — nothing is fetched at install
# time; only live DATA (USGS feed, FDSN stations, map tiles) ever
# comes over the wire, and that happens when the program runs.
FILES = [
    "captain_ricks_seismic_detector.py",
    "updater.py",
    "make_update_package.py",
    "install.py",
    "uninstall.py",
    "seismic-detector-panel.html",
    "captain-rick-helm-console.jpg",
    "assets/hatch-maps.js",
    "assets/hatch-maps.css",
    "assets/map_helpers.js",
    "updates/index.json",
    "updates/shelf.json",
    "updates/incoming/README.txt",
    "updates/refused/README.txt",
    "addon/seismic-detector-addon.html",
    "addon/captain-rick-helm-console.jpg",
    "addon/assets/hatch-maps.js",
    "addon/assets/hatch-maps.css",
    "addon/assets/map_helpers.js",
    "addon/ADDON-README.txt",
    "README.txt",
    "SOUND-DRIVERS.txt",
    "ANTENNA-DRIVERS.txt",
    "LICENSE.txt",
    "LISTING.txt",
    "MARKETING.txt",
    "BUILD-NOTES.txt",
]

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv):
    target = os.path.abspath(os.path.expanduser(
        argv[1] if len(argv) > 1 else "~/CaptainRicksSeismicDetector"))
    if os.path.abspath(target) == HERE:
        print("That is the folder the program already stands in — nothing to install.")
        return 0
    placed = []
    for rel in FILES:
        src = os.path.join(HERE, rel)
        if not os.path.isfile(src):
            print(f"MISSING FROM PACKAGE: {rel} — the install stops; nothing half-placed counts.")
            return 1
        dst = os.path.join(target, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        src_sha, dst_sha = sha256_file(src), sha256_file(dst)
        if src_sha != dst_sha:
            print(f"CHECKSUM MISMATCH after copy: {rel} — the install stops.")
            return 1
        placed.append({"path": rel, "sha256": dst_sha})
    manifest = {
        "program": "captain-ricks-seismic-detector",
        "installed_at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
        "target": target,
        "files": placed,
    }
    with open(os.path.join(target, ".seismic-manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=2)
        fh.write("\n")
    lines = [
        "CAPTAIN RICK'S SEISMIC DETECTOR — INSTALL REPORT",
        f"Installed: {manifest['installed_at']}",
        f"Target: {target}",
        f"Files placed and checksum-verified: {len(placed)}",
        "",
    ]
    lines += [f"  {p['path']}  {p['sha256'][:16]}…" for p in placed]
    lines += [
        "",
        "Run the detector:  python3 captain_ricks_seismic_detector.py",
        "Open the panel:    seismic-detector-panel.html",
        "Remove her clean:  python3 uninstall.py",
        "Terms: BUY IT ONCE — IT'S YOURS FOR LIFE. Updates free and automatic.",
    ]
    with open(os.path.join(target, "INSTALL-REPORT.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
