# making the sparse matrix needed by our lightFM model 
import pandas as pd
from lightfm.data import Dataset
from scipy import sparse

df = pd.read_csv('dataset/1/merged.csv')

dataset = Dataset()

unique_users = df['UserID'].unique()
unique_items = df['Item_ID'].unique()
unique_owners = df['Owner_ID'].unique()

# formatting owner id to ensure it doesnt clash with user id 
owner_features = [f"owner_{oid}" for oid in unique_owners]

dataset.fit(
    users = unique_users,
    items = unique_items,
    item_features = owner_features
)

(interaction_matrix, weights_matrix) = dataset.build_interactions(
    ((row['UserID'], row['Item_ID']) for index, row in df.iterrows())
)

# building item features matrix, recommends items based on the creator even if the item has 0 interactions 
# (Item_ID, [List_of_Features])
def feature_generator(df):
    for index, row in df.iterrows():
        yield (row['Item_ID'], [f"owner_{row['Owner_ID']}"])

item_features_matrix = dataset.build_item_features(feature_generator(df))

# Exporting the matrices and dataset
import pickle
import os

output_dir = 'dataset/1/processed'
os.makedirs(output_dir, exist_ok=True)

# Save matrices
sparse.save_npz(f'{output_dir}/interaction_matrix.npz', interaction_matrix)
sparse.save_npz(f'{output_dir}/item_features_matrix.npz', item_features_matrix)
sparse.save_npz(f'{output_dir}/weights_matrix.npz', weights_matrix)

# Save dataset for mapping
with open(f'{output_dir}/dataset.pickle', 'wb') as f:
    pickle.dump(dataset, f)

print(f"Files saved to {output_dir}: interaction_matrix.npz, item_features_matrix.npz, weights_matrix.npz, dataset.pickle")