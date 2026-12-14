# SPDX-FileCopyrightText: Copyright (c) 2025-2026 XSigma
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0 OR LicenseRef-Commercial

"""One call into each library: checks the interpreter and gives breakpoints a way in."""

from __future__ import annotations

import datetime as dt

import khwarizmi.datetime as kdt
import khwarizmi.instruments as ki
import khwarizmi.market as km

start, end = dt.date(2026, 1, 15), dt.date(2026, 7, 15)

day_count = kdt.DayCountFraction(kdt.DayCountFractionType.ACT_360)
fraction = day_count.fraction(start, end, kdt.DayCountContext())
assert fraction == (end - start).days / 360

series = km.FixingSeries([(start, 0.021)])
assert series.value(start) == 0.021

for module in (kdt, km, ki):
    print(f"{module.__name__:24} {module.__file__}")
print(f"ACT/360 {start} -> {end} = {fraction}")
