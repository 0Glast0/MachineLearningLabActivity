# 🏠 Brazilian House Price Estimator

A machine learning project that predicts total monthly costs for housing in Brazilian cities. This project features a **FastAPI** backend to serve model predictions and a **Streamlit** frontend for a user-friendly interface.

## ✨ Features

- **Accurate Predictions**: Uses a Random Forest Regressor trained on real-world Brazilian housing data.
- **Modern UI**: A clean, responsive Streamlit dashboard to input property details.
- **RESTful API**: Scalable FastAPI backend for model serving.
- **Automated Preprocessing**: Handles categorical data and missing values automatically using a Scikit-Learn pipeline.

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **Backend**: [FastAPI](https://fastapi.tiangolo.com/)
- **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/), [Pandas](https://pandas.pydata.org/), [Joblib](https://joblib.readthedocs.io/)
- **Dataset**: Brazilian Houses to Rent (OpenML Data ID: 44990)

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/br-house-price-estimator.git
cd br-house-price-estimator
```

### 2. Set Up a Virtual Environment (Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Direct Model Training
The model is already provided as `rf_model.joblib`. If you wish to retrain it:
```bash
python save_model.py
```

## 🎮 Usage

To run the full application, you need to start both the API and the Web App.

### Step 1: Start the FastAPI Backend
```bash
uvicorn main:app --reload
```
The API will be available at `http://127.0.0.1:8000`. You can explore the interactive docs at `/docs`.

### Step 2: Start the Streamlit Frontend
In a new terminal:
```bash
streamlit run app.py
```
The dashboard will open automatically in your browser at `http://localhost:8501`.

## 📁 Project Structure

- `app.py`: Streamlit frontend application.
- `main.py`: FastAPI server script.
- `save_model.py`: Script to download data, train the model, and save it.
- `rf_model.joblib`: The trained Random Forest model pipeline.
- `Sample.py`: A simple test script to verify the API independently.
- `requirements.txt`: Project dependencies.

## 📄 License

This project is open-source and available under the MIT License.
