import pandas as pd
df=pd.read_csv("sales.csv")
print(df)

# --exploring and understanding datasets--

# display first 5 records
print(df.head())  #head used to display first 5 records

# displaying last 5 records
print(df.tail())  #tail used to display last 5 records

# check number of rows and columns
print("Number of rows and columns:",df.shape)

# understand column datatypes and not-null values
print(df.info())

# statistical summary of the dataset
print(df.describe())
# (for object type of data no summary will be generated)

# unique category
print("unique categories:",df["Category"].unique())

# count the occurance of each unique category
print(df["Category"].value_counts())

# --filtering and soring--

# filtering the products based on price
exp_prouduct=df[df["Price"]<100]
print("products above 100:",exp_prouduct)

# filtering based on multiple conditions
print("Multiple conditions filter:")
result=df[(df["Category"]=="Electronics") & (df["Price"]>100)]
print(result)

# sort the products by price
print("Data sorted according to hightest to lowest price:")
sorted_df=df.sort_values(by="Price",ascending=False)
print(sorted_df)

# sort based on multiple columns
sort_df=df.sort_values(by=["Category","Price"],ascending=[True,False])
print(sort_df)

# --handling missing values and duplicate data--

# student data (kept separate from the sales data)
data={
    "Name":["rohan","harshita","chitra","rohan","ameya","chitra"],
    "Marks":[85,None,74,85,91,None],
    "Attendance":[72,56,None,85,72,None]
}
students=pd.DataFrame(data)
print(students)

# identify missing values
print(students.isnull())

# count missing values column vise
print(students.isnull().sum())

# remove records containing null values
clean_df=students.dropna()
print(clean_df)

# fill missing values
students["Marks"]=students["Marks"].fillna(students["Marks"].mean())
students["Attendance"]=students["Attendance"].fillna(students["Attendance"].mean())
print(students)

# identify duplicate records
print(students.duplicated())

# remove duplicate records
students=students.drop_duplicates()
print(students)

# --back to the sales data (df)--

# remove duplicate records from sales data
df=df.drop_duplicates()
print(df)

# create category based on price
df["Price_Category"]=df["Price"].apply(
    lambda x:"Premium" if x>100
    else "Medium" if x>=30
    else "Budget"
)
print(df[["Product","Price","Price_Category"]])

# calculate discount and discounted price
# 10% discount on all products
df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[["Product","Price","Discount","Disc_Price"]])

# apply category specific discount
# electronics 10%
# furniture 15%
# office supplies 15%
# stationary 8%
disc_rates={"Electronics":0.10,"Furniture":0.15,"Office Supplies":0.15,"Stationary":0.08}
df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))
print(df[["Product","Category","Price","Discount_Rate","Final_Price"]])

# create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]

# calculate the revenue category wise
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

# calculate multiple aggregate values
category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_price=("Price","mean")
)
print(category_report.round(2))