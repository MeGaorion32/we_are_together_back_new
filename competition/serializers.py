from user.models import UserModel
from user.serializers import UserModelSerializer, UserModelExcludeSerializer
from django.db.models import fields
from django.db.models.fields import CharField
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from competition.models import Competition, Criterion, Nomination, Work, WorkImg, WorkRate, WorkText, WorkVideo, WorkDoc, WorkOtherUser
import json
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail, EmailMessage, send_mass_mail, EmailMultiAlternatives
from django.template.loader import render_to_string, get_template
from django.template import Context
# from server.settings import EMAIL_HOST_USER




class CompetitionsSerializer(ModelSerializer):
    class Meta:
        model = Competition
        fields = ['id', 'name', 'img', 'description', 'date']


class NominationsSerializer(ModelSerializer):    

    class Meta:
        model = Nomination
        fields = '__all__'


class OndutyNominationsSerializer(ModelSerializer):
    jury = UserModelExcludeSerializer(many=True)

    class Meta:
        model = Nomination
        fields = '__all__'



class WorksSerializer(ModelSerializer):
    nomination = NominationsSerializer()

    class Meta:
        model = Work
        fields = ['id', 'name', 'img', 'rejected',
                  'reject_reason', 'trusted', 'nomination']


class WorkImgSerializer(ModelSerializer):
    class Meta:
        model = WorkImg
        fields = ['id', 'work', 'get_img','img']


class WorkVideoSerializer(ModelSerializer):
    class Meta:
        model = WorkVideo
        fields = '__all__'


class WorkTextSerializer(ModelSerializer):
    class Meta:
        model = WorkText
        fields = '__all__'


class WorkDocSerializer(ModelSerializer):
    class Meta:
        model = WorkDoc
        fields = ['id', 'work', 'get_doc','doc']


class WorkOtherUserSerializer(ModelSerializer):
    class Meta:
        model = WorkOtherUser
        fields = ['id', 'work', 'otheruser']


class WorkRateSerializer(ModelSerializer):
    class Meta:
        model = WorkRate
        fields = '__all__'


class JuryWorkSerializer(ModelSerializer):   
    user = UserModelExcludeSerializer()
    jury_ratings = WorkRateSerializer(many=True)
    somejuryrate = serializers.CharField()

    class Meta:
        model = Work
        fields = ['id', 'name', 'member_city', 'member_region', 'member_name', 'member_head_fio', 'user', 'jury_rating', 'jury_ratings', 
        'member_education_organization_name', 'somejuryrate', 'member_name', 'nomination']


class WorkSerializer(ModelSerializer):
    jury_ratings = WorkRateSerializer(many=True)
    user_ratings = WorkRateSerializer(many=True)
    imgs = WorkImgSerializer(many=True)
    videos = WorkVideoSerializer(many=True)
    texts = WorkTextSerializer(many=True)
    docs = WorkDocSerializer(many=True)
    otherusers = WorkOtherUserSerializer(many=True)
    nomination = NominationsSerializer()
    # user = UserModelSerializer()
    user = UserModelExcludeSerializer()

    class Meta:
        model = Work
        fields = ['id', 'nomination', 'name', 'preview_img', 'img', 
        'user',
                  'member_class', 'member_name', 'member_phone', 'member_age', 'member_education_organization_name', 'member_city',
                  'member_region', 'member_head_fio', 'member_head_post', 'rejected', 'reject_reason', 'trusted',
                  'imgs', 'videos', 'texts', 'docs', 'otherusers', 'user_ratings', 'jury_ratings', 'user_rating', 'jury_rating', 'date', 'round']



class OndutyWorkSerializer(ModelSerializer):
    # jury_ratings = WorkRateSerializer(many=True)
    # user_ratings = WorkRateSerializer(many=True)
    # imgs = WorkImgSerializer(many=True)
    # videos = WorkVideoSerializer(many=True)
    # texts = WorkTextSerializer(many=True)
    # docs = WorkDocSerializer(many=True)
    # otherusers = WorkOtherUserSerializer(many=True)
    nomination = OndutyNominationsSerializer()
    # user = UserModelSerializer()
    user = UserModelExcludeSerializer()

    class Meta:
        model = Work
        fields = ['id', 'nomination', 'name', 'preview_img', 'img', 
        'user',
                  'member_class', 'member_name', 'member_phone', 'member_age', 'member_education_organization_name', 'member_city',
                  'member_region', 'member_head_fio', 'member_head_post', 'rejected', 'reject_reason', 'trusted',
                  'user_rating', 'jury_rating', 'date', 'round']



class WorkExcludeSerializer(ModelSerializer):
    jury_ratings = WorkRateSerializer(many=True)
    user_ratings = WorkRateSerializer(many=True)
    imgs = WorkImgSerializer(many=True)
    videos = WorkVideoSerializer(many=True)
    texts = WorkTextSerializer(many=True)
    docs = WorkDocSerializer(many=True)
    otherusers = WorkOtherUserSerializer(many=True)
    nomination = NominationsSerializer()    
    user = UserModelExcludeSerializer()

    class Meta:
        model = Work
        fields = ['id', 'nomination', 'name', 'preview_img', 'img', 
        'user',
                  'member_name', 'member_education_organization_name', 'member_city',
                  'member_region', 'rejected', 'reject_reason', 'trusted',
                  'imgs', 'videos', 'texts', 'docs', 'otherusers', 'user_ratings', 'jury_ratings', 'user_rating', 'jury_rating', 'date', 'round']


class WorkOnlySerializer(ModelSerializer):       

    class Meta:
        model = Work
        fields = "__all__"


class WorkPostSerializer(ModelSerializer):
    member_email = serializers.EmailField()
    member_phone = serializers.CharField()
    # member_name = serializers.CharField()
    member_second_name = serializers.CharField()
    # member_last_name = serializers.CharField()
    competition = serializers.CharField()    
    


    class Meta:
        model = Work
        fields = ['nomination', 'name', 'member_email', 'member_phone', 'member_name', 'member_second_name', 'competition', 'preview_img',
        # 'member_name', 
        # 'member_last_name',  
                  'member_class', 'member_age', 'member_education_organization_name',
                  'member_city', 'member_region', 'member_head_fio', 'member_head_post']

    def create(self, validated_data):
        try:
            user = UserModel.objects.get(
                email=validated_data.get('member_email'))
            # user.phone = validated_data.get('member_phone'),    
            # user.second_name = validated_data.get('member_second_name'),
            # user.name = validated_data.get('member_name'),
            # user.last_name = validated_data.get('member_last_name'),

            # otherusers = WorkOtherUser.objects.filter(work=validated_data.get("id"))

            htmly = get_template('email/email_repeat.html')
            d = { 'competition': validated_data.get('competition') }        

            subject, from_email, to = 'Ваша заявка принята', 'my.vmeste.dety@gmail.com', [validated_data.get('member_email')]
            text_content = 'Добро пожаловать на конкурсный проект "Мы вместе"!'
            html_content = htmly.render(d)
            msg = EmailMultiAlternatives(subject, text_content, from_email, to)
            msg.attach_alternative(html_content, "text/html")
            msg.send()

            user.save()
        except UserModel.DoesNotExist:
            user = UserModel(
                phone=validated_data.get('member_phone'),
                email=validated_data.get('member_email'),
                second_name=validated_data.get('member_second_name'),
                # name=validated_data.get('member_name'),
                # last_name=validated_data.get('member_last_name'),
            )
            password = UserModel.objects.make_random_password()
            print(password)
            print(validated_data.get('competition'))            

            
            htmly = get_template('email/email.html')
            d = { 'email': validated_data.get('member_email'), 'password': password, 'competition': validated_data.get('competition') }        

            subject, from_email, to = 'Ваша заявка принята', 'my.vmeste.dety@gmail.com', [validated_data.get('member_email')]
            text_content = 'Добро пожаловать на конкурсный проект "Мы вместе"!'
            html_content = htmly.render(d)
            msg = EmailMultiAlternatives(subject, text_content, from_email, to)
            msg.attach_alternative(html_content, "text/html")
            msg.send()

            user.set_password(password)
            # user.set_password("7777")
            user.save()





        # text =  'Добро пожаловать на конкурсный проект "Мы вместе"!',
        # msg_html = render_to_string('email/email.html', {'email': [validated_data.get('member_email')], 'password': password})

        # email = send_mail (
        # 'Ваша заявка принято',        
        # 'Добро пожаловать на конкурсный проект "Мы вместе"!', 
        # 'my-vmeste-dety@yandex.ru',
        # 'wearetogether248@gmail.com',
        # [validated_data.get('member_email')],
        # [request.data["email"]],  
        # html_message=msg_html,  
        # )           
            
        # email.send()        
        
        # email = send_mail(
        # 'Отправка пароля',
        # password,
        # validated_data.get('member_email'),
        # [password]
        # )
        
        # email.send()         
        # send_mail('Пароль для авторизации', 
        # password, EMAIL_HOST_USER, [validated_data.get('member_email')], fail_silently = False)  

       

        nomination = validated_data.get('nomination')
        work = Work(
            user=user,
            nomination=nomination,
            name=validated_data.get('name'),
            member_class=validated_data.get('member_class'),
            member_age=validated_data.get('member_age'),
            member_name=validated_data.get('member_second_name'),
            member_phone=validated_data.get('member_phone'),
            member_education_organization_name=validated_data.get(
                'member_education_organization_name'),
            member_city=validated_data.get('member_city'),
            member_region=validated_data.get('member_region'),
            member_head_fio=validated_data.get('member_head_fio'),
            member_head_post=validated_data.get('member_head_post'),
            preview_img=validated_data.get('preview_img'),
            round=nomination.competition.round,
        )
        work.save()
        return work


