# Initial migration for the Social Media Platform.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("bio", models.CharField(blank=True, max_length=240)),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                    ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="profile", to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name="Post",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("caption", models.TextField(max_length=2000)), ("image_url", models.URLField(blank=True)),
                    ("created_at", models.DateTimeField(auto_now_add=True)), ("updated_at", models.DateTimeField(auto_now=True)),
                    ("author", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="posts", to=settings.AUTH_USER_MODEL))],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Follow",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                    ("follower", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="following_links", to=settings.AUTH_USER_MODEL)),
                    ("following", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="follower_links", to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name="Like",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                    ("post", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="likes", to="network.post")),
                    ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
        ),
        migrations.CreateModel(
            name="Comment",
            fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("body", models.CharField(max_length=500)), ("created_at", models.DateTimeField(auto_now_add=True)),
                    ("post", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="comments", to="network.post")),
                    ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL))],
            options={"ordering": ["created_at"]},
        ),
        migrations.AddConstraint(model_name="follow", constraint=models.UniqueConstraint(fields=("follower", "following"), name="unique_follow")),
        migrations.AddConstraint(model_name="like", constraint=models.UniqueConstraint(fields=("user", "post"), name="unique_like")),
    ]
