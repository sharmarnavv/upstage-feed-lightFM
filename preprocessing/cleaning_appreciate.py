import pandas as pd
import os

def clean_dataset():
    appreciate_path = f"dataset/1/Behance_appreciate_1M/Behance_appreciate_1M"
    col_names = ['UserID', 'Item_ID', 'Timestamp']
    df = pd.read_csv(appreciate_path, sep=' ', header=None, names=col_names)
    df = df.dropna()
    df = df.drop_duplicates()

    #removing users with less than 5 appreciations
    df = df.groupby("UserID").filter(lambda x: len(x) >= 5)
    
    #removing items with less than 5 appreciations
    df = df.groupby("Item_ID").filter(lambda x: len(x) >= 5)
    
    #saving the cleaned dataset
    df.to_csv("dataset/1/Behance_appreciate_1M/appreciate_cleaned.csv", index=False)

def main():
    clean_dataset()

if __name__ == "__main__":
    main()

    #checking the shape of the cleaned dataset
    df = pd.read_csv("dataset/1/Behance_appreciate_1M/appreciate_cleaned.csv")
    print(df.shape)
