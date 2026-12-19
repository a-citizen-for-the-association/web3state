"""Story 02: products, customers and deterministic baskets.

JAN codes use the GS1 prefix range 20-29, which is reserved for restricted (in-store) use, so no
fictional maker collides with a real company. The first 7 digits stand for the maker.
"""

import random

KOGANE_PREFIX = "2012345"  # Kogane Foods (こがね食品), fictional
OTHER_MAKER_PREFIX = "2023456"  # another fictional maker
STORE_PREFIX = "2100000"  # Himawari's own in-store codes (fresh food)


def jan(prefix, item_ref):
    """13-digit JAN with its check digit."""
    body = f"{prefix}{item_ref:05d}"
    total = sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(body))
    return int(body + str((10 - total % 10) % 10))


PRODUCTS = {
    jan(KOGANE_PREFIX, 1): ("Kogane curry roux", 298),
    jan(KOGANE_PREFIX, 2): ("Kogane miso", 398),
    jan(KOGANE_PREFIX, 3): ("Kogane sesame dressing", 248),
    jan(OTHER_MAKER_PREFIX, 1): ("Other maker curry roux", 278),
    jan(OTHER_MAKER_PREFIX, 2): ("Other maker miso", 378),
    jan(OTHER_MAKER_PREFIX, 3): ("Other maker soy sauce", 298),
}
FRESH = jan(STORE_PREFIX, 1)  # "fresh food and other groceries", priced to balance the basket
PRODUCTS[FRESH] = ("Fresh food and other groceries (in-store code)", None)
NEW_PRODUCT = ("Kogane yuzu ponzu", jan(KOGANE_PREFIX, 4))  # the sample; not on sale in 2027

KOGANE_ITEMS = [j for j in PRODUCTS if str(j).startswith(KOGANE_PREFIX)]
OTHER_ITEMS = [j for j in PRODUCTS if str(j).startswith(OTHER_MAKER_PREFIX)]

# Other customers: (name, probability that a monthly trip includes Kogane products, basket yen).
# They shop once a month at Himawari; Sato (residentA) shops four times a month (story 01).
OTHERS = [
    ("customer01", 1.0, 9_000), ("customer02", 0.9, 6_000), ("customer03", 0.8, 12_000),
    ("customer04", 0.6, 5_000), ("customer05", 0.5, 8_000), ("customer06", 0.4, 7_000),
    ("customer07", 0.3, 10_000), ("customer08", 0.2, 4_000), ("customer09", 0.1, 6_000),
    ("customer10", 0.0, 9_000), ("customer11", 0.0, 5_000), ("customer12", 0.0, 11_000),
    ("customer13", 0.0, 3_000), ("customer14", 0.0, 7_000),
]
SATO_BASKET = 25_000
SATO_KOGANE_P = 1.0  # Sato buys Kogane curry roux every week


def basket(who, trip, kogane_p, total):
    """Deterministic item list (jan, qty, unit price) summing exactly to `total`."""
    rnd = random.Random(f"{who}-{trip}")
    items = []
    if rnd.random() < kogane_p:
        items.append((KOGANE_ITEMS[0], 1, PRODUCTS[KOGANE_ITEMS[0]][1]))
        for j in KOGANE_ITEMS[1:]:
            if rnd.random() < 0.4:
                items.append((j, 1, PRODUCTS[j][1]))
    else:
        j = rnd.choice(OTHER_ITEMS)
        items.append((j, 1, PRODUCTS[j][1]))
    if rnd.random() < 0.5:
        j = rnd.choice(OTHER_ITEMS)
        if all(j != x[0] for x in items):
            items.append((j, 1, PRODUCTS[j][1]))
    rest = total - sum(q * p for _, q, p in items)
    items.append((FRESH, 1, rest))
    return items
