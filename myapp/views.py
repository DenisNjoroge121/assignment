from django.shortcuts import get_object_or_404, redirect, render

from myapp.models import Course, Trainer, Announcement

# Create your views here.
def course(request):
    course=Course.objects.all()
    return render(request, 'course.html',{'course':course})

def add_course(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration')

        Course.objects.create(
            title=title,
            description=description,
            duration=duration
        )
        return redirect('course')
    return render(request, 'add_course.html')

def trainer(request):
    trainer=Trainer.objects.all()
    return render(request, 'trainer.html',{'trainer':trainer})

def add_trainer(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        bio = request.POST.get('bio')
        year = request.POST.get('year')

        Trainer.objects.create(
            name=name,
            bio=bio,
            year=year
        )
        return redirect('trainer')
    return render(request, 'add_trainer.html')

def announcement(request):
    announcement=Announcement.objects.all()
    return render(request, 'announcement.html',{'announcement':announcement})

def add_announcement(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        date = request.POST.get('date')

        Announcement.objects.create(
            title=title,
            message=message,
            date=date
        )
        return redirect('announcement')
    return render(request, 'add_announcement.html')
        

def delete_course(request,id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course')

def delete_trainer(request,id):
    trainer = get_object_or_404(Trainer, id=id)
    trainer.delete()
    return redirect('trainer')

def delete_announcement(request,id):
    announcement = get_object_or_404(Announcement, id=id)
    announcement.delete()
    return redirect('announcement')

# def edit_record(request, patient_id):
#     patient = get_object_or_404(Patient, id=patient_id)
#     if request.method == 'POST':
#         patient.first_name = request.POST.get('first_name')
#         patient.last_name = request.POST.get('last_name')
#         patient.age = request.POST.get('age')
#         patient.gender = request.POST.get('gender')
#         patient.symptoms = request.POST.get('symptoms')
#         patient.diagnosis = request.POST.get('diagnosis')
#         patient.prescription = request.POST.get('prescription')
#         patient.date = request.POST.get('date')
#         patient.save()
#         return redirect('doctor')
#     return render(request, 'edit_record.html', {'patient': patient})
