"""Public CI reliability verification gate for Jyotish-AI.apk releases.

Runs on Ubuntu (GitHub Actions) or locally using Android build-tools + pyelftools.
Enforces signature integrity, 16 KB page alignment across every .so (including nested .imy),
manifest package/version/SDK/<queries> contracts, app.imy native-only invariant,
owner_source.vault header/entropy integrity, DEX crash-safety contracts, and README SHA-256 parity.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from collections import Counter
from pathlib import Path

from elftools.elf.elffile import ELFFile

EXPECTED_PACKAGE = "com.jyotishai.app"
EXPECTED_VERSION_CODE = "6"
EXPECTED_VERSION_NAME = "1.4.1"
EXPECTED_CERT_SHA256 = "40dbaa63fece6d5279590e4460ebb7e3fb0b63798ae7d823513adebbc6a01214"
EXPECTED_QUERIES = (
    "com.termux",
    "android.media.action.IMAGE_CAPTURE",
    "android.speech.RecognitionService",
    "android.speech.action.RECOGNIZE_SPEECH",
)
STUB_EXPECT = {
    "lib/arm64-v8a/libcrypto_chaquopy.so": "libcrypto_python.so",
    "lib/arm64-v8a/libssl_chaquopy.so": "libssl_python.so",
    "lib/arm64-v8a/libsqlite3_chaquopy.so": "libsqlite3_python.so",
}
SECRET_PATTERNS = (
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-or-v1-[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_\-]{25,}"),
    re.compile(r"C:\\Users\\[^\\\s]+\\Desktop\\Jyotish", re.IGNORECASE),
)


def find_tool(name: str) -> str:
    found = shutil.which(name)
    if found:
        return found
    sdk_root = os.environ.get("ANDROID_SDK_ROOT") or os.environ.get("ANDROID_HOME") or ""
    if sdk_root:
        bt = Path(sdk_root) / "build-tools"
        if bt.is_dir():
            for d in sorted(bt.iterdir(), reverse=True):
                for cand in (d / name, d / f"{name}.exe", d / f"{name}.bat"):
                    if cand.is_file():
                        return str(cand)
    raise FileNotFoundError(f"Android build-tool not found: {name}")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def shannon_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    counts = Counter(data)
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("apk_path", type=Path)
    ap.add_argument("--readme", type=Path, default=None)
    ap.add_argument("--expect-version-code", default=EXPECTED_VERSION_CODE)
    ap.add_argument("--expect-version-name", default=EXPECTED_VERSION_NAME)
    args = ap.parse_args()

    apk = args.apk_path
    assert apk.is_file(), f"APK not found: {apk}"
    apksigner = find_tool("apksigner")
    zipalign = find_tool("zipalign")
    aapt2 = find_tool("aapt2")
    dexdump = find_tool("dexdump")

    # 1. APK Signature Scheme v2 + v3 + pinned release certificate
    rv = subprocess.run([apksigner, "verify", "--verbose", "--print-certs", str(apk)], capture_output=True, text=True)
    assert rv.returncode == 0, f"apksigner verify failed:\n{rv.stdout}\n{rv.stderr}"
    assert "APK Signature Scheme v2): true" in rv.stdout, "Missing v2 signature"
    assert "APK Signature Scheme v3): true" in rv.stdout, "Missing v3 signature"
    cm = re.search(r"certificate SHA-256 digest:\s*([0-9a-fA-F]+)", rv.stdout)
    assert cm and cm.group(1).lower() == EXPECTED_CERT_SHA256, f"Certificate mismatch: {cm.group(1) if cm else 'MISSING'}"

    # 2. zipalign
    rz = subprocess.run([zipalign, "-c", "-p", "4", str(apk)], capture_output=True, text=True)
    assert rz.returncode == 0, f"zipalign failed:\n{rz.stdout}\n{rz.stderr}"

    # 3. Manifest contract
    badging = subprocess.run([aapt2, "dump", "badging", str(apk)], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    assert f"name='{EXPECTED_PACKAGE}'" in badging
    assert f"versionCode='{args.expect_version_code}'" in badging
    assert f"versionName='{args.expect_version_name}'" in badging
    assert "minSdkVersion:'26'" in badging
    assert "targetSdkVersion:'35'" in badging

    tree = subprocess.run([aapt2, "dump", "xmltree", str(apk), "--file", "AndroidManifest.xml"],
                          capture_output=True, check=True).stdout.decode("utf-8", "replace")
    for q in EXPECTED_QUERIES:
        assert q in tree, f"Missing <queries> declaration: {q}"
    assert "android.permission.RECORD_AUDIO" in tree
    assert "com.jyotishai.app.ui.JyotishPickerActivity" in tree

    # 4. 16 KB ELF alignment across all top-level and nested .so files + app.imy + vault
    top_so = 0
    nested_so = 0
    bad_align = []
    with zipfile.ZipFile(apk, "r") as z:
        for nm in z.namelist():
            if nm.endswith(".so"):
                top_so += 1
                elf = ELFFile(io.BytesIO(z.read(nm)))
                assert elf.header["e_machine"] == "EM_AARCH64", f"Non-ARM64 .so: {nm}"
                als = [s["p_align"] for s in elf.iter_segments() if s["p_type"] == "PT_LOAD"]
                if not als or min(als) < 0x4000:
                    bad_align.append((nm, [hex(a) for a in als]))
                if nm in STUB_EXPECT:
                    dyn = elf.get_section_by_name(".dynamic")
                    needed = [t.needed for t in dyn.iter_tags() if t.entry.d_tag == "DT_NEEDED"]
                    assert STUB_EXPECT[nm] in needed, f"Stub {nm} missing {STUB_EXPECT[nm]}: {needed}"
            elif nm.endswith((".imy", ".zip")):
                try:
                    with zipfile.ZipFile(io.BytesIO(z.read(nm)), "r") as nz:
                        for nn in nz.namelist():
                            if nn.endswith(".so"):
                                nested_so += 1
                                elf = ELFFile(io.BytesIO(nz.read(nn)))
                                assert elf.header["e_machine"] == "EM_AARCH64", f"Non-ARM64 nested .so: {nm}::{nn}"
                                als = [s["p_align"] for s in elf.iter_segments() if s["p_type"] == "PT_LOAD"]
                                if not als or min(als) < 0x4000:
                                    bad_align.append((f"{nm}::{nn}", [hex(a) for a in als]))
                except zipfile.BadZipFile:
                    pass
        assert top_so >= 23 and (top_so + nested_so) >= 124 and not bad_align, (
            f"16 KB alignment failed: top={top_so}, nested={nested_so}, bad={bad_align}"
        )

        imy_info = z.getinfo("assets/chaquopy/app.imy")
        assert imy_info.compress_type == zipfile.ZIP_STORED
        imy_bytes = z.read("assets/chaquopy/app.imy")
        bj = json.loads(z.read("assets/chaquopy/build.json").decode("utf-8"))
        assert bj["assets"]["app.imy"] == hashlib.sha1(imy_bytes).hexdigest()
        with zipfile.ZipFile(io.BytesIO(imy_bytes), "r") as zimy:
            inames = zimy.namelist()
        assert sum(1 for n in inames if n.endswith(".py")) == 0
        assert sum(1 for n in inames if n.endswith(".pyc")) == 0
        assert sum(1 for n in inames if n.endswith(".so")) == 33

        vinfo = z.getinfo("assets/protected/owner_source.vault")
        assert vinfo.compress_type == zipfile.ZIP_STORED
        vbytes = z.read("assets/protected/owner_source.vault")
        assert vbytes[:8] == b"JYVLT001"
        ent = shannon_entropy(vbytes[64:min(len(vbytes), 65600)])
        assert ent > 7.97, f"Vault entropy too low: {ent:.4f}"

        # 5. DEX reliability & secret scan
        with tempfile.TemporaryDirectory(prefix="jy_ci_dex_") as td:
            d1 = Path(td) / "classes.dex"
            d2 = Path(td) / "classes2.dex"
            d1_bytes = z.read("classes.dex")
            d2_bytes = z.read("classes2.dex")
            d1.write_bytes(d1_bytes)
            d2.write_bytes(d2_bytes)
            raw1 = subprocess.run([dexdump, "-d", str(d1)], capture_output=True).stdout.decode("utf-8", "replace")
            raw2 = subprocess.run([dexdump, "-d", str(d2)], capture_output=True).stdout.decode("utf-8", "replace")
            assert "jyotish_llm_api_master_key_v1" in raw1 and "deleteEntry" in raw1
            assert "LH/p;.a:LS0/y;" in raw2
            assert "LW/n;.a:LW/n;" in raw2
            assert "127.0.0.1:8765" not in raw2
            assert "BACKEND_STARTING" in raw2
            assert "isActivityAlive" in raw2
            for blob in (d1_bytes.decode("latin-1"), d2_bytes.decode("latin-1")):
                for pat in SECRET_PATTERNS:
                    assert not pat.search(blob), f"Secret/path leak matched: {pat.pattern}"

    # 6. README byte size and SHA-256 consistency
    apk_sha = sha256_file(apk)
    apk_bytes = apk.stat().st_size
    if args.readme is not None:
        rtxt = args.readme.read_text(encoding="utf-8")
        assert apk_sha.lower() in rtxt.lower(), f"README missing SHA-256 {apk_sha}"
        assert f"{apk_bytes:,}" in rtxt or str(apk_bytes) in rtxt, f"README missing byte size {apk_bytes}"
        for pat in SECRET_PATTERNS:
            assert not pat.search(rtxt), f"Secret/path leak in README: {pat.pattern}"

    print(json.dumps({
        "ok": True,
        "package": EXPECTED_PACKAGE,
        "version_name": args.expect_version_name,
        "version_code": int(args.expect_version_code),
        "apk_bytes": apk_bytes,
        "apk_sha256": apk_sha,
        "elf_16kb_aligned": f"{top_so + nested_so}/{top_so + nested_so}",
        "vault_entropy": round(ent, 5),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
