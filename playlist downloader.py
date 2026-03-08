import yt_dlp as dlp
import os
def playlist_download(url):
    with dlp.YoutubeDL() as dl:
        video_information = dl.extract_info(url, download = False)
        qualities = video_information.get('formats', [])
        print('Avaliable qualites')
        home = os.path.expanduser("~")
        folder_name = video_information.get('title', 'playlist')
        path = os.path.join(home, "Downloads", folder_name)
        if not os.path.exists(path):
            os.makedirs(path)
        ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
                    'outtmpl': os.path.join(path, '%(title)s.%(ext)s'),
                    'merge output format': 'mp4',
                    'postprocessors': [{
                        'key': 'FFmpegVideoConvertor',
                        'preferedformat': 'mp4',
                    }],
                    'noplaylist': False,
                }
        try:
                    with dlp.YoutubeDL(ydl_opts) as ydl:
                        ydl.download([url])
        except Exception as e:
                    print(f"An error occurred: {e}")


url = input("Enter url of playlist: ")
playlist_download(url)



       
            
            
       
               