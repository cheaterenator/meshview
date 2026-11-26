#!/usr/bin/env python3
"""Regenerate the MT_SW firmware protobufs (OnDemand, Telemetry extensions).

The sources live in scripts/mtsw_protos/. ondemand.proto is kept exactly as the MT_SW fork
ships it (package meshtastic) and is mapped to Meshview's meshtastic.protobuf package here,
the same way update_meshtastic_protobufs.py maps the upstream files.
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROTOS = ["ondemand.proto", "mtsw_telemetry.proto"]

# protoc 26+ makes the generated module refuse to load on an older protobuf runtime than the
# compiler. The generated code works on every runtime Meshview supports, so drop the check.
RUNTIME_CHECK = re.compile(
    r"^from google\.protobuf import runtime_version as _runtime_version\n"
    r"|^_runtime_version\.ValidateProtobufRuntimeVersion\(\n(?:.*\n)*?\)\n",
    re.MULTILINE,
)


def protoc_command():
    protoc = shutil.which("protoc")
    if protoc:
        return [protoc]
    try:
        import grpc_tools.protoc  # noqa: F401
    except Exception:
        return None
    return [sys.executable, "-m", "grpc_tools.protoc"]


def main():
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Regenerate MT_SW protobufs")
    parser.add_argument(
        "--source",
        type=Path,
        default=repo_root / "scripts" / "mtsw_protos",
        help="Directory containing ondemand.proto and mtsw_telemetry.proto",
    )
    args = parser.parse_args()

    protoc = protoc_command()
    if protoc is None:
        print(
            "protoc not found. Install it with your package manager, "
            "or install grpcio-tools and re-run.",
            file=sys.stderr,
        )
        return 1

    out_dir = repo_root / "meshtastic" / "protobuf"
    with tempfile.TemporaryDirectory(prefix="mtsw-protobufs-") as tmp:
        stage_root = Path(tmp)
        staged_dir = stage_root / "meshtastic" / "protobuf"
        staged_dir.mkdir(parents=True)
        for name in PROTOS:
            text = (args.source / name).read_text(encoding="utf-8")
            text = text.replace("package meshtastic;", "package meshtastic.protobuf;")
            (staged_dir / name).write_text(text, encoding="utf-8")

        cmd = [
            *protoc,
            f"-I{stage_root}",
            f"--python_out={repo_root}",
            f"--pyi_out={repo_root}",
            *[f"meshtastic/protobuf/{name}" for name in PROTOS],
        ]
        print("Running protoc...")
        subprocess.run(cmd, cwd=stage_root, check=True)

    for name in PROTOS:
        module = out_dir / f"{Path(name).stem}_pb2.py"
        module.write_text(RUNTIME_CHECK.sub("", module.read_text(encoding="utf-8")), "utf-8")

    print(f"MT_SW protobufs updated in {out_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
