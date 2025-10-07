from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from competitionrequests.models import CompetitionRequest
from competitionrequests.serializers import CompetitionRequestSerializer, CompetitionRequestWithRatingsSerializer
from rate.models import Rate
from functools import reduce

class CompetitionRequestsView(APIView):
    permission_classes = [AllowAny]
    """ Список заявок """


    def get(self, request): 
        role = request.query_params.get("role")
        competition = request.query_params.get('competition')
        searchname = request.query_params.get('searchname')
        minuserrate = request.query_params.get('minuserrate')
        maxuserrate = request.query_params.get('maxuserrate')
        minjuryrate = request.query_params.get('minjuryrate')
        maxjuryrate = request.query_params.get('maxjuryrate')
        competition_requests = CompetitionRequest.objects.all()
        if competition:
            competition_requests = competition_requests.filter(competition=competition) 
        if searchname:
            competition_requests = competition_requests.filter(title__contains=searchname)        
        if minuserrate or maxuserrate:
            for competition_request in competition_requests:
                rates = Rate.objects.filter(work=competition_request.id, isJury=False)
                if len(rates) > 0:
                    rates = list(map(lambda x: x.rate, rates))
                    rate = reduce(lambda x,y: x + y, rates)
                    rate = rate  / len(rates)
                    if minuserrate and rate < float(minuserrate):
                        competition_requests = competition_requests.exclude(id=competition_request.id)
                    if maxuserrate and rate > float(maxuserrate):
                        competition_requests = competition_requests.exclude(id=competition_request.id)
                else:
                    competition_requests = competition_requests.exclude(id=competition_request.id)
        if minjuryrate or maxjuryrate:
            for competition_request in competition_requests:
                rates = Rate.objects.filter(work=competition_request.id, isJury=True)
                if len(rates) > 0:
                    rates = list(map(lambda x: x.rate, rates))
                    rate = reduce(lambda x,y: x + y, rates)
                    rate = rate  / len(rates)
                    if minuserrate and rate < float(minuserrate):
                        competition_requests = competition_requests.exclude(id=competition_request.id)
                    if maxuserrate and rate > float(maxuserrate):
                        competition_requests = competition_requests.exclude(id=competition_request.id)
                else:
                    competition_requests = competition_requests.exclude(id=competition_request.id)


        
        if role == 'OnDuty' or role == 'Admin':
            competition_requests = competition_requests.all() 
        else:
            competition_requests = competition_requests.filter(trusted=True) 

        serializer = CompetitionRequestSerializer(competition_requests, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    
    def post(self, request):        
        serializer = CompetitionRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompetitionRequestDetailView(APIView):
    def get(self, request, id):
        work = CompetitionRequest.objects.get(id=id)
        work.user_ratings = Rate.objects.filter(work=id, isJury=False)
        work.jury_ratings = Rate.objects.filter(work=id, isJury=True)
        serializer = CompetitionRequestWithRatingsSerializer(work)
        return Response(serializer.data, status=status.HTTP_200_OK)



class PatchCompetitionRequestView(APIView):
    permission_classes = [AllowAny]

    def patch(self, request, id):
        competition_request = get_object_or_404(CompetitionRequest, id=id)
        serializer = CompetitionRequestSerializer(competition_request, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




    




