from django.db import transaction
from django.http import HttpResponse

from .models import Comment, Post


def create_success(request):
    with transaction.atomic():
        post = Post.objects.create(title='Transaction Post')
        Comment.objects.create(post=post, text='Transaction Comment')
    return HttpResponse('Post and comment created successfully.')


def create_error(request):
    try:
        with transaction.atomic():
            Post.objects.create(title='Rollback Post')
            raise ValueError('Artificial error')
    except ValueError as error:
        return HttpResponse(f'Creation failed and was rolled back: {error}')
