import matplotlib.pyplot as plt
import numpy as np

import model

def plot_data(df):
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Size (sqft)'], df['Price ($)'], alpha=0.5)
    plt.title('House Price vs. Size')
    plt.xlabel('Size (sqft)')
    plt.ylabel('Price ($)')
    plt.grid(True)
    plt.gca().yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    plt.savefig('data_scatter.png', dpi=150)
    plt.show()

def plot_regression(df, model):
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Size (sqft)'], df['Price ($)'], alpha=0.5, label='Data Points')
    
    x_line = np.linspace(df['Size (sqft)'].min(), df['Size (sqft)'].max(), 300)
    y_line = model.predict(x_line.reshape(-1, 1))
    plt.plot(x_line, y_line, color='red', label='Regression Line')
    plt.title('House Price vs. Size with Regression Line')
    plt.xlabel('Size (sqft)')
    plt.ylabel('Price ($)')
    plt.grid(True)
    plt.legend()
    plt.gca().yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    plt.savefig('regression_plot.png', dpi=150)
    plt.show()