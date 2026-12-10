def calculate_onroad_price(ex_price, rto_rate):
    rto = int(ex_price * rto_rate)
    insurance = int(ex_price * 0.05) + 1800
    misc = 1500
    total = ex_price + rto + insurance + misc

    return {
        "rto": rto,
        "insurance": insurance,
        "misc": misc,
        "total": total
    }