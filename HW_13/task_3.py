class ExchangeRates:
    '''
    - Initializes with a dictionary or list of (currency, rate) pairs
    - Allows attribute access to currency rates 
    - Supports dynamic conversion methods like rates.change_usd_euro(amount)
    - Allows updating known currency rates 
    '''
    def __init__(self, rates):
        self.__dict__["rates"] = dict(rates)

    def __getattr__(self, name):
        if name in self.__dict__["rates"]:
            return self.__dict__["rates"][name]

        if name.startswith("change_"):
            parts = name.split("_")
            if len(parts) == 3:
                from_curr = parts[1]
                to_curr = parts[2]
                def converter(amount):
                    rate_from = self.__dict__["rates"][from_curr]
                    rate_to = self.__dict__["rates"][to_curr]
                    return amount * rate_from / rate_to
                return converter

        raise AttributeError("Unknown attribute or operation")

    def __setattr__(self, name, value):
        if name in self.__dict__["rates"]:
            self.__dict__["rates"][name] = value
        else:
            raise AttributeError("Can't set unknown currency")

rates_data = {
    "usd": 1.75,
    "euro": 1.95,
    "gbp": 2.9,
    "lv": 1.0
}

rates = ExchangeRates(rates_data)

print(rates.usd)                   # 1.75
print(rates.euro)                 # 1.95
print(rates.change_lv_usd(1.5))   # Converts 1.5 lv to usd
rates.usd = 1.99
print(rates.usd)                  # 1.99 after change


# tuple example - still converted to dict
data = [("usd", 1.75), ("euro", 1.95), ("gbp", 2.9)]
rates = ExchangeRates(data)

print(rates.usd)  # 1.75
print(rates.change_usd_euro(1))  # Converts 1 USD to EURO