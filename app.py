import streamlit as st
import requests

# Set the page configuration
st.set_page_config(page_title="Brazilian House Price Estimator", page_icon="🏠", layout="centered")

# Custom CSS to make it look modern
st.markdown("""
    <style>
    .main {background-color: #f8f9fa;}
    h1 {color: #1e3d59; text-align: center;}
    .stButton>button {width: 100%; background-color: #ff6b6b; color: white; border-radius: 8px;}
    .stButton>button:hover {background-color: #ff4757; color: white;}
    .price-box {background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); text-align: center; border-left: 5px solid #ff6b6b;}
    </style>
""", unsafe_allow_html=True)

st.title("🏠 Brazilian House Price Estimator")
st.write("Enter the details of the property below to get an instant estimated total price (Rent + Taxes + HOA + Fire Insurance).")

st.markdown("---")

# Layout: Two columns for inputs
col1, col2 = st.columns(2)

with col1:
    city = st.selectbox("📍 City", ["Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Campinas", "Porto Alegre"])
    area = st.number_input("📏 Area (sq meters)", min_value=10.0, max_value=2000.0, value=85.0, step=5.0)
    rooms = st.number_input("🛏️ Rooms", min_value=1.0, max_value=15.0, value=2.0, step=1.0)
    bathroom = st.number_input("🚿 Bathrooms", min_value=1.0, max_value=10.0, value=1.0, step=1.0)

with col2:
    parking_spaces = st.number_input("🚗 Parking Spaces", min_value=0.0, max_value=10.0, value=1.0, step=1.0)
    floor = st.text_input("🏢 Floor Level (Type '-' for house)", value="5")
    animal = st.selectbox("🐾 Pets Allowed?", ["accept", "not accept"])
    furniture = st.selectbox("🛋️ Furniture", ["furnished", "not furnished"])

hoa = st.number_input("🏢 Monthly HOA Fee (R$)", min_value=0.0, value=800.0, step=50.0)

st.markdown("---")

# The Prediction Button
if st.button("Calculate Estimated Price"):
    # 1. Gather all the inputs into a dictionary
    house_data = {
        "city": city,
        "area": area,
        "rooms": rooms,
        "bathroom": bathroom,
        "parking_spaces": parking_spaces,
        "floor": floor,
        "animal": animal,
        "furniture": furniture,
        "hoa": hoa
    }

    # 2. Send the data to your FastAPI backend
    API_URL = "http://127.0.0.1:8000/predict"
    
    try:
        with st.spinner("Analyzing market data..."):
            response = requests.post(API_URL, json=house_data)
        
        if response.status_code == 200:
            # 3. Display the result!
            predicted_price = response.json()["predicted_total_price_BRL"]
            
            st.markdown(f"""
            <div class="price-box">
                <h3 style="color: #7f8fa6;">Estimated Total Monthly Cost</h3>
                <h1 style="color: #2ed573; font-size: 3rem;">R$ {predicted_price:,.2f}</h1>
            </div>
            """, unsafe_allow_html=True)
            st.balloons()
            
        else:
            st.error(f"Error from API: {response.text}")
            
    except requests.exceptions.ConnectionError:
        st.error("🚨 Could not connect to the API. Is your FastAPI server (main.py) running?")