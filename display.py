from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.columns import Columns
from rich.text import Text

console = Console()

WEATHER_ICONS = {
    "clear sky": "☀️",
    "few clouds": "🌤️",
    "scattered clouds": "⛅",
    "broken clouds": "☁️",
    "overcast clouds": "☁️",
    "light rain": "🌦️",
    "moderate rain": "🌧️",
    "heavy rain": "⛈️",
    "thunderstorm": "⛈️",
    "snow": "❄️",
    "mist": "🌫️",
    "fog": "🌫️",
    "haze": "🌫️",
}

def get_icon(description):
    return WEATHER_ICONS.get(description.lower(),"🌡️")

def show_current_weather(data, units):
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]
    visibility = data.get("visibility",0)//1000

    unit_symbol = "°C" if units == "metric" else "°F"
    speed_unit = "m/s" if units == "metric" else "mph"
    icon = get_icon(description)

    table = Table(show_header=False, box=None, padding=(0,2))
    table.add_column("Label",style="bold cyan", width=18)
    table.add_column("Value", style="white")

    table.add_row("Temperature", f"{temp}{unit_symbol}")
    table.add_row("Feels Like", f"{feels_like}{unit_symbol}")
    table.add_row("Condition", f"{icon}  {description.title()}")
    table.add_row("Humidity", f"{humidity}%")
    table.add_row("Pressure", f"{pressure} hPa")
    table.add_row("Wind Speed", f"{wind_speed}{speed_unit}")
    table.add_row("Visibility", f"{visibility} km")

    panel = Panel(
        table,
        title=f"[bold yellow]📍 {city}, {country}[/bold yellow]",
        subtitle="[dim]Current Weather[/dim]",
        border_style="white"
    )

    console.print(panel)

def show_forecast(data, units):
    city = data["city"]["name"]
    country = data["city"]["country"]
    items = data["list"]

    unit_symbol = "°C" if units == "metric" else "°F"

    table = Table(
        title=f"📅 24-Hour Forecast — {city}, {country}",
        border_style="white",
        header_style="bold yellow"
    )

    table.add_column("Time",        style="yellow",  width=10)
    table.add_column("Condition",   style="white",   width=22)
    table.add_column("Temp",        style="magenta", width=8)
    table.add_column("Humidity",    style="cyan",    width=10)
    table.add_column("Wind",        style="green",   width=10)

    for item in items:
        time        = item["dt_txt"][11:16]          
        temp        = item["main"]["temp"]
        humidity    = item["main"]["humidity"]
        description = item["weather"][0]["description"]
        wind        = item["wind"]["speed"]
        icon        = get_icon(description)

        table.add_row(
            time,
            f"{icon} {description.title()}",
            f"{temp}{unit_symbol}",
            f"{humidity}%",
            f"{wind} m/s"
        )

    console.print(table)

def show_error(message):
    console.print(
        Panel(f"[red]❌ {message}[/red]", title="Error", border_style="red")
    )


def show_loading(city):
    console.print(f"\n[dim]Fetching weather for[/dim] [bold cyan]{city}[/bold cyan]...\n")

