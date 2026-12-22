from calc import calculate_total

def test_calculate_total():
    result = calculate_total([12.50, 7.25, 30.25])

    assert result == 50.00, (
        f"Expected 50.00, but got {result}"
    )

    print("Calculation test passed!")


if __name__ == "__main__":
    test_calculate_total()