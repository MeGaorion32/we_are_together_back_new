from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.serializers import Serializer
from rest_framework.views import APIView
from rest_framework.response import Response
from functools import reduce
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from competition.serializers import (
    CompetitionSerializer, 
    WorkSerializer, 
    CompetitionForOndutySerializer, 
    OndutyWorksSerializer, 
    NominationSerializer, 
    OndutyCompetitionSerializer,
    OndutyWorkSerializer,
    NominationsOnlySerializer
    )

from competition.models import Competition, Work, Nomination, WorkRate
from ondutyrequests.serializers import OndutyCompetitionSerializer
from user.models import UserModel
import pandas as pd
import functools
from django.core.files.storage import FileSystemStorage
from django.conf import settings
from django.core.mail import send_mail, EmailMessage, send_mass_mail, EmailMultiAlternatives
from django.template.loader import render_to_string, get_template
from django.template import Context
class CompetitionsView(APIView):
    permission_classes = [IsAuthenticated]    
    """Просмотр конкурсы ответственного"""

    def get(self,request):
        competitions = Competition.objects.filter(on_duty=request.user.id)   
        serializer = CompetitionForOndutySerializer(competitions, many=True)
        return Response(serializer.data)


class JuryFile(APIView):
    permission_classes = [IsAuthenticated]    
    """Документы про жюри"""

    def get(self, request):
        competitions = Competition.objects.filter(on_duty=request.user.id) 
        jury_id = request.query_params.get('juryId')
        nomination_id =  request.query_params.get('nominationId')

        jury = UserModel.objects.get(id=jury_id)
        nomination = Nomination.objects.get(id=nomination_id)
        competition = nomination.competition
        works = nomination.works()
        criterions = competition.criterions()

        data = {
            
            'Наименование работы': list(),
            'ФИО участника': list(),
            'Email участника': list(),
            'Номер телефона участника': list(),
            'Класс участника': list(),
            'Образовательная организация': list(),
            'Регион участника': list(),
            'Город участника': list(),
            'ФИО руководителя': list(),
            'Должность руководителя': list(),     
            
        }
        for criterion in criterions:
            data[criterion.name] = list()

        data['Итоги'] = list()

        for work in works:
            
            data['Наименование работы'].append(work.name)            
            if work.member_name:
                data['ФИО участника'].append(work.member_name)
            elif work.user.name and work.user.last_name:
                data['ФИО участника'].append("{0} {1} {2}".format(work.user.second_name, work.user.name, work.user.last_name))                
            else:
                data['ФИО участника'].append(work.user.second_name)                  
            data['Email участника'].append(work.user.email)            
            data['Номер телефона участника'].append(work.user.phone)         
            data['Класс участника'].append(work.member_class)
            data['Образовательная организация'].append(work.member_education_organization_name)
            data['Регион участника'].append(work.member_region)
            data['Город участника'].append(work.member_city)
            data['ФИО руководителя'].append(work.member_head_fio)
            data['Должность руководителя'].append(work.member_head_post)
            
            
            all_score = 0
            for criterion in criterions:
                try:
                    score = WorkRate.objects.get(work=work.id, criterion=criterion.id, user=jury.id).score                    
                    data[criterion.name].append("{0}/{1}".format(score, criterion.max_score))                
                    all_score += score
                    
                except WorkRate.DoesNotExist:
                    score = 0
                    data[criterion.name].append("{0}/{1}".format(score, criterion.max_score))                
                    all_score += score


            data['Итоги'].append(all_score)
        df = pd.DataFrame(data)
        df.index = df.index + 1        
        path = str(settings.BASE_DIR) + '/media/excels/nomination{0}-jury{1}.xls'.format(nomination_id, jury_id)
        df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/nomination{0}-jury{1}.xls'.format(nomination_id, jury_id)
        return Response(file_full_url)

