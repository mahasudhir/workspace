from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render


def error_404_view(request, exception):
    return HttpResponse(render(request, '<b>Page not found</b>', status=404))