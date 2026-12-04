def longest_zero_sum(flow: list[int]) -> int:
    """Return the length of the longest contiguous subarray with sum zero."""
    first_index = {0: -1}
    prefix_sum = 0
    longest = 0

    for i, num in enumerate(flow):
        prefix_sum += num
        if prefix_sum in first_index:
            longest = max(longest, i - first_index[prefix_sum])
        else:
            first_index[prefix_sum] = i

    return longest
