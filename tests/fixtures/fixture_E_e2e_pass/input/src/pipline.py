"""Report pipeline module."""

def generate(input_data):
    """Generate report data."""
    return {"rows": len(input_data), "summary": "ok"}

def send(report):
    """Send report to downstream."""
    return {"status": "sent", "id": 12345}

def query(report_id):
    """Query downstream result."""
    return {"status": "processed", "result": "match"}

def compare(expected, actual):
    """Compare results."""
    return expected == actual
