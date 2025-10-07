from rest_framework import serializers
from competitionrequests.models import CompetitionRequest
from rate.serializers import RateSerializer
from competition.models import Competition
from user.serializers import UserModelSelectSerializer
from competition.serializers import CompetitionSerializer 




class CompetitionRequestSerializer(serializers.ModelSerializer):
    user = UserModelSelectSerializer()
    competition = CompetitionSerializer()
    # jury_ratings = serializers.FloatField()
    # user_ratings = serializers.FloatField()
  

    class Meta:
        model = CompetitionRequest
        fields = "__all__"

class CompetitionRequestWithRatingsSerializer(serializers.ModelSerializer):
    jury_ratings = RateSerializer(many=True)
    user_ratings = RateSerializer(many=True)
    user = UserModelSelectSerializer()
    class Meta:
        model = CompetitionRequest
        fields = "__all__"