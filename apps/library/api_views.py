from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.cache import cache
from rest_framework import status

from .models import Book
from .serializers import BookSerializer

class BookListAPIView(APIView):

    def get(self, request):
        author = request.query_params.get("author")

        cache_key = f"books_{author if author else 'all'}"
        cached_books = cache.get(cache_key)

        if cached_books:
            return Response(cached_books, status=status.HTTP_200_OK)

        books = Book.objects.select_related("publisher").all()

        if author:
            books = books.filter(author=author)

        serializer = BookSerializer(books, many=True)

        cache.set(cache_key, serializer.data, timeout=60)

        return Response(serializer.data, status=status.HTTP_200_OK)
