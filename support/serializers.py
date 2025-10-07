from rest_framework import serializers
from support.models import SupportMsg
from user.serializers import UserModelSerializer

class SupportMsgSerializer(serializers.ModelSerializer):
    user = UserModelSerializer()

    class Meta:
        model = SupportMsg
        fields = '__all__'

class SupportMsgPostSerializer(serializers.ModelSerializer):    

    class Meta:
        model = SupportMsg
        fields = '__all__'

