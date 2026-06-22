from rest_framework import serializers
from .models import Post, Record

class RecordSerializer(serializers.ModelSerializer):
    post_title = serializers.CharField(source='post.title', read_only=True)
    record_text_display = serializers.CharField(source='get_record_text_display', read_only=True)

    class Meta:
        model = Record
        fields = (
            'id',
            'post',
            'post_title',
            'username',
            'record_text',
            'record_text_display',
            'created_at',
        )


class PostSerializer(serializers.ModelSerializer):
    records = RecordSerializer(many=True,read_only=True)
    class Meta:
        model = Post
        fields = (
            'id','title','date','photo','body','rental','records'
        )