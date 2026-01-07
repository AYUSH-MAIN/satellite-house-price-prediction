# 🛰️ Satellite + Tabular House Price Prediction

A multimodal machine learning project that predicts house prices by combining traditional tabular property features with visual information extracted from satellite imagery using deep learning.

## 📖 Project Overview

This project implements a hybrid approach to house price prediction:

- **Tabular Features**: Property characteristics (bedrooms, bathrooms, square footage, location, etc.)
- **Satellite Features**: Visual embeddings extracted from satellite imagery using pretrained ResNet-18
- **Fusion Model**: Combined approach leveraging both data modalities for improved predictions

The satellite images are downloaded using the Mapbox Static Images API and processed locally. Image files are **not included** in this repository.

## 🎯 Key Features

- Multimodal learning combining structured and unstructured data
- Transfer learning using ResNet-18 (ImageNet pretrained)
- Automated satellite image downloading from Mapbox API
- Comprehensive preprocessing pipeline
- End-to-end training and prediction workflow

## 📁 Project Structure

```
satellite-house-price-prediction/
├── data/                                    # Data directory (not in repo)
│   ├── train.csv                           # Training dataset with property features
│   ├── test.csv                            # Test dataset
│   └── images/
│       ├── train/                          # Training satellite images (256x256 PNG)
│       └── test/                           # Test satellite images (256x256 PNG)
├── data_fetcher.py                          # Script to download satellite images from Mapbox
├── preprocessing.ipynb                      # Data cleaning and feature engineering
├── model_training.ipynb                     # Model training, evaluation, and prediction
├── submission_combinedmodel (1).xls         # Final submission file with predictions
├── README.md                                # Project documentation (this file)
└── REPORT.md                                # Detailed project report (if available)
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Mapbox API token (for downloading satellite images)
- Jupyter Notebook or JupyterLab

### Installation

This project uses **two separate Python environments** to manage dependencies efficiently:

#### 1️⃣ General Data Science Environment (for tabular ML)

Used for data preprocessing and model training with scikit-learn.

```bash
# Create virtual environment
python -m venv ds_env

# Activate environment
# On Linux/Mac:
source ds_env/bin/activate
# On Windows:
ds_env\Scripts\activate

# Install dependencies
pip install pandas numpy scikit-learn matplotlib seaborn tqdm joblib openpyxl
```

#### 2️⃣ PyTorch Environment (for satellite image processing)

Used **only** for extracting image embeddings using ResNet-18.

```bash
# Create virtual environment
python -m venv ds_satellite_env

# Activate environment
# On Linux/Mac:
source ds_satellite_env/bin/activate
# On Windows:
ds_satellite_env\Scripts\activate

# Install dependencies
pip install torch torchvision pillow numpy tqdm
```

⚠️ **Important**: Switch to the PyTorch environment only when running satellite image feature extraction in the model training notebook.

## 📋 Step-by-Step Workflow

### Step 1: Download Satellite Images

First, ensure you have your data files (`train.csv` and `test.csv`) in the `data/` directory.

```bash
# Activate general environment
source ds_env/bin/activate  # or ds_env\Scripts\activate on Windows

# Run the data fetcher
python data_fetcher.py
```

**What this does:**
- Reads training and test CSV files
- Extracts latitude and longitude for each property
- Downloads satellite images from Mapbox Static Images API
- Saves images locally to:
  - `images/train/` for training data
  - `images/test/` for test data
- Images are saved as 256x256 PNG files

**Note**: You may need to update the Mapbox API token in `data_fetcher.py` if required.

### Step 2: Data Preprocessing and Feature Engineering

```bash
# Make sure you're in the general environment
source ds_env/bin/activate

# Open and run the preprocessing notebook
jupyter notebook preprocessing.ipynb
```

**What this notebook does:**
- Performs exploratory data analysis (EDA)
- Handles missing values
- Engineers new features from existing data
- Creates derived features (e.g., property age, renovation status)
- Scales and normalizes numerical features
- Prepares data for model training

### Step 3: Model Training and Prediction

```bash
# Start in general environment for initial steps
source ds_env/bin/activate

# Open the training notebook
jupyter notebook model_training.ipynb
```

**What this notebook does:**

1. **Tabular Feature Processing**
   - Loads preprocessed tabular data
   - Applies final transformations
   
2. **Image Feature Extraction** (⚠️ Switch to PyTorch environment)
   - Loads satellite images
   - Uses pretrained ResNet-18 to extract 512-dimensional feature vectors
   - Processes all training and test images
   
3. **Feature Fusion**
   - Combines tabular features with image embeddings
   - Creates unified feature matrix for each property
   
4. **Model Training**
   - Trains regression model on combined features
   - Evaluates model performance
   
5. **Prediction & Submission**
   - Generates predictions on test set
   - Creates submission file (`submission_combinedmodel.xls`)

### Step 4: Generate Submission

After running the model training notebook, your submission file will be ready:

```bash
# The submission file is automatically generated
ls submission_combinedmodel*.xls
```

This file contains predictions for all test properties and can be submitted directly to the competition or evaluation platform.

## 🔧 Configuration

### Mapbox API Setup

1. Sign up for a free Mapbox account at [mapbox.com](https://www.mapbox.com/)
2. Generate an API token from your account dashboard
3. Update the token in `data_fetcher.py`:

### Image Parameters

You can customize image parameters in `data_fetcher.py`:

```python
IMAGE_SIZE = 256  # Image dimensions (256x256)
ZOOM_LEVEL = 17   # Satellite zoom level (higher = more detailed)
```

## 🧪 Technical Details

### Tabular Features

The dataset includes various property features such as:
- Property characteristics (bedrooms, bathrooms, sqft_living, etc.)
- Location information (latitude, longitude, zipcode)
- Property quality indicators (grade, condition, view)
- Historical data (year built, year renovated)

### Image Features

- **Model**: ResNet-18 pretrained on ImageNet
- **Feature Dimension**: 512 (from final pooling layer)
- **Image Size**: 256x256 pixels
- **Source**: Mapbox Static Images API

### Model Architecture

The combined model combines:
- **Tabular Branch**: Processed property features
- **Visual Branch**: CNN-extracted image embeddings
- **Combined**: Concatenated feature vector for final prediction

## 📊 Model Performance

Results and metrics are documented in the training notebook and can include:
- RMSE (Root Mean Squared Error)
- R² Score

## 📝 Environment Management Tips

```bash
# To switch between environments:

# Deactivate current environment
deactivate

# Activate the environment you need
source ds_env/bin/activate              # For general work
source ds_satellite_env/bin/activate    # For image processing
```
