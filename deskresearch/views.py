from django.shortcuts import render
from django.http import HttpRequest, Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Post, Record
from .serializers import PostSerializer, RecordSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminOrReadOnly


class PostListView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    
    def get(self, request:HttpRequest,format = None):
        posts = Post.objects.all()
        serializer = PostSerializer(posts,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request:HttpRequest, format = None):
        serializer=PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        
class PostDetailView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    def get_object(self,pk):
        try:
            return Post.objects.get(pk=pk)
        except Post.DoesNotExist:
            raise Http404

    def get(self, request:HttpRequest,pk,format=None):
        post = self.get_object(pk)
        serializer=PostSerializer(post)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self, request:HttpRequest,pk, format=None):
        post=self.get_object(pk)
        serializer=PostSerializer(post,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request:HttpRequest, pk, format=None):
        post = self.get_object(pk)
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
class RecordView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request: HttpRequest, format=None):
        records = Record.objects.filter(username=request.user.username).order_by('-created_at')
        serializer = RecordSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request:HttpRequest,format=None):
        post_id = request.data.get("post")
        record_text = request.data.get("record_text",1)

        try : 
            post = Post.objects.get(pk=post_id)
        except Post.DoesNotExist:
            raise Http404
        
        if post.rental == False:
            return Response(
                {"message": "이미 대여 중인 물품입니다."},
                status=status.HTTP_400_BAD_REQUEST
            )


        data = {
            "post":post.id,
            "username" : request.user.username,
            "record_text": record_text,
        }

        serializer = RecordSerializer(data=data)

        if serializer.is_valid():
            serializer.save()

            post.rental = False
            post.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class ReturnRecordView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request: HttpRequest, pk, format=None):
        try:
            record = Record.objects.get(pk=pk, username=request.user.username)
        except Record.DoesNotExist:
            raise Http404

        if record.record_text == 2:
            return Response(
                {"message": "이미 반납된 물품입니다."},
                status=status.HTTP_400_BAD_REQUEST
            )


        record.record_text = 2
        record.save()

        post = record.post
        post.rental = True
        post.save()

        serializer = RecordSerializer(record)
        return Response(serializer.data, status=status.HTTP_200_OK)

