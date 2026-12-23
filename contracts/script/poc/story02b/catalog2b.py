"""Story 02b: story 02's catalog plus the convenience store's items (fictional JAN codes, GS1 20-29)."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "story02"))
from catalog import KOGANE_PREFIX, NEW_PRODUCT, PRODUCTS, jan  # noqa: E402,F401

KONBINI_PREFIX = "2200000"  # the convenience store's own in-store codes
CUP_SOUP = jan(KOGANE_PREFIX, 5)
KONBINI_OTHER = jan(KONBINI_PREFIX, 1)
KONBINI_BASKET = 1_000

ALL_PRODUCTS = {**PRODUCTS,
                CUP_SOUP: ("Kogane cup soup", 168),
                KONBINI_OTHER: ("Rice balls and other items (convenience store in-store code)", None)}


def konbini_basket(_trip):
    """Sato's convenience-store basket: a Kogane cup soup and the rest under the store's own code."""
    price = ALL_PRODUCTS[CUP_SOUP][1]
    return [(CUP_SOUP, 1, price), (KONBINI_OTHER, 1, KONBINI_BASKET - price)]
