import pandas as pd
import os

def clean_dataset():
    owner_to_item_path = f"dataset/1/Behance_Item_to_Owners/Behance_Item_to_Owners"
    col_names = ['Owner_ID','Item_ID']
    df_owner_to_item = pd.read_csv(owner_to_item_path, sep=' ', header=None, names=col_names)
    df_owner_to_item = df_owner_to_item.dropna()
    df_owner_to_item = df_owner_to_item.drop_duplicates()
    
    df_owner_to_item.to_csv("dataset/1/Behance_Item_to_Owners/owner_to_item_cleaned.csv", index=False)

def main():
    clean_dataset()

if __name__ == "__main__":
    main()
