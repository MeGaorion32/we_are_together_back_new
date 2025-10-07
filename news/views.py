from django.shortcuts import render, get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from news.models import News
from news.serializers import NewsSerializer
from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 8
    page_size_query_param = 'page_size'
    max_page_size = 1000

class NewsView(APIView, StandardResultsSetPagination):
   
    """ Список новостей проекта """

    def get(self, request):
        news = News.objects.all().order_by('-publication_date')
        results = self.paginate_queryset(news, request, view=self)
        serializer = NewsSerializer(results, many=True)
        return self.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = NewsSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)


class DetailNewsView(APIView):
    
    """ Детальная новость """

    def get(self, request, id):
        news = News.objects.get(id=id)
        serializer = NewsSerializer(news)
        return Response(serializer.data, status = status.HTTP_200_OK)

    def delete(self, request, id):
        try:
            news = News.objects.get(id=id)
            news.delete()
            return Response("Новость удален")
        except Competition.DoesNotExist:
            return Responce("<h2>News not found</h2>")

    

class PatchNewsView(APIView):
    permission_classes = [IsAuthenticated]
    """ Изменить новость """

    def patch(self, request, id):
        news = get_object_or_404(News, id=id)
        serializer = NewsSerializer(news, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(request.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)








