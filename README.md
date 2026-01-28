# 🌍 Landslide Risk Prediction Application

A Streamlit-based web application that uses satellite data (Sentinel-1 SAR, rainfall, and DEM) to predict landslide risk in Italy using machine learning.

## Features

- **Real Satellite Data**: Integrates Sentinel-1 SAR, NASA GPM rainfall data, and USGS DEM
- **Machine Learning**: Random Forest classifier trained on satellite-derived features
- **Interactive Map**: Geemap-based visualization of risk layers
- **Feature Analysis**: Displays feature importance from the trained model
- **Real-time Processing**: Uses Google Earth Engine for data processing

## Prerequisites

Before running this application, ensure you have:

1. **Python 3.8+** installed
2. **Google Earth Engine Account** (free at https://earthengine.google.com/)
3. **Earth Engine Authentication**

## Installation

### Step 1: Clone or Download the Project

```bash
cd landslide-risk-app
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Authenticate with Earth Engine

```bash
earthengine authenticate
```

This will open a browser window for you to authorize access to Google Earth Engine. Follow the prompts and copy the authentication code back to your terminal.

## Running the Application

Once authentication is complete, run:

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Application Structure

```
landslide-risk-app/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .streamlit/
    └── config.toml    # Streamlit configuration (optional)
```

## How It Works

1. **Data Collection**: Fetches satellite data from Google Earth Engine for Italy (Jan 1-10, 2023)
2. **Feature Engineering**: Combines rainfall, elevation, slope, and SAR polarization data
3. **Training**: Generates 2,500 random samples and trains a Random Forest model
4. **Prediction**: Classifies pixels as high/low landslide risk based on learned patterns
5. **Visualization**: Displays interactive maps with different satellite layers

## Data Sources

- **Rainfall**: NASA GPM IMERG V06
- **Digital Elevation Model**: USGS SRTM GL1
- **SAR Data**: Copernicus Sentinel-1 GRD
- **Administrative Boundaries**: FAO GAUL 2015

## Model Details

- **Algorithm**: Random Forest Classifier
- **Number of Trees**: 300
- **Max Depth**: 12
- **Features**: 5 (rainfall, elevation, slope, VV polarization, VH polarization)
- **Training Samples**: 2,500
- **Test Split**: 20%

## Customization

### Change Region

Edit the region filter in `app.py`:

```python
italy = ee.FeatureCollection("FAO/GAUL/2015/level0") \
    .filter(ee.Filter.eq("ADM0_NAME", "Your Country Name"))
```

### Adjust Date Range

Modify the date filters in `get_features()`:

```python
.filterDate("2023-01-01", "2023-01-10")  # Change these dates
```

### Tune Model Parameters

Adjust the Random Forest parameters:

```python
model = RandomForestClassifier(
    n_estimators=300,      # Number of trees
    max_depth=12,          # Maximum tree depth
    class_weight="balanced",
    random_state=42
)
```

## Troubleshooting

### Earth Engine Authentication Error

```bash
earthengine authenticate
```

### Memory Issues

If the application runs out of memory, reduce the number of training samples:

```python
points = ee.FeatureCollection.randomPoints(
    region=italy.geometry(),
    points=1000,  # Reduce from 2500
    seed=42
)
```

### Slow Performance

- Reduce the `scale` parameter in `sampleRegions()` (currently 1000m)
- Use a smaller date range
- Reduce the number of model trees

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.28.1 | Web framework |
| geemap | 0.31.0 | Interactive mapping |
| earthengine-api | 0.1.387 | Google Earth Engine access |
| pandas | 2.1.3 | Data manipulation |
| numpy | 1.26.2 | Numerical computing |
| scikit-learn | 1.3.2 | Machine learning |
| folium | 0.14.0 | Map visualization |
| geopandas | 0.14.0 | Geospatial data |

## Performance Notes

- **First Run**: May take 5-10 minutes to fetch and process satellite data
- **Subsequent Runs**: Cached data loads in seconds (Streamlit caching)
- **Map Rendering**: Interactive map may take 30-60 seconds to load

## Deployment

### Deploy on Streamlit Cloud

1. Push your code to GitHub
2. Visit https://share.streamlit.io/
3. Connect your GitHub repository
4. Set up Earth Engine authentication secrets in Streamlit Cloud settings

### Deploy on Cloud Platforms

- **AWS**: Use EC2 with Streamlit
- **Google Cloud**: Use Cloud Run with Streamlit
- **Heroku**: Create a `Procfile` and deploy

## License

This project is provided as-is for educational and research purposes.

## Support

For issues with:

- **Streamlit**: https://docs.streamlit.io/
- **Google Earth Engine**: https://developers.google.com/earth-engine
- **Geemap**: https://geemap.org/

## Author

Created for landslide risk assessment using satellite data and machine learning.

---

**Last Updated**: January 2026
