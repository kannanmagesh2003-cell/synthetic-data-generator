from django.urls import path
from .views import DatasetUploadView, DatasetListView

urlpatterns = [
    path("upload/<int:project_id>/",DatasetUploadView.as_view(),name="dataset-upload",),
    path("upload/<int:project_id>/list/",DatasetListView.as_view(),name="dataset-list"),
]