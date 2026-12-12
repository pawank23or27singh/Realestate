import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

# Load the cleaned data
df = pd.read_csv('gurgaon_properties_post_feature_selection_v2.csv')

# Handle missing values
df = df.dropna()

# Convert furnishing_type to categorical labels
df['furnishing_type'] = df['furnishing_type'].replace({
    0.0: 'unfurnished', 
    1.0: 'furnished', 
    2.0: 'semi-furnished'
})

# Prepare features and target
X = df.drop(columns=['price'])
y = df['price']

# Log transform the target
y_transformed = np.log1p(y)

# Define categorical and numerical columns
categorical_cols = ['property_type', 'sector', 'balcony', 'agePossession', 'furnishing_type', 'luxury_category', 'floor_category']
numerical_cols = ['bedRoom', 'bathroom', 'built_up_area', 'servant room', 'store room']

# Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols)
    ],
    remainder='passthrough'
)

# Create the full pipeline with Random Forest
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
])

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y_transformed, test_size=0.2, random_state=42)

# Train the model
print("Training the model...")
pipeline.fit(X_train, y_train)

# Evaluate the model
y_pred = pipeline.predict(X_test)
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Model R² Score: {r2:.4f}")
print(f"Model RMSE: {rmse:.4f}")

# Save the model and preprocessing pipeline
joblib.dump(pipeline, 'real estate_price_model.pkl')
print("Model saved as 'real_estate_price_model.pkl'")

# Save the feature information for the app
feature_info = {
    'categorical_cols': categorical_cols,
    'numerical_cols': numerical_cols,
    'categorical_values': {
        col: df[col].unique().tolist() for col in categorical_cols
    }
}
joblib.dump(feature_info, 'feature_info.pkl')
print("Feature information saved as 'feature_info.pkl'")