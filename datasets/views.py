from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser,FormParser

from .models import Dataset
from .serializers import DatasetSerializer


class DatasetUploadView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser,FormParser]
    
    
       Wwaesdfgjhfdzfhrsetugyfcjghgcv 

