def find_cheapest_city(ex_price, cities_rto):
    results = {}
    for city, rate in cities_rto.items():
        total = ex_price * (1 + rate + 0.05)
        results[city] = int(total)

    cheapest_city = min(results, key=results.get)
    return cheapest_city, results