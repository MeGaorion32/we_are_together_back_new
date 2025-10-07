# encoding: utf-8
from django.urls import path
from document.views import DocumentsView, DocumentChange, DocumentView

urlpatterns = [
    path("", DocumentsView.as_view(), name="DocumentsView"),
    path("change/<int:id>", DocumentChange.as_view(), name="DocumentChange"),
    path("<int:id>", DocumentView.as_view(), name="DocumentView")
]
