from django.contrib import admin
from .models import Product, Group, UserProfile, JiraQueryConfig, TypeOfWork, CommentTemplate

admin.site.register(Product)
admin.site.register(Group)
admin.site.register(UserProfile)
admin.site.register(JiraQueryConfig)
admin.site.register(TypeOfWork)
admin.site.register(CommentTemplate)
