from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from rest_framework import serializers, status
from competition.serializers import (
    CompetitionsSerializer, 
    CompetitionPostSerializer, 
    CompetitionPutSerializer, 
    CompetitionSerializer, 
    AdminCompetitionSerializer,
    AdminNominationSerializer)
from competition.models import Competition, Nomination, Criterion, Work, WorkRate, WorkImg, WorkDoc, WorkVideo, WorkText, WorkOtherUser
from user.models import UserModel
from user.serializers import UserModelSerializer
from comments.models import Comments
from comments.serializers import CommentsSerializer
from adminrequests.serializers import AdminCommentsSerializer, AdminAllWorksSerializer
from rest_framework.pagination import PageNumberPagination

import pandas as pd
import functools
from django.core.files.storage import FileSystemStorage
from django.conf import settings

class CompetitionsView(APIView):
    permission_classes = [IsAdminUser]
    """Все конкурсы на платформе. Создание нового конкурса"""

    def get(self, request):
        competitions = Competition.objects.all()
        serializer = CompetitionsSerializer(competitions, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = CompetitionPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminCompetitionsView(APIView):
    permission_classes = [IsAdminUser]    
    """Просмотр конкурсы админа"""

    def get(self,request):
        competitions = Competition.objects.all()
        serializer = AdminCompetitionSerializer(competitions, many=True)
        return Response(serializer.data)


class AllJuriesView(APIView):
    permission_classes = [IsAdminUser]    
    """Просмотр список всех жюри"""

    def get(self,request):
        juries = UserModel.objects.filter(role="Jury")        
        serializer = UserModelSerializer(juries, many=True)
        return Response(serializer.data)


class CompetitionJuriesView(APIView):
    permission_classes = [IsAdminUser]    
    """Просмотр жюри конкретного конкурса"""

    def get(self,request, id):
        competition = Competition.objects.get(id=id)
        nominations = Nomination.objects.filter(competition=id)                
        serializer = AdminNominationSerializer(nominations, many=True)
        return Response(serializer.data)



class CompetitionView(APIView):
    permission_classes = [IsAdminUser]
    """Конкурс по id. Изменение конкурса"""

    def get(self, request, id):
        competition = get_object_or_404(Competition,id=id)
        # serializer = CompetitionSerializer(competition)
        serializer = AdminCompetitionSerializer(competition)
        return Response(serializer.data)

    def put(self, request, id):
        competition = get_object_or_404(Competition,id=id)
        serializer = CompetitionPutSerializer(competition, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.update(competition, validated_data=request.data)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UsersView(APIView):
    permission_classes = [IsAdminUser]
    """Все пользователи с фильтром по роли"""
    def get(self, request):
        role = request.query_params.get('role')
        users = UserModel.objects.all()
        if role:
            users = users.filter(role=role)
        serializer = UserModelSerializer(users,many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UserModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class NominationView(APIView):
    permission_classes = [IsAdminUser]
    """Удаление номинации по id"""

    def delete(self, request, id):
        nomination = get_object_or_404(Nomination, id=id)
        nomination.delete()
        return Response({'msg':"Deleted succesfully"})

class CriterionView(APIView):
    permission_classes = [IsAdminUser]
    """Удаление критерия по id"""

    def delete(self, request, id):
        criterion = get_object_or_404(Criterion, id=id)
        criterion.delete()
        return Response({'msg':"Deleted succesfully"})


class JuryFile(APIView):
    permission_classes = [IsAdminUser]    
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
            print(criterion.name)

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
                    print(criterion.max_score)            
                    all_score += score
                    

            data['Итоги'].append(all_score)
        df = pd.DataFrame(data)
        df.index = df.index + 1
        path = str(settings.BASE_DIR) + '/media/excels/nomination{0}-jury{1}.xls'.format(nomination_id, jury_id)
        df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/nomination{0}-jury{1}.xls'.format(nomination_id, jury_id)
        return Response(file_full_url)


class UserFiles(APIView):
    permission_classes = [IsAdminUser]    
    """Документы про пользователей"""

    def get(self, request):
       
        work_id = ""

        works = Work.objects.all()        

        data = {
                
            'ФИО участника': list(),
            'Email участника': list(),
            'Номер телефона участника': list(),            
            'Образовательная организация': list(),
            'Регион участника': list(),
            'Город участника': list(),
            'ФИО руководителя': list(),
            'Должность руководителя': list(),
            'Работа пользователя': list(),
            'Номинация работы': list(),                    
            }
       
        for work in works:
            work_id = work.id       
            
            if work.member_name:
                data['ФИО участника'].append(work.member_name)
            elif work.user.name and work.user.last_name:
                data['ФИО участника'].append("{0} {1} {2}".format(work.user.second_name, work.user.name, work.user.last_name))                
            else:
                data['ФИО участника'].append(work.user.second_name)       
            data['Email участника'].append(work.user.email)
            data['Номер телефона участника'].append(work.user.phone)
            data['Образовательная организация'].append(work.member_education_organization_name)
            data['Регион участника'].append(work.member_region)
            data['Город участника'].append(work.member_city)
            data['ФИО руководителя'].append(work.member_head_fio)
            data['Должность руководителя'].append(work.member_head_post)
            data['Работа пользователя'].append(work.name)
            data['Номинация работы'].append(work.nomination.name)
          
        df = pd.DataFrame(data)
        sorted_df = df.sort_values(by='Email участника').reset_index(drop=True)
        sorted_df.index = sorted_df.index + 1
        sorted_df.index.name = "Номер"
        path = str(settings.BASE_DIR) + '/media/excels/users{0}.xls'.format(work_id)
        sorted_df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/users{0}.xls'.format(work_id)
        return Response(file_full_url)


class StandardResultsSetCommentPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 10000


class GetComments(APIView, StandardResultsSetCommentPagination):
    permission_classes = [IsAdminUser] 
    """Получение комментарии""" 

    def get(self, request):
        comments = Comments.objects.filter(trusted=True) 
        results = self.paginate_queryset(comments, request, view=self)       
        serializer = AdminCommentsSerializer(results, many=True)
        return self.get_paginated_response(serializer.data)
        # return Response(serializer.data, status = status.HTTP_200_OK)


class PatchComment(APIView):
    permission_classes = [IsAdminUser]
    """Изменить комментарии"""    

    def patch(self, request, id):
        comments = get_object_or_404(Comments, id=id)
        serializer = AdminCommentsSerializer(comments, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

    def delete(self,request, id):
        
        try:
            comments = Comments.objects.get(id=id)
            comments.delete()
            return Response("Комментария удален")
        except Comments.DoesNotExist:
            return Responce("<h2>Comment not found</h2>")


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 40
    page_size_query_param = 'page_size'
    max_page_size = 10000


class AdminWorksView(APIView, StandardResultsSetPagination):
    permission_classes = [IsAdminUser]
    """Реестр всех работ"""    

    def get(self, request):
        allworks = []
        works = Work.objects.all()
        # for work in works:
        #     nomination = Nomination.objects.get(id=work.nomination)
        #     competition = Competition.objects.get(id=nomination.competition)

        results = self.paginate_queryset(works, request, view=self)       

        serializer = AdminAllWorksSerializer(results, many=True)       
        # return Response(serializer.data, status = status.HTTP_200_OK)
        return self.get_paginated_response(serializer.data)



class AdminWorksDownloadWithOther(APIView):
    permission_classes = [IsAdminUser]
    """Документы excel всех работ"""

    def get(self, request):
       
        work_id = ""
        # worktext = []
        # workotherusers = []       

        data = {
                
            'Id работы': list(),
            'Называние работы': list(),  
            'Конкурс работы': list(),
            'Номинация работы': list(),         
            # 'Описание работы': list(),
            'ФИО участника': list(),
            'Email участника': list(),
            'Номер телефона участника': list(),            
            'Другие участники': list(),
            'Возраст участника': list(),
            'Организация': list(),
            'Регион': list(),
            'Город': list(),
            'ФИО руководителя': list(),
            'Должность руководителя': list(),   
            'Какой сезон': list(),            
            'Статус работы': list(),
            # 'Время создания работы': list(),
            # 'Оценка судьи': list(),
            # 'Оценка пользователей': list(),                        
            }    

        works = Work.objects.all() 
        for work in works:
            work_id = work.id    
            worktext = WorkText.objects.filter(work=work.id)   
            nomination = Nomination.objects.get(id=work.nomination.id)
            competition = Competition.objects.get(id=nomination.competition.id)
           
            workotherusers = WorkOtherUser.objects.filter(work=work.id) 

            for otheruser in workotherusers:  
            
                data['Id работы'].append(work.id)
                data['Называние работы'].append(work.name)
                data['Конкурс работы'].append(competition.name)
                data['Номинация работы'].append(nomination.name)

                
                # for text in worktext:   
                #     data['Описание работы'] = list()                                    
                    # data['Описание работы'].append(text.text)
                if work.member_name:
                    data['ФИО участника'].append(work.member_name)
                elif work.user.name and work.user.last_name:
                    data['ФИО участника'].append("{0} {1} {2}".format(work.user.second_name, work.user.name, work.user.last_name))                
                else:
                    data['ФИО участника'].append(work.user.second_name)       
                data['Email участника'].append(work.user.email)
                if work.member_phone:
                    data['Номер телефона участника'].append(work.member_phone)
                else:
                    data['Номер телефона участника'].append(work.user.phone)                
                
                data['Другие участники'].append(otheruser.otheruser)
                data['Возраст участника'].append(work.member_age)
                data['Организация'].append(work.member_education_organization_name)
                data['Регион'].append(work.member_region)
                data['Город'].append(work.member_city)
                data['ФИО руководителя'].append(work.member_head_fio)
                data['Должность руководителя'].append(work.member_head_post)
                data['Какой сезон'].append(work.round)
                if work.trusted:                
                    data['Статус работы'].append("Принято")
                elif work.rejected:
                    data['Статус работы'].append("Отклонено")
                else:
                    data['Статус работы'].append("Не проверено")
                # data['Время создания работы'].append(work.creation_date)
                # data['Оценка судьи'].append(work.jury_rating)
                # data['Оценка пользователей'].append(work.user_rating)
          
        df = pd.DataFrame(data)
        sorted_df = df.sort_values(by='Email участника').reset_index(drop=True)
        sorted_df.index = sorted_df.index + 1
        sorted_df.index.name = "Номер"
        path = str(settings.BASE_DIR) + '/media/excels/works{0}.xls'.format(work_id)
        sorted_df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/works{0}.xls'.format(work_id)
        return Response(file_full_url)



class AdminWorksDownload(APIView):
    permission_classes = [IsAdminUser]
    """Документы excel всех работ"""

    def get(self, request):
       
        work_id = ""
        # worktext = []
        # workotherusers = []       

        data = {
                
            'Id работы': list(),
            'Называние работы': list(),  
            'Конкурс работы': list(),    
            'Номинация работы': list(),     
            # 'Описание работы': list(),
            'ФИО участника': list(),
            'Email участника': list(),
            'Номер телефона участника': list(),            
            # 'Другие участники': list(),
            'Возраст участника': list(),
            'Организация': list(),
            'Регион': list(),
            'Город': list(),
            'ФИО руководителя': list(),
            'Должность руководителя': list(),   
            'Какой сезон': list(),            
            'Статус работы': list(),
            # 'Время создания работы': list(),
            # 'Оценка судьи': list(),
            # 'Оценка пользователей': list(),                        
            }    

        works = Work.objects.all() 
        for work in works:
            work_id = work.id    
            worktext = WorkText.objects.filter(work=work.id)   
            nomination = Nomination.objects.get(id=work.nomination.id)
            competition = Competition.objects.get(id=nomination.competition.id)
           
            # workotherusers = WorkOtherUser.objects.filter(work=work.id) 

            # for otheruser in workotherusers:  
            
            data['Id работы'].append(work.id)
            data['Называние работы'].append(work.name)
            data['Конкурс работы'].append(competition.name)
            data['Номинация работы'].append(nomination.name)
                        
            # for text in worktext:   
            #     data['Описание работы'] = list()                                    
                # data['Описание работы'].append(text.text)
            if work.member_name:
                data['ФИО участника'].append(work.member_name)
            elif work.user.name and work.user.last_name:
                data['ФИО участника'].append("{0} {1} {2}".format(work.user.second_name, work.user.name, work.user.last_name))                
            else:
                data['ФИО участника'].append(work.user.second_name)       
            data['Email участника'].append(work.user.email)
            if work.member_phone:
                data['Номер телефона участника'].append(work.member_phone)
            else:
                data['Номер телефона участника'].append(work.user.phone)                
            
            # data['Другие участники'].append(otheruser.otheruser)
            data['Возраст участника'].append(work.member_age)
            data['Организация'].append(work.member_education_organization_name)
            data['Регион'].append(work.member_region)
            data['Город'].append(work.member_city)
            data['ФИО руководителя'].append(work.member_head_fio)
            data['Должность руководителя'].append(work.member_head_post)
            data['Какой сезон'].append(work.round)
            if work.trusted:                
                data['Статус работы'].append("Принято")
            elif work.rejected:
                data['Статус работы'].append("Отклонено")
            else:
                data['Статус работы'].append("Не проверено")
            # data['Время создания работы'].append(work.creation_date)
            # data['Оценка судьи'].append(work.jury_rating)
            # data['Оценка пользователей'].append(work.user_rating)
          
        df = pd.DataFrame(data)
        sorted_df = df.sort_values(by='Email участника').reset_index(drop=True)
        sorted_df.index = sorted_df.index + 1
        sorted_df.index.name = "Номер"
        path = str(settings.BASE_DIR) + '/media/excels/works{0}.xls'.format(work_id)
        sorted_df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/works{0}.xls'.format(work_id)
        return Response(file_full_url)




class CompetitionRatingsView(APIView):
    permission_classes = [IsAdminUser]
    """Вывод рейтингов по конкурсам"""


    def get(self, request, id):

        competiton = Competition.objects.get(id=id)
        nominations = Nomination.objects.filter(competition=id)
        works = []
        juries = []      

        for nomination in nominations:
            juries = nomination.jury.all()

            works = Work.objects.filter(nomination=nomination.id)
        criterions = Criterion.objects.filter(competition=id)
        # print(juries)
        data = {            
        'Конкурс': list(),
        # 'Номинации': list(),          
        'Жюри': list(),  

        'Работы': list(),                                         
        }            
        
        for criterion in criterions:
            data["{0}/{1}".format(criterion.name, criterion.max_score)] = list()  

               
        data['Итоги'] = list()
        # print(works)   

        for nomination in nominations:        

            data['Конкурс'].append(competiton.name)
            data['Номинации'].append(nomination.name)
            for jury in nomination.jury.all():                                                
                data['Жюри'].append("{0} {1} {2}".format(jury.second_name, jury.name, jury.last_name))
            works = Work.objects.filter(nomination=nomination.id)
            for work in works:
                data['Работы'].append(work.name) 
            
                all_score = 0
                for criterion in criterions:
                    try:
                        score = WorkRate.objects.get(user=jury.id, criterion=criterion.id, work=work.id).score                    
                        data["{0}/{1}".format(criterion.name, criterion.max_score)].append(score)                
                        all_score += score
                        
                    except WorkRate.DoesNotExist:
                        score = 0
                        data["{0}/{1}".format(criterion.name, criterion.max_score)].append(score)                
                        all_score += score 

                data['Итоги'].append(all_score)

        df = pd.DataFrame(data)
        sorted_df = df.sort_values(by='Работы').reset_index(drop=True)
        sorted_df.index = sorted_df.index + 1
        sorted_df.index.name = "Номер"
        path = str(settings.BASE_DIR) + '/media/excels/works{0}.xls'.format(id)
        sorted_df.to_excel(path)
        file_full_url = settings.BASE_URL + '/media/excels/works{0}.xls'.format(id)
        return Response(file_full_url)





