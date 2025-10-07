from django.db.models.base import Model
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from user.serializers import UserModelSerializer
from competition.models import Competition, Criterion, Nomination, Work, WorkImg, WorkRate, WorkText, WorkVideo, WorkDoc, WorkOtherUser
from comments.models import Comments
from news.serializers import NewsSerializer
from competition.serializers import WorkSerializer
from user.serializers import UserModelSelectSerializer


class AdminCompetitionSerializer(serializers.ModelSerializer):

    class Meta:

        model = Competition
        fields = ["name"]




class AdminCommentsSerializer(serializers.ModelSerializer):
    user = UserModelSelectSerializer()
    work = WorkSerializer()
    news = NewsSerializer()

    class Meta:

        model = Comments
        fields = "__all__"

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

class NominationsSerializer(ModelSerializer):
    competition = AdminCompetitionSerializer()
    
    class Meta:
        model = Nomination
        fields = '__all__'

# class AdminNominationsSerializer(ModelSerializer):
    
#     class Meta:
#         model = Nomination
#         fields = ["competition", "name", "ageCategory", "description"]



class AdminAllWorksSerializer(serializers.ModelSerializer):
    jury_ratings = WorkRateSerializer(many=True)
    user_ratings = WorkRateSerializer(many=True)
    imgs = WorkImgSerializer(many=True)
    videos = WorkVideoSerializer(many=True)
    texts = WorkTextSerializer(many=True)
    docs = WorkDocSerializer(many=True)
    otherusers = WorkOtherUserSerializer(many=True)
    nomination = NominationsSerializer()
    user = UserModelSerializer()

    class Meta:
        model = Work
        fields = ['id', 'nomination', 'name', 'preview_img', 'img', 
        'user',
                  'member_class', 'member_name', 'member_phone', 'member_age', 'member_education_organization_name', 'member_city',
                  'member_region', 'member_head_fio', 'member_head_post', 'rejected', 'reject_reason', 'trusted',
                  'imgs', 'videos', 'texts', 'docs', 'otherusers', 'user_ratings', 'jury_ratings', 'user_rating', 'jury_rating', 'date', 'round']








