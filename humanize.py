from typing import Union

def humanize_bytes(num_bytes: Union[int, float], suffix: str = "B") -> str:
    """
    Converts a number of bytes into a human-readable format.

    For example:
        1024 -> 1.0 KB
        1234567 -> 1.2 MB

    Args:
        num_bytes: The number of bytes.
        suffix: The suffix to use for the base unit (e.g., 'B' for bytes).

    Returns:
        A string representing the human-readable size.
    """
    if not isinstance(num_bytes, (int, float)):
        raise TypeError("Input must be a number.")

    if num_bytes < 0:
        return f"-{humanize_bytes(-num_bytes, suffix)}"

    if num_bytes == 0:
        return f"0 {suffix}"

    for unit in ["", "K", "M", "G", "T", "P", "E", "Z"]:
        if abs(num_bytes) < 1024.0:
            # Use str.format for consistent formatting and to handle small numbers
            return f"{num_bytes:3.1f} {unit}{suffix}"
        num_bytes /= 1024.0

    return f"{num_bytes:.1f} Y{suffix}"
