from django.shortcuts import render, get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny

from comments.serializers import CommentsSerializer, CommentWithAnswersSerializer, CommentPostSerialzier
from comments.models import Comments

class CommentsListView (APIView):
    """Список комментарии и создание комментарии"""

    def get(self, request):
        work = request.query_params.get('work')
        news = request.query_params.get('news')
        # comments = []
        if work:            
            comments = Comments.objects.filter(work=work,comment=None)
        if news:
            comments = Comments.objects.filter(news=news, comment=None)
        for comment in comments:
            comment.answers = Comments.objects.filter(comment=comment.id)
        serializer = CommentWithAnswersSerializer(comments, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)
   
    def post(self, request):
        serializer = CommentPostSerialzier(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)


class GetCommentsDetail(APIView):
    """Детальная комментария""" 

    def get(self, request, id):
        comments = Comments.objects.get(id=id)        
        serializer = CommentsSerializer(comments)
        return Response(serializer.data, status = status.HTTP_200_OK)


class PatchCommentsView(APIView):
    permission_classes = [AllowAny]
    """Изменить комментарии""" 

    # def get(self, request):
    #     comments = []
    #     if(request.query_params.get("page") == "work"):            
    #         comments = Comments.objects.filter(work=request.query_params.get("pageId"))
    #     if(request.query_params.get("page") == "news"):
    #         comments = Comments.objects.filter(news=request.query_params.get("pageId"))
    #     serializer = CommentsSerializer(comments, many=True)
    #     return Response(serializer.data, status = status.HTTP_200_OK)

    def patch(self, request, id):
        comments = get_object_or_404(Comments, id=id)
        serializer = CommentsSerializer(comments, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

    def delete(self,request, id):
        
        try:
            comments = Comments.objects.get(id=id)
            comments.delete()
            return Response("Комментария удален")
        except Comments.DoesNotExist:
            return Responce("<h2>Comment not found</h2>")



