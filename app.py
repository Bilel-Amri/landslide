import ee
import geemap
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


# =============================
# CONFIG
# =============================

st.set_page_config(page_title="Landslide Risk Map", layout="wide")

st.title("🌍 Landslide Risk Prediction – Real Satellite Data")
st.markdown("Using **Sentinel-1 SAR + Rainfall + DEM**")


# =============================
# INIT EARTH ENGINE
# =============================

@st.cache_resource
def init_ee():
    """Initialize Earth Engine with your project credentials."""
    try:
        ee.Initialize(project="rare-shuttle-418914")
        return True
    except Exception as e:
        st.error(f"Earth Engine initialization failed: {e}")
        st.info("Please ensure you have authenticated with Earth Engine using: `earthengine authenticate`")
        return False


if not init_ee():
    st.stop()

st.success("✅ Earth Engine initialized")


# =============================
# REGION
# =============================

italy = ee.FeatureCollection("FAO/GAUL/2015/level0") \
    .filter(ee.Filter.eq("ADM0_NAME", "Italy"))


# =============================
# DATA SOURCES
# =============================

def get_features():
    """Fetch and combine satellite data features for landslide prediction."""
    
    # Rainfall data from NASA GPM
    rain = (
        ee.ImageCollection("NASA/GPM_L3/IMERG_V06")
        .filterDate("2023-01-01", "2023-01-10")
        .select("precipitationCal")
        .sum()
        .clip(italy)
    )

    # Digital Elevation Model and slope calculation
    dem = ee.Image("USGS/SRTMGL1_003").clip(italy)
    slope = ee.Terrain.slope(dem)

    # Sentinel-1 SAR data
    s1 = (
        ee.ImageCollection("COPERNICUS/S1_GRD")
        .filterBounds(italy)
        .filterDate("2023-01-01", "2023-01-10")
        .filter(ee.Filter.eq("instrumentMode", "IW"))
        .filter(ee.Filter.listContains("transmitterReceiverPolarisation", "VV"))
        .filter(ee.Filter.listContains("transmitterReceiverPolarisation", "VH"))
        .select(["VV", "VH"])
        .median()
        .clip(italy)
    )

    # Combine all features
    features = (
        rain.rename("rain")
        .addBands(dem.rename("elevation"))
        .addBands(slope.rename("slope"))
        .addBands(s1.select("VV"))
        .addBands(s1.select("VH"))
    )

    return features


# =============================
# SAMPLE TRAINING DATA
# =============================

@st.cache_data
def generate_samples():
    """Generate training samples from satellite data."""
    
    features = get_features()

    # Generate random points across Italy
    points = ee.FeatureCollection.randomPoints(
        region=italy.geometry(),
        points=2500,
        seed=42
    )

    # Sample features at random points
    samples = features.sampleRegions(
        collection=points,
        scale=1000,
        geometries=False
    )

    # Convert to pandas DataFrame
    df = pd.DataFrame([f["properties"] for f in samples.getInfo()["features"]])

    # Create labels based on rainfall and slope (proxy for landslide risk)
    df["label"] = (
        (df["rain"] > df["rain"].quantile(0.75)) &
        (df["slope"] > 15)
    ).astype(int)

    return df


# =============================
# TRAIN MODEL
# =============================

st.subheader("📊 Model Training")

with st.spinner("Generating training samples..."):
    df = generate_samples()

st.write(f"Training samples generated: {len(df)} points")

X = df[["rain", "elevation", "slope", "VV", "VH"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    class_weight="balanced",
    random_state=42
)

with st.spinner("Training model..."):
    model.fit(X_train, y_train)

auc = model.score(X_test, y_test)

st.success(f"🎯 Model trained — Accuracy ≈ {auc:.3f}")

# Display feature importance
st.subheader("📈 Feature Importance")
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

st.bar_chart(feature_importance.set_index('Feature'))


# =============================
# INTERACTIVE PREDICTION
# =============================

st.subheader("🎯 Test Landslide Risk Prediction")
st.markdown("Adjust the values below to see how different conditions affect landslide risk:")

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Environmental Factors**")
    rain_input = st.slider(
        "Rainfall (mm)",
        min_value=0.0,
        max_value=500.0,
        value=100.0,
        step=10.0,
        help="Total rainfall in millimeters"
    )
    
    elevation_input = st.slider(
        "Elevation (m)",
        min_value=0,
        max_value=3000,
        value=500,
        step=50,
        help="Elevation above sea level in meters"
    )
    
    slope_input = st.slider(
        "Slope (degrees)",
        min_value=0.0,
        max_value=90.0,
        value=20.0,
        step=1.0,
        help="Terrain slope in degrees"
    )

with col2:
    st.markdown("**Satellite Data (SAR)**")
    vv_input = st.slider(
        "Sentinel-1 VV Polarization (dB)",
        min_value=-30.0,
        max_value=5.0,
        value=-15.0,
        step=1.0,
        help="VV polarization backscatter intensity"
    )
    
    vh_input = st.slider(
        "Sentinel-1 VH Polarization (dB)",
        min_value=-30.0,
        max_value=5.0,
        value=-20.0,
        step=1.0,
        help="VH polarization backscatter intensity"
    )

# Make prediction
input_data = np.array([[rain_input, elevation_input, slope_input, vv_input, vh_input]])
prediction = model.predict(input_data)[0]
prediction_proba = model.predict_proba(input_data)[0]

# Display results
st.markdown("---")

# Risk level determination
risk_level = "🟢 LOW RISK" if prediction == 0 else "🔴 HIGH RISK"
risk_color = "#00ff00" if prediction == 0 else "#ff0000"

# Create a nice display box
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown(f"""
    <div style="background-color: {risk_color}; padding: 20px; border-radius: 10px; text-align: center;">
        <h2 style="color: white; margin: 0;">Landslide Risk: {risk_level}</h2>
        <p style="color: white; font-size: 18px; margin: 10px 0;">
            Confidence: {max(prediction_proba) * 100:.1f}%
        </p>
    </div>
    """, unsafe_allow_html=True)

# Display detailed probabilities
st.markdown("**Prediction Probabilities:**")
prob_df = pd.DataFrame({
    'Risk Level': ['Low Risk', 'High Risk'],
    'Probability': [prediction_proba[0] * 100, prediction_proba[1] * 100]
})

st.bar_chart(prob_df.set_index('Risk Level'))

# Display input summary
st.markdown("**Input Summary:**")
summary_df = pd.DataFrame({
    'Parameter': ['Rainfall', 'Elevation', 'Slope', 'VV Polarization', 'VH Polarization'],
    'Value': [
        f"{rain_input:.1f} mm",
        f"{elevation_input} m",
        f"{slope_input:.1f}°",
        f"{vv_input:.1f} dB",
        f"{vh_input:.1f} dB"
    ]
})

st.table(summary_df)


# =============================
# DISPLAY MAP
# =============================

st.subheader("🗺️ Landslide Risk Map")

st.info("Loading interactive map with satellite layers...")

Map = geemap.Map(center=[43.0, 12.5], zoom=6)

# Add visualization layers
risk_vis = {
    "min": 0,
    "max": 1,
    "palette": ["green", "yellow", "red"]
}

Map.addLayer(get_features().select("slope"), {"min": 0, "max": 40}, "Slope")
Map.addLayer(get_features().select("rain"), {"min": 0, "max": 100}, "Rainfall")
Map.addLayer(get_features().select("VV"), {"min": -20, "max": 0}, "Sentinel-1 VV")

Map.addLayerControl()
Map.to_streamlit(height=650)

st.success("✅ Pipeline complete — Ready for deployment")
