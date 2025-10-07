from django.contrib.auth.models import User
from user.models import UserModel
from django.db.models import fields
from django.db.models.fields import CharField
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from competition.models import Competition, Criterion, Nomination, Work, WorkImg,WorkRate,WorkText,WorkVideo
import json
from django.shortcuts import get_object_or_404

from competition.models import Competition

class OndutyCompetitionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Competition
        fields = ["open", "round", "registration", "name", "id"]
