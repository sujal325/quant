print('Price Breakout Alert System Initialized')
support_level = 1.1000
resistance_level = 1.1050
prices = [
    1.0985,  # clear breakdown
    1.0990,  # below support
    1.1002,  # just above support
    1.1015,  # inside range
    1.1025,  # inside range
    1.1040,  # near resistance
    1.1048,  # just below resistance
    1.1055,  # breakout
    1.1062,  # strong breakout
    1.1045,  # pullback into range
    1.1020,  # range again
    1.1008,  # near support
    1.0995   # breakdown again
]
for prices in prices:
    if prices>support_level:
        print('price is above support level we bought.')

    elif prices<resistance_level:
        print('price is below resistance level we sold.')
    else:
        continue