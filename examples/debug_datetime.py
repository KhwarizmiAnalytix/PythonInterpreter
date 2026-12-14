# SPDX-FileCopyrightText: Copyright (c) 2025-2026 XSigma
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0 OR LicenseRef-Commercial

"""The script F5 runs in the Visual Studio solution: edit it, or point F5 at your own.

Breakpoints to try, one per call below:
  DateTime/src/day_count_fraction/day_count_fraction.cpp  day_count_fraction::fraction
  DateTime/src/calendar/calendar_single.cpp               calendar_single::add_business_days
"""

import datetime as dt

import khwarizmi.datetime as kdt

start, end = dt.date(2026, 1, 15), dt.date(2026, 7, 15)

day_count = kdt.DayCountFraction(kdt.DayCountFractionType.ACT_360)
print("fraction:", day_count.fraction(start, end))
print("fraction with context:", day_count.fraction(start, end, kdt.DayCountContext()))

calendar = kdt.CalendarSingle(kdt.Weekend.SATURDAY_SUNDAY)
print("5 business days before:", calendar.add_business_days(start, -5))
