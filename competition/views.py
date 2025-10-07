from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.serializers import Serializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from competition.models import Competition, Criterion, Nomination, Work, WorkRate, WorkImg
from rest_framework.pagination import PageNumberPagination
from functools import reduce
from django.core.mail import send_mail, EmailMessage, send_mass_mail, EmailMultiAlternatives
from django.template.loader import render_to_string, get_template
from django.template import Context
from competition.serializers import (
    CompetitionsSerializer, 
    CompetitionPostSerializer, 
    CompetitionSerializer, 
    CompetitionOnlySerializer,
    NominationsOnlySerializer,
    WorksSerializer, 
    WorkSerializer, 
    WorkPostSerializer, 
    WorkImgSerializer, 
    WorkVideoSerializer, 
    WorkTextSerializer, 
    WorkDocSerializer, 
    WorkOtherUserSerializer,
    WorkRateSerializer,
    WorkOnlySerializer,
    WorkExcludeSerializer
    )

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 1000


class CompetitionsView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Список открытых конкурсов, создание конкурса """

    def get(self, request):
        competitions = Competition.objects.filter(open=True, round__gt=0)
        serializer = CompetitionsSerializer(competitions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CompetitionPostSerializer(data=request.data)
        print("1")
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# class CompetitionView(APIView):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     """ Конкурс по id """

#     def get(self, request, id):
#         competition = get_object_or_404(Competition, id=id)
#         serializer = CompetitionSerializer(competition)
#         return Response(serializer.data)


class CompetitionView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    """ Конкурс по id """

    def get(self, request, id):
        competition = get_object_or_404(Competition, id=id)
        serializer = CompetitionOnlySerializer(competition)
        return Response(serializer.data)


class CompetitionAllInfoView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    """ Полная информация о конкурсе """
    def get(self, request, id):
        competition = get_object_or_404(Competition, id=id)
        serializer = CompetitionSerializer(competition)
        return Response(serializer.data)

class CompetitionNominationsView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    """ Номинации конкурса """
    def get(self, request, id):
        # competition = get_object_or_404(Competition, id=id)
        nominations = Nomination.objects.filter(competition=id)
        serializer = NominationsOnlySerializer(nominations, many=True)
        return Response(serializer.data)


class CompetitionWorksView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    """ Работы конкурса """
    def get(self, request, id):
        allworks = []
        nominations = Nomination.objects.filter(competition=id)   

        for nomination in nominations:
            works = Work.objects.filter(nomination=nomination.id)
            print(works)
            allworks += works
        serializer = WorkExcludeSerializer(allworks, many=True)
        return Response(serializer.data)





class WorksView(APIView, StandardResultsSetPagination):
    permission_classes = [AllowAny]

    # def get(self, request):
    #     print(self)
    #     works = Work.objects.filter(
    #         trusted=True, nomination__competition__open=True)
    #     competition = request.query_params.get('competition')
    #     if competition:
    #         works = works.filter(
    #             nomination__competition__id=competition)
    #     nomination = request.query_params.get('nomination')
    #     if nomination:
    #         works = works.filter(nomination__id=nomination)
    #     work_list = []
    #     for work in works:
    #         if work.round == work.nomination.competition.round:
    #             work_list.append(work)
    #     serializer = WorksSerializer(work_list, many=True)
    #     return Response(serializer.data)

    # def get(self, request):
    #     print(self)
    #     works = Work.objects.filter(
    #         trusted=True, nomination__competition__open=True)
    #     results = self.paginate_queryset(works, request, view=self)
    #     print(works)
    #     print(results)
    #     competition = request.query_params.get('competition')
    #     if competition:
    #         results = works.filter(
    #             nomination__competition__id=competition)            
                
    #     nomination = request.query_params.get('nomination')
    #     if nomination:
    #         results = works.filter(nomination__id=nomination)
    #     work_list = []
    #     for result in results:
    #         if result.round == result.nomination.competition.round:
    #             work_list.append(result)
    #     serializer = WorksSerializer(work_list, many=True)
    #     return self.get_paginated_response(serializer.data)


    def get(self, request):
        print(self)
        works = Work.objects.filter(
            trusted=True, nomination__competition__open=True)
        results = self.paginate_queryset(works, request, view=self)
        print(works)
        print(results)
        competition = request.query_params.get('competition')
        if competition:
            filtered_works = works.filter(
                nomination__competition__id=competition)               
            results = self.paginate_queryset(filtered_works, request, view=self)         
            
                
        nomination = request.query_params.get('nomination')
        if nomination:
            filtered_works = works.filter(nomination__id=nomination)   
            results = self.paginate_queryset(filtered_works, request, view=self)        
        work_list = []
        for result in results:
            if result.round == result.nomination.competition.round:
                work_list.append(result)
        serializer = WorkExcludeSerializer(work_list, many=True)
        return self.get_paginated_response(serializer.data)

    def post(self, request):
        # try:
        #     work = Work.objects.get(user__email=request.data['member_email'])
        #     return Response({'msg': 'Работа с данной почты уже была зарегистрирована'}, status=status.HTTP_406_NOT_ACCEPTABLE)
        # except Work.DoesNotExist:
        #     pass
        serializer = WorkPostSerializer(data=request.data)
        if serializer.is_valid():
            print(request.data['competition'])
            print(request.data['preview_img'])
            serializer.save()
           
            work = get_object_or_404(
                Work, user__email=request.data['member_email'], name=request.data["name"])
            
            return Response({"id": work.id}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    # def post(self, request):

    #     work = 0
    #     try:
    #         work = Work.objects.get(user__email=request.data['member_email']) 
    #         work = work  
            
    #         return Response({'msg': 'Работа с данной почты уже была зарегистрирована'}, status=status.HTTP_406_NOT_ACCEPTABLE)
    #     except Work.DoesNotExist:
    #         pass          
    #     serializer = WorkPostSerializer(data=request.data)
    #     try:
    #             workimg = WorkImg.objects.get(work=work)
    #             pass
    #     except WorkImg.DoesNotExist:
    #             return Response({'msg': 'Работа не создано. Пожалуйста перезагрузите страницу и заново грузите работу'}, status=status.HTTP_406_NOT_ACCEPTABLE) 

    #     if serializer.is_valid():
    #         serializer.save()
    #         work = get_object_or_404(
    #             Work, user__email=request.data['member_email'])
          
    #         return Response({'id': work.id})

    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FiltersView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        competitions = Competition.objects.filter(open=True)
        serializer = CompetitionSerializer(competitions, many=True)
        return Response(serializer.data)


class WorkImgsView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = WorkImgSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorkVideosView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = WorkVideoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorkOtherUsersView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = WorkOtherUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorkTextsView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = WorkTextSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorkDocsView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = WorkDocSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SendEmail(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        htmly = get_template('email/second_email.html')
        d = { 'id': request.data["id"], 'name': request.data["name"], 'fio': request.data["member_name"], 'otherusers': request.data["otherusers"] }        

        subject, from_email, to = 'Данные о работе', 'my.vmeste.dety@gmail.com', [request.data['member_email']]
        text_content = 'Ваши данные о работе'
        html_content = htmly.render(d)
        msg = EmailMultiAlternatives(subject, text_content, from_email, to)
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        return Response(request.data, status=status.HTTP_200_OK)


class WorkView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, id):
        work = get_object_or_404(Work, id=id)
        serializer = WorkSerializer(work)
        return Response(serializer.data)

    def put(self, request, id):
        work = get_object_or_404(Work, id=id)
        serializer = WorkSerializer(work, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(work, validated_data=request.data)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserWorkView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        work = Work.objects.filter(user=request.user.id)
        serializer = WorkSerializer(work, many=True)
        return Response(serializer.data)


class OndutyJuryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        # competition = get_object_or_404(Competition, id=id)
        nominations = Nomination.objects.filter(competition=id)

        serializer = OndutyNominationsSerializer(nominations, many=True)
        return Response(serializer.data)


class WorkRateView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            rate = WorkRate.objects.get(
                # work=request.data['work'], user=request.data['user'])
                work=request.data['work'])
            
            print(rate)
            # rate_score = []
            # for rate in rates:
            #     rate_score.append(rate.score)

            scores = []
            scores.append(rate.score)
            scores.append(request.data["score"])

            rate_sum = reduce(
                    lambda x, y: x+y, scores) / len(scores)
            print(rate_sum)
            request.data["mutable"] = True
            request.data["score"] = rate_sum    
            request.data["mutable"] = False       


            serializer = WorkRateSerializer(
                rate, data=request.data, partial=True)
        except WorkRate.DoesNotExist:
            serializer = WorkRateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
