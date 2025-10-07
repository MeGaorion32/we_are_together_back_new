from django.shortcuts import render, HttpResponse
from django.core.files.storage import FileSystemStorage
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.conf import settings
@csrf_exempt
def upload(request):
    """Загружает файл, отправленный с фронта. Функция нужна для едитора фронта. Чтобы картинки с едитора отображались у всех пользователей"""
    if request.method == 'POST' and request.FILES['file']:
        upload = request.FILES['file']
        fss = FileSystemStorage()
        file = fss.save(upload.name, upload)
        file_url = fss.url(file)
        file_full_url = settings.BASE_URL + file_url
        return HttpResponse(file_full_url)
    return HttpResponse(status=400)