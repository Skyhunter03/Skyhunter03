"""Streak maths for the contribution calendar, kept pure so it can be tested."""


def streaks(days, today):
    """days: [(iso_date, count)] in order. Returns (current, longest, active_days, last_active).
    Today may still be empty without breaking the current streak."""
    days = [x for x in days if x[0] <= today]
    seq = days[::-1]
    if seq and seq[0][0] == today and seq[0][1] == 0:
        seq = seq[1:]
    current = 0
    for _, c in seq:
        if c > 0:
            current += 1
        else:
            break
    longest = run = 0
    for _, c in days:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    active = [d for d, c in days if c > 0]
    return current, longest, len(active), (active[-1] if active else "")
