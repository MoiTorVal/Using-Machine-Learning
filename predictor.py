import pandas as pd

def predict_price(model):
    while True:
        try:
            size_input = input("Enter house size in sqft (or 'exit' to quit): ")
            if size_input.lower() == 'exit':
                print("Exiting predictor.")
                break
            size = float(size_input)
            if size <= 0:
                print("Size must be a positive number. Please try again.")
                continue
            predicted_price = model.predict(pd.DataFrame({'Size (sqft)': [size]}))[0]
            print(f"Predicted price for {size:,.0f} sqft: ${predicted_price:,.2f}")
        except ValueError:
            print("Invalid input. Please enter a numeric value for size or 'exit' to quit.")