import random
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="Weather Decision Support System",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1E88E5;
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #555;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .recommendation-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    .weather-icon {
        font-size: 3rem;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

def generate_weather_forecast():
    """Generate 7-day weather forecast with random values"""
    weather_conditions = ["☀️ Sunny", "🌧️ Rainy", "☁️ Cloudy", "⛈️ Stormy", "💨 Windy", "🌫️ Foggy"]
    forecast = []
    
    for day in range(7):
        temp = random.randint(15, 45)
        humidity = random.randint(30, 95)
        wind_speed = random.randint(0, 50)
        condition = random.choice(weather_conditions)
        
        forecast.append({
            "day": day + 1,
            "date": (datetime.now() + timedelta(days=day)).strftime("%A, %B %d"),
            "temperature": temp,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "condition": condition
        })
    
    return forecast

def get_retail_recommendations(weather_data):
    """Generate recommendations for retail sector"""
    recommendations = []
    impact_score = 0
    
    temp = weather_data['temperature']
    humidity = weather_data['humidity']
    condition = weather_data['condition']
    
    if temp > 30:
        recommendations.append("☀️ **HIGH TEMPERATURE ALERT:** Increase stock of cooling products (ACs, fans, coolers, ice cream, cold drinks)")
        recommendations.append("📈 Promote summer collection and sunscreen products")
        impact_score += 30
    
    if temp < 18:
        recommendations.append("❄️ **LOW TEMPERATURE ALERT:** Increase stock of winter products (jackets, heaters, blankets, hot beverages)")
        recommendations.append("🔥 Promote warm clothing and heating appliances")
        impact_score += 30
    
    if "Rainy" in condition or "Stormy" in condition:
        recommendations.append("🌧️ **RAINY/STORM ALERT:** Expected reduction in customer footfall")
        recommendations.append("☔ Increase stock of umbrellas, raincoats, and waterproof gear")
        recommendations.append("📦 Consider increasing online delivery promotions")
        impact_score += 40
    
    if humidity > 80:
        recommendations.append("💧 **HIGH HUMIDITY:** Promote dehumidifiers and anti-fungal products")
        impact_score += 15
    
    if "Windy" in condition:
        recommendations.append("💨 **WINDY CONDITIONS:** Secure outdoor displays and signage")
        impact_score += 10
    
    return recommendations, impact_score

def get_logistics_recommendations(weather_data):
    """Generate recommendations for logistics sector"""
    recommendations = []
    impact_score = 0
    
    condition = weather_data['condition']
    wind_speed = weather_data['wind_speed']
    humidity = weather_data['humidity']
    
    if "Rainy" in condition or "Stormy" in condition:
        recommendations.append("⚠️ **DELAY WARNING:** Rainy/Stormy conditions will cause delivery delays")
        recommendations.append("🚚 Increase delivery timelines by 2-3 hours")
        recommendations.append("🛡️ Ensure waterproof packaging for all shipments")
        impact_score += 50
    
    if wind_speed > 30:
        recommendations.append("💨 **HIGH WIND SPEED WARNING:** Delivery delays expected for 2-wheelers and light vehicles")
        recommendations.append("🚛 Use heavy vehicles for critical deliveries")
        impact_score += 30
    
    if "Foggy" in condition:
        recommendations.append("🌫️ **FOG ALERT:** Reduce vehicle speed, maintain safe distance")
        recommendations.append("⚠️ Expect 1-2 hour delays in morning deliveries")
        impact_score += 25
    
    if humidity > 85:
        recommendations.append("💧 **HIGH HUMIDITY:** Use moisture-resistant packaging for sensitive goods")
        impact_score += 15
    
    if "Sunny" in condition and wind_speed < 20:
        recommendations.append("✅ **IDEAL CONDITIONS:** No delays expected, optimize routes for efficiency")
        impact_score = 5
    
    return recommendations, impact_score

def get_agriculture_recommendations(weather_data):
    """Generate recommendations for agriculture sector"""
    recommendations = []
    impact_score = 0
    
    temp = weather_data['temperature']
    humidity = weather_data['humidity']
    condition = weather_data['condition']
    wind_speed = weather_data['wind_speed']
    
    if humidity < 40 and temp > 30:
        recommendations.append("💧 **IRRIGATION ADVISORY:** Low humidity and high temperature detected")
        recommendations.append("🚿 Increase irrigation frequency, water crops in early morning or late evening")
        recommendations.append("🌾 Consider drip irrigation to conserve water")
        impact_score += 40
    elif humidity < 45:
        recommendations.append("💧 **LOW HUMIDITY ALERT:** Monitor soil moisture levels")
        recommendations.append("🚿 Light irrigation recommended")
        impact_score += 20
    
    if "Rainy" in condition or "Stormy" in condition:
        recommendations.append("🌧️ **RAIN ALERT:** Delay fertilizer and pesticide application")
        recommendations.append("🚜 Ensure proper drainage in fields to prevent waterlogging")
        recommendations.append("📦 Cover harvested crops to prevent damage")
        impact_score += 35
    
    if temp > 35:
        recommendations.append("🌡️ **EXTREME HEAT WARNING:** Protect crops with shade nets")
        recommendations.append("💧 Increase watering schedule for heat-sensitive crops")
        impact_score += 30
    
    if temp < 12:
        recommendations.append("❄️ **FROST WARNING:** Cover sensitive crops with plastic or straw")
        recommendations.append("🔥 Consider using frost protection methods")
        impact_score += 35
    
    if wind_speed > 35:
        recommendations.append("💨 **HIGH WIND ALERT:** Secure greenhouses and trellises")
        recommendations.append("🌽 Delay sowing/planting activities until winds subside")
        impact_score += 25
    
    if "Sunny" in condition and 18 <= temp <= 30 and 40 <= humidity <= 70:
        recommendations.append("✅ **IDEAL GROWING CONDITIONS:** Perfect for most crops")
        recommendations.append("🌱 Consider this window for planting/sowing activities")
        impact_score = 10
    
    return recommendations, impact_score

