from django.shortcuts import render

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Project
from .serializer import ProjecrSerializer


class ProjectCreatView(generics.CreateAPIView):
    serializer_class = ProjecrSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProjectListView(generics.ListAPIView):
    serializer_class = ProjecrSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            user=self.request.user
        )
    
class ProjectDetailView(generics.RetrieveAPIView):
    serializer_class = ProjecrSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            user=self.request.user
        )



    
class ProjectUpdateView(generics.UpdateAPIView):
    serializer_class = ProjecrSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            user=self.request.user
        )
    
class ProjectDeleteView(generics.DestroyAPIView):
    serializer_class = ProjecrSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            user=self.request.user
        )