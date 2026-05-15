from rest_framework import generics
from .models import Book
from .serializers import BookSerializer

# GET all books + POST new book
class BookListView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

# GET one book + DELETE a book (optional but included)
class BookDetailView(generics.RetrieveDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer