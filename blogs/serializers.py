from .models import User, Blog, Comment
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    username = serializers.CharField()
    password = serializers.CharField(min_length=8, write_only = True)
    confirm_password = serializers.CharField(write_only = True)
    email = serializers.EmailField()
    
    class Meta: 
        model = User
        fields = ['username', 'password', 'confirm_password', 'bio', 'email',]  

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError('Password do not matches.')
        return data
    
    def create(self, validated_data):
        password = validated_data['password'] #accessing the password
        user = User.objects.create(**validated_data) #creating the user without the password at first
        user.set_password(password) #hashing the password
        user.save() #saving the user to the database
        return user 


class CommentSerializer(serializers.ModelSerializer):
    blog = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = Comment
        fields = ['id','blog','content','created_at']

    def get_blog(self, obj):
        return obj.blog.title

class BlogSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(read_only = True, many=True)
    class Meta:
        model = Blog
        fields = ['id', 'title', 'content', 'author', 'comments', 'created_at']
        read_only_fields = ['author', 'created_at']

