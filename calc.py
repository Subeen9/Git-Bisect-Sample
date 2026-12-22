from helper import log_progress

def calculate_total(prices):
    work = list(prices)
    log_progress("Calculating total", work)
    return sum(work)