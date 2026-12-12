# Gurgaon Real Estate Web Application

A professional full-stack web application for predicting real estate prices in Gurgaon, India. Built with Streamlit and Machine Learning.

## 🚀 Features

### 1. **Price Prediction Tool**
- AI-powered property price estimation
- Interactive input forms for property details
- Real-time predictions using trained ML model
- Price range estimates with confidence intervals

### 2. **Analytics Dashboard**
- Market statistics and key metrics
- Price distribution analysis
- Property type comparisons
- Area vs price correlations
- Top sectors by average price
- Interactive charts and visualizations

### 3. **Property Search**
- Advanced filtering system
- Search by property type, sector, price range
- Filter by bedrooms, area, furnishing type
- Clean property listing display
- Real-time search results

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python-based web framework)
- **Machine Learning**: scikit-learn (Random Forest Regressor)
- **Data Processing**: pandas, numpy
- **Visualization**: Plotly, Streamlit Charts
- **Model Persistence**: joblib

## 📋 Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Train the ML model (if not already trained):**
```bash
python train_model.py
```

This will create:
- `real_estate_price_model.pkl` - Trained ML model
- `feature_info.pkl` - Feature information for the app

## 🚀 Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Or using Python module:

```bash
python -m streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 📊 Application Structure

```
Realesate/
├── app.py                          # Main Streamlit application
├── train_model.py                  # ML model training script
├── real_estate_price_model.pkl     # Trained ML model
├── feature_info.pkl                # Feature information
├── gurgaon_properties_post_feature_selection_v2.csv  # Dataset
├── requirements.txt                # Python dependencies
└── WEB_APP_README.md              # This file
```

## 🎯 How to Use

### Price Prediction
1. Navigate to "Price Prediction" page
2. Enter property details (type, sector, bedrooms, etc.)
3. Click "Predict Price" button
4. View AI-powered price estimate with property summary

### Analytics Dashboard
1. Navigate to "Analytics Dashboard" page
2. View market statistics and key metrics
3. Explore interactive charts and visualizations
4. Analyze price distributions and trends

### Property Search
1. Navigate to "Property Search" page
2. Use sidebar filters to narrow down properties
3. Filter by type, sector, price, bedrooms, area
4. Browse matching properties with detailed information

## 🤖 Machine Learning Model

- **Algorithm**: Random Forest Regressor
- **Training Data**: Gurgaon property listings
- **Features**: Property type, sector, bedrooms, bathrooms, area, furnishing, luxury category, etc.
- **Performance**: R² Score ≈ 0.89
- **Target**: Property price in Crores (log-transformed)

## 📈 Key Features Explained

### Property Details Input
- **Property Type**: Flat or House
- **Sector**: Location within Gurgaon
- **Bedrooms/Bathrooms**: Number of rooms
- **Built-up Area**: Property size in square feet
- **Balcony**: Number of balconies
- **Age of Property**: New, Relatively New, Moderately Old, Old
- **Furnishing Type**: Unfurnished, Semi-furnished, Furnished
- **Luxury Category**: Low, Medium, High
- **Floor Category**: Low Floor, Mid Floor, High Floor
- **Additional Rooms**: Servant room, Store room

### Analytics Metrics
- Average property prices
- Total property count
- Average area sizes
- Bedroom distribution
- Price trends by sector
- Property type comparisons

## 🎨 Professional UI Features

- Modern gradient styling
- Responsive layout
- Interactive charts with Plotly
- Clean property cards
- Professional color scheme
- Mobile-friendly design
- Real-time filtering

## 🔧 Customization

### Adding New Features
To add new prediction features:
1. Update the `train_model.py` script
2. Retrain the model
3. Update the input form in `app.py`

### Styling Changes
Modify the CSS in the `st.markdown()` section at the top of `app.py`

### Additional Charts
Add new visualizations in the Analytics Dashboard section using Plotly

## 📝 Notes

- Predictions are based on historical data and should be used as estimates
- The model was trained on Gurgaon property data
- Real estate prices can vary based on many factors not included in the model
- Regular model retraining is recommended for improved accuracy

## 🤝 Support

For issues or questions about the web application, please refer to the main project README.md

## 📄 License

This project is for educational purposes.

---

**Built with ❤️ using Streamlit and Machine Learning**