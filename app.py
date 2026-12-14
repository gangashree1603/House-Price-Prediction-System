
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="HomeValue | California",
    page_icon="🏡",
    layout="wide"
)

model = joblib.load("house_price_model.pkl")
df = pd.read_csv("housing.csv")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(
        135deg,
        #eaf2ff 0%,
        #f3efff 50%,
        #e6f4ff 100%
    ) !important;
    background-attachment: fixed !important;
}

.stApp > header {
    background: transparent !important;
}

.block-container {
    background: transparent !important;
}

.block-container {
    max-width: 1150px;
    padding: 2rem 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(120deg, #142747, #285a9f);
    padding: 55px 45px;
    border-radius: 20px;
    color: white;
    margin-bottom: 35px;
}

.hero-tag {
    color: #a9caff;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 700;
}

.hero h1 {
    color: white !important;
    font-size: 43px;
    line-height: 1.2;
    margin: 15px 0;
}

.hero p {
    color: #d8e5f8 !important;
    font-size: 15px;
}

.section-title {
    color: #172b4d;
    font-size: 23px;
    font-weight: 800;
    margin: 30px 0 8px;
}

.section-description {
    color: #78869b;
    margin-bottom: 20px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #e5eaf2;
    border-radius: 16px;
    padding: 20px;
}

label {
    color: #344563 !important;
    font-weight: 600 !important;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: #f8faff;
    border-radius: 9px;
    border-color: #dce4f0;
}

.stSlider {
    padding-top: 8px;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: #2864c8;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 13px;
    font-weight: 700;
    width: 100%;
    min-height: 50px;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background: #194fa9;
    color: white;
    border: none;
}

.result-card {
    background: linear-gradient(120deg, #e5efff, #f4f8ff);
    border: 1px solid #c9dcff;
    border-radius: 18px;
    text-align: center;
    padding: 35px;
    margin-top: 25px;
}

.result-label {
    color: #3978dc;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 700;
}

.result-value {
    color: #2059b3;
    font-size: 42px;
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #65738a;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #8290a5;
    font-size: 12px;
    padding: 35px 0 10px;
}
</style>
""", unsafe_allow_html=True)

# Hero section
st.markdown("""
<div class="hero">
    <div class="hero-tag">SMART PROPERTY VALUATION</div>
    <h1>Discover What Your<br>Home Is Worth.</h1>
    <p>Machine learning powered property value estimation<br>
    using California housing data.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">Property Estimator</div>', unsafe_allow_html=True)
st.markdown('<div class="section-description">Enter your property details to receive an estimated value.</div>', unsafe_allow_html=True)

with st.form("property_form"):

    with st.container(border=True):
        st.markdown("### 📍 Location Details")

        col1, col2, col3 = st.columns(3)

        with col1:
            longitude = st.number_input(
                "Longitude",
                min_value=float(df.longitude.min()),
                max_value=float(df.longitude.max()),
                value=float(df.longitude.median()),
                step=0.01
            )

        with col2:
            latitude = st.number_input(
                "Latitude",
                min_value=float(df.latitude.min()),
                max_value=float(df.latitude.max()),
                value=float(df.latitude.median()),
                step=0.01
            )

        with col3:
            ocean_proximity = st.selectbox(
                "Ocean Proximity",
                sorted(df.ocean_proximity.unique())
            )

    with st.container(border=True):
        st.markdown("### 🏠 Property Details")

        col1, col2 = st.columns(2)

        with col1:
            housing_median_age = st.slider(
                "House Age (Years)",
                int(df.housing_median_age.min()),
                int(df.housing_median_age.max()),
                int(df.housing_median_age.median())
            )

            total_rooms = st.slider(
                "Total Rooms",
                int(df.total_rooms.min()),
                int(df.total_rooms.max()),
                int(df.total_rooms.median()),
                step=10
            )

            total_bedrooms = st.slider(
                "Total Bedrooms",
                int(df.total_bedrooms.min()),
                int(df.total_bedrooms.max()),
                int(df.total_bedrooms.median()),
                step=5
            )

        with col2:
            population = st.slider(
                "Community Population",
                int(df.population.min()),
                int(df.population.max()),
                int(df.population.median()),
                step=10
            )

            households = st.slider(
                "Number of Households",
                int(df.households.min()),
                int(df.households.max()),
                int(df.households.median()),
                step=5
            )

            median_income = st.slider(
                "Median Income (in $10,000s)",
                float(df.median_income.min()),
                float(df.median_income.max()),
                float(df.median_income.median()),
                step=0.1
            )

    st.write("")
    submitted = st.form_submit_button("Estimate Property Value →")

if submitted:
    input_data = pd.DataFrame([{
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
        "ocean_proximity": ocean_proximity
    }])

    prediction = model.predict(input_data)[0]

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">YOUR ESTIMATED PROPERTY VALUE</div>
        <div class="result-value">${prediction:,.2f}</div>
        <div class="result-note">
            Estimated using the trained Machine Learning model.
            This is not an actual property quotation.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    HomeValue | California House Price Prediction System<br>
    Powered by Machine Learning
</div>
""", unsafe_allow_html=True)
