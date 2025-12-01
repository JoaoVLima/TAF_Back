from django.contrib.auth.models import Group, User
from rest_framework import permissions, viewsets

from core.models import Tarefas
from core.serializers import GroupSerializer, UserSerializer, TarefasSerializer


class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """

    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class GroupViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows groups to be viewed or edited.
    """

    queryset = Group.objects.all().order_by("name")
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]

class TarefasViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Tarefas to be viewed or edited.
    """
    queryset = Tarefas.objects.all()
    serializer_class = TarefasSerializer
    permission_classes = [permissions.IsAuthenticated]