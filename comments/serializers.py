from rest_framework.serializers import ModelSerializer
from rest_framework import serializers

from comments.models import Comments
from user.serializers import UserModelSelectSerializer

class CommentPostSerialzier(serializers.ModelSerializer):
    class Meta:

        model = Comments
        fields = '__all__'

class CommentsSerializer(serializers.ModelSerializer):
    user = UserModelSelectSerializer()

    class Meta:

        model = Comments
        fields = '__all__'

class CommentWithAnswersSerializer(serializers.ModelSerializer):
    user = UserModelSelectSerializer()
    answers = CommentsSerializer(many=True)
    class Meta:

        model = Comments
        fields = '__all__'