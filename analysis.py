import matplotlib.pyplot as plt


def sales_by_country(df):

    country_sales = df.groupby("Country")["TotalPrice"].sum().sort_values(ascending=False)

    print("\nTop Countries by Sales:\n")
    print(country_sales.head(10))

    country_sales.head(10).plot(kind="bar")
    plt.title("Top Countries by Sales")
    plt.ylabel("Revenue")
    plt.show()


def top_products(df):

    products = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False)

    print("\nTop Products:\n")
    print(products.head(10))

    products.head(10).plot(kind="bar")
    plt.title("Top Products")
    plt.ylabel("Quantity Sold")
    plt.show()


def monthly_sales(df):

    monthly = df.groupby("Month")["TotalPrice"].sum()

    print("\nMonthly Sales:\n")
    print(monthly)

    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Sales")
    plt.ylabel("Revenue")
    plt.show()


def top_customers(df):

    customers = df.groupby("CustomerID")["TotalPrice"].sum().sort_values(ascending=False)

    print("\nTop Customers:\n")
    print(customers.head(10))

    customers.head(10).plot(kind="bar")
    plt.title("Top Customers")
    plt.ylabel("Revenue")
    plt.show()