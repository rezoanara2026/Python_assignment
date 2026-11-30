import numpy as np
sales = np.array([
    [120, 150, 135, 170],
    [ 80, 95, 110, 105],
    [200, 180, 220, 240]])
product_total= sales.sum(axis=1)
print("Product total",product_total)
month_total= sales.sum(axis=0)
print("Month total",month_total)
print("Highest total sale:",np.argmax(product_total)+1)
print("Lowest total sale:",np.argmin(month_total)+1)
Copied = sales.copy()
Copied[sales<100]=0
print("Original:", sales)
print("Modified:", Copied)