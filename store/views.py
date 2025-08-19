from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Book
from .serializers import BookSerializer


# List + Create
class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # Filtering
    filterset_fields = {
        "category__name": ["exact"],
        "price": ["gte", "lte"],
        "author__name": ["exact", "icontains"],
    }

    # Searching
    search_fields = ["title", "author__name"]

    # Ordering
    ordering_fields = ["rating", "published_date"]


# Retrieve + Update + Delete
class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    lookup_field = "id"  # or "pk"
