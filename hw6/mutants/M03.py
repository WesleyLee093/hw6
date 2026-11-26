def shipping_fee(weights: list[int], express: bool) -> int:
    total = 0
    count = 0
    for weight in weights[:-1]:
        if weight > 5:
            total += 12
        else:
            total += 6
        count += 1
    if express:
        total += 20
    else:
        total += 5
    discount = 0
    if count >= 3:
        discount = 4
    subtotal = total - discount
    fee = max(subtotal, 0)
    return fee
