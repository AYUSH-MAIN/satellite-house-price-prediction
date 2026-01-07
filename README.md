🛰️ Satellite + Tabular House Price Prediction

This project predicts house prices using a multimodal approach that combines:

Tabular property data (size, bedrooms, grade, etc.)

Satellite imagery features extracted using a pretrained CNN (ResNet-18)

Satellite images are downloaded locally using the Mapbox Static Images API and are not included in this repository.

Repository Structure

├── data_fetcher.py          # Downloads satellite images (train + test)
├── preprocessing.ipynb      # Data cleaning & feature engineering
├── model_training.ipynb     # Model training & prediction
├── README.md
├── REPORT.md

⚙️ Environment Setup

This project uses two Python environments:

1️⃣ General Data Environment (Tabular ML)

Used for:

Data preprocessing

Model training (scikit-learn)

python -m venv ds_env
source ds_env/bin/activate   # Windows: ds_env\Scripts\activate
pip install pandas numpy scikit-learn matplotlib tqdm

2️⃣ Torch Environment (Satellite Feature Extraction)

Used only for:

Extracting image embeddings using ResNet-18

python -m venv ds_satellite_env
source ds_satellite_env/bin/activate   # Windows: ds_satellite_env\Scripts\activate
pip install torch torchvision pillow numpy tqdm

⚠️ Switch to this environment only when running satellite image feature extraction.

📥 Step 1: Download Satellite Images

Run the image downloader script:

python data_fetcher.py

What this does:

Reads training & test files

Downloads satellite images using latitude & longitude

Saves images locally under:
images/train/
images/test/
