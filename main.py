import pandas as pd

from cleaning import clean_data
from analysis import (
    sales_by_country,
    top_products,
    monthly_sales,
    top_customers
)

from ml_model import train_model


def main():

    print("Loading dataset...")

    df = pd.read_excel("data/Online_Retail.xlsx")

    print("Dataset loaded successfully")

    # تنظيف البيانات
    df = clean_data(df)

    # تحليل البيانات
    sales_by_country(df)
    top_products(df)
    monthly_sales(df)
    top_customers(df)

    # تدريب نموذج ML
    model = train_model(df)

    # حفظ البيانات النظيفة
    df.to_csv("cleaned_online_retail.csv", index=False)

    print("\nCleaned dataset saved for Power BI")


if __name__ == "__main__":
    main()