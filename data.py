import pandas as pd

def load_data(filepath):
    try:
        data = pd.read_csv(filepath)
        data = data[['GrLivArea', 'SalePrice']]
        data.columns = ['Size (sqft)', 'Price ($)']
        data.dropna(inplace=True)
        print(f"Data loaded: {len(data)} records found.")
        return data
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
    
def explore_data(df):
    print("Data Summary:")
    
    for col in df.columns:
        stats = df[col].describe()
        print(f"\n{col}:")
        print(f"  Count: {stats['count']:,.0f}")
        print(f"  Mean: {stats['mean']:,.2f}")
        print(f"  Std: {stats['std']:,.2f}")
        print(f"  Min: {stats['min']:,.2f}")
        print(f"  Max: {stats['max']:,.2f}")
        print(f"  25th Percentile: {stats['25%']:,.2f}")
        print(f"  50th Percentile: {stats['50%']:,.2f}")
        print(f"  75th Percentile: {stats['75%']:,.2f}")

