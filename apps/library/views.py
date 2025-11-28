from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from rest_framework import status

from .models import Book
from .serializers import BookSerializer


def books_list(request):
    """
    GET  /books/ — список книг
    POST /books/ — создать книгу
    """
    if request.method == "GET":
        books = Book.objects.select_related("publisher").all()
        serializer = BookSerializer(books, many=True)
        return JsonResponse(serializer.data, safe=False, status=status.HTTP_200_OK)

    elif request.method == "POST":
        data = JSONParser().parse(request)
        serializer = BookSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=status.HTTP_201_CREATED)

        return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def book_detail(request, pk):
    """
    GET    /books/<id>/ — получить книгу
    PUT    /books/<id>/ — обновить книгу
    PATCH  /books/<id>/ — частичное обновление
    DELETE /books/<id>/ — удалить книгу
    """
    try:
        book = Book.objects.select_related("publisher").get(pk=pk)
    except Book.DoesNotExist:
        return JsonResponse({"error": "Book not found"}, status=404)

    if request.method == "GET":
        serializer = BookSerializer(book)
        return JsonResponse(serializer.data, status=status.HTTP_200_OK)

    elif request.method in ["PUT", "PATCH"]:
        data = JSONParser().parse(request)
        serializer = BookSerializer(book, data=data, partial=(request.method == "PATCH"))

        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=status.HTTP_200_OK)

        return JsonResponse(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        book.delete()
        return HttpResponse(status=status.HTTP_204_NO_CONTENT)
