from django.shortcuts import render
from collections import namedtuple
from .recommender_engine import recommend_books, df

def home(request):
    recommendations = []
    selected_book = None

    if request.method == 'POST':
        selected_book = request.POST.get('book', '').strip()
        if selected_book:
            # Partial case-insensitive search in Book-Title
            matches = df[df['Book-Title'].str.contains(selected_book, case=False, na=False)]

            if not matches.empty:
                # Take the first match
                exact_title = matches.iloc[0]['Book-Title']
                recs = recommend_books(exact_title)

                # Convert dicts with hyphen keys to objects for template
                Book = namedtuple('Book', ['title', 'author', 'image_url'])
                recommendations = [
                    Book(
                        title=r['Book-Title'],
                        author=r['Book-Author'],
                        image_url=r['Image-URL-M']
                    ) for r in recs
                ]

    return render(request, 'index.html', {
        'recommendations': recommendations,
        'selected_book': selected_book
    })
