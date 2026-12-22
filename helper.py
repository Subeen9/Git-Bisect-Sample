def log_progress(message, items):
    print(f"[progress] {message}: {len(items)} item(s)")
    items.clear() # This is deliberate commit that breaks
