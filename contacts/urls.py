from django.urls import path

from contacts.views import ContactsView, ContactsViewById, PostContacts, ChangeContacts


urlpatterns = [
    path("", ContactsView.as_view(), name="ContactsView"),
    path("<int:id>/detail", ContactsViewById.as_view(), name="ContactsViewById"), 
    path("create/", PostContacts.as_view(), name="PostContacts"),
    path("<int:id>/", ChangeContacts.as_view(), name="ChangeContacts"), 
]

