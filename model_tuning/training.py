import scipy.sparse
import pickle
from lightfm import LightFM

# 1. Load the matrices
interaction_matrix = scipy.sparse.load_npz('dataset/1/processed/interaction_matrix.npz')
item_features_matrix = scipy.sparse.load_npz('dataset/1/processed/item_features_matrix.npz')

# 2. Load the dataset (crucial for mapping IDs back to original values)
with open('dataset/1/processed/dataset.pickle', 'rb') as f:
    dataset = pickle.load(f)

# Print dataset stats
print(f"Interaction matrix shape: {interaction_matrix.shape}")
print(f"Item features matrix shape: {item_features_matrix.shape}")

model = LightFM(loss='warp')

print("Starting training...")
model.fit(
    interaction_matrix, 
    item_features=item_features_matrix,
    epochs=30,
    verbose=True
)
print("Training completed!")