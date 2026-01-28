# 🚀 Complete Setup Guide

This guide provides step-by-step instructions to get your Landslide Risk Prediction application up and running.

## Prerequisites Checklist

- [ ] Python 3.8 or higher installed
- [ ] pip (Python package manager) installed
- [ ] Git installed (optional, for version control)
- [ ] Google account (for Earth Engine authentication)
- [ ] Internet connection

## Installation Steps

### Windows Users (Recommended Method)

1. **Extract the ZIP file** you downloaded.
2. **Double-click `run.bat`**. This script is designed to handle the setup for you automatically.

---

### If `run.bat` fails with "Python not found":

The error you saw means Python is either not installed or not in your "System PATH".

#### Step 1: Install/Fix Python
1. Go to [python.org](https://www.python.org/downloads/) and download the latest version.
2. Run the installer.
3. **CRITICAL STEP**: At the very first screen of the installer, check the box that says **"Add Python to PATH"** at the bottom.
4. Click "Install Now".

#### Step 2: Run the App
1. Close your current Command Prompt window.
2. Open the `landslide-risk-app` folder.
3. Double-click **`run.bat`** again. It should now find Python and work perfectly.

---

### Manual Installation (Windows)

If you prefer to type commands manually, use these **correct Windows commands**:

```cmd
:: Create the environment
python -m venv venv

:: Activate it (Note the backslashes \)
venv\Scripts\activate

:: Install requirements
pip install -r requirements.txt

:: Run the app
streamlit run app.py
```

#### Step 4: Authenticate with Earth Engine

```cmd
earthengine authenticate
```

A browser window will open. Follow these steps:

1. Click the link to authorize access
2. Sign in with your Google account
3. Grant permissions to Earth Engine
4. Copy the authorization code
5. Paste it back into the Command Prompt

#### Step 5: Run the Application

```cmd
streamlit run app.py
```

Your browser will automatically open to `http://localhost:8501`

---

### macOS Users

#### Step 1: Extract the Project

```bash
unzip landslide-risk-app.zip
cd landslide-risk-app
```

#### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4: Authenticate with Earth Engine

```bash
earthengine authenticate
```

Follow the browser prompts:

1. Click the authorization link
2. Sign in with your Google account
3. Grant permissions
4. Copy the authorization code
5. Paste it into your terminal

#### Step 5: Run the Application

```bash
streamlit run app.py
```

---

### Linux Users

#### Step 1: Extract the Project

```bash
unzip landslide-risk-app.zip
cd landslide-risk-app
```

#### Step 2: Install Python Development Tools (if needed)

```bash
sudo apt-get update
sudo apt-get install python3-dev python3-pip python3-venv
```

#### Step 3: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 4: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 5: Authenticate with Earth Engine

```bash
earthengine authenticate
```

Follow the browser prompts as described above.

#### Step 6: Run the Application

```bash
streamlit run app.py
```

---

## First Run Checklist

After starting the application, you should see:

- [ ] ✅ Earth Engine initialized message
- [ ] 📊 "Model Training" section with progress
- [ ] 📈 Feature Importance chart
- [ ] 🗺️ Interactive map with satellite layers
- [ ] ✅ "Pipeline complete" success message

**Note**: The first run may take 5-10 minutes as it fetches satellite data.

---

## Troubleshooting

### Issue: "earthengine command not found"

**Solution**: Make sure your virtual environment is activated:

```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

Then try again:

```bash
earthengine authenticate
```

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution**: Reinstall dependencies:

```bash
pip install --upgrade -r requirements.txt
```

### Issue: Earth Engine authentication fails

**Solution**:

1. Visit https://earthengine.google.com/
2. Click "Sign up" and follow the registration process
3. Wait for approval (usually 24-48 hours)
4. Then run `earthengine authenticate` again

### Issue: Application runs very slowly

**Solution**: This is normal for the first run. Subsequent runs use cached data and will be much faster.

To clear cache and start fresh:

```bash
# Windows
rmdir /s .streamlit\cache

# macOS/Linux
rm -rf .streamlit/cache
```

### Issue: "SSL: CERTIFICATE_VERIFY_FAILED"

**Solution**: Update certificates (macOS only):

```bash
/Applications/Python\ 3.x/Install\ Certificates.command
```

---

## Using the Application

### Navigation

1. **Model Training Section**: Shows training progress and accuracy
2. **Feature Importance Chart**: Displays which factors matter most
3. **Interactive Map**: 
   - Use the layer control (top-right) to toggle layers
   - Zoom and pan with mouse
   - Click on features for more information

### Interpreting Results

- **Green areas**: Low landslide risk
- **Yellow areas**: Medium landslide risk
- **Red areas**: High landslide risk

Risk is based on:
- High rainfall
- Steep slopes
- Specific terrain characteristics

---

## Customization

### Change the Region

Edit `app.py` and find this line:

```python
italy = ee.FeatureCollection("FAO/GAUL/2015/level0") \
    .filter(ee.Filter.eq("ADM0_NAME", "Italy"))
```

Change "Italy" to any country name (e.g., "Nepal", "Indonesia")

### Change the Date Range

Find this line in the `get_features()` function:

```python
.filterDate("2023-01-01", "2023-01-10")
```

Change the dates to your desired period.

### Adjust Model Parameters

Find the `RandomForestClassifier` section:

```python
model = RandomForestClassifier(
    n_estimators=300,      # Increase for better accuracy (slower)
    max_depth=12,          # Increase for more complex patterns
    class_weight="balanced",
    random_state=42
)
```

---

## Next Steps

1. **Explore the Map**: Zoom into different regions and examine the layers
2. **Modify Parameters**: Try different countries, dates, or model settings
3. **Export Results**: Use Streamlit's download feature to export data
4. **Deploy Online**: Share your app on Streamlit Cloud (free tier available)

---

## Getting Help

### Documentation Links

- **Streamlit Docs**: https://docs.streamlit.io/
- **Google Earth Engine**: https://developers.google.com/earth-engine
- **Geemap Documentation**: https://geemap.org/
- **Scikit-learn Guide**: https://scikit-learn.org/

### Common Commands

```bash
# Deactivate virtual environment
deactivate

# Update dependencies
pip install --upgrade -r requirements.txt

# Check installed packages
pip list

# Clear Streamlit cache
streamlit cache clear
```

---

## Performance Tips

1. **Reduce Sample Size**: Change `points=2500` to `points=1000` for faster training
2. **Smaller Date Range**: Use fewer days to reduce data fetching time
3. **Lower Resolution**: Change `scale=1000` to `scale=5000` for faster processing
4. **Disable Caching**: Comment out `@st.cache_data` for debugging (but slower)

---

## Security Notes

- **Never commit** `.streamlit/secrets.toml` to version control
- **Keep credentials safe**: Don't share your Earth Engine authentication tokens
- **Use environment variables** for sensitive information in production

---

**Ready to go!** 🚀

If you encounter any issues, refer to the troubleshooting section or check the official documentation links above.
