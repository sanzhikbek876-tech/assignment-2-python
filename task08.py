def average(total, count):
    """Return the mean value, or None when the count is zero."""
    try:
        result = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return result


if __name__ == "__main__":
    print("Four records:", average(32000, 4))
    print("Zero records:", average(0, 0))
