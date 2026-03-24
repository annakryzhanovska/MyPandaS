from pandas import Series

gdp_bln = Series(data = {
    'USA' : 28515,
    'Russia' : 5656,
    'China' : 54455,
    'South Korea' : 454545,
    'UK' : 989898,
    'France' : 54878,
    'Germany' : 45647,
    'Japan': 456789,
    'Canada' : 12346
}, name = 'gdp_countries')

gdp_as_pct = gdp_bln / gdp_bln.max() * 100
rounded_series = gdp_as_pct.apply(lambda x: f"{round(x, 2)}%")
print('Initial series:')
print(gdp_as_pct)

print('\nAfter apply')
print(rounded_series)


def convert(usd_value: float, currency: str, exchange_rates:dict[str, float]) -> float:
    if currency not in exchange_rates.keys():
        raise Exception(f'{currency} not exists')
    ex_rate = exchange_rates[currency]
    return usd_value / ex_rate

print('\nConvert using exchange rate:')
converted_gdp = gdp_bln.apply(func = convert,
                               currency='EUR',
                               exchange_rates= {
                                   'GBP' : 1.1,
                                   'EUR' : 1.23
                               })
print(converted_gdp)



