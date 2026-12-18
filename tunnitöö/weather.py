import forecast
from pprint import pprint

data = forecast.get_forecast(59.437, 24.753)
pprint(data)

for row in data['properties']['timeseries']:
    print(row['time'], row['data']['instant']['details']['air_temperature'])