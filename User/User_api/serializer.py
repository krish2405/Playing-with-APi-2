from rest_framework import serializers
from User.models import user


class userserializer(serializers.Serializer):
    username=serializers.CharField(max_length=100)  
    email=serializers.EmailField(max_length=100)
    password=serializers.CharField(max_length=100,write_only=True,required=False)

    def create(self, validated_data):  
        return user.objects.create(**validated_data)
    
    def update(self,instance,validated_data):
        instance.username=validated_data.get('username',instance.username)
        instance.email=validated_data.get('email',instance.email)
        instance.password=validated_data.get('password',instance.password)
        instance.save()
        return instance
    
    def validate(self, data):
        if user.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError("Username already exists")
        if user.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email already exists")
        return data