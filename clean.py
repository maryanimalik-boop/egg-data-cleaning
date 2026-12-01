import pandas as pd
df = pd.read_csv("messy_eggs.csv")
df["Buyer"]=df["Buyer"].str.strip().str.title()
df["Buyer"]=df["Buyer"].fillna("Unknown")
df["Collected"]=df["Collected"].replace("thirty",30)
df["Collected"]=pd.to_numeric(df["Collected"])
df.loc[6,"Collected"]=25
df["Sold"]=df["Sold"].fillna(0)
df["Sold"]=df["Sold"].astype(int)
df["Check"]=df["Collected"]-df["Sold"]
df["Date"]=pd.to_datetime(df["Date"],dayfirst=True,format="mixed")
df.loc[2,"Date"]=pd.Timestamp("2026-12-03")
df=df.drop_duplicates()
df=df.reset_index(drop=True)
df.to_csv("clean_eggs.csv",index=False)
print("Total Collected:",df["Collected"].sum())
print("Total Sold:",df["Sold"].sum())
print("Total Left:",df["Left"].sum())
print("Best day:",df.loc[df["Collected"].idxmax(),"Date"].date())
print(df.groupby("Buyer")["Sold"].sum())
                      



print(df)
