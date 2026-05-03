import pandas as pd


def clean_data(df):

    print("Initial Shape:", df.shape)

    # حذف القيم الفارغة
    df = df.dropna(subset=["CustomerID"])

    # حذف التكرار
    df = df.drop_duplicates()

    # حذف القيم غير المنطقية
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    # تحويل التاريخ
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # إنشاء عمود المبيعات
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    # استخراج الشهر والسنة
    df["Month"] = df["InvoiceDate"].dt.month
    df["Year"] = df["InvoiceDate"].dt.year

    print("Cleaned Shape:", df.shape)

    return df