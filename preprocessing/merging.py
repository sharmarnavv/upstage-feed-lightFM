import pandas as pd
import os 

# merging both the cleaned datasets on the basis of item_id
def merge():
    df1 = pd.read_csv("dataset/1/Behance_appreciate_1M/appreciate_cleaned.csv")
    df2 = pd.read_csv("dataset/1/Behance_Item_to_Owners/owner_to_item_cleaned.csv")

    merged_df = pd.merge(df1, df2, on="Item_ID", how='inner')
    print(merged_df.shape)
    merged_df.to_csv("dataset/1/merged.csv", index=False)

if __name__ == "__main__":
    merge()
    
    