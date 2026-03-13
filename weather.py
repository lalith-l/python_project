# Weather App (API Call) - Standalone Version
import requests
import json
from datetime import datetime

class WeatherApp:
    def __init__(self):
        # Using OpenWeatherMap API (free tier)
        # Get your free API key from: https://openweathermap.org/api
        self.api_key = "your_api_key_here"  # Replace with your actual API key
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "http://api.openweathermap.org/data/2.5/forecast"
        
        # Check if using demo mode
        self.demo_mode = self.api_key == "your_api_key_here"
    
    def get_weather(self, city):
        if self.demo_mode:
            return self.demo_weather_data(city)
        
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'  # Use Celsius
            }
            
            print(f"🔍 Fetching weather data for {city}...")
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                return None  # City not found
            elif response.status_code == 401:
                print("❌ Invalid API key! Please check your API key.")
                return False
            else:
                print(f"❌ API Error: {response.status_code}")
                return False
        
        except requests.exceptions.Timeout:
            print("❌ Request timed out. Please try again.")
            return False
        except requests.exceptions.ConnectionError:
            print("❌ Network error. Please check your internet connection.")
            return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def demo_weather_data(self, city):
        """Demo data when API key is not provided"""
        import random
        
        # Generate realistic demo data
        temp = round(random.uniform(15, 35), 1)
        humidity = random.randint(40, 80)
        
        weather_conditions = [
            {'main': 'Clear', 'description': 'clear sky', 'icon': '01d'},
            {'main': 'Clouds', 'description': 'scattered clouds', 'icon': '03d'},
            {'main': 'Rain', 'description': 'light rain', 'icon': '10d'},
            {'main': 'Thunderstorm', 'description': 'thunderstorm', 'icon': '11d'},
            {'main': 'Snow', 'description': 'light snow', 'icon': '13d'}
        ]
        
        weather = random.choice(weather_conditions)
        
        demo_data = {
            'name': city.title(),
            'main': {
                'temp': temp,
                'feels_like': temp + random.uniform(-2, 3),
                'humidity': humidity,
                'pressure': random.randint(1000, 1025),
                'temp_min': temp - random.uniform(2, 5),
                'temp_max': temp + random.uniform(2, 5)
            },
            'weather': [weather],
            'wind': {
                'speed': round(random.uniform(0, 15), 1),
                'deg': random.randint(0, 360)
            },
            'sys': {
                'country': 'DEMO',
                'sunrise': 1643000000,
                'sunset': 1643040000
            },
            'visibility': random.randint(5000, 10000),
            'clouds': {
                'all': random.randint(0, 100)
            }
        }
        return demo_data
    
    def get_weather_emoji(self, weather_main, icon):
        """Get appropriate emoji for weather condition"""
        weather_emojis = {
            'Clear': '☀️',
            'Clouds': '☁️',
            'Rain': '🌧️',
            'Drizzle': '🌦️',
            'Thunderstorm': '⛈️',
            'Snow': '❄️',
            'Mist': '🌫️',
            'Fog': '🌫️',
            'Haze': '🌫️'
        }
        
        return weather_emojis.get(weather_main, '🌤️')
    
    def display_weather(self, data):
        if data is None:
            print("❌ City not found! Please check the spelling.")
            return
        elif data is False:
            print("❌ Unable to fetch weather data. Please try again later.")
            return
        
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        temp_min = data['main'].get('temp_min', temp)
        temp_max = data['main'].get('temp_max', temp)
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        weather_main = data['weather'][0]['main']
        description = data['weather'][0]['description'].title()
        wind_speed = data['wind']['speed']
        visibility = data.get('visibility', 0) / 1000  # Convert to km
        
        emoji = self.get_weather_emoji(weather_main, data['weather'][0].get('icon', ''))
        
        print(f"\n{emoji} Weather in {city}, {country}")
        print("=" * 50)
        print(f"🌡️  Temperature: {temp}°C (feels like {feels_like:.1f}°C)")
        print(f"📊 Min/Max: {temp_min:.1f}°C / {temp_max:.1f}°C")
        print(f"☁️  Condition: {description}")
        print(f"💧 Humidity: {humidity}%")
        print(f"📈 Pressure: {pressure} hPa")
        print(f"💨 Wind Speed: {wind_speed} m/s")
        if visibility > 0:
            print(f"👁️  Visibility: {visibility:.1f} km")
        
        # Add current time
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"🕐 Updated: {current_time}")
        
        # Weather recommendations
        self.weather_recommendations(temp, description.lower(), wind_speed, humidity)
    
    def weather_recommendations(self, temp, description, wind_speed, humidity):
        print(f"\n💡 Recommendations:")
        
        # Temperature recommendations
        if temp >= 30:
            print("🔥 It's hot! Stay hydrated, wear light colors, seek shade.")
        elif temp >= 25:
            print("☀️ Warm weather! Great for outdoor activities.")
        elif temp >= 15:
            print("🌤️ Pleasant weather! Perfect for a walk.")
        elif temp >= 5:
            print("🧥 Cool weather, consider wearing a jacket.")
        else:
            print("🧊 It's cold! Bundle up with warm clothes.")
        
        # Weather condition recommendations
        if 'rain' in description or 'drizzle' in description:
            print("☔ Don't forget your umbrella and waterproof jacket!")
        elif 'thunderstorm' in description:
            print("⛈️ Stay indoors! Avoid outdoor activities during thunderstorms.")
        elif 'snow' in description:
            print("❄️ Drive carefully! Roads may be slippery and visibility reduced.")
        elif 'fog' in description or 'mist' in description:
            print("🌫️ Low visibility! Drive carefully and use headlights.")
        elif 'clear' in description:
            print("🌞 Perfect weather for outdoor plans!")
        
        # Wind recommendations
        if wind_speed > 10:
            print("💨 Very windy! Secure loose items and be cautious outdoors.")
        elif wind_speed > 5:
            print("🌬️ Breezy conditions, great for flying kites!")
        
        # Humidity recommendations
        if humidity > 80:
            print("💧 Very humid! You might feel warmer than the actual temperature.")
        elif humidity < 30:
            print("🏜️ Low humidity! Stay hydrated and use moisturizer.")
    
    def get_multiple_cities(self, cities):
        results = {}
        print(f"\n🌍 Fetching weather for {len(cities)} cities...")
        print("-" * 40)
        
        for i, city in enumerate(cities, 1):
            print(f"[{i}/{len(cities)}] Getting weather for {city}...")
            data = self.get_weather(city)
            results[city] = data
            
            if data is None:
                print(f"   ❌ {city} not found")
            elif data is False:
                print(f"   ❌ Error getting data for {city}")
            else:
                temp = data['main']['temp']
                condition = data['weather'][0]['description']
                print(f"   ✅ {city}: {temp}°C, {condition}")
        
        return results
    
    def compare_cities(self, cities_data):
        print(f"\n🌍 Weather Comparison")
        print("=" * 70)
        
        valid_cities = {city: data for city, data in cities_data.items() if data and data is not None}
        
        if not valid_cities:
            print("❌ No valid weather data to compare!")
            return
        
        # Find interesting comparisons
        temps = {city: data['main']['temp'] for city, data in valid_cities.items()}
        humidity_data = {city: data['main']['humidity'] for city, data in valid_cities.items()}
        
        if len(temps) > 1:
            hottest = max(temps, key=temps.get)
            coldest = min(temps, key=temps.get)
            most_humid = max(humidity_data, key=humidity_data.get)
            least_humid = min(humidity_data, key=humidity_data.get)
            
            print(f"🔥 Hottest: {hottest} ({temps[hottest]:.1f}°C)")
            print(f"🧊 Coldest: {coldest} ({temps[coldest]:.1f}°C)")
            print(f"💧 Most Humid: {most_humid} ({humidity_data[most_humid]}%)")
            print(f"🏜️  Least Humid: {least_humid} ({humidity_data[least_humid]}%)")
            
            temp_diff = temps[hottest] - temps[coldest]
            print(f"🌡️  Temperature Range: {temp_diff:.1f}°C difference")
        
        print(f"\n📋 Detailed Comparison:")
        print(f"{'City':15} | {'Temp':>8} | {'Humidity':>8} | {'Condition':20}")
        print("-" * 70)
        
        for city, data in valid_cities.items():
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            condition = data['weather'][0]['description']
            emoji = self.get_weather_emoji(data['weather'][0]['main'], '')
            
            print(f"{city:15} | {temp:>6.1f}°C | {humidity:>6}% | {emoji} {condition}")
    
    def setup_api_key(self):
        print(f"\n🔑 API Key Setup")
        print("=" * 40)
        print("To get real weather data, you need a free API key:")
        print("1. Go to: https://openweathermap.org/api")
        print("2. Sign up for a free account")
        print("3. Get your API key")
        print("4. Replace 'your_api_key_here' in the code")
        print("\n⚠️  Note: It may take a few minutes for new API keys to activate")
        
        api_key = input("\nEnter your API key (or press Enter to continue with demo): ").strip()
        if api_key:
            self.api_key = api_key
            self.demo_mode = False
            print("✅ API key set! Testing connection...")
            # Test with a known city
            test_data = self.get_weather("London")
            if test_data and test_data is not None:
                print("🎉 API key works! You now have access to real weather data.")
            else:
                print("❌ API key test failed. Using demo mode.")
                self.demo_mode = True
                self.api_key = "your_api_key_here"

def weather_app():
    print("🌤️  Welcome to Weather App!")
    print("=" * 50)
    
    app = WeatherApp()
    
    if app.demo_mode:
        print("⚠️  DEMO MODE: Using sample weather data")
        print("For real weather data, you need a free API key from OpenWeatherMap")
        
        setup_key = input("Would you like to set up your API key now? (y/n): ").lower()
        if setup_key.startswith('y'):
            app.setup_api_key()
    
    while True:
        print(f"\n=== Weather App Menu ===")
        print("1. 🌡️  Get weather for a city")
        print("2. 🌍 Compare multiple cities")
        print("3. 🔑 Setup/Change API key")
        print("4. 💡 Weather tips & info")
        print("5. 🌈 About this app")
        print("6. 🚪 Exit")
        
        choice = input("\nChoose option (1-6): ").strip()
        
        if choice == '1':
            city = input("\n🏙️  Enter city name (or 'city, country' for better accuracy): ").strip()
            if not city:
                print("❌ City name cannot be empty!")
                continue
            
            data = app.get_weather(city)
            app.display_weather(data)
        
        elif choice == '2':
            cities_input = input("\n🌍 Enter cities separated by commas: ").strip()
            if not cities_input:
                print("❌ Please enter at least one city!")
                continue
            
            cities = [city.strip() for city in cities_input.split(',')]
            cities = [city for city in cities if city]  # Remove empty strings
            
            if len(cities) < 2:
                print("❌ Please enter at least 2 cities for comparison!")
                continue
            
            cities_data = app.get_multiple_cities(cities)
            app.compare_cities(cities_data)
        
        elif choice == '3':
            app.setup_api_key()
        
        elif choice == '4':
            print(f"\n🌦️  Weather Tips & Information")
            print("=" * 40)
            print("📋 General Tips:")
            print("• Check weather before planning outdoor activities")
            print("• Layer clothing when temperature varies throughout the day")
            print("• Stay hydrated in hot weather (>30°C)")
            print("• Carry an umbrella when rain probability > 50%")
            print("• Drive carefully in adverse weather conditions")
            print("\n🌡️  Temperature Guide:")
            print("• 30°C+: Very hot - stay cool and hydrated")
            print("• 25-30°C: Warm - great for outdoor activities")
            print("• 15-25°C: Pleasant - ideal weather")
            print("• 5-15°C: Cool - light jacket recommended")
            print("• Below 5°C: Cold - warm clothing needed")
            print("\n💨 Wind Speed Guide:")
            print("• 0-5 m/s: Light breeze")
            print("• 5-10 m/s: Moderate breeze")  
            print("• 10-15 m/s: Strong breeze - hold onto hats!")
            print("• 15+ m/s: Very strong - be cautious outdoors")
        
        elif choice == '5':
            print(f"\n🌈 About Weather App")
            print("=" * 40)
            print("📱 Version: 2.0")
            print("🔌 Data Source: OpenWeatherMap API")
            print("🌍 Coverage: Worldwide weather data")
            print("⚡ Features:")
            print("  • Real-time weather information")
            print("  • Multi-city comparison")
            print("  • Weather recommendations")
            print("  • Demo mode for testing")
            print("\n👨‍💻 Created with Python")
            print("🆓 Free to use and modify")
        
        elif choice == '6':
            print("\n🌤️  Thank you for using Weather App!")
            print("☀️  Stay safe and weather-aware!")
            if app.demo_mode:
                print("💡 Remember: Get a free API key for real weather data!")
            break
        
        else:
            print("❌ Invalid option! Please choose 1-6.")

if __name__ == "__main__":
    weather_app()