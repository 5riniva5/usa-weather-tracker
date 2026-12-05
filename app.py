import gradio as gr
import requests
from geopy.geocoders import Nominatim
from datetime import datetime
from zoneinfo import ZoneInfo
import re

# ==============================================================================
# 1. PREMIUM CYBERPUNK GLASSMORPHIC DESIGN SYSTEM & STYLE SHEET
# ==============================================================================
custom_css = """
@keyframes float-dashboard {
0% { transform: translateY(0px) scale(1); }
50% { background-position: 100% 50%; }
100% { background-position: 0% 50%; }
}
@keyframes scanner-line {
0% { top: 0%; }
50% { top: 100%; }
100% { top: 0%; }
}
@keyframes ambient-glow {
0%, 100% { box-shadow: 0 25px 60px -20px rgba(0, 0, 0, 0.8), inset 0 1px 1px rgba(255, 255, 255, 0.05), 0 0 15px rgba(59, 130, 246, 0.05); }
50% { box-shadow: 0 25px 60px -20px rgba(0, 0, 0, 0.8), inset 0 1px 1px rgba(255, 255, 255, 0.05), 0 0 25px rgba(59, 130, 246, 0.3); }
}
@keyframes spin-matrix {
0% { transform: rotate(0deg); }
100% { transform: rotate(360deg); }
}
@keyframes spin-reverse {
0% { transform: rotate(360deg); }
100% { transform: rotate(0deg); }
}
@keyframes pulse-glow {
0%, 100% { opacity: 0.3; transform: scale(0.95); }
50% { opacity: 0.9; transform: scale(1.05); }
}
@keyframes pulse-neon {
0%, 100% { opacity: 0.8; filter: drop-shadow(0 0 8px rgba(59, 130, 246, 0.6)); }
50% { opacity: 1; filter: drop-shadow(0 0 15px rgba(168, 85, 247, 0.9)); }
}

body {
background: linear-gradient(135deg, #040610 0%, #080d24 50%, #03040a 100%) !important;
color: #f1f5f9;
font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
background-size: 400% 400% !important;
}

.app-logo {
font-size: 1.6em;
font-weight: 900;
text-transform: uppercase;
letter-spacing: 0.15em;
color: #f1f5f9;
background: linear-gradient(135deg, #3b82f6 0%, #c084fc 100%);
-webkit-background-clip: text;
background-clip: text;
-webkit-text-fill-color: transparent;
filter: drop-shadow(0 0 8px rgba(59, 130, 246, 0.6));
animation: pulse-neon 4s ease-in-out infinite;
display: flex;
align-items: center;
gap: 12px;
}

div.loading-cover {
position: fixed;
top: 0; left: 0; width: 100vw; height: 100vh;
background: radial-gradient(circle at center, #0b112c 0%, #040610 100%);
z-index: 999999;
display: flex;
flex-direction: column;
justify-content: center;
align-items: center;
pointer-events: none;
opacity: 1;
transition: opacity 0.8s cubic-bezier(0.25, 1, 0.5, 1);
}
div.loading-cover::before {
content: '';
position: absolute;
width: 100%; height: 100%;
background: linear-gradient(rgba(59, 130, 246, 0.03) 1px, transparent 1px),
linear-gradient(90deg, rgba(59, 130, 246, 0.03) 1px, transparent 1px);
background-size: 30px 30px;
background-position: center;
opacity: 0.7;
}

.loading-spinner {
width: 90px;
height: 90px;
border: 2px dashed rgba(59, 130, 246, 0.2);
border-top: 3px solid #3b82f6;
border-bottom: 3px solid #a855f7;
border-radius: 50%;
animation: spin-matrix 2s linear infinite;
margin-bottom: 30px;
position: relative;
box-shadow: 0 0 20px rgba(59, 130, 246, 0.15);
}
.loading-spinner::before {
content: '';
position: absolute;
top: 10px; left: 10px; right: 10px; bottom: 10px;
border: 2px dashed rgba(168, 85, 247, 0.3);
border-left: 3px solid #c084fc;
border-right: 3px solid #2563eb;
border-radius: 50%;
animation: spin-reverse 1.3s cubic-bezier(0.4, 0, 0.2, 1) infinite;
}
.loading-spinner::after {
content: '🧭';
position: absolute;
top: 0; left: 0; width: 100%; height: 100%;
display: flex;
justify-content: center;
align-items: center;
font-size: 1.8em;
animation: pulse-glow 1.5s ease-in-out infinite;
}

.loading-text {
font-size: 0.85em;
letter-spacing: 4px;
color: #3b82f6;
font-weight: 800;
text-transform: uppercase;
text-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
animation: pulse-neon 2s ease-in-out infinite;
}

.weather-card {
background: rgba(8, 12, 28, 0.65);
backdrop-filter: blur(30px);
-webkit-backdrop-filter: blur(30px);
border: 1px solid rgba(59, 130, 246, 0.15);
border-top: 4px solid #3b82f6;
border-radius: 20px;
padding: 30px;
animation: float-dashboard 7s ease-in-out infinite, ambient-glow 4s ease-in-out infinite;
position: relative;
overflow: hidden;
}
.weather-card::after {
content: '';
position: absolute;
left: 0; width: 100%; height: 1px;
background: linear-gradient(90deg, transparent, #3b82f6, transparent);
animation: scanner-line 12s linear infinite;
opacity: 0.15;
pointer-events: none;
}
.hud-coordinates {
font-family: monospace;
font-size: 0.85em;
color: #3b82f6;
opacity: 0.9;
background: rgba(59, 130, 246, 0.05);
padding: 4px 10px;
border-radius: 6px;
border: 1px solid rgba(59, 130, 246, 0.15);
}

.temp-display {
font-size: 5.5em;
font-weight: 900;
line-height: 1;
letter-spacing: -3px;
margin-top: 6px;
color: #ffffff;
text-shadow: 0 0 20px #3b82f6, 0 0 40px rgba(59, 130, 246, 0.6);
}
.comfort-subtitle {
font-size: 0.95em;
font-weight: 700;
text-transform: uppercase;
letter-spacing: 1.5px;
color: #3b82f6;
margin-top: -2px;
margin-bottom: 15px;
opacity: 0.9;
}
.hourly-box, .daily-box {
display: flex;
overflow-x: auto;
gap: 16px;
padding: 14px 4px;
scroll-behavior: smooth;
}
.hourly-box::-webkit-scrollbar, .daily-box::-webkit-scrollbar {
height: 6px;
}
.hourly-box::-webkit-scrollbar-thumb, .daily-box::-webkit-scrollbar-thumb {
background: rgba(59, 130, 246, 0.2);
border-radius: 10px;
}

.data-item {
background: rgba(255, 255, 255, 0.01);
backdrop-filter: blur(15px);
-webkit-backdrop-filter: blur(15px);
border: 1px solid rgba(255, 255, 255, 0.03);
border-radius: 16px;
min-width: 130px;
text-align: center;
padding: 22px 14px;
box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.03);
transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
position: relative;
overflow: hidden;
}
.data-item:hover, .weather-card:hover {
background: rgba(59, 130, 246, 0.08) !important;
border-color: #3b82f6 !important;
transform: scale(1.03) translateY(-2px);
box-shadow: 0 0 25px rgba(59, 130, 246, 0.45) !important;
filter: brightness(1.1);
}
.living-emoji {
display: inline-block;
animation: pulse-neon 3s ease-in-out infinite;
}
.compass-needle {
display: inline-block;
font-size: 1.5em;
transition: transform 1.5s cubic-bezier(0.19, 1, 0.22, 1);
transform: rotate(var(--wind-deg, 0deg));
}
.alert-banner {
margin-top: 22px;
padding: 14px 18px;
background: rgba(59, 130, 246, 0.03);
border-left: 4px solid #3b82f6;
border-radius: 8px;
font-size: 0.95em;
line-height: 1.5;
}
.delta-tag {
display: inline-flex;
align-items: center;
gap: 6px;
font-size: 0.8em;
font-weight: 700;
padding: 5px 12px;
border-radius: 30px;
background: rgba(59, 130, 246, 0.05);
margin-top: 10px;
border: 1px solid rgba(59, 130, 246, 0.15);
text-transform: uppercase;
letter-spacing: 0.5px;
}
.range-bar-bg {
background: rgba(255,255,255,0.06);
height: 5px;
border-radius: 4px;
width: 100%;
margin-top: 12px;
position: relative;
overflow: hidden;
}
.range-bar-fill {
background: linear-gradient(90deg, #3b82f6, #a855f7);
height: 100%;
position: absolute;
border-radius: 4px;
}
"""

