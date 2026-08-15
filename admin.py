from django.contrib import admin
# Import đầy đủ 7 lớp model
from .models import Course, Lesson, Instructor, Learner, Question, Choice, Submission

# 1. ChoiceInline để hiển thị các Choice bên trong Question
class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 5

# 2. QuestionInline để hiển thị các Question bên trong Lesson
class QuestionInline(admin.StackedInline):
    model = Question
    extra = 5

# 3. QuestionAdmin với ChoiceInline
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'grade']

# 4. LessonAdmin với QuestionInline
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title']
    inlines = [QuestionInline]

class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline]
    list_display = ('name', 'pub_date')
    list_filter = ['pub_date']
    search_fields = ['name', 'description']

class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 5

# Đăng ký các model vào trang Admin
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Instructor)
admin.site.register(Learner)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
