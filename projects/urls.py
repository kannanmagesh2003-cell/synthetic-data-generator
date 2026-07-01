from django.urls import path

from .views import(ProjectCreatView,ProjectListView,ProjectDetailView,ProjectUpdateView,ProjectDeleteView)
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('create/',ProjectCreatView.as_view()),
    path('list/',ProjectListView.as_view()),
    path('details/<int:pk>/',ProjectDetailView.as_view()),
    path('update/<int:pk>/',ProjectUpdateView.as_view()),
    path('delete/<int:pk>/',ProjectDeleteView.as_view()),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)