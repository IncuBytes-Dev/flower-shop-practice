"""A small flower shop. Practice code, all prices are invented."""

PRICES = {"rose": 45, "lily": 60, "jasmine": 35, "lotus": 50}
DELIVERY = 40


def bill(cart, delivery=False):
    """Add up a cart, for example {"rose": 3, "lily": 1}."""
    total = 0
    for flower, count in cart.items():
        total += PRICES[flower] * count
    if delivery and total < 500:
        total += DELIVERY
    return total


if __name__ == "__main__":
    print("Rs", bill({"rose": 3, "lily": 1}))
