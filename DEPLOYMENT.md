# 🚀 Deployment Guide

This guide covers deploying your Landslide Risk Prediction application to various cloud platforms.

## Table of Contents

1. [Streamlit Cloud](#streamlit-cloud)
2. [Heroku](#heroku)
3. [Docker](#docker)
4. [AWS](#aws)
5. [Google Cloud](#google-cloud)
6. [Azure](#azure)

---

## Streamlit Cloud

**Easiest option** - Free tier available

### Prerequisites

- GitHub account with your code repository
- Streamlit Cloud account (https://share.streamlit.io/)

### Steps

1. **Push to GitHub**

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/landslide-risk-app.git
git push -u origin main
```

2. **Create Streamlit Cloud Account**

Visit https://share.streamlit.io/ and sign in with GitHub

3. **Deploy App**

- Click "New app"
- Select your repository
- Select `main` branch
- Set main file path to `app.py`
- Click "Deploy"

4. **Configure Secrets**

In your app settings, add Earth Engine credentials:

```toml
# .streamlit/secrets.toml (in Streamlit Cloud)
EARTHENGINE_PROJECT = "your-project-id"
```

### Cost

- **Free**: 1 app, limited resources
- **Pro**: $5/month, more resources

---

## Heroku

**Traditional PaaS** - Free tier removed, but still affordable

### Prerequisites

- Heroku account (https://www.heroku.com/)
- Heroku CLI installed
- Git repository

### Steps

1. **Install Heroku CLI**

```bash
# macOS
brew tap heroku/brew && brew install heroku

# Windows (via npm)
npm install -g heroku

# Linux
curl https://cli.heroku.com/install.sh | sh
```

2. **Login to Heroku**

```bash
heroku login
```

3. **Create Heroku App**

```bash
heroku create your-app-name
```

4. **Deploy**

```bash
git push heroku main
```

5. **View Logs**

```bash
heroku logs --tail
```

### Cost

- **Dyno**: Starting at $7/month

---

## Docker

**Container-based** - Run anywhere

### Prerequisites

- Docker installed (https://www.docker.com/)

### Build and Run Locally

```bash
# Build image
docker build -t landslide-app .

# Run container
docker run -p 8501:8501 landslide-app
```

### Push to Docker Hub

```bash
# Login to Docker Hub
docker login

# Tag image
docker tag landslide-app YOUR_USERNAME/landslide-app:latest

# Push
docker push YOUR_USERNAME/landslide-app:latest
```

### Using Docker Compose

```bash
# Start services
docker-compose up

# Stop services
docker-compose down
```

---

## AWS

**Scalable cloud platform**

### Option 1: AWS App Runner (Easiest)

1. **Create Docker image** (see Docker section)
2. **Push to ECR**:

```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

docker tag landslide-app:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/landslide-app:latest

docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/landslide-app:latest
```

3. **Deploy via App Runner**:
   - Go to AWS App Runner console
   - Create new service
   - Select ECR image
   - Configure and deploy

### Option 2: EC2 Instance

1. **Launch EC2 instance** (Ubuntu 22.04)
2. **SSH into instance**:

```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

3. **Install dependencies**:

```bash
sudo apt-get update
sudo apt-get install python3-pip python3-venv git
```

4. **Clone repository**:

```bash
git clone your-repo-url
cd landslide-risk-app
```

5. **Setup and run**:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
earthengine authenticate
streamlit run app.py
```

6. **Use Nginx as reverse proxy**:

```bash
sudo apt-get install nginx
# Configure nginx to forward to localhost:8501
```

### Cost

- **App Runner**: ~$0.07/hour
- **EC2 t3.micro**: ~$0.0104/hour (free tier eligible)

---

## Google Cloud

**Google's cloud platform** - Good for Earth Engine integration

### Cloud Run (Recommended)

1. **Create Google Cloud project**
2. **Enable Cloud Run API**
3. **Deploy with gcloud CLI**:

```bash
gcloud run deploy landslide-app \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

4. **Set environment variables**:

```bash
gcloud run services update landslide-app \
  --set-env-vars EARTHENGINE_PROJECT=your-project-id
```

### Cost

- **Cloud Run**: $0.00002400 per GB-second
- **Free tier**: 2M requests/month

---

## Azure

**Microsoft's cloud platform**

### Azure App Service

1. **Create resource group**:

```bash
az group create --name landslide-rg --location eastus
```

2. **Create App Service Plan**:

```bash
az appservice plan create \
  --name landslide-plan \
  --resource-group landslide-rg \
  --sku B1 --is-linux
```

3. **Create Web App**:

```bash
az webapp create \
  --resource-group landslide-rg \
  --plan landslide-plan \
  --name landslide-app \
  --runtime "PYTHON|3.11"
```

4. **Deploy code**:

```bash
az webapp up --name landslide-app --resource-group landslide-rg
```

### Cost

- **App Service B1**: ~$12.50/month

---

## Environment Variables

For all cloud platforms, set these environment variables:

```bash
EARTHENGINE_PROJECT=your-project-id
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_SERVER_ENABLECORS=false
```

---

## Monitoring and Logging

### Streamlit Cloud

- Built-in logs in dashboard
- Email alerts for errors

### Heroku

```bash
heroku logs --tail
heroku addons:create papertrail
```

### Docker/Cloud Run

```bash
docker logs container-id
gcloud run services describe landslide-app
```

### AWS

- CloudWatch Logs
- CloudWatch Alarms

---

## Performance Optimization

### For Production

1. **Reduce sample size**:

```python
points = ee.FeatureCollection.randomPoints(
    region=italy.geometry(),
    points=1000,  # Reduced from 2500
    seed=42
)
```

2. **Enable caching**:

```python
@st.cache_data(ttl=3600)  # Cache for 1 hour
def generate_samples():
    ...
```

3. **Use CDN** for static assets

4. **Set resource limits**:

```bash
# Docker
docker run -m 2g --cpus 1 landslide-app
```

---

## Troubleshooting Deployment

### Issue: Earth Engine Authentication Fails

**Solution**: Use service account instead of user account

1. Create service account in Google Cloud Console
2. Download JSON key
3. Set environment variable:

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
```

### Issue: Out of Memory

**Solution**: Reduce data processing

```python
# Use smaller date range
.filterDate("2023-01-01", "2023-01-05")

# Reduce sample size
points=500
```

### Issue: Slow Performance

**Solution**: Enable caching and optimize queries

```python
@st.cache_resource
def init_ee():
    ee.Initialize()
    return True
```

---

## Cost Comparison

| Platform | Cost | Pros | Cons |
|----------|------|------|------|
| Streamlit Cloud | Free-$30/mo | Easiest, free tier | Limited resources |
| Heroku | $7+/mo | Simple deployment | Higher cost |
| AWS | $0.01+/mo | Scalable, flexible | Complex setup |
| Google Cloud | $0.02+/mo | Great EE integration | Learning curve |
| Azure | $12.50+/mo | Enterprise ready | Expensive |
| Docker (self-hosted) | $5+/mo | Full control | Maintenance |

---

## Recommended Setup

**For beginners**: Streamlit Cloud (free tier)

**For production**: AWS App Runner or Google Cloud Run

**For maximum control**: Docker on AWS EC2 or self-hosted server

---

## Support

- **Streamlit**: https://docs.streamlit.io/deploy
- **Heroku**: https://devcenter.heroku.com/
- **AWS**: https://aws.amazon.com/getting-started/
- **Google Cloud**: https://cloud.google.com/docs

