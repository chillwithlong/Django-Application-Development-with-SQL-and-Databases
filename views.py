from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Course, Lesson, Enrollment, Question, Choice, Submission

# Hàm submit bài thi
def submit(request, course_id):
    user = request.user
    course = get_object_or_404(Course, pk=course_id)
    enrollment = Enrollment.objects.get(user=user, course=course)
    
    if request.method == 'POST':
        # Tạo mới một Submission cho lượt nộp bài này
        submission = Submission.objects.create(enrollment=enrollment)
        
        # Lấy danh sách ID của các choice người dùng đã chọn từ request.POST
        selected_ids = []
        for key, value in request.POST.items():
            if key.startswith('choice_'):
                selected_ids.append(int(value))
                
        # Lưu các choices đã chọn vào submission
        for choice_id in selected_ids:
            choice = Choice.objects.get(pk=choice_id)
            submission.choices.add(choice)
            
        submission.save()
        return redirect('onlinecourse:show_exam_result', course_id=course.id, submission_id=submission.id)

# Hàm hiển thị kết quả bài thi
def show_exam_result(request, course_id, submission_id):
    context = {}
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    
    # Lấy danh sách các choice đã chọn trong bài nộp
    selected_choices = submission.choices.all()
    selected_ids = [choice.id for choice in selected_choices]
    
    # Tính tổng điểm
    total_score = 0
    possible_score = 0
    
    for lesson in course.lesson_set.all():
        for question in lesson.question_set.all():
            possible_score += question.grade
            if question.is_get_score(selected_ids):
                total_score += question.grade
                
    grade = int((total_score / possible_score) * 100) if possible_score > 0 else 0
    
    context['course'] = course
    context['grade'] = grade
    context['submission'] = submission
    context['selected_ids'] = selected_ids
    
    return render(request, 'onlinecourse:exam_result_bootstrap.html', context)
