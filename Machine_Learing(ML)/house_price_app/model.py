def predict_price(size):
    m = 5000   # السعر لكل متر
    b = 20000  # سعر ثابت
    return m * size + b