class NominationSerializer(ModelSerializer):
    works = WorkSerializer(many=True)
    all_works = WorkSerializer(many=True)
    jury = UserModelSerializer(many=True)

    class Meta:
        model = Nomination
        exclude = ['competition']


class AdminNominationSerializer(ModelSerializer):    
    jury = UserModelSerializer(many=True)

    class Meta:
        model = Nomination
        exclude = ['competition']

class NominationsOnlySerializer(ModelSerializer):
    jury = UserModelSerializer(many=True)

    class Meta:
        model = Nomination
        fields = '__all__'



class NominationPostSerializer(ModelSerializer):

    class Meta:
        model = Nomination
        exclude = ['competition']


class CriterionSerializer(ModelSerializer):
    class Meta:
        model = Criterion
        exclude = ['competition']


class CompetitionSerializer(ModelSerializer):
    nominations = NominationSerializer(many=True)
    criterions = CriterionSerializer(many=True)
    on_duty = UserModelSerializer()    

    class Meta:
        model = Competition
        fields = ['id', 'name', 'description', 'img', 'nominations', 'criterions',
                  'on_duty', 'date', 'open', 'round', 'template', 'registration' ]



class AdminCompetitionSerializer(ModelSerializer):
    nominations = AdminNominationSerializer(many=True)  
    criterions = CriterionSerializer(many=True)
    on_duty = UserModelSerializer()   

    class Meta:
        model = Competition
        fields = ['id', 'name', 'nominations', 'on_duty', 'description', 'preview_img', 'creation_date', 'open', 'round', 
        'template', 'registration', 'img', 'date', 'criterions']






class CompetitionForOndutySerializer(ModelSerializer):    

    class Meta:
        model = Competition
        fields = ['id', 'name', 'img']


class JuryNominationsSerializer(ModelSerializer):

    class Meta:
        model = Nomination
        fields = '__all__'