class NominationFile(APIView):
    permission_classes = [IsAuthenticated]    
    """Документы про номинации"""

    def get(self, request):

        nomination_id =  request.query_params.get('nominationId')
        nomination = Nomination.objects.get(id=nomination_id)
        works = nomination.works()

        data = {

            'Работа участника': list(),
            'ФИО участника': list(),
            'Возраст': list(),
            'Образовательное учреждение': list(),
            'Регион': list(),
            'Город': list(),
            'ФИО руководителя': list(),
            'Класс': list(),
            'Номинация': list(),
            'Email участника': list(),
            'Рейтинг': list(),
            'Ссылка на работу': list(),
        }

        for work in works:
            # user = UserModel.objects.get(id=work.user)                        
            # userwork = Work.objects.get(user=user.id)
            data['Работа участника'].append(work.name)
            if work.member_name:
                data['ФИО участника'].append(work.member_name)
            elif work.user.name and work.user.last_name:
                data['ФИО участника'].append("{0} {1} {2}".format(work.user.second_name, work.user.name, work.user.last_name))                
            else:
                data['ФИО участника'].append(work.user.second_name)                
            data['Возраст'].append(work.member_age)
            data['Образовательное учреждение'].append(work.member_education_organization_name)
            data['Регион'].append(work.member_region)
            data['Город'].append(work.member_city)
            data['ФИО руководителя'].append(work.member_head_fio)
            data['Класс'].append(work.member_class) 
            data['Номинация'].append(work.nomination.name)
            data['Email участника'].append(work.user.email)
            data['Ссылка на работу'].append('http://мы-вместе.дети/works/' + str(work.id))
           
            try:
                juries = work.nomination.jury.all()
                juryrates = []
                for jury in juries:
                    rates = WorkRate.objects.filter(work=work.id, user=jury.id)
                    rates_scores_only = list(map(lambda x: x.score, rates))                     
                    juryratescore = reduce(
                        lambda x, y: x+y, rates_scores_only, 0)
                    print(juryratescore)
                    print(juryrates)
                    juryrates.append(juryratescore)
                if len(juryrates):
                    medium_score = reduce(
                    lambda x, y: x+y, juryrates, 0) / len(juryrates)
                    data['Рейтинг'].append(round(medium_score, 2))
                else:
                    medium_score = reduce(
                    lambda x, y: x+y, juryrates, 0)  
                    data['Рейтинг'].append(medium_score)                 
                
            except WorkRate.DoesNotExist:
                medium_score = 0
                data['Рейтинг'].append(medium_score)
            
            # rating = work.jury_rating()

            # data['Рейтинг'].append(rating)

        df = pd.DataFrame(data)   
        sorted_df = df.sort_values(by='Рейтинг', ascending=False).reset_index(drop=True)
        sorted_df.index = sorted_df.index + 1
        sorted_df.index.name = "Место"
        path = str(settings.BASE_DIR) + '/media/excels/nomination{0}.xls'.format(nomination_id)        
        sorted_df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/nomination{0}.xls'.format(nomination_id)
        return Response(file_full_url)


        
        

        # competitions = Competition.objects.filter(on_duty=request.user.id)   
        # data = {
        #     'Жюри': list(),
        #     'Номинация': list(),
        #     'Работа': list(),
        #     'Макс. балл': list(),
        #     'Общий балл': list()
        # }
        # request.data['jury']
        # for competition in competitions:
        #     criterions = competition.criterions()
        #     for criterion in criterions:
        #         data[criterion.name] = list()
        #     nominations = competition.nominations()
        #     for nomination in nominations:
        #         for jury_item in nomination.jury.all():
        #             works = nomination.works()
        #             for work_item in works:
        #                 data['Жюри'].append("{0} {1} {2}".format(jury_item.second_name, jury_item.name, jury_item.last_name))
        #                 data['Номинация'].append(nomination.name)
        #                 data['Работа'].append(work_item.name)
        #                 ratings = work_item.jury_ratings().filter(user=jury_item.id, work=work_item.id)
        #                 for rating in ratings:
        #                     data[rating.criterion.name].append(rating.score)
        #                 data['Макс. балл'].append(rating.criterion.max_score)
        #                 all_rating = map(lambda rate: rate.score, list(ratings))
        #                 all_rating = functools.reduce(lambda x,y:x+y, all_rating)
        #                 data['Общий балл'].append(all_rating)
        # df = pd.DataFrame(data)
        # excelfile = df.to_excel(filename.)
        # print(df)

        # def upload(request):
        #     if request.method == 'GET' and request.FILES['file']:
        #         upload = request.FILES['file']
        #         fss = FileSystemStorage()
        #         file = fss.save(upload.name, upload)
        #         file_url = fss.url(file)
        #         file_full_url = settings.BASE_URL + file_url
        #         return HttpResponse(file_full_url)
        #     return HttpResponse(status=400)
        



class CompetitionView(APIView):
    permission_classes = [IsAuthenticated]    
    """Детальный просмотр и изменение конкурса ответственным"""

    def get(self,request,id):
        competition = get_object_or_404(Competition, id=id)       
        serializer = OndutyCompetitionSerializer(competition)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    # def get(self,request,id):
    #     competition = get_object_or_404(Competition, id=id)
    #     serializer = CompetitionSerializer(competition)
    #     return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self,request,id):
        competition = get_object_or_404(Competition, id=id)
        serializer = OndutyCompetitionSerializer(competition, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NominationsView(APIView):
    permission_classes = [IsAuthenticated]    
    """Детальный просмотр и изменение конкурса ответственным"""

    def get(self,request,id):
        nominations = Nomination.objects.filter(competition=id)       
        serializer = NominationsOnlySerializer(nominations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)      


class WorksView(APIView):
    permission_classes = [IsAuthenticated]    
    """Детальный просмотр и изменение конкурса ответственным"""

    def get(self,request,id):
        nominations = Nomination.objects.filter(competition=id)       
        for nomination in nominations:
            works = Work.objects.filter(nomination=nomination.id)
            for work in works:
                work.nomination = nomination
        serializer = OndutyWorkSerializer(works, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)      
   


class WorkChange(APIView):
    permission_classes = [IsAuthenticated]    
    """Изменение работы ответственным"""

    def put(self, request, id):
        work = get_object_or_404(Work, id=id)
        serializer = WorkSerializer(work, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()

            if request.data['trusted'] == True:

                htmly = get_template('email/accepted_work.html')
                d = { 'id': work.id, 'name': work.name, 'fio': work.member_name, 'link': 'http://мы-вместе.дети/works/' + str(work.id) }        

                subject, from_email, to = 'Статус заявки', 'my.vmeste.dety@gmail.com', [work.user.email]
                text_content = 'Поздравляем, Ваша заявка одобрено.'
                html_content = htmly.render(d)
                msg = EmailMultiAlternatives(subject, text_content, from_email, to)
                msg.attach_alternative(html_content, "text/html")
                msg.send()

            if request.data['trusted'] == False: 
               

                 htmly = get_template('email/declined_work.html')
                 d = { 'id': work.id, 'name': work.name, 'fio': work.member_name, 'reason': work.reject_reason  }        

                 subject, from_email, to = 'Статус заявки', 'my.vmeste.dety@gmail.com', [work.user.email]
                 text_content = 'К сожелению, Ваша заявка отклонено.'
                 html_content = htmly.render(d)
                 msg = EmailMultiAlternatives(subject, text_content, from_email, to)
                 msg.attach_alternative(html_content, "text/html")
                 msg.send()               

            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OndutyJuryView(APIView):
    permission_classes = [IsAuthenticated]    
    """Все жюри этого конкурса"""

    def get(self, request, id):
        competition = get_object_or_404(Competition, id=id)
        nominations = Nomination.objects.filter(competition=id)   
        juries = []

        for nomination in nominations:           
            juries += nomination.jury       

        # serializer = OndutyNominationsSerializer(nominations, many=True)
        return Response(juries)







