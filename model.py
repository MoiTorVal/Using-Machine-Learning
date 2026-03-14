from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

def train_model(df):
    X = df[['Size (sqft)']]
    y = df['Price ($)']
    
    model = LinearRegression()
    model.fit(X, y)
    
    predictions = model.predict(X)
    r2 = r2_score(y, predictions)
    
    print(f"  Slope (coef): ${model.coef_[0]:,.2f} per sqft")
    print(f"  Intercept:    ${model.intercept_:,.2f}")
    print(f" Model trained: R² score = {r2:.4f}")
    
    return model