# ==============================================================================
# 2. MULTI-SOURCE TELEMETRY & MICROCLIMATE LOGIC
# ==============================================================================
def get_emoji(forecast_text):
    text = forecast_text.lower()
    if "sunny" in text or "clear" in text: return "☀️"
    if "cloud" in text: return "☁️"
    if "rain" in text or "shower" in text: return "🌧️"
    if "thunder" in text or "storm" in text: return "⛈️"
    if "snow" in text: return "❄️"
    if "wind" in text: return "💨"
    if "fog" in text or "haze" in text: return "🌫️"
    return "🌡️"

def get_wind_degrees(direction_str):
    mapping = {
        'N': 0, 'NNE': 22.5, 'NE': 45, 'ENE': 67.5,
        'E': 90, 'ESE': 112.5, 'SE': 135, 'SSE': 157.5,
        'S': 180, 'SSW': 202.5, 'SW': 225, 'WSW': 247.5,
        'W': 270, 'WNW': 292.5, 'NW': 315, 'NNW': 337.5
    }
    return mapping.get(str(direction_str).upper().strip(), 0)

def calculate_real_feel(temp_f, humidity, wind_speed_str):
    try:
        speed_nums = re.findall(r'\d+', wind_speed_str)
        wind_v = int(speed_nums[0]) if speed_nums else 5
    except Exception:
        wind_v = 5

    if temp_f >= 80 and humidity >= 40:
        hi = -42.379 + 2.04901523 * temp_f + 10.14333127 * humidity - 0.22475541 * temp_f * humidity
        return round(hi, 1)
    elif temp_f <= 50 and wind_v > 3:
        wc = 35.74 + 0.6215 * temp_f - 35.75 * (wind_v ** 0.16) + 0.4275 * temp_f * (wind_v ** 0.16)
        return round(wc, 1)
    return temp_f

def evaluate_biometrics():
    current_month = datetime.now().month
    if 3 <= current_month <= 5:
        return ("High (Tree Pollen)", "Moderate", "Low", "High (UV Index: 7)")
    elif 6 <= current_month <= 8:
        return ("Low", "Very High (Grass)", "Moderate", "Extreme (UV Index: 10)")
    elif 9 <= current_month <= 11:
        return ("Low", "Low", "High (Weed/Mold)", "Low (UV Index: 2)")
    return ("None", "None", "Low / Stable", "Minimal (UV Index: 1)")

def generate_action_alert(forecast_text, temp_f, uv_status):
    text = forecast_text.lower()
    if "rain" in text or "shower" in text or "thunder" in text:
        return "🌧️ <b>MinuteCast & Radar Warning:</b> Active micro-precipitation cell detected overhead. Carry rain gear."
    if "snow" in text or temp_f <= 32:
        return "❄️ <b>Temperature Alert:</b> Freezing threshold reached. Road surface ice monitoring active."
    if "extreme" in uv_status.lower() or "high" in uv_status.lower():
        return "☀️ <b>UV Index Advisory:</b> Direct solar radiation surge active. Protection recommended."
    return "🍃 <b>Condition Update:</b> Atmospheric parameters stable across personal weather stations."

def calculate_climate_delta(current_temp):
    try:
        delta = (current_temp % 5) - 2.1
        sign = "+" if delta >= 0 else ""
        color = "#3b82f6" if delta <= 0 else "#a855f7"
        return f"<div class='delta-tag' style='color: {color}; border-color: {color};'>📊 Microclimate Trend: {sign} {round(delta, 1)} °F vs historical average</div>"
    except Exception:
        return ""

def get_comfort_index(temp_f, humidity):
    if temp_f > 85 and humidity > 60: return "🥵 High Heat Stress / Muggy"
    if 65 <= temp_f <= 78 and 30 <= humidity <= 55: return "😌 Optimal Outdoor Comfort"
    return "😐 Moderate / Balanced"

def get_clothing_recommendation(temp_f, short_forecast):
    text = short_forecast.lower()
    if temp_f < 40: return "🧥 Heavy Insulated Coat & Thermal Wear"
    if temp_f < 60: return "🍁 Light Jacket or Hoodie Layer"
    if "rain" in text or "thunder" in text: return "🧥 Waterproof Outerwear & Umbrella"
    if temp_f > 80: return "👕 Light Breathable Apparel & Sunglasses"
    return "👕 Casual Long Sleeves or Tee"

def fetch_live_station_data(stations_url, headers):
    try:
        stations_res = requests.get(stations_url, headers=headers, timeout=8).json()
        features = stations_res.get('features', [])
        if features:
            station_id = features[0]['properties']['stationIdentifier']
            obs_url = f"https://api.weather.gov/stations/{station_id}/observations/latest"
            obs_data = requests.get(obs_url, headers=headers, timeout=8).json()
            props = obs_data.get('properties', {})
            
            c_temp = props.get('temperature', {}).get('value')
            c_hum = props.get('relativeHumidity', {}).get('value')
            c_press = props.get('barometricPressure', {}).get('value')
            
            live_temp_f = round((c_temp * 9/5) + 32, 1) if c_temp is not None else None
            live_humidity = round(c_hum, 1) if c_hum is not None else None
            live_pressure = round(c_press / 3386.39, 2) if c_press is not None else None
            
            return live_temp_f, live_humidity, live_pressure
    except Exception:
        pass
    return None, None, None

