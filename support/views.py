from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from support.serializers import SupportMsgSerializer, SupportMsgPostSerializer
from support.models import SupportMsg
from django.shortcuts import get_object_or_404


class SupportView(APIView):
    permission_classes = [IsAuthenticated]
    """Создание и получение сообщении поддержки"""

    def get(self, request):
        support = SupportMsg.objects.all()
        serializer = SupportMsgSerializer(support, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)


    def post(self, request):
        serializer = SupportMsgPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)


class SupportDetailView(APIView):
    permission_classes = [IsAuthenticated]
    """Создание и получение сообщении поддержки"""

    def get(self, request, id):
        support = SupportMsg.objects.get(id=id)
        serializer = SupportMsgSerializer(support)
        return Response(serializer.data, status = status.HTTP_200_OK)

