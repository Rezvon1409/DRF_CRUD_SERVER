from rest_framework import serializers
from .models import Post
from django.contrib.auth.models import User

class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')
    
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'user', 'created_at')
        read_only_feilds = ('id', 'created_at')

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['fullname'] = 'Rezvon Rajabov'
        repr['age'] = 20
        if instance.user:
            repr['user'] = {
            'id':instance.user.id,
            'username':instance.user.username,
            'email':instance.user.email
        }
        return repr
        

        