# Day 12 - Hospital Appointment Booking

## Task 1: Unit Testing with pytest
- Tests for invalid doctor ID, missing name, past date, duplicate slot, invalid time.
- Run: `pytest`
- Coverage: `pytest --cov=. --cov-report=html`
- Coverage >85%

## Task 2: Pandas EDA
- Cleaned nulls, duplicates, wrong dates, invalid status.
- Analytics: per doctor, per department, per day, cancellation & no-show rate.
- Run: `python analysis.py`

## Trade-offs & Limits
- Used in-memory list for booking, not real DB for simplicity.
- Small sample CSV for EDA demo.

## What I would improve next
- Add real DB integration, more test cases, visualization with matplotlib.
