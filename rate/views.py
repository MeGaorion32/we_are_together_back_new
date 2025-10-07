from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rate.models import Rate
from rate.serializers import RateSerializer
from competitionrequests.models import CompetitionRequest


class RateView(APIView):
    permission_classes = [IsAuthenticated]
    """ Информация о проекте """


    def get(self, request):        
        rate = Rate.objects.all()
        serializer = RateSerializer(rate, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    
    def post(self, request, id):        
        serializer = RateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RatePatch(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, id):
        request.data['_mutable'] = True
        request.data['work'] = id
        try:
            rate = Rate.objects.get(work=id, user=request.user.id, isJury=request.data['isJury'])
            serializer = RateSerializer(rate, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)            
            
            work.save()
        except Rate.DoesNotExist:
            serializer = RateSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)

        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




    




