import kagglehub

# Download latest version
path = kagglehub.dataset_download("pypiahmad/behance-community-art-data")

print("Path to dataset files:", path)