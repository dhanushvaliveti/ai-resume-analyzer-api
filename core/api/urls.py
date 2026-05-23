from django.urls import path,include
from core.api.views import registration_view,loginview,resumeview,ResumeListAV,ResumeDetailsAV,analyze_resume

urlpatterns = [
    path('register/',registration_view,name="register"),
    path('login/',loginview,name="login"),
    path('upload/',resumeview,name='upload'),
    path('list/',ResumeListAV.as_view(),name='resume_list'),
    path('<int:pk>/',ResumeDetailsAV.as_view(),name='resume_details'),
    path('analyze/<int:pk>/', analyze_resume,name='analyze'),
]