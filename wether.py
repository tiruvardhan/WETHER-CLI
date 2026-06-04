import argparse
import sys

from api import get_current_weather, get_forecast
from display import show_current_weather, show_error, show_forecast, show_loading

def main():
    parser = argparse.ArgumentParser(
        description="🌤️  Weather CLI — Get current weather and forecasts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=
        """
        Examples:
        python wether.py --city London
        python wether.py --city "New York" --units imperial
        python wether.py --city TOKYO --forecast
        """
    )

    parser.add_argument(
        "--city",
        type=str,
        required=True,
        help="City name"
    )

    parser.add_argument(
        "--units",
        type=str,
        default="metric",
        choices=["metric","imperial"],
        help="metric=Celsius | imperial = Fahrenheit"
    )

    parser.add_argument(
        "--forecast",
        action="store_true",
        default=False,
        help="Show 24-hour forecast instead of current weather"
    )

    args = parser.parse_args()

    show_loading(args.city)

    try:
        if args.forecast:
            data = get_forecast(args.city, args.units)
            show_forecast(data, args.units)
        else:
            data = get_current_weather(args.city, args.units)
            show_current_weather(data, args.units)
    except Exception as e: 
        show_error(str(e))
        sys.exit(1)

if __name__=="__main__":
    main()
