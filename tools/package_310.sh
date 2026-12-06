#!/usr/bin/env bash
# Wrap the SDK build in a VST2 Plugins directory for manual installation.
#   tools/package_310.sh <version>    after ./build-sdk.sh all <version>
set -euo pipefail
cd "$(dirname "$0")/.."
VER="${1:?usage: tools/package_310.sh <version>}"
NAME="TK - VST - VAVRA"
SRC="build/sdk/$NAME"
STAGE="dist"
OUT="$STAGE/VST2 Plugins/$NAME"
ZIP="$PWD/dist/0-TK-VAVRA-$VER-VST2-Plugins.zip"
python3 tools/validate_sdk.py --public "$SRC"
python3 - "$SRC/plugin.json" "$VER" <<'PY'
import json, sys
with open(sys.argv[1], encoding='utf-8') as f:
    manifest = json.load(f)
if manifest['version'] != sys.argv[2] or manifest['uid'] != 'VavQ':
    sys.exit('Build the requested release version before packaging')
PY
rm -rf "$OUT"
mkdir -p "$(dirname "$OUT")" dist
cp -r "$SRC" "$OUT"
(cd "$STAGE" && python3 - "$ZIP" "VST2 Plugins/$NAME" <<'PY'
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile

folder = Path(sys.argv[2])
with ZipFile(sys.argv[1], 'w', ZIP_DEFLATED) as archive:
    for path in sorted(folder.rglob('*')):
        if path.is_file():
            archive.write(path, path.as_posix())
PY
)
echo "built: $ZIP"