class JuryNominationSerializer(ModelSerializer):
    # works = JuryWorkSerializer(many=True)
    # all_works = JuryWorkSerializer(many=True)  
     

    class Meta:
        model = Nomination
        # exclude = ['competition']
        fields = ['name', 'ageCategory', 'description', 'jury']




class CompetitionOnlySerializer(ModelSerializer):

    class Meta:
        model = Competition
        fields = ['id', 'name', 'description', 'on_duty', 'date', 'open', 'round', 'template', 'registration']

class OndutyWorksSerializer(ModelSerializer):

    class Meta:
        model = Work
        fields = '__all__'

class OndutyCompetitionSerializer(ModelSerializer):

     class Meta:
        model = Competition
        fields = '__all__'





class CompetitionPostSerializer(ModelSerializer):
    nominations = NominationPostSerializer(many=True)
    criterions = CriterionSerializer(many=True)

    class Meta:
        model = Competition
        fields = ['id', 'name', 'description', 'nominations',
                  'criterions', 'on_duty', 'template']

    def create(self, validated_data):
        competition = Competition(
            name=validated_data.get('name'),
            description=validated_data.get('description'),
            on_duty=validated_data.get('on_duty'),
            template=validated_data.get('template')
        )
        competition.save()
        nominations = []
        for n in validated_data.get('nominations'):
            nomination = Nomination(
                competition=competition,
                name=n['name'],
                ageCategory=n['ageCategory'],
                description=n['description'],
            )
            nomination.save()
            nomination.jury.set(n['jury'])
            nominations.append(nomination)

        criterions = []
        for c in validated_data.get('criterions'):
            criterion = Criterion(
                competition=competition,
                name=c['name'],
                max_score=c['max_score']
            )
            criterion.save()
            criterions.append(criterion)
        res_competition = competition
        res_competition.nominations = nominations
        res_competition.criterions = criterions
        return res_competition


class OndutyNominationsSerializer(ModelSerializer):
    jury = UserModelSerializer()

    class Meta:
        model = Nomination
        fields = '__all__'


class CompetitionPutSerializer(ModelSerializer):
    class Meta:
        model = Competition
        fields = '__all__'

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get(
            'description', instance.description)
        instance.on_duty = get_object_or_404(UserModel,
                                             id=validated_data.get('on_duty', instance.on_duty.id))
        instance.open = validated_data.get('open', instance.open)
        instance.round = validated_data.get('round', instance.round)
        instance.template = validated_data.get('template', instance.template)
        instance.preview_img = validated_data.get(
            'preview_img', instance.preview_img)
        instance.save()
        nominations = []
        if validated_data.get('nominations'):
            for nomination in validated_data.get('nominations'):
                if not nomination.get('id'):
                    new_nomination = Nomination(
                        competition=instance,
                        name=nomination.get('name'),
                        description=nomination.get('description'),
                    )
                    new_nomination.save()
                    new_nomination.jury.set(nomination.get('jury', []))
                    nominations.append(new_nomination)
                else:
                    old_nomination = get_object_or_404(
                        Nomination, id=nomination.get('id'))
                    old_nomination.name = nomination.get(
                        'name', old_nomination.name)
                    old_nomination.description = nomination.get(
                        'description', old_nomination.description)
                    old_nomination.save()
                    old_nomination.jury.set(nomination.get(
                        'jury', old_nomination.jury.all()))
                    nominations.append(old_nomination)
        criterions = []
        if validated_data.get('criterions'):
            for criterion in validated_data.get('criterions'):
                if not criterion.get('id'):
                    new_criterion = Criterion(
                        **criterion,
                        competition=instance
                    )
                    new_criterion.save()
                    criterions.append(new_criterion)
                else:
                    old_criterion = get_object_or_404(
                        Criterion, id=criterion['id'])
                    old_criterion.name = criterion.get(
                        'name', old_criterion.name)
                    old_criterion.max_score = criterion.get(
                        'max_score', old_criterion.max_score)
                    old_criterion.save()
                    criterions.append(old_criterion)
        competition = instance
        competition.nominations = nominations
        competition.criterions = criterions
        return instance
