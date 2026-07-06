from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

import pandas as pd

from projects.models import Project
from .models import Dataset
from .serializer import DatasetSerializer
from .utils import validate_csv

class DatasetUploadView(generics.CreateAPIView):
    serializer_class = DatasetSerializer
    permission_classes = [IsAuthenticated]

    def create(self,request,*args,**kwargs):
        project = get_object_or_404(
            Project,
            id=kwargs["project_id"],
            user=request.user
        )
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        file = serializer.validated_data["file"]
        error = validate_csv(file)
        if error:
            return Response({"error":error},status=status.HTTP_400_BAD_REQUEST)
        df = pd.read_csv(file)
        file.seek(0)

        dataset = serializer.save(
            user=request.user,
            project=project,
            row_count=len(df),
            column_count=len(df.columns)
        )
        preview = df.head(5).to_dict(orient="records")
        return Response(
            {
                "message":"Dataset uploaded successfully",
                "dataset": DatasetSerializer(dataset).data,
                "columns":list(df.columns),
                "preview_rows":preview
            },status=status.HTTP_201_CREATED
        )


class DatasetListView(generics.ListAPIView):
    serializer_class = DatasetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project = get_object_or_404(
        Project,
        id=self.kwargs["project_id"],
        user=self.request.user
        )
        return Dataset.objects.filter(
            project=project,
            user=self.request.user
        )