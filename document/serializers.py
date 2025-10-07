# encoding: utf-8
from rest_framework import serializers
from document.models import Document

class DocumentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Document
        fields = ['id','user','competition', 'document', 'name', 'file','created']

