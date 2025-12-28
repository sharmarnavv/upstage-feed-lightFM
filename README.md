# Recommendation System Prototype

This is a prototype for a smart recommendation engine designed to suggest content to users based on their preferences. 

It works by analyzing:
1.  **What users like:** Patterns in how people interact with content (e.g., "appreciating" an artwork).
2.  **Who created it:** Using the content creator's identity to find similar styles or themes.

The goal is to personalize the "Front Page" experience by showing users items they are most likely to enjoy, even if they haven't seen them before.

## How to Run

1.  **Install**:
    ```bash
    uv sync
    ```

2.  **Process the data**:
    ```bash
    uv run -m preprocessing.matrix_construction
    ```

3.  **Train the model**:
    ```bash
    uv run -m model_tuning.training
    ```
