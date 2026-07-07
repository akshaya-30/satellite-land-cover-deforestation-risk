# Satellite Land Cover & Deforestation Risk Classifier

This project is a prototype for satellite-image-based land-cover classification and deforestation-risk detection.

It uses the EuroSAT Sentinel-2 dataset to classify land-cover categories such as forest, crop, residential, industrial, river, and sea/lake. The project includes a simple rule-based risk layer to flag possible forest-to-non-forest land-cover changes.

## Features

- Satellite image classification
- CNN-based model training
- Deforestation risk scoring
- Streamlit web interface
- Model evaluation and visualization

## Tech Stack

- Python
- TensorFlow/Keras
- Streamlit
- NumPy
- Matplotlib
- scikit-learn

## How to Run

```bash
pip install -r requirements.txt
Run the notebook
streamlit run app/streamlit_app.py