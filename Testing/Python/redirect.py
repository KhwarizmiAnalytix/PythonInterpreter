# SPDX-FileCopyrightText: Copyright (c) 2025-2026 XSigma
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0 OR LicenseRef-Commercial

"""A subprocess still starts after stdin was redirected, as pytest does.

It fails with "the handle is invalid" when the interpreter and python3xx.dll use different C
runtimes.
"""

import os
import subprocess
import sys

with open(os.devnull, encoding="utf-8") as null:
    os.dup2(null.fileno(), 0)
sys.exit(subprocess.call([sys.executable, "-c", ""], stdout=subprocess.DEVNULL))
