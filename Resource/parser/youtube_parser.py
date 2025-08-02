import re
import shutil
import sys
import yt_dlp
import os
import json
from parser.parser_info import ParserInfo

class YouTubeParseInfo:
    def __init__(self, channel_url, base_dir):
        self.channel_url = channel_url
        self.base_dir = base_dir
        self.data_parse = {}
        self.video_file = None
        self.channel_name = None

        # Kiểm tra và trích xuất tên kênh từ URL
        self.extract_channel_name()

    def extract_channel_name(self):
        """Trích xuất tên kênh từ URL và kiểm tra thư mục kênh."""
        match = re.search(r"youtube\.com/c/([a-zA-Z0-9_-]+)", self.channel_url)
        if match:
            self.checkChannelFolder(match.group(1))
        else:
            print(f"Không thể trích xuất tên kênh từ URL: {self.channel_url}")
            # Tạm thời không thoát mà chỉ in thông báo, sau đó có thể thử lấy thông tin kênh từ YouTube

    def checkChannelFolder(self, new_channel_name):
        """Kiểm tra và cập nhật thư mục của kênh nếu cần thiết."""
        channel_path = os.path.join(self.base_dir, new_channel_name)

        # Kiểm tra nếu thư mục kênh đã thay đổi
        if self.channel_name != new_channel_name:
            # Kiểm tra xem thư mục kênh cũ có tồn tại không
            if self.channel_name:
                channel_path_old = os.path.join(self.base_dir, self.channel_name)
                if os.path.exists(channel_path_old):
                    print(f"Xóa thư mục cũ: {channel_path_old}")
                    shutil.rmtree(channel_path_old)

            # Cập nhật lại tên kênh và tạo thư mục mới
            self.channel_name = new_channel_name
            channel_path = os.path.join(self.base_dir, self.channel_name)
            self.data_parse[ParserInfo.CHANNEL_NAME] = self.channel_name

            if not os.path.exists(channel_path):
                os.makedirs(channel_path)
                print(f"Đã tạo thư mục mới: {channel_path}")

            # Cập nhật đường dẫn đến file video
        self.video_file = os.path.join(channel_path, f'{self.channel_name}.json')

        print(f"Đường dẫn file video: {self.video_file}")

    def load_data_from_json(self):
        """Tải dữ liệu từ tệp JSON nếu có."""
        if not self.video_file or not os.path.exists(self.video_file):
            return None
        with open(self.video_file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                print(f"Đã tải dữ liệu từ {self.video_file}")
                return data
            except json.JSONDecodeError:
                print(f"File {self.video_file} bị lỗi hoặc rỗng.")
        return None

    def write_to_json_file(self):
        """Ghi dữ liệu vào tệp JSON."""
        with open(self.video_file, "w", encoding="utf-8") as f:
            json.dump(self.data_parse, f, ensure_ascii=False)
            f.write("\n")

    def parseInfo(self,entries):
        videos_url_info = []
        for entryChild in entries:
            video_url = entryChild[ParserInfo.URL]
            video_title = entryChild[ParserInfo.TITLE]
            video_description = entryChild[ParserInfo.DESCRIPTION]
            video_duration = entryChild[ParserInfo.DURATION]

            video_info = {
                ParserInfo.URL: video_url,
                ParserInfo.TITLE: video_title,
                ParserInfo.DESCRIPTION: video_description,
                ParserInfo.DURATION: video_duration,
            }
            if video_duration >= 120:
                videos_url_info.append(video_info)
        self.data_parse[ParserInfo.VIDEOS_URL_INFO] = sorted(videos_url_info, key=lambda video: float(video[ParserInfo.DURATION]))
        self.data_parse[ParserInfo.VIDEOS_URL_COUNT] = len(videos_url_info)
        self.write_to_json_file()

    def checkChannelFileInfo(self):
        saved_data = self.load_data_from_json()

        if saved_data:
            # Nếu đã có dữ liệu từ file JSON, kiểm tra số lượng entries
            video_urls_info = saved_data.get(ParserInfo.VIDEOS_URL_INFO, [])
            saved_entries_count = saved_data.get(ParserInfo.VIDEOS_URL_COUNT, 0)
            
            if video_urls_info and len(video_urls_info) == saved_entries_count:
                print(f"Dữ liệu video đã tồn tại, sử dụng dữ liệu từ file JSON (số lượng entries: {saved_entries_count})")
                return saved_data
            else:
                # Nếu không thỏa mãn điều kiện, xóa tệp JSON
                if os.path.exists(self.video_file):
                    os.remove(self.video_file)
                    print(f"File {self.video_file} đã bị xóa vì không khớp với dữ liệu lưu trữ.")
        return None

    def get_video_links(self):

        data_local = self.checkChannelFileInfo()
        if data_local:
            return data_local

        ydl_opts = {
            'extract_flat': True,  # Chỉ lấy URL video mà không tải video
            'quiet': False,         # Tắt thông báo không cần thiết
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(self.channel_url, download=False)

        if 'channel' in result:
            self.checkChannelFolder(result['channel'].replace(" ", ""))
            data_local = self.checkChannelFileInfo()
            if data_local:
                return data_local
        else:
            if not self.channel_name:
                print("Không thể lấy tên kênh từ YouTube.")
                sys.exit(1)

        if 'entries' in result:
            video_with_most_entries = None
            max_entries_count = 0

            # Tìm video có nhiều entries nhất
            for entry in result['entries']:
                entries_list = entry.get('entries', [])
                if len(entries_list) > max_entries_count:
                    max_entries_count = len(entries_list)
                    video_with_most_entries = entry

            if video_with_most_entries:
                self.parseInfo(video_with_most_entries['entries'])
            else:
                self.parseInfo(result['entries'])

        return self.data_parse


