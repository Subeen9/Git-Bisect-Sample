from helper import log_progress

def calculate_total(prices):
    work = list(prices)
    log_progress("Calculating total", work)
    return sum(work)

if __name__ == "__main__":
    from helper import format_currency

    print(format_currency(calculate_total([12.50, 7.25, 30.25])))