from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def songs_list(request):
    songs =[
        {'id':1,'name':'song1'},
        {'id':2,'name':'song2'},
        {'id':3,'name':'song3'},
        {'id':4,'name':'song4'},
            ]
    return render(request, 'songs_list.html',{'songs':songs})
    # return HttpResponse(f'<b>Song list page</b>')

def song_detail(request, song_id):
    return render(request, 'song_detail.html', {'song_id': song_id})
    # return HttpResponse(f'<b>Song detail page</b> {song_id}')