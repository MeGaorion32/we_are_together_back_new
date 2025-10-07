from django.urls import path

from comments.views import CommentsListView, PatchCommentsView, GetCommentsDetail


urlpatterns = [
    path("", CommentsListView.as_view(), name="CommentsListView"),
    path("<int:id>", GetCommentsDetail.as_view(), name="GetCommentsDetail"),
    path("<int:id>/", PatchCommentsView.as_view(), name="PatchCommentsView"), 
]

