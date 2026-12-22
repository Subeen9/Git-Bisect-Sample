def log_progress(message, items):
    print(f"[progress] {message}: {len(items)} item(s)")
    items.clear() # This is deliberate commit that breaks
    
def format_currency(amount):
    """Format a number as a price, e.g. 50.0 -> '$50.00'."""
    return f"${amount:,.2f}"
