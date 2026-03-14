from data import load_data, explore_data
from visualization import plot_data, plot_regression
from model import train_model
from predictor import predict_price 

def main():
    print("Loading data...")
    df = load_data('train.csv')
    if df is None:
        return
    
    print("\nExploring data...")
    explore_data(df)
    
    print("\nPlotting data...")
    plot_data(df)
    
    print("\nTraining model...")
    model = train_model(df)
    
    print("\nPlotting regression line...")
    plot_regression(df, model)
    
    print("\nStarting price predictor...")
    predict_price(model)

if __name__ == "__main__":
    main()