from django.contrib.auth.models import Group, User
from rest_framework import serializers
from core.models import Tarefas


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "groups"]


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ["url", "name"]

class TarefasSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Tarefas
        fields = ["checked", "text"]

    def create(self, validated_data):
        """
        Create and return a new `Tarefas` instance, given the validated data.
        """
        user = self.context["request"].user
        return Tarefas.objects.create(user_created=user,**validated_data)