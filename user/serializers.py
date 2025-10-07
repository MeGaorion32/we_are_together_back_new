from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import UserModel


class UserModelSerializer(ModelSerializer):

    class Meta:
        model = UserModel
        fields = ['id', 'email', 'phone', 'second_name',
                  'name', 'last_name', 'role', 'is_active']
        extra_kwargs = {'password': {'write_only': True}}

    def update(self, instance, validated_data):

        instance.email = validated_data.get('email', instance.email)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.is_active = validated_data.get(
            'is_active', instance.is_active)
        instance.role = validated_data.get('role', instance.role)
        instance.name = validated_data.get('name', instance.name)
        instance.second_name = validated_data.get(
            'second_name', instance.second_name)
        instance.last_name = validated_data.get(
            'last_name', instance.last_name)
        instance.save()

        if(validated_data.get('password', False)):
            instance.set_password(validated_data['password'])
            instance.save()
        return instance

    def create(self, validated_data):
        user = UserModel(
            phone=validated_data['phone'],
            email=validated_data['email'],
            name=validated_data.get('name', ''),
            second_name=validated_data.get('second_name', ''),
            last_name=validated_data.get('last_name', ''),
            role=validated_data['role'] if validated_data['role'] else 'User'
        )
        user.set_password('7777')
        user.save()
        return user


class UserModelSelectSerializer(ModelSerializer):

    class Meta:
        model = UserModel
        fields = "__all__"


class UserModelExcludeSerializer(ModelSerializer):

    class Meta:
        model = UserModel
        exclude = ["phone", "email", "password"]
