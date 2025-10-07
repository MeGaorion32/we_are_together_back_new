import json

from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import UserModel
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.conf import settings

from .serializers import UserModelSerializer, UserModelSelectSerializer
from rest_framework.authtoken.models import Token 


class UsersView(APIView):
    """ Список пользователей """

    def get(self, request):
        users = UserModel.objects.all()
        serializer = UserModelSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = UserModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            token = Token.objects.get(user=serializer.data['id'])
            return Response({'msg': 'User created', 'data': serializer.data, 'token': token.key}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserView(APIView):
    permission_classes = [IsAuthenticated]
    """ Пользователь """

    def get(self, request, id):
        user = get_object_or_404(UserModel, id=id)
        serializer = UserModelSerializer(user)
        return Response({'msg': 'User received', 'data': serializer.data}, status=status.HTTP_200_OK)

    def patch(self, request, id):
        user = get_object_or_404(UserModel, id=id)
        serializer = UserModelSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(user, request.data)
        return Response({'msg': 'User updated', 'data': serializer.data}, status=status.HTTP_200_OK)

    def delete(self, request, id):
        user = get_object_or_404(UserModel, id=id)
        user.delete()
        return Response({'msg': 'User deleted'}, status=status.HTTP_200_OK)


class MeView(APIView):
    """ Пользователь по токену """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = get_object_or_404(UserModel, id=request.user.id)
        serializer = UserModelSerializer(user)
        return Response({'msg': 'User received', 'data': serializer.data}, status=status.HTTP_200_OK)

    def put(self, request):
        user = get_object_or_404(UserModel, id=request.user.id)
        serializer = UserModelSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(user, request.data)
        return Response({'msg': 'User updated', 'data': serializer.data}, status=status.HTTP_200_OK)


class AdminJuryView(APIView):
    """Список Жюри"""

    def get(self, request):
        jury = UserModel.objects.filter(role="Jury")
        serializer = UserModelSelectSerializer(jury, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class AdminJuryDetailView(APIView):
    """Детальная информация про Жюри"""

    def get(self, request, id):
        jury = get_object_or_404(UserModel, id=id)
        serializer = UserModelSelectSerializer(jury)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id):
        jury = get_object_or_404(UserModel, id=id)
        serializer = UserModelSelectSerializer(jury, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(jury, request.data)
        return Response(serializer.data, status=status.HTTP_200_OK)

class AdminOndutyView(APIView):
    """Список Ответственных"""

    def get(self, request):
        onduty = UserModel.objects.filter(role="OnDuty")
        serializer = UserModelSelectSerializer(onduty, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AdminOndutyDetailView(APIView):
    """Детальная информация про Ответственного"""

    def get(self, request, id):
        onduty = UserModel.objects.filter(role="Onduty", id=id)
        serializer = UserModelSelectSerializer(onduty)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id):
        onduty = get_object_or_404(UserModel, id=id, role="OnDuty")
        serializer = UserModelSelectSerializer(onduty, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(onduty, request.data)
        return Response(serializer.data, status=status.HTTP_200_OK)


