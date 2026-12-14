from django.test import TestCase

from .models import Comment, Post


class TransactionViewTests(TestCase):
    def test_create_success_commits_post_and_comment(self):
        response = self.client.get('/create-success/')

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Post.objects.filter(title='Transaction Post').exists())
        self.assertTrue(
            Comment.objects.filter(
                post__title='Transaction Post',
                text='Transaction Comment',
            ).exists()
        )

    def test_create_error_rolls_back_post(self):
        response = self.client.get('/create-error/')

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.filter(title='Rollback Post').exists())
