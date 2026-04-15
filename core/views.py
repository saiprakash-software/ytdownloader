from django.shortcuts import render
import yt_dlp
import os

def home(request):
    context = {}

    if request.method == 'POST':
        url = request.POST.get('url')

        try:
            download_path = os.path.join(os.getcwd(), 'media')
            os.makedirs(download_path, exist_ok=True)

            ydl_opts = {
                'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
                'format': 'best'
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            context['success'] = "Download completed!"

        except Exception as e:
            print(e)
            context['error'] = "Download failed"

    return render(request, 'index.html', context)