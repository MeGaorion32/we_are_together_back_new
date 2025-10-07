from django.shortcuts import get_object_or_404

from functools import reduce
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from competition.models import Competition, Nomination, Work, WorkRate
from competition.serializers import (
    CompetitionsSerializer, 
    CompetitionSerializer, 
    NominationSerializer, 
    WorkSerializer, 
    CriterionSerializer, 
    WorkRateSerializer, 
    JuryNominationsSerializer,
    JuryNominationSerializer,
    JuryWorkSerializer )



class CompetitionsView(APIView):
    permission_classes=[IsAuthenticated]
    """Получение Жюри все свои конкурсы"""

    def get(self, request):
        nominations = Nomination.objects.filter(jury__id=request.user.id)
        print(nominations)
        competitions = set()
        for nomination in nominations:
            competitions.add(nomination.competition)
        serializer = CompetitionsSerializer(competitions, many=True)
        return Response(serializer.data)


class NominationsView(APIView):
    permission_classes=[IsAuthenticated]
    """Получение номинации конкурса"""

    def get(self, request, id):
        # competition = Competition.objects.get(id=id) 
        nominations = Nomination.objects.filter(competition=id)               
        # serializer = CompetitionSerializer(competition)
        serializer = JuryNominationsSerializer(nominations, many=True)
        return Response(serializer.data)


class NominationDetailView(APIView):
    permission_classes=[IsAuthenticated]
    """Получение детальную номинацию"""

    def get(self, request, id):
        nomination = Nomination.objects.get(id=id)  
        serializer = JuryNominationSerializer(nomination)
        return Response(serializer.data)


class JuryWorksView(APIView):
    permission_classes=[IsAuthenticated]
    """Получение детальную номинацию"""

    def get(self, request, id):
        nomination = Nomination.objects.get(id=id)
        works = Work.objects.filter(nomination=nomination.id, trusted=True)
        juryId = request.query_params.get('juryId') 

        for work in works:
            juryrate = WorkRate.objects.filter(user=juryId, work=work.id)  
            print(juryrate)  

            
            rates_scores_only = list(map(lambda x: x.score, juryrate))
            rates_int = list(map(lambda x: int(x), rates_scores_only))
            print(rates_int)
            medium_score = ""
            
            if rates_int:
                medium_score = reduce(
                        lambda x, y: x+y, rates_int)
                print(medium_score)
            
            work.somejuryrate = medium_score

        serializer = JuryWorkSerializer(works, many=True)
        return Response(serializer.data)



class WorkDetailView(APIView):
    permission_classes=[IsAuthenticated]
    """Получение детальную работу"""

    def get(self, request, id):
        work = Work.objects.get(id=id)                
        serializer = WorkSerializer(work)
        return Response(serializer.data)

class WorkCriterions(APIView):
    permission_classes=[IsAuthenticated]
    """Получение критерии конкурса одного работы"""

    def get(self,request,id):
        work = Work.objects.get(id=id)  
        criterions = work.nomination.competition.criterions()
        serializer = CriterionSerializer(criterions, many=True)
        return Response(serializer.data)
        
class WorkRateView(APIView):
    permission_classes=[IsAuthenticated]
    
    def post(self, request):
        try:
            work_rate = get_object_or_404(WorkRate, id=request.data['id'])
            serializer = WorkRateSerializer(work_rate, data=request.data, partial=True)
        except KeyError:
            serializer = WorkRateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)





        

