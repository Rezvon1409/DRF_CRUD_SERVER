from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Post
from .serializers import PostSerializer
from datetime import datetime


@api_view(['GET', 'POST'])
def post_list_create(request):
    if request.method == "GET":
        posts = Post.objects.all()

        title = request.query_params.get('title', None)
        date_str = request.query_params.get('date', None)
        if title:
            posts = posts.filter(title__icontains=title)

        
        if date_str:
            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                posts = posts.filter(created_at__year=date_obj.year,created_at__month=date_obj.month,created_at__day=date_obj.day)
            except ValueError:
                return Response({'error': 'Invalid date format. Use YYYY-MM-DD.'},status=status.HTTP_400_BAD_REQUEST)       

        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)


    elif request.method == 'POST':
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


@api_view(["GET", "PUT", "DELETE"])
def post_detail(request, pk):
    try:
        post = Post.objects.get(id=pk)
    except Post.DoesNotExist:
        return Response({'error': 'Post not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = PostSerializer(post)
        return Response(serializer.data)
    
    elif request.method == "PUT":
        serializer = PostSerializer(post, data=request.data)  
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
