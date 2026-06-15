from django.shortcuts import render, redirect
from .models import User, Game
from django.contrib import messages
import bcrypt


# Create your views here.
def index(request):
    return render(request, "index.html")


def register(request):
    # errors = User.objects.validator(request.POST)
    # if errors:
    #     for key, value in errors.items():
    #         messages.error(request, value)
    #     return redirect("/")

    password = request.POST["password"].strip()
    hash_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    confirm_pw = request.POST["confirm_pw"].strip()
    if not password == confirm_pw:
        messages.error(request, "password dose not match")
        return redirect("/")

    first_name = request.POST["first_name"].strip()
    last_name = request.POST["last_name"].strip()
    email = request.POST["email"].strip()
    if len(first_name) < 4:
        messages.error(request, "first name must be at least 4 char")
        return redirect("/")
    if len(last_name) < 4:
        messages.error(request, "last name must be at least 4 char")
        return redirect("/")
    if User.objects.filter(email=email).exists():
        messages.error(request, "email exists")
        return redirect("/")

    user = User.objects.create(
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=hash_pw,
        date_of_birth=request.POST["date_of_birth"].strip(),
        # avatar=request.POST["avatar"].strip(),
    )
    user.save()
    user.session["user_id"] = user.id
    return redirect("/dashboard")


def login(request):
    user = User.objects.filter(email=request.POST["email"])
    if not user:
        messages.error(request, "invalid email or password")
        return redirect("/")
    user = user[0]
    if not bcrypt.checkpw(request.POST["password"].encode(), user.password.encode()):
        messages.error(request, "invalid email or password")
        return redirect("/")
    user.session["user_id"] = user.id
    return redirect("/dashboard")


def logout(request):
    user = User.objects.get(id=request.POST["user_id"])
    user.session.clear()
    return redirect("/")


def dashboard(request):
    if not "user_id" in request.session:
        return redirect("/")

    return redirect(request, "dashboard.html")


def create_game(request, id):
    user = User.objects.get(id=user.session["user_id"])
    Game.objects.create(
        name=request.POST["name"],
        genre=request.POST["genre"],
        release_date=request.POST["release_date"],
        user=user,
    )
    return redirect("/dashboard")


def show_game(request):
    context = {"game": Game.objects.all()}
    return redirect(request, "dashboard.html", context)


def details_game(request, game_id):
    context = {"game": Game.objects.get(id=game_id)}
    return redirect(request, "details_game.html", context)


def edit_game(request,id):
    game=Game.objects.get(id=id)
    context={
        'game':game
    }
    return redirect()


def delete_game(request, game_id):
    game = Game.objects.get(id=game_id)
    game.delete()
    return redirect("/dashboard")


def profile(request, id):
    user = User.objects.get(id=user.session["user_id"])
    context = {user}
    return redirect(request, "profile.html", context)

def add_to_favorit(request,id):
    user=User.objects.get(id=request.session['user_id'])
    game=Game.objects.get(id=id)
    context={
    'who_likes':game.who_likes.add(),
    'user':user
    }
    return redirect('')