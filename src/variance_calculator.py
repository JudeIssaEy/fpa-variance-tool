def calculate_variance(actual, forecast):
    return actual - forecast

if __name__ == "__main__":
    actual = 120000
    forecast = 100000
    print("Variance:", calculate_variance(actual, forecast))