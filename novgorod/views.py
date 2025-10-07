from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.response import Response

from novgorod.models import Novgorod
from novgorod.serializers import NovgorodSerializer


class NovgorodView(APIView):
    permission_classes = [AllowAny]
    """Просмотр информации о Нижнем-Новгороде"""

    def get(self, request):

        novgorod = Novgorod.objects.all()
        serializer = NovgorodSerializer(novgorod, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class NovgorodViewById(APIView):
    permission_classes = [AllowAny]
    """Просмотр информацию о Нижнем-Новгороде"""

    def get(self, request, id):

        novgorod = Novgorod.objects.get(id=id)
        serializer = NovgorodSerializer(novgorod)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PostNovgorod(APIView):
    permission_classes = [IsAdminUser]
    """Создания информации о городе"""

    def post(self, request):

        serializer = NovgorodSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangeNovgorod(APIView):
    permission_classes = [IsAdminUser]
    """Изменении информации"""

    def patch(self, request, id):

        novgorod = Novgorod.objects.get(id=id)
        serializer = NovgorodSerializer(novgorod, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(novgorod, validated_data=request.data)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


