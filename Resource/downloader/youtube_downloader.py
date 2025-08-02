import json
import os
import yt_dlp
from parser.youtube_parser import YouTubeParseInfo
from parser.parser_info import ParserInfo


class YouTubeDownload:
    def __init__(self, channel_url, base_dir):
        self.channel_url = channel_url
        self.base_dir = base_dir  # Đảm bảo base_dir được gán chính xác
        self.ytb_parse = YouTubeParseInfo(channel_url, base_dir)

    def is_video_downloaded(self, video_url):
        """Kiểm tra video đã tải chưa"""
        if not os.path.exists(self.complete_file):
            return False  # Nếu chưa có file complete.json, chưa tải video nào
        
        with open(self.complete_file, 'r', encoding='utf-8') as f:
            completed_links = f.readlines()
            # Kiểm tra nếu video đã tải rồi trong complete.json
            for line in completed_links:
                if video_url.strip() == json.loads(line)['url'].strip():
                    return True
        return False

    def download_video(self, video_url):
        """Tải video từ URL"""
        cookies_path = os.path.join(self.base_dir, 'cookies.txt')
        print(cookies_path)
        ydl_opts = {
            'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            'format': 'bestvideo+bestaudio/best',  # This selects the best video and audio, and then combines them.
            'postprocessors': [{  # Optional: To convert to MP4 if the format isn't already MP4
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',  # Force conversion to MP4
            }],
            # 'cookies-from-browser': 'chrome',
            'cookies': cookies_path,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

    def write_to_complete_file(self, video_url):
        """Ghi URL video đã tải vào file complete.json"""
        with open(self.complete_file, 'a', encoding='utf-8') as f:
            json.dump({'url': video_url}, f, ensure_ascii=False)
            f.write('\n')  # Thêm một dòng mới sau mỗi đối tượng

    def downloadChannel(self):
        video_data = self.ytb_parse.get_video_links()
        channel_name = video_data.get(ParserInfo.CHANNEL_NAME)

        if not video_data or not channel_name:
            print("Không có video nào được tìm thấy trong kênh.")
            return
        video_data = self.ytb_parse.get_video_links()
        channel_name = video_data.get(ParserInfo.CHANNEL_NAME)
        if not video_data or not channel_name:
            print("Không có video nào được tìm thấy trong kênh.")
            return
        self.download(channel_name=channel_name,video_urls=video_data.get(ParserInfo.VIDEOS_URL_INFO, [])[ParserInfo.URL])

    def downloadFromListFile(self,path_file):
        with open(path_file, "r", encoding="utf-8") as file:
            data = json.load(file)
        for key in data:
            urls = data[key]
            self.download(key,urls)

        
    def download(self,name,video_urls):
        self.channel_path = os.path.join(self.base_dir, name)

        if not os.path.exists(self.channel_path):
            os.makedirs(self.channel_path)

        self.download_path = os.path.join(self.channel_path, 'videos')

        if not os.path.exists(self.download_path):
            os.makedirs(self.download_path)

        self.complete_file = os.path.join(self.channel_path, f'{name}_url_complete.json')

        # Bước 2: Tải từng video nếu chưa tải
        for video_url in video_urls:
            print(f"Đang kiểm tra video: {video_url}")

            if self.is_video_downloaded(video_url):
                print(f"Video {video_url} đã được tải về hoặc có file hoàn chỉnh.")
                continue  # Nếu đã tải rồi, bỏ qua
            
            print(f"Tải video {video_url}...")
            self.download_video(video_url)

            print(f"Lưu link video {video_url} vào file complete.json...")
            self.write_to_complete_file(video_url)
