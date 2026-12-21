import re
import sys
from pathlib import Path

import cv2 as cv

info = cv.getBuildInformation()
print(info)

# The Windows wheel test installs the wheel before running this script.
# Check the built artifact, including headless wheels, rather than the source tree.
if sys.platform == "win32" and re.search(r"^[ \t]*Intel IPP:[ \t]+\d", info, re.MULTILINE):
    notices = Path(cv.__file__).parent / "licenses"
    if not (
        any((notices / f"ippicv-EULA.{ext}").is_file() for ext in ("rtf", "txt"))
        and (notices / "ippicv-third-party-programs.txt").is_file()
    ):
        raise RuntimeError("The IPP-enabled Windows wheel is missing Intel IPPICV notices")
