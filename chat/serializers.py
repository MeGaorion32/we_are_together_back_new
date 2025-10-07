from rest_framework import serializers
from .models import Message, Room
from user.serializers import UserModelSerializer


class MessageSerializer(serializers.ModelSerializer):
    user = UserModelSerializer()

    class Meta:
        model = Message
        fields = '__all__'


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

    def create(self, validated_data):
        room = Room(
            name=validated_data['roomName'],
        )
        room.save()
        return room
