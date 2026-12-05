"""Check that the packaged stack-guard initializer can initialize its guard."""

import os
from pathlib import Path
import subprocess


prefix = Path(os.environ["PREFIX"])
if os.name == "nt":
    prefix /= "Library"

archive = prefix / "x86_64-w64-mingw32/sysroot/usr/lib/libmingwex.a"
symbols = subprocess.check_output(
    ["llvm-nm", "--print-file-name", "--no-demangle", str(archive)], text=True
)
initializer_symbols = {
    line.rsplit(maxsplit=1)[-1]
    for line in symbols.splitlines()
    if "-stack_chk_guard.o:" in line
}
if "__stack_chk_guard" not in initializer_symbols:
    raise SystemExit(f"Could not find the stack-guard object in {archive}")
if "__stack_chk_fail" in initializer_symbols:
    raise SystemExit("The stack-guard initializer references __stack_chk_fail")
