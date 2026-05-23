from rest_framework.decorators import api_view
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes
)
from core.api.serializer import RegistrationSerializer,LoginSerializer,ResumeSerializer
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from core.models import Resume
from rest_framework.views import APIView
from core.utils.parser import extract_text_from_pdf
from django.shortcuts import get_object_or_404
from core.utils.analyzer import extract_skills, calculate_score,generate_summary


@api_view(["POST",])

def registration_view(request):
    if request.method=='POST':
        serializer=RegistrationSerializer(data=request.data)
        data={}
        if serializer.is_valid():
            account=serializer.save()
            data['response']="registration completed"
            data['username']=account.username
            token = Token.objects.create(user=account)
            data['token'] = token.key
            
        else:
            data=serializer.errors
        return Response(data,status=status.HTTP_200_OK) 

@api_view(["POST",])
def loginview(request):
    if request.method=='POST':
        serializer=LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']

            token, created = Token.objects.get_or_create(user=user)

            return Response({
                'token': token.key,
                'username': user.username
                }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(["POST",])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def resumeview(request):
    if request.method=='POST':
        serializer=ResumeSerializer(data=request.data)
        if serializer.is_valid():
            instance = serializer.save(user=User.objects.first())
            return Response({
                'username': instance.user.username,
                'filename': instance.file.name
            })
        else:
            return Response(serializer.errors, status=400)                        
class ResumeListAV(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        resumes = Resume.objects.filter(user=request.user)

        serializer = ResumeSerializer(resumes, many=True)

        return Response(serializer.data)
class ResumeDetailsAV(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self,request,pk):
        resume=Resume.objects.get(pk=pk,user=User.objects.first())
        serializer=ResumeSerializer(resume)
        return Response(serializer.data)
    def delete(self,request,pk):
        resume=Resume.objects.get(pk=pk,user=User.objects.first())
        resume.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def analyze_resume(request, pk):
    resume = get_object_or_404(Resume,pk=pk,user=request.user)

    file_path = resume.file.path

    text = extract_text_from_pdf(file_path)

    categorized_skills = extract_skills(text)
    score = calculate_score(categorized_skills)
    summary = generate_summary(score)

    resume.extracted_text = text
    resume.skills = str(categorized_skills)
    resume.score = score
    resume.save()

    return Response({
        "skills": categorized_skills,
        "score": score,
        "summary": summary
    })