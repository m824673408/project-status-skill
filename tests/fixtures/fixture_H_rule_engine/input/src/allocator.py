"""Allocation rule engine."""

def allocate(inventory, orders):
    """Allocate inventory to orders based on FIFO rules."""
    results = []
    remaining = dict(inventory)
    for order in sorted(orders, key=lambda o: o["date"]):
        allocated = {}
        for sku, qty in order["items"].items():
            if sku in remaining and remaining[sku] >= qty:
                allocated[sku] = qty
                remaining[sku] -= qty
            else:
                allocated[sku] = 0
        results.append({"order_id": order["id"], "allocated": allocated})
    return results
