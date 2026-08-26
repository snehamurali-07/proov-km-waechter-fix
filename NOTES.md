# What I checked, and what the agent got wrong

## What the agent got wrong

The agent fixed the five bugs correctly and the tests all passed. What I noticed when
I reviewed the work:

- The agent initially described the `MILES_PER_KM` bug as "quietly wrong" in its
  pre-fix sweep, which was accurate, but it did not flag that this had been silently
  producing wrong output in the live nightly report for every run since 2015. I made
  sure that consequence was stated clearly before accepting the fix.
- In `fleet_utils.py` the agent deleted `parse_service_date`, `chunk_list`, `is_due`,
  and `mean` without asking. I confirmed each one was truly dead (no import or call
  site anywhere) before accepting the deletions.
- The `analyze.py` risk score weights (60/25/15) were chosen by the agent. I checked
  them against the group-comparison table: `km_since_service` separates the groups by
  61%, `avg_daily_km` by 22%, `load_factor` by 19%. The 60/25/15 split is reasonable
  and consistent with those proportions.

## What I checked before I accepted the work

- Ran `python -m pytest -v` myself and watched all four tests go green.
- Ran `python verify.py` and confirmed 9 of 11 checks passed before `analyze.py`
  was written, then 11 of 11 after.
- Opened `km_wachter.py` and confirmed `SERVICE_INTERVAL_KM = 15000` and
  `WARN_AT_PERCENT = 80` were not changed.
- Opened `settings.cfg` and confirmed both rule values were still 15000 and 80.
- Ran `python -c "import fleet_utils; print(fleet_utils.km_to_miles(100))"` and
  confirmed the output changed from 160.9 to 62.1 after the constant was fixed.

## What the data actually said

The obvious answer — that older, higher-mileage cars break down — turned out to be
wrong. Total odometer and age_years each differed by less than 0.3% between cars
that broke down and cars that did not. They are noise.

The real predictors were `km_since_service` (+61% higher in breakdown cars) and
`avg_daily_km` (+22%). In plain words: a car breaks down because it has run a long
way since its last service while being driven hard every day, not because it is old
or has high total mileage. That distinction matters for scheduling: the 80% rule
already catches `km_since_service`, but `avg_daily_km` gives an early warning before
a car even crosses the 80% threshold.