def main():
    # Header
    st.markdown('<h1 class="main-header">🌤️ Weather Decision Support System</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Powered Business Intelligence Tool for Weather-Based Decision Making</p>', unsafe_allow_html=True)
    
    # Sidebar for controls
    with st.sidebar:
        st.header("🎮 Controls")
        
        if st.button("🔄 Generate New Forecast", use_container_width=True):
            st.session_state.forecast = generate_weather_forecast()
            st.rerun()
        
        st.markdown("---")
        
        st.header("ℹ️ About")
        st.info("""
        This system simulates weather conditions and provides 
        business intelligence insights for:
        - 🏬 **Retail** - Stock management and promotions
        - 🚚 **Logistics** - Delivery planning and risk assessment  
        - 🌾 **Agriculture** - Crop management and irrigation
        
        Select a day and business sector to get AI-powered recommendations!
        """)
        
        st.markdown("---")
        st.caption("Made with ❤️ by Suyoga Gaikwad")
    
    # Initialize forecast in session state
    if 'forecast' not in st.session_state:
        st.session_state.forecast = generate_weather_forecast()
    
    forecast = st.session_state.forecast
    
    # Display forecast in a nice table
    st.header("📅 7-Day Weather Forecast")
    
    # Create DataFrame for display
    df = pd.DataFrame(forecast)
    df_display = df[['day', 'date', 'condition', 'temperature', 'humidity', 'wind_speed']].copy()
    df_display.columns = ['Day', 'Date', 'Condition', 'Temp (°C)', 'Humidity (%)', 'Wind Speed (km/h)']
    
    # Color code temperatures
    def color_temp(val):
        if val > 30:
            return 'background-color: #ffcccc'
        elif val < 18:
            return 'background-color: #cce5ff'
        return ''
    
    st.dataframe(
        df_display.style.applymap(color_temp, subset=['Temp (°C)']),
        use_container_width=True,
        hide_index=True
    )
    
    # Create two columns for main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("🎯 Select Analysis Parameters")
        
        # Day selection with nice formatting
        day_options = {f"Day {d['day']} - {d['date']}": d for d in forecast}
        selected_day_label = st.selectbox(
            "Select Day to Analyze",
            options=list(day_options.keys()),
            help="Choose which day's weather you want to analyze"
        )
        selected_weather = day_options[selected_day_label]
        
        # Display selected weather details
        st.markdown("### 📊 Current Weather Details")
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            st.metric("Temperature", f"{selected_weather['temperature']}°C", 
                     delta="Hot" if selected_weather['temperature'] > 30 else "Cool" if selected_weather['temperature'] < 18 else "Normal")
        with col_b:
            st.metric("Humidity", f"{selected_weather['humidity']}%")
        with col_c:
            st.metric("Wind Speed", f"{selected_weather['wind_speed']} km/h")
        
        st.markdown(f"<div class='weather-icon'>{selected_weather['condition']}</div>", unsafe_allow_html=True)
        
        # Business sector selection with icons
        st.markdown("### 🏢 Select Business Sector")
        sector_icons = {
            "Retail": "🏬",
            "Logistics": "🚚",
            "Agriculture": "🌾"
        }
        
        sector = st.radio(
            "Choose your business sector",
            options=list(sector_icons.keys()),
            format_func=lambda x: f"{sector_icons[x]} {x}",
            horizontal=True
        )
    
    with col2:
        st.header("💡 Business Intelligence Recommendations")
        
        # Get recommendations based on sector
        if sector == "Retail":
            recommendations, impact_score = get_retail_recommendations(selected_weather)
        elif sector == "Logistics":
            recommendations, impact_score = get_logistics_recommendations(selected_weather)
        else:
            recommendations, impact_score = get_agriculture_recommendations(selected_weather)
        
        # Display impact score gauge
        if impact_score > 0:
            st.markdown("#### ⚡ Impact Score")
            st.progress(min(impact_score / 100, 1.0))
            st.caption(f"Business Impact: {impact_score}% - Action Recommended")
        else:
            st.success("✅ Low Impact - Normal Operations")
        
        # Display recommendations
        if recommendations:
            for rec in recommendations:
                st.markdown(f"<div class='recommendation-card'>{rec}</div>", unsafe_allow_html=True)
        else:
            st.info("📋 No specific recommendations. Weather conditions are normal for your sector.")
        
        # Additional insights
        st.markdown("---")
        st.markdown("#### 📈 Action Items")
        
        if recommendations:
            action_items = [
                "✓ Review inventory levels",
                "✓ Update customer communications",
                "✓ Adjust operational schedules",
                "✓ Monitor weather updates"
            ]
            for item in action_items:
                st.markdown(item)
    
    # Footer with additional information
    st.markdown("---")
    st.caption("⚠️ **Disclaimer:** This is a simulation-based decision support system. Always verify weather conditions with official meteorological sources before making critical business decisions.")

if __name__ == "__main__":
    main()
    
    
    
    