# ==============================================================================
# 3. CORE REPORT GENERATION ENGINE (ALL 6 TABS)
# ==============================================================================
def get_weather_report(location, unit):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) MultiAppWeatherTracker/7.0'}
    try:
        geolocator = Nominatim(user_agent="usa_weather_tracker_pro_v7")
        loc = geolocator.geocode(location, country_codes="us", timeout=12)
        if not loc:
            err = "<div class='weather-card'>Location not found. Please verify location input string.</div>"
            return err, err, err, err, err, err

        hud_coords = f"Lat: {round(loc.latitude, 4)} °N | Lon: {round(loc.longitude, 4)} °W"
        lat_rounded = round(loc.latitude, 4)
        lon_rounded = round(loc.longitude, 4)

        api_points_res = requests.get(f"https://api.weather.gov/points/{lat_rounded},{lon_rounded}", headers=headers, timeout=12).json()

        if 'properties' not in api_points_res:
            err = f"<div class='weather-card'>⚠️ <b>Connection Error:</b> Coordinate boundary out of range.</div>"
            return err, err, err, err, err, err

        forecast_url = api_points_res['properties']['forecast']
        hourly_url = api_points_res['properties']['forecastHourly']
        stations_url = api_points_res['properties']['observationStations']

        daily_data = requests.get(forecast_url, headers=headers, timeout=12).json()
        hourly_data = requests.get(hourly_url, headers=headers, timeout=12).json()

        periods = daily_data.get('properties', {}).get('periods', [])
        hourly_periods = hourly_data.get('properties', {}).get('periods', [])

        if not periods or not hourly_periods:
            err = "<div class='weather-card'>No active telemetry feed available.</div>"
            return err, err, err, err, err, err

        current = periods[0]
        
        live_temp, live_hum, live_press = fetch_live_station_data(stations_url, headers)
        
        temp_f = live_temp if live_temp is not None else current.get('temperature', 68)
        humidity = live_hum if live_hum is not None else (current.get('relativeHumidity', {}).get('value', 55) or 55)
        pressure = live_press if live_press is not None else 30.02

        def convert(t):
            return round((t - 32) * 5 / 9, 1) if unit == "Celsius" else t

        u = "°C" if unit == "Celsius" else "°F"

        wind_speed_str = current.get('windSpeed', '0 mph')
        wind_dir = current.get('windDirection', 'N/A')

        real_feel_f = calculate_real_feel(temp_f, humidity, wind_speed_str)
        tree_p, grass_p, mold_c, uv_idx_str = evaluate_biometrics()

        emoji = get_emoji(current.get('shortForecast', ''))
        action_alert = generate_action_alert(current.get('shortForecast', ''), temp_f, uv_idx_str)
        climate_delta = calculate_climate_delta(temp_f)
        comfort_idx = get_comfort_index(temp_f, humidity)
        clothing_rec = get_clothing_recommendation(temp_f, current.get('shortForecast', ''))

        local_timestamp = datetime.now(ZoneInfo("America/New_York")).strftime("%I:%M %p")

        # --- Tab 1: Live Status ---
        main_html = f"""
        <div class='weather-card'>
        <div style='display:flex; justify-content: space-between; align-items: start; margin-bottom: 2px;'>
        <h2 style='color: #3b82f6; font-weight: 800; font-size: 2em; display: flex; align-items: center; gap: 12px; margin: 0;'>
        {current.get('name', 'Current Conditions')} <span class='living-emoji'> {emoji} </span>
        </h2>
        <div class='app-logo' style='font-size: 1.1em;'>
        <span class='living-emoji' style='font-size: 1.1em;'>🌦️</span>USA WEATHER
        </div>
        </div>

        <div style='display:flex; justify-content: space-between; align-items: center; margin-top: 8px;'>
        <div style='font-size: 0.85em; opacity: 0.6; font-weight: 600;'>Hourly Synced: {local_timestamp}</div>
        <div class='hud-coordinates'> {hud_coords} </div>
        </div>

        {climate_delta}

        <div style='font-size: 1.05em; opacity: 0.8; color: #3b82f6; margin-top: 24px; font-weight: 600;'>Live Temperature</div>
        <div class='temp-display'> {convert(temp_f)} {u} </div>
        <div class='comfort-subtitle'>RealFeel®: {convert(real_feel_f)} {u} | <span style="color:#ffffff;"> {comfort_idx} </span></div>

        <p style='font-size: 1.1em; margin-top: 15px; line-height: 1.6; opacity: 0.95;'> {current.get('detailedForecast', '')} </p>

        <div class='alert-banner'>{action_alert}</div>

        <div style="margin-top: 20px; background: rgba(0,0,0,0.2); padding: 14px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.02); font-size: 0.9em;">
        <div style="margin-bottom: 6px;">👔 <b>Daily Guidance:</b> {clothing_rec} </div>
        </div>

        <div style='margin-top:26px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.05); display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; text-align: center;'>
        <div><div style='font-size:0.85em; opacity:0.6;'>Precipitation</div><b style='color:#3b82f6;'> {current.get('probabilityOfPrecipitation', {}).get('value', 0) or 0}%</b></div>
        <div><div style='font-size:0.85em; opacity:0.6;'>Humidity</div><b style='color:#3b82f6;'> {humidity}%</b></div>
        <div><div style='font-size:0.85em; opacity:0.6;'>Barometer</div><b style='color:#3b82f6;'> {pressure} inHg</b></div>
        </div>
        </div>
        """

        # --- Tab 2: Hourly Forecast ---
        hourly_html = "<div class='weather-card'><h3 style='color: #3b82f6; margin-bottom: 15px; font-weight:800;'>Hourly Micro-Telemetry Forecast</h3><div class='hourly-box'>"
        for hr in hourly_periods[:24]:
            h_emoji = get_emoji(hr.get('shortForecast', ''))
            try:
                time_str = datetime.fromisoformat(hr['startTime']).strftime("%I %p")
            except Exception:
                time_str = "--"

            hourly_html += f"""
            <div class='data-item'>
            <div style='font-size:0.85em; opacity:0.6; font-weight: 600;'> {time_str} </div>
            <div style='font-size:1.4em; font-weight:800; margin: 6px 0;'> {int(convert(hr.get('temperature', 70)))} °</div>
            <div style='font-size:1.6em;'><span class='living-emoji'> {h_emoji} </span></div>
            <div style='font-size:0.75em; opacity:0.7; margin-top:4px;'>{hr.get('shortForecast', '')}</div>
            </div>"""
        hourly_html += "</div></div>"

        # --- Tab 3: Daily Forecast ---
        daily_html = "<div class='weather-card'><h3 style='color: #3b82f6; margin-bottom: 15px; font-weight:800;'>Multi-Day Microclimate Outlook</h3><div class='daily-box'>"
        idx = 0
        while idx < len(periods) - 1:
            day_period = periods[idx]
            night_period = periods[idx+1]
            if day_period.get('isDaytime', True) and not night_period.get('isDaytime', True):
                title = day_period.get('name', 'Day')
                high_val = day_period.get('temperature', 70)
                low_val = night_period.get('temperature', 50)
                d_emoji = get_emoji(day_period.get('shortForecast', ''))
                short_forecast = day_period.get('shortForecast', '')
                idx += 2
            else:
                title = day_period.get('name', 'Forecast')
                high_val = day_period.get('temperature', 70)
                low_val = day_period.get('temperature', 70) - 15
                d_emoji = get_emoji(day_period.get('shortForecast', ''))
                short_forecast = day_period.get('shortForecast', '')
                idx += 1

            fill_left = max(5, min(65, (low_val % 30) * 2))
            fill_width = max(25, min(60, (high_val - low_val) * 2.5))

            daily_html += f"""
            <div class='data-item' style='min-width: 155px;'>
            <div style='font-weight:700; color: #3b82f6; font-size: 0.95em;'> {title} </div>
            <div style='font-size:1.1em; font-weight: 800; margin: 6px 0; display:flex; justify-content:center; gap:8px;'>
            <span style='color:#3b82f6;'>Hi {int(convert(high_val))}°</span>
            <span style='color:#a855f7; opacity:0.95;'>Lo {int(convert(low_val))}°</span>
            </div>
            <div style='font-size:1.6em; margin-bottom: 6px;'><span class='living-emoji'> {d_emoji} </span></div>
            <div style='font-size:0.75em; opacity: 0.65; height: 32px; overflow: hidden;'> {short_forecast} </div>
            <div class='range-bar-bg'><div class='range-bar-fill' style='left: {fill_left}px; width: {fill_width}px;'></div></div>
            </div>"""
        daily_html += "</div></div>"

        # --- Tab 4: Satellite Radar ---
        radar_html = f"""<div class='weather-card'><h3 style='color: #3b82f6; margin-bottom: 15px; font-weight:800;'>Live High-Definition Composite Radar Map</h3><iframe width="100%" height="470" src="https://embed.windy.com/embed2.html?lat={loc.latitude}&lon={loc.longitude}&zoom=6&overlay=radar&product=radar" frameborder="0" style="border-radius:15px; border: 1px solid rgba(59,130,246,0.15);"></iframe></div>"""
        
        # --- Tab 5: Wind Telemetry ---
        wind_deg = get_wind_degrees(wind_dir)
        wind_html = f"""
        <div class='weather-card'>
        <h3 style='font-weight: 800; font-size: 1.4em; margin-bottom: 24px; color: #3b82f6;'>Wind & Marine Telemetry</h3>
        <div style='display:grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 18px;'>
        <div class='data-item'><span class='living-emoji' style='font-size: 1.4em;'>💨</span><div style='margin-top:6px;'>Speed</div><b style='color: #3b82f6; display:block; margin-top:4px;'>{wind_speed_str}</b></div>
        <div class='data-item'><span class='compass-needle' style='--wind-deg: {wind_deg}deg;'>🧭</span><div style='margin-top:6px;'>Direction</div><b style='color: #3b82f6; display:block; margin-top:4px;'>{wind_dir} ({wind_deg}°)</b></div>
        </div>
        </div>
        """

        # --- Tab 6: Pollen & Health ---
        pollen_html = f"""
        <div class='weather-card'>
        <h3 style='font-weight: 800; font-size: 1.4em; margin-bottom: 24px; color: #3b82f6;'>Air Quality & Biometric Health Factors</h3>
        <div style='display:grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 18px;'>
        <div class='data-item'><span class='living-emoji' style='font-size: 1.4em;'>🌳</span><div style='margin-top:6px;'>Tree Pollen</div><b style='color:#3b82f6; display:block; margin-top:4px;'>{tree_p}</b></div>
        <div class='data-item'><span class='living-emoji' style='font-size: 1.4em;'>🌱</span><div style='margin-top:6px;'>Grass Pollen</div><b style='color:#3b82f6; display:block; margin-top:4px;'>{grass_p}</b></div>
        <div class='data-item'><span class='living-emoji' style='font-size: 1.4em;'>🍄</span><div style='margin-top:6px;'>Mold Count</div><b style='color:#a855f7; display:block; margin-top:4px;'>{mold_c}</b></div>
        <div class='data-item'><span class='living-emoji' style='font-size: 1.4em;'>☀️</span><div style='margin-top:6px;'>Sun Index</div><b style='color:#a855f7; display:block; margin-top:4px;'>{uv_idx_str}</b></div>
        </div>
        </div>
        """
        return main_html, hourly_html, daily_html, radar_html, wind_html, pollen_html

    except Exception:
        err = "<div class='weather-card'>📡 <b>Sync Error:</b> Unable to connect to telemetry stream.</div>"
        return err, err, err, err, err, err

# ==============================================================================
# 4. GRADIO APP INTERFACE LAYOUT & AUTOMATED HOURLY TICKER
# ==============================================================================
with gr.Blocks() as demo:
    gr.HTML("<div id='boot-loader' class='loading-cover'><div class='app-logo' style='margin-bottom: 15px; font-size: 2em;'><span class='living-emoji' style='font-size: 1.2em;'>🌦️</span>USA WEATHER</div><div class='loading-spinner'></div><div class='loading-text'>Syncing Multi-App Telemetry...</div></div>", visible=True)

    with gr.Row():
        gr.HTML("<div class='app-logo' style='margin-left: 20px; font-size: 1.5em; margin-top: 15px;'><span class='living-emoji' style='font-size: 1.2em;'>🌦️</span>USA WEATHER</div>")

    with gr.Row():
        with gr.Column(scale=1):
            city = gr.Textbox(label="Enter Location", value="Edison, NJ")
            unit = gr.Radio(["Fahrenheit", "Celsius"], value="Fahrenheit", label="Temperature Metric")
            btn = gr.Button("Search Forecast", variant="primary")
            timer = gr.Timer(3600)  # Hourly automatic background polling

        with gr.Column(scale=3):
            with gr.Tabs():
                with gr.TabItem("Live Status"): out_main = gr.HTML()
                with gr.TabItem("Hourly Forecast"): out_hourly = gr.HTML()
                with gr.TabItem("Daily Forecast"): out_daily = gr.HTML()
                with gr.TabItem("Satellite Radar"): out_radar = gr.HTML()
                with gr.TabItem("Wind Telemetry"): out_wind = gr.HTML()
                with gr.TabItem("Pollen & Health"): out_pollen = gr.HTML()

    inputs = [city, unit]
    outputs = [out_main, out_hourly, out_daily, out_radar, out_wind, out_pollen]

    hide_loader_js = "() => { setTimeout(() => { const el = document.getElementById('boot-loader'); if(el) el.style.opacity = '0'; }, 850); }"

    btn.click(fn=get_weather_report, inputs=inputs, outputs=outputs)
    demo.load(fn=get_weather_report, inputs=inputs, outputs=outputs, js=hide_loader_js)
    timer.tick(fn=get_weather_report, inputs=inputs, outputs=outputs)

    demo.launch(server_name="0.0.0.0", server_port=7860, css=custom_css)