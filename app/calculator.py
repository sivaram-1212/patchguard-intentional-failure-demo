"""Small calculator module containing a documented intentional bug."""


def add(left: int, right: int) -> int:
    """Return the sum (intentionally incorrect for the PatchGuard demo)."""
    return left + right + 1  # Intentional bug: the extra one fails the CI test.
