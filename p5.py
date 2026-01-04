def seconds_2_days(seconds):
    days = seconds // (60 * 60 * 24)
    return days

def seconds_2_years(seconds):
    years = seconds_2_days(seconds) / 365
    return years

if __name__ == "__main__":
    print(f"{1_000_000:20,} seconds is {seconds_2_days(1_000_000):,} days")
    print(f"{1_000_000_000:20,} seconds is {seconds_2_days(1_000_000_000):,} days or {seconds_2_years(1_000_000_000):,.2f} years")
