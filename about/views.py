from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.response import Response

from about.models import About
from about.serializers import AboutSerializer


class AboutView(APIView):
    permission_classes = [AllowAny]
    """Просмотр информацию о конкурсе"""

    def get(self, request):

        about = About.objects.all()
        serializer = AboutSerializer(about, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AboutViewById(APIView):
    permission_classes = [AllowAny]
    """Просмотр информацию о конкурсе"""

    def get(self, request, id):

        about = About.objects.get(id=id)
        serializer = AboutSerializer(about)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PostAbout(APIView):
    permission_classes = [IsAdminUser]
    """Создания информации"""

    def post(self, request):

        serializer = AboutSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangeAbout(APIView):
    permission_classes = [IsAdminUser]
    """Изменении информации"""

    def patch(self, request, id):

        about = get_object_or_404(About, id=id)        
        serializer = AboutSerializer(about, data=request.data)
        if serializer.is_valid():
            serializer.update(about, validated_data=request.data)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


