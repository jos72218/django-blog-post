from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User, auth
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import PostModel, LikeModel, CommentModel


def home(request):
    if request.user.is_authenticated:
        return redirect('uploads')
    posts = PostModel.objects.all()
    return render(request, 'accounts/home.html', {'posts': posts})


def register(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        email = request.POST['email']

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username Taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email Taken')
                return redirect('register')
            else:
                user = User.objects.create_user(
                    username=username,
                    password=password1,
                    email=email,
                    first_name=first_name,
                    last_name=last_name
                )
                user.save()
                return redirect('login')
        else:
            messages.info(request, 'Passwords do not match')
            return redirect('register')

    return render(request, 'accounts/register.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('uploads')
        else:
            messages.info(request, 'Invalid credentials')
            return redirect('login')

    return render(request, 'accounts/login.html')


def logout(request):
    auth.logout(request)
    return redirect('/')


@login_required
def uploads(request):
    posts = PostModel.objects.all() if request.user.is_superuser else PostModel.objects.filter(user=request.user)

    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        image = request.FILES.get('image')
        PostModel.objects.create(user=request.user, title=title, content=content, image=image)
        return redirect('uploads')

    return render(request, 'accounts/uploads.html', {'posts': posts})


def editz(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    if request.method == 'POST':
        post.title = request.POST['title']
        post.content = request.POST['content']
        if request.FILES.get('image'):
            post.image = request.FILES['image']
        post.save()
        return redirect('uploads')
    return render(request, 'accounts/edit.html', {'post': post})


def delete_page(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    return render(request, 'accounts/delete_page.html', {'post': post})


def delete_confirm(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    if request.method == 'POST':
        if 'yes' in request.POST:
            post.delete()
        return redirect('uploads')
    return redirect('uploads')


# ⭐ Create or get session ID for anonymous users
def get_session_id(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


# ⭐ Like/unlike POST
def like_post(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    session_id = get_session_id(request)

    like, created = LikeModel.objects.get_or_create(
        post=post,
        session_id=session_id
    )

    if not created:  # Already liked → unlike
        like.delete()
        liked = False
    else:
        liked = True

    return JsonResponse({
        "liked": liked,
        "likes": post.total_likes()
    })


# ⭐ Add anonymous comment
def add_comment(request, pk):
    post = get_object_or_404(PostModel, pk=pk)

    if request.method == 'POST':
        name = request.POST.get("name", "")
        text = request.POST.get("text", "")

        if name.strip() and text.strip():
            CommentModel.objects.create(
                post=post,
                name=name,
                text=text
            )

    return redirect('post_detail', pk=pk)


# ⭐ Post detail page
def post_detail(request, pk):
    post = get_object_or_404(PostModel, pk=pk)
    comments = post.comments.all()

    session_id = get_session_id(request)
    has_liked = LikeModel.objects.filter(post=post, session_id=session_id).exists()

    return render(request, "accounts/post_detail.html", {
        "post": post,
        "comments": comments,
        "has_liked": has_liked
    })