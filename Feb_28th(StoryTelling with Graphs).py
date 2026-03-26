import matplotlib.pyplot as plt

# Sample data: products and their sales values
products = ['A', 'B', 'C', 'D']
sales = [50, 70, 30, 90]

# -------- BAR CHART --------
# This chart compares sales of each product
plt.figure()
plt.bar(products, sales)
plt.title("Sales by Product")
plt.xlabel("Products")
plt.ylabel("Sales")

# Product D has highest sales, Product C has lowest
plt.show()

# -------- PIE CHART --------
# This chart shows percentage contribution of each product
plt.figure()
plt.pie(sales, labels=products, autopct='%1.1f%%')
plt.title("Sales Distribution")

# Product D takes the largest share of total sales
plt.show()

# -------- HISTOGRAM --------
# This chart shows distribution of sales values
plt.figure()
plt.hist(sales)
plt.title("Sales Frequency")
plt.xlabel("Sales")
plt.ylabel("Frequency")

# Most values are in mid to high range, showing overall good performance
plt.show()