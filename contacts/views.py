from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.response import Response

from contacts.models import Contacts
from contacts.serializers import ContactsSerializer


class ContactsView(APIView):
    permission_classes = [AllowAny]
    """Просмотр информации о Контактах"""

    def get(self, request):

        contacts = Contacts.objects.all()
        serializer = ContactsSerializer(contacts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ContactsViewById(APIView):
    permission_classes = [AllowAny]
    """Просмотр информацию о Контактах"""

    def get(self, request, id):

        contacts = Contacts.objects.get(id=id)
        serializer = ContactsSerializer(contacts)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PostContacts(APIView):
    permission_classes = [IsAdminUser]
    """Создания информации о контактах"""

    def post(self, request):

        serializer = ContactsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangeContacts(APIView):
    permission_classes = [IsAdminUser]
    """Изменении информации"""

    def patch(self, request, id):

        contacts = Contacts.objects.get(id=id)
        serializer = ContactsSerializer(contacts, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(contacts, validated_data=request.data)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


