from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('language/', views.language, name='language'),
    path('language/select/<str:language>/', views.select_language, name='select_language'),
    path('learning/<str:language>/', views.language_dashboard, name='language_dashboard'),
    path('lessons/', views.lessons, name='lessons'),
    path('lessons/<str:language>/', views.lessons_language, name='lessons_language'),
    path('lesson/<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
    path('api/lesson/complete/', views.complete_lesson, name='complete_lesson'),
    path('quiz/', views.quiz, name='quiz'),
    path('voice-quiz/', views.voice_quiz, name='voice_quiz'),
    path('profile/', views.profile, name='profile'),
    path('ai/', views.ai_chat, name='ai'),
    path('ai/chat/', views.ai_chat, name='ai_chat'),
    path('ai/correct/', views.ai_correct, name='ai_correct'),
    path('voice-practice/', views.voice_practice, name='voice_practice'),
    path('ai/voice-practice/', views.voice_practice, name='ai_voice_practice'),
    path('api/tts/', views.tts, name='tts'),
    path('api/health/', views.health, name='health'),
]
