"""Example data processor."""

def process_data(input_data):
    """Process input data and return results."""
    return {"processed": True, "count": len(input_data)}

def validate_results(results):
    """Validate processing results."""
    return all(r.get("processed") for r in results)

if __name__ == "__main__":
    data = [{"id": 1}, {"id": 2}, {"id": 3}]
    output = [process_data(d) for d in data]
    print(f"Processed {len(output)} items")
