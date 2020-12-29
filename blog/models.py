from django.utils import timezone
from django.db import models
from django.conf import settings


class Tag(models.Model):
    tag_name = models.CharField('Label_name', max_length=30)

    def __str__(self):
        return self.tag_name


class Article(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    category = models.ForeignKey('Category', verbose_name='Article_type', on_delete=models.CASCADE)
    date_time = models.DateField(auto_now_add=True)
    content = models.TextField(blank=True, null=True)
    digest = models.TextField(blank=True, null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name='Author', on_delete=models.CASCADE)
    view = models.BigIntegerField(default=0)
    comment = models.BigIntegerField(default=0)
    view_comments = models.ManyToManyField("blog.Commented", blank=True)
    picture = models.ImageField(null=True, blank=True)
    tag = models.ManyToManyField(Tag)

    def __str__(self):
        return self.title

    def sourceUrl(self):
        source_url = settings.HOST + '/blog/detail/{id}'.format(id=self.pk)
        return source_url

    def viewed(self):
        self.view += 1
        self.save(update_fields=['view'])

    def commenced(self):
        self.comment += 1
        self.save(update_fields=['comment'])

    class Meta:
        ordering = ['-date_time']


class Category(models.Model):
    name = models.CharField('Article_type', max_length=30)
    created_time = models.DateTimeField('Creation_time', auto_now_add=True)
    last_mod_time = models.DateTimeField('Change_the_time', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Article_type"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Comment(models.Model):
    title = models.CharField("title", max_length=100)
    source_id = models.CharField('Article id or source name', max_length=25)
    create_time = models.DateTimeField('Comment time', auto_now=True)
    user_name = models.CharField('Comment user', max_length=25)
    url = models.CharField('link', max_length=100)
    comment = models.CharField('comments', max_length=500)


class Commented(models.Model):
    id = models.AutoField(primary_key=True)
    article_id = models.ForeignKey('Article', on_delete=models.CASCADE, null=True, related_name='articlelist')
    name = models.CharField(max_length=200, blank=False)
    comment = models.TextField(max_length=500, blank=False)
    url = models.CharField('link', max_length=100, null=True)
    create_time = models.DateTimeField('Comment time', default=timezone.now())

    def __str__(self):
        return "{} {}".format(self.name, self.comment)
