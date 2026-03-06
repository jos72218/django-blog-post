from django.db import models
from django.contrib.auth.models import User


class PostModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-date_created',)

    def __str__(self):
        return self.title

    def total_likes(self):
        return self.likes.count()

    def total_comments(self):
        return self.comments.count()


# ⭐ ANONYMOUS LIKE SYSTEM
class LikeModel(models.Model):
    post = models.ForeignKey(PostModel, related_name='likes', on_delete=models.CASCADE)
    session_id = models.CharField(max_length=255, null=True, blank=True)
    date_liked = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('post', 'session_id')

    def __str__(self):
        return f"{self.session_id} liked {self.post.title}"


# ⭐ ANONYMOUS COMMENTS
class CommentModel(models.Model):
    post = models.ForeignKey(PostModel, related_name='comments', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)   # Anonymous name
    text = models.TextField()
    date_commented = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} commented on {self.post.title}"