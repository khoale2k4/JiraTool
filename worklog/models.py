from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Group(models.Model):
    name = models.CharField(max_length=100)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='groups')

    def __str__(self):
        return f"{self.name} ({self.product.name})"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    jira_username = models.CharField(max_length=100, blank=True, null=True)
    jira_password = models.CharField(max_length=255, blank=True, null=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.user.username

class JiraQueryConfig(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='jql_configs')
    query_name = models.CharField(max_length=100)
    jql_string = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"[{self.product.name}] {self.query_name}"

class TypeOfWork(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class CommentTemplate(models.Model):
    type_of_work = models.ForeignKey(TypeOfWork, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)
    template_string = models.TextField()

    def __str__(self):
        product_name = self.product.name if self.product else "Global"
        return f"[{product_name}] {self.type_of_work.name}"
