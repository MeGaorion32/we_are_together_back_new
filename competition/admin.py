from django.contrib import admin
from .models import Competition, Criterion, Nomination, Work, WorkImg, WorkRate, WorkText, WorkVideo, WorkDoc, WorkOtherUser
# Register your models here.


# @admin.register(Competition)
# class CompetitionList(admin.ModelAdmin):
#     list_display = ['name']


# admin.site.register(Nomination)
# admin.site.register(Criterion)
# admin.site.register(Work)
# admin.site.register(WorkImg)
# admin.site.register(WorkDoc)
# admin.site.register(WorkRate)
# admin.site.register(WorkText)
# admin.site.register(WorkVideo)


@admin.register(Competition)
class CompetitionList(admin.ModelAdmin):
    list_display = ['id', 'name', 'on_duty', 'creation_date', 'round', 'open']
    search_fields = ('id', 'name', 'on_duty__email', 'creation_date', 'round', 'open')


@admin.register(Nomination)
class NominationList(admin.ModelAdmin):
    list_display = ['id', 'name', 'description', 'competition', 'ageCategory']
    search_fields = ('id', 'name', 'description', 'competition__name', 'ageCategory')


@admin.register(Criterion)
class CriterionList(admin.ModelAdmin):
    list_display = ['id', 'name', 'competition', 'max_score']
    search_fields = ('id', 'name', 'competition__name', 'max_score')


@admin.register(Work)
class WorkList(admin.ModelAdmin):
    list_display = ['id', 'name', 'nomination', 'user', 'member_age', 'member_education_organization_name', 'member_city', 'member_region', 'member_head_post', 'creation_date']
    search_fields = ('id', 'name', 'nomination__name', 'user__email', 'member_age', 'member_education_organization_name', 'member_city', 'member_region', 'member_head_post')


@admin.register(WorkImg)
class WorkImgList(admin.ModelAdmin):
    list_display = ['id', 'work', 'img']
    search_fields = ('id', 'work__name', 'img')
    autocomplete_fields = ['work']
    


@admin.register(WorkDoc)
class WorkDocList(admin.ModelAdmin):
    list_display = ['id', 'work', 'doc']
    search_fields = ('id', 'work__name', 'doc')
    autocomplete_fields = ['work']
    


@admin.register(WorkRate)
class WorkRateList(admin.ModelAdmin):
    list_display = ['id', 'work', 'criterion', 'user', 'score']
    search_fields = ('id', 'work__name', 'criterion__name', 'user__email', 'score')


@admin.register(WorkText)
class WorkTextList(admin.ModelAdmin):
    list_display = ['id', 'work', 'text']
    search_fields = ('id', 'work__name', 'text')
    autocomplete_fields = ['work']
    


@admin.register(WorkVideo)
class WorkVideoList(admin.ModelAdmin):
    list_display = ['id', 'work', 'video']
    search_fields = ('id', 'work__name', 'video')
    autocomplete_fields = ['work']
    


@admin.register(WorkOtherUser)
class WorkOyherUserList(admin.ModelAdmin):
    list_display = ['id', 'work', 'otheruser']
    search_fields = ('id', 'work__name', 'otheruser')
    autocomplete_fields = ['work']
    
