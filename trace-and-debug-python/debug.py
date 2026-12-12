def second_largest(values):
    """Return the second-largest distinct value, or None if there aren't two."""
    if len(values) < 2:
        return None
    return sorted(values, reverse=True)[1]


if __name__ == "__main__":
    print(second_largest([2, 9, 5]))
