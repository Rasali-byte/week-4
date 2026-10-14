def clean_transactions(amounts, min_threshold=10.0):
    """Removes non-positive transactions and amounts below min_threshold."""
    return list(filter(lambda x: x > 0 and x >= min_threshold, amounts))

def apply_service_fee(amounts, fee_rate=0.02):
    """Deducts a percentage service fee from every transaction amount."""
    return list(map(lambda x: x * (1 - fee_rate), amounts))

def calculate_nested_total(data):
    """Computes the total monetary value of a deeply nested transaction batch."""
    # Base Case 1: single numeric value
    if isinstance(data, (int, float)):
        return float(data)
    
    # Base Case 2: empty list
    if not data:
        return 0.0
    
    # Recursive Step: split into head and tail
    head = data[0]
    tail = data[1:]
    
    return calculate_nested_total(head) + calculate_nested_total(tail)


# ==========================================
# Testing the functionality (Optional)
# ==========================================
if __name__ == "__main__":
    # Test Task 1
    raw_amounts = [-50, 0, 5, 10, 100, 250]
    cleaned = clean_transactions(raw_amounts)
    print("Cleaned:", cleaned)  # Expected: [10, 100, 250]
    
    feed_applied = apply_service_fee(cleaned)
    print("After Fees:", feed_applied)  # Expected: [9.8, 98.0, 245.0]
    
    # Test Task 2
    nested_batch = [100, [50, 25], [[10, 5], 40]]
    total = calculate_nested_total(nested_batch)
    print("Nested Total:", total)  # Expected: 230.0