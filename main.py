import pandas as pd
import requests
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def main():
    city_name=input("Введите название города: ").capitalize()
    start_date=input("Введите начальную дату в формате YYYY-MM-DD: ")
    end_date=input("Введите конечную дату в формате YYYY-MM-DD: ")
    data_set="geonames-postal-code@public/records"
    url=f"https://data.opendatasoft.com/api/explore/v2.1/catalog/datasets/{data_set}"
    params={
        "limit":20,
        "where":f'place_name: "{city_name}" and country_code:"RU"'
    }
    response=requests.get(url,params=params)
    response.raise_for_status()
    coordinates=response.json()
    if coordinates["total_count"]==0:
        print("Город не найден")
        exit()
    latitude=coordinates["results"][0]["latitude"]
    longitude=coordinates["results"][0]["longitude"]
    url="https://archive-api.open-meteo.com/v1/era5"
    params={
        "latitude":latitude,
        "longitude":longitude,
        "start_date":start_date,
        "end_date":end_date,
        "hourly":"temperature_2m"
    }
    response=requests.get(url,params=params)
    response.raise_for_status()
    weather_data=response.json()
    temperature_value=weather_data["hourly"]["temperature_2m"]
    tempеrature_date=weather_data["hourly"]["time"]
    df = pd.DataFrame(list(zip(tempеrature_date, temperature_value)), columns=['date','temp'])
    df['date'] = pd.to_datetime(df['date'])
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.plot(df['date'], df['temp'])
    plt.xlabel('Даты')
    plt.ylabel('Температуры (°C)')
    plt.title(f'График температуры в {city_name}')
    plt.show()


if __name__ == '__main__':
    main()