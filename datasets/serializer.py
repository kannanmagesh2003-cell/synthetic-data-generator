from rest_framework import serializers
from .models import Dataset


class DatasetSerializer(serializers.ModelSerializer):

     class Meta:
        model = Dataset
        fields = ["id","name","description","file","created_at","row_count","column_count"]
        read_only_fields = ["id","created_at","row_count","column_count"]

class DatasetPreviewSerializer(serializers.Serializer):
    id= serializers.IntegerField()
    name = serializers.CharField()
    row_count = serializers.IntegerField()
    column_count = serializers.IntegerField()
    columns = serializers.ListField()
    preview_rows = serializers.ListField()




    
        