from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'onlinecourse'
urlpatterns = [
    path(route='', view=views.CourseListView.as_view(), name='index'),
    path('registration/', views.registration_request, name='registration'),
    path('login/', views.login_request, name='login'),
    path('logout/', views.logout_request, name='logout'),
    path('<int:pk>/', views.CourseDetailView.as_view(), name='course_details'),
    path('<int:pk>/enroll/', views.enroll, name='enroll'),

    # 1. Path cho hàm submit bài thi
    path('<int:course_id>/submit/', views.submit, name='submit'),

    # 2. Path cho hàm hiển thị kết quả bài thi (show_exam_result)
    path('<int:course_id>/submission/<int:submission_id>/show_exam_result/', views.show_exam_result, name='show_exam_result'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
