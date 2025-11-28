from django.urls import path
from . import views
from .api_views import BookListAPIView

urlpatterns = [
    path("api/books/", BookListAPIView.as_view()),
    path("books/<int:pk>/", views.book_detail),
]
