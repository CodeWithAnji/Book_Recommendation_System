import pandas as pd
from pathlib import Path

# Base directory of project
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / 'data' / 'books.csv'

# Load CSV
df = pd.read_csv(DATA_PATH)

# Keep only necessary columns
df = df[['Book-Title', 'Book-Author', 'Image-URL-M']]

def recommend_books(book_name):
    """Return other books by the same author."""
    if book_name not in df['Book-Title'].values:
        return []

    author = df[df['Book-Title'] == book_name]['Book-Author'].values[0]
    recommendations = df[(df['Book-Author'] == author) & (df['Book-Title'] != book_name)]
    return recommendations.to_dict(orient='records')
