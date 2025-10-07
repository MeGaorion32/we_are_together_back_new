from rest_framework import serializers
from novgorod.models import Novgorod


class NovgorodSerializer(serializers.ModelSerializer):

    class Meta:

        model = Novgorod
        fields = '__all__'