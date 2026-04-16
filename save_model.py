import joblib
from sklearn.datasets import fetch_openml
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor

print("Downloading dataset and training final optimized model...")
df = fetch_openml(data_id=44990, as_frame=True).frame.drop_duplicates()
X = df.drop(columns=['total'])
y = df['total'] # We will predict the actual real-world price!

# 1. Setup the Preprocessor
numerical_features = ['area', 'rooms', 'bathroom', 'parking_spaces', 'hoa']
categorical_features = ['city', 'floor', 'animal', 'furniture']

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numerical_features),
    ("cat", categorical_transformer, categorical_features)])

# 2. Use your Optimized Parameters from TP#2!
rf = RandomForestRegressor(n_estimators=50, max_depth=11, min_samples_split=3, random_state=42, n_jobs=-1)
pipeline = Pipeline(steps=[("preprocessor", preprocessor), ("regressor", rf)])

# 3. Train and Save
pipeline.fit(X, y)
joblib.dump(pipeline, "rf_model.joblib")
print("Success! Model saved as 'rf_model.joblib'")