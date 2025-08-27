from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .models import UserProfile, Movie, Category
from django.contrib.auth.models import User
from .forms import CategoryForm



def createMovie(request):
    movies = Movie.objects.all()
    categories = Category.objects.all()
    if request.method=='POST':

        title = request.POST.get('title')
        description = request.POST.get('description')
        release_date = request.POST.get('release_date')
        actors = request.POST.get('actors')
        rating = request.POST.get('rating')
        category_id = request.POST.get('category')

        try:
            category = Category.objects.get(id=category_id)
            movie = Movie.objects.create(
                title=title,
                description=description,
                release_date=release_date,
                actors=actors,
                rating=rating,
                category=category,)
            movie.save()
        except:
            Category.DoesNotExist:(
                messages.error(request, "Selected category does not exist."))

    return render(request, 'movie.html', {'movies':movies, 'categories':categories})




def userRegistration(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword= request.POST.get('password1')

        if password==cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request, "Username already exist")
            elif User.objects.filter(email=email).exists():
                messages.info(request, "Mail-id already exist")
            else:
                register = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email,
                    first_name=firstname,
                    last_name=lastname
                )
                register.save()
                messages.success(request, "Registration successful")
                return redirect('login')
        else:
            messages.warning(request, "Passwords do not match")

    return render(request, 'register.html')


def loginUser(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user=auth.authenticate(username=username,password=password)

        if user is not None:
            auth.login(request, user)
            return render(request,'movie.html')
        else:
            messages.info(request,"please provide correct details")
            return render(request,'login.html')
    return render(request, 'login.html')

def logOut(request):
    auth.logout(request)
    return redirect('login')

def listMovie(request):
    movies=Movie.objects.all()
    return render(request,'listmovies.html',{'movies':movies})

def createCategory(request):
    if request.method=='POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie')

    else:
        form = CategoryForm()
    return render(request, 'category.html', {'form': form})

def detailsView(request, movie_id):
    movie=Movie.objects.get(id=movie_id)
    return render(request, 'detailsview.html', {'movie':movie})

def updateMovie(request, movie_id):
    movie=Movie.objects.get(id=movie_id)
    categories = Category.objects.all()

    if request.method=="POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        release_date = request.POST.get('release_date')
        actors = request.POST.get('actors')
        rating = request.POST.get('rating')
        category_id = request.POST.get('category')

        movie.title=title
        movie.description=description
        movie.release_date=release_date
        movie.actors=actors
        movie.rating=rating
        movie.category_id=category_id

        movie.save()
        return redirect('movie')
    return render(request,'updateview.html', {'movie':movie,
        'categories': categories
})

def deleteView(request,movie_id):

    movie=Movie.objects.get(id=movie_id)
    if request.method=="POST":
        movie.delete()
        return redirect('movie')
    return render(request,'deleteview.html', {'movie':movie})













