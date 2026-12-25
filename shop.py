"""A small flower shop. Practice code, all prices are invented."""

PRICES = {"rose": 45, "lily": 60, "jasmine": 35}


def bill(cart):
    """Add up a cart, for example {"rose": 3, "lily": 1}."""
    total = 0
    for flower, count in cart.items():
        total += PRICES[flower] * count
    return total


if __name__ == "__main__":
    print("Rs", bill({"rose": 3, "lily": 1}))
