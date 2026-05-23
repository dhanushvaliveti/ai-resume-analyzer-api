from rest_framework.exceptions import ValidationError
from rest_framework import serializers
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from core.models import Resume

class RegistrationSerializer(serializers.ModelSerializer):
    password2=serializers.CharField(style={'input_type':'password'},write_only=True)
    class Meta:
        model=User
        fields=['username','email','password','password2']
        extra_kwargs={
            
            'password':{'write_only':True}
        }
    def save(self):
        password=self.validated_data['password']
        password2=self.validated_data['password2']
        if password!=password2:
            raise serializers.ValidationError({'error':'p1 and p2 are not same'})  
        queryset=User.objects.filter(email=self.validated_data['email'])
        if queryset.exists():
            raise ValidationError({'error':'email already exists'})
        account=User(email=self.validated_data ['email'],username=self.validated_data['username'])
        account.set_password(password)
        account.save()
        return account 
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    def validate(self,data):
        username=data.get('username')
        password=data.get('password')
        user=authenticate(username=username,password=password)
        if user is None:
            raise serializers.ValidationError("invalid credentials")
        if not user.is_active:
            raise serializers.ValidationError("user is not active")
        data['user']=user
        return data
class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['id', 'file', 'created_at']
    def validate_file(self, value):
        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                'Only PDF files are allowed'
            )

        return value
        
