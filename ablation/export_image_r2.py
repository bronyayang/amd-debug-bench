"""Export an exact Docker image using a verified, already-installed base prefix.

Run on an image-bearing source host. Docker 20.10's load implementation skips
registered chain IDs before opening their tar files. The delta contains empty
placeholders for these existing layers, and original bytes for all new layers.
No image tags are imported or replaced. Never modify Docker's internal store.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import time

IMAGE = "sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d"
BASE = "sha256:4d3089df267d340afff609175b7504bcc0c3b7488012f36f9e0b2309748b6d16"
ROOT = Path("/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-ablation-20261118/image-transfer-r2")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reuse-export', action='store_true')
    args = parser.parse_args()
    started = time.time()
    status = {"started": started, "source": os.uname().nodename, "image": IMAGE, "base": BASE}
    try:
        image = json.loads(subprocess.check_output(["docker", "image", "inspect", IMAGE], text=True))[0]
        base = json.loads(subprocess.check_output(["docker", "image", "inspect", BASE], text=True))[0]
        layers, prefix = image["RootFS"]["Layers"], base["RootFS"]["Layers"]
        assert layers[:len(prefix)] == prefix and len(prefix) == 70 and len(layers) == 73
        s = os.statvfs("/tmp")
        assert s.f_bavail * s.f_frsize > image["Size"] + 20 * 2**30
        s = os.statvfs(ROOT)
        assert s.f_bavail * s.f_frsize > image["Size"] + 20 * 2**30
        status.update(base_layers=len(prefix), total_layers=len(layers), extra_bytes=image["Size"]-base["Size"])
        (ROOT / "progress.json").write_text(json.dumps(status | {"phase": "docker-save"}, indent=2))
        full = ROOT / "source-image.tar"
        delta = ROOT / "image-delta.tar.partial"
        assert not delta.exists() and not (ROOT / "image-delta.tar").exists()
        if args.reuse_export:
            assert full.is_file() and full.stat().st_size > image['Size']
        else:
            assert not full.exists()
            subprocess.run(["nice", "-n", "15", "docker", "save", "--output", str(full), IMAGE], check=True, timeout=1800)
        (ROOT / "progress.json").write_text(json.dumps(status | {"phase": "filter-existing-layers", "full_bytes": full.stat().st_size}, indent=2))
        hashes = {}
        with tarfile.open(full, "r:") as src:
            manifest = json.load(src.extractfile("manifest.json"))
            assert len(manifest) == 1
            entry = manifest[0]
            config = src.extractfile(entry["Config"]).read()
            assert "sha256:" + hashlib.sha256(config).hexdigest() == IMAGE
            assert json.loads(config)["rootfs"]["diff_ids"] == layers
            assert len(entry["Layers"]) == len(layers)
            # Scope the delta to this image ID; do not replace any destination tags.
            entry["RepoTags"] = []
            manifest_bytes = json.dumps(manifest, separators=(",", ":")).encode()
            skipped = set(entry["Layers"][:len(prefix)])
            added = dict(zip(entry["Layers"][len(prefix):], layers[len(prefix):]))
            with tarfile.open(delta, "w:") as dst:
                for member in src:
                    if member.name == "repositories":
                        continue
                    # Fresh outer headers avoid carrying a PAX size override
                    # from a >8 GiB source layer into its empty placeholder.
                    # The inner layer tar and image config bytes are unchanged.
                    header = tarfile.TarInfo(member.name)
                    header.mode = member.mode
                    header.type = member.type
                    header.linkname = member.linkname
                    header.size = member.size
                    header.mtime = member.mtime
                    if member.name == "manifest.json":
                        header.size = len(manifest_bytes)
                        dst.addfile(header, io.BytesIO(manifest_bytes))
                    elif member.name in skipped:
                        header.size = 0
                        dst.addfile(header, io.BytesIO(b""))
                    else:
                        dst.addfile(header, src.extractfile(member) if member.isfile() else None)
            with tarfile.open(delta, "r:") as check:
                for name, expected in added.items():
                    h = hashlib.sha256()
                    with check.extractfile(name) as f:
                        for block in iter(lambda: f.read(8 * 1024**2), b""):
                            h.update(block)
                    actual = "sha256:" + h.hexdigest()
                    assert actual == expected, (name, actual, expected)
                    hashes[name] = actual
        final = ROOT / "image-delta.tar"
        delta.replace(final)
        h = hashlib.sha256()
        with final.open("rb") as f:
            for block in iter(lambda: f.read(8 * 1024**2), b""):
                h.update(block)
        status.update(ok=True, delta_bytes=final.stat().st_size, delta_sha256=h.hexdigest(),
                      layers=layers, verified_new_layers=hashes, full_bytes=full.stat().st_size)
        # Only this task's just-created redundant archive is removed.
        full.unlink()
    except BaseException as exc:
        status.update(ok=False, error=repr(exc))
        raise
    finally:
        status["ended"] = time.time()
        (ROOT / "export-status.json").write_text(json.dumps(status, indent=2) + "\n")


if __name__ == "__main__":
    main()
