#!/usr/bin/env python3
"""Build and run the authors' code in Docker, and compare the output with the values used in check_artifact.py.

Not part of `pnpm check`: it needs Docker, about 5 GB of disk and 10 minutes, and the Zenodo archive
10.5281/zenodo.6442206 unpacked in docs/local/PrivaDome-master (or at the path given as argument).
The authors' files are copied to a temporary folder; nothing of theirs is stored in this repository.
The "probe" copies differ from the originals only by the replacements listed below (a variable number
of drones, printed outputs, a byte counter, and the products that Algorithm 3 asks for).
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import check_artifact  # noqa: E402

N_DRONES = ("int noOfDrones = 1000;", 'int noOfDrones = std::getenv("N") ? std::atoi(std::getenv("N")) : 1000;')
STATS = "  const auto& stats = party->GetBackend()->GetRunTimeStatistics();"


def printer(tag: str, shares: list[str], rows: int) -> tuple[str, str]:
    values = ", ".join(f"{s}[i].As<std::uint32_t>()" for s in shares)
    line = (f'  for (int i = 0; i < {rows}; i++) fprintf(stderr, "{tag} %zu %d{" %u" * len(shares)}\\n", '
            f"(std::size_t)party->GetConfiguration()->GetMyId(), i, {values});\n")
    return STATS, line + STATS


def patched(src: Path, dst: Path, *changes: tuple[str, str]) -> None:
    text = src.read_text()
    for old, new in changes:
        if text.count(old) != 1:
            sys.exit(f"{src}: expected exactly one occurrence of: {old}")
        text = text.replace(old, new)
    dst.write_text(text)


def prepare(artifact: Path, ctx: Path) -> None:
    gmw = artifact / "PD-MPC/GMW-MOTION"
    for name, probe, target, source, change in (
        ("privadome", "probe1", "privadome", "common/privadome.cpp",
         printer("PHASE1", ["NearbyLat_r", "NearbyLong_r", "NormSquare_1_r", "NormSquare_2_r"], 3)),
        ("privadome-pt-2", "probe2", "phase2", "common/phase2.cpp",
         printer("PHASE2", ["dotP_r", "NormSquare_1_r", "NormSquare_2_r"], 1)),
    ):
        shutil.copytree(gmw / name, ctx / "motion" / name)
        shutil.copytree(gmw / name, ctx / "motion" / probe)
        patched(gmw / name / source, ctx / "motion" / probe / source, N_DRONES, change)
        cmake = ctx / "motion" / probe / "CMakeLists.txt"
        cmake.write_text(re.sub(rf"(add_executable|target_link_libraries)\({target}\b", rf"\1({probe}", cmake.read_text()))

    (ctx / "emp").mkdir()
    gc = artifact / "PD-MPC/GC-EMP/privadome.cpp"
    count = ("int count = 100;", 'int count = getenv("N") ? atoi(getenv("N")) : 100;')
    call = "CheckVisibility(x_u, y_u, latVic, longVic, x_d, y_d, x_l, y_l, party, count);"
    sent = (call, call + ' io->flush(); fprintf(stderr, "SENT %.3f\\n", io->counter / 1e6);')
    products = (("sum(x1.operator+(x2), y1.operator+(y2))", "sum(mul(x1, x2), mul(y1, y2))"),
                ("sum(x2.operator+(x2),y2.operator+(y2))", "sum(mul(x2, x2), mul(y2, y2))"))
    angle = ("*57.324;", '*57.324; if (party == 1) fprintf(stderr, "ANGLE %d %.1f\\n", i, res_revealed);')
    for name, changes in (("original", ()), ("products", products), ("original_print", (angle,)),
                          ("products_print", (*products, angle))):
        patched(gc, ctx / f"emp/{name}.cpp", count, sent, *changes)

    drone, agent = ctx / "drone", artifact / "PD-ROS/Trusty/hwkey-agent"
    drone.mkdir()
    for f in (agent / "rng_srv.c", agent / "include/rng_srv.h", agent / "include/common.h",
              HERE / "blur.c", HERE / "overflow.c", HERE / "hash.c"):
        shutil.copy(f, drone)
    for stub in ("err.h", "tegra_se_rng1.h"):  # board headers, unused by the blur
        (drone / stub).write_text("#pragma once\n")
    (drone / "trusty_ipc.h").write_text("#pragma once\n#include <stddef.h>\ntypedef struct { void *base; size_t len; } iovec_t;\n")
    patch = (artifact / "PD-ROS/Trusty/0001-binary-file-attestation-implemneted.patch").read_text()
    for name in ("sha256.c", "sha256.h"):  # added files: keep the lines that start with "+"
        part = patch.split(f"+++ b/kernel-4.9/attestation/{name}\n")[1].split("\ndiff --git")[0]
        (drone / name).write_text("\n".join(ln[1:] for ln in part.splitlines() if ln.startswith("+")) + "\n")
    for f in ("motion.sh", "emp.sh"):
        shutil.copy(HERE / f, ctx)


def main() -> int:
    artifact = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent.parent / "docs/local/PrivaDome-master").resolve()
    if not (artifact / "PD-MPC").is_dir():
        sys.exit(f"authors' code not found in {artifact}")
    log = ""
    with tempfile.TemporaryDirectory() as tmp:
        ctx = Path(tmp)
        prepare(artifact, ctx)
        for name in ("motion", "emp"):
            tag = f"privadome-artifact-{name}"
            print(f"building {tag} ...", flush=True)
            subprocess.run(["docker", "build", "-q", "-t", tag, "-f", str(HERE / f"Dockerfile.{name}"), str(ctx)], check=True)
            out = subprocess.run(["docker", "run", "--rm", "--network", "none", tag], check=True, text=True, stdout=subprocess.PIPE).stdout
            print(out, flush=True)
            log += out
    missing = [ln for ln in check_artifact.RUN_LOG.strip().splitlines() if ln not in log.splitlines()]
    for ln in missing:
        print(f"DIFFERENT from the recorded run: {ln}")
    print("run differs from check_artifact.py" if missing else "run matches every line recorded in check_artifact.py")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
