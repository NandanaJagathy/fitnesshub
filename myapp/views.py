from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Register,Review,UserProfile,Review,Announcement,MonthlyWorkoutSummary,DietProgress
from django.utils import timezone
from .forms import MonthlyWorkoutSummaryForm,MonthlyDietProgressForm
from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect, get_object_or_404


def delete_userprofile(request, user_id):
    if request.method == 'POST':
        user = get_object_or_404(UserProfile, id=user_id)
        user.delete()
    return redirect('students_list/')


def delete_review(request, review_id):
    if request.method == 'POST':
        review = get_object_or_404(Review, id=review_id)
        review.delete()
    return redirect('/reviews')

def delete_user_profile(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    if request.method == "POST":
        profile.delete()
    return redirect('admin_dashboard/')

def delete_summary(request, pk):
    summary = get_object_or_404(MonthlyWorkoutSummary, pk=pk)
    summary.delete()
    return redirect('monthly-summary/')

def admin_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('psw')
        admin_user = Register.objects.get(email=email)
        if admin_user:
            request.session['email'] = email
            messages.success(request, f"Welcome back,  (Admin)!")
            return redirect('/admin_dashboard/')
        else:
            messages.error(request, 'Invalid admin credentials! Password does not match.')
    return render(request, 'admin_login.html')


def user_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = Register.objects.filter(email=email).first()
        if user:
            request.session['email'] = email
            messages.success(request, "Login successful!")
            return redirect('/home/')
        else:
                messages.error(request, "Invalid password")

    return render(request, 'user_login.html')



def register(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']  # Get the selected role from the form
        image = request.FILES.get('image', None)  # Get the image file (optional)
        if Register.objects.filter(email=email).exists():
            messages.error(request, "A user with that email already exists.")
            return redirect('register')
        user = Register(email=email, password=password, role=role, image=image)
        user.save()
        messages.success(request, "Registration successful!")
        if role == 'admin':
            return redirect('admin_login')
        else:
            return redirect('user_login')
    return render(request, 'register.html')



def admin_dashboard(request):
        return render(request, 'admin_dashboard.html')


def home(request):
    return render(request,'home.html')

def logout(request):
    if 'email' in request.session:
      del request.session['email']
      return redirect('home/')


def profile(request):
   return render(request, 'profile.html')


def edit_goal(request):
    if request.method == 'POST':
        print(request.POST)
        user_profile = UserProfile()
        user_profile.name = request.POST.get('name')
        user_profile.age = request.POST.get('age')
        user_profile.weight = request.POST.get('weight')
        user_profile.sex = request.POST.get('sex')
        user_profile.fitness_goal = request.POST.get('fitness_goal')
        user_profile.save()
        return redirect('/home')
    return render(request, 'edit_goals.html')


def display_user_profile(request):
    user_profiles = UserProfile.objects.all()
    return render(request, 'display_user_profile.html', {'user_profiles': user_profiles})

def submit_review(request):
    if request.method == 'POST':

        Review.objects.create(
            username=request.POST.get('username'),
            rating=request.POST.get('rating'),
            comment=request.POST.get('comment')
        )
        return redirect('/home')

    return render(request, 'submit_review.html')


def view_reviews(request):
    reviews = Review.objects.all()
    return render(request, 'view_reviews.html', {'reviews': reviews})


def announcements_board(request):
    announcements = Announcement.objects.all().order_by('-date_posted')
    return render(request, 'announcement.html', {'announcements': announcements})


def add_announcement(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        type_ = request.POST.get('type')
        author = request.user.username if request.user.is_authenticated else 'Anonymous'

        Announcement.objects.create(
            title=title,
            message=message,
            type=type_,
            author=author,
            date_posted=timezone.now()
        )
        return redirect('announcements')

    return render(request, 'add_announcement.html')


def add_monthly_summary(request):
    if request.method == 'POST':
        form = MonthlyWorkoutSummaryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Monthly summary added successfully.")
            return redirect('/home')
    else:
        form = MonthlyWorkoutSummaryForm()

    return render(request, 'add_monthly_summary.html', {'form': form})

def monthly_summary_view(request):
    summaries = MonthlyWorkoutSummary.objects.all()
    return render(request, "monthly_summary.html", {"summaries": summaries})

def student_diet_list(request):
    students = UserProfile.objects.all()
    return render(request, 'student_list.html', {'students': students})

def diet_progress_detail(request, user_id):
    user = get_object_or_404(UserProfile, id=user_id)
    progress = DietProgress.objects.filter(user=user).order_by('week')
    return render(request, 'progress_detail.html', {
        'user': user,
        'progress': progress,
    })

def add_diet_progress(request):
    if request.method == 'POST':
        form = MonthlyDietProgressForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # adjust this to your summary page url name
    else:
        form = MonthlyDietProgressForm()
    return render(request, 'add_diet_progress.html', {'form': form})
