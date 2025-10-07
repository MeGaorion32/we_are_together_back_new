from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from info.models import Info
from info.serializers import InfoSerializer


class InfoView(APIView):
    permission_classes = [IsAuthenticated]
    """ Информация о проекте """


    def get(self, request):        
        info = Info.objects.all()
        serializer = InfoSerializer(info, many=True)
        return Response({"data": serializer.data}, status=status.HTTP_200_OK)

    
    def post(self, request):        
        serializer = InfoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InfoPatch(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, id):
        info = get_object_or_404(Info, id=id)
        serializer = InfoSerializer(info, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"data": request.data}, status=HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




    




