# encoding: utf-8
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from document.models import Document
from document.serializers import DocumentSerializer


class DocumentsView(APIView):
    permission_classes = [IsAuthenticated]
    """ Список заявок """


    def get(self, request):        
        documents = Document.objects.all()
        serializer = DocumentSerializer(documents, many=True)
        return Response({"data": serializer.data}, status=status.HTTP_200_OK)

    
    def post(self, request):        
        serializer = DocumentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DocumentChange(APIView):
    permission_classes = [IsAuthenticated]   

    def patch(self, request, id):
        document = get_object_or_404(Document, id=id)
        serializer = DocumentSerializer(document, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"data": request.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DocumentView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, id):
        document = Document.objects.filter(competition=id)
        serializer = DocumentSerializer(document, many=True)         
        return Response(serializer.data, status=status.HTTP_200_OK)

   




    




