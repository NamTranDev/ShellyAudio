import os
import sys
from downloader import YouTubeDownload  # Đảm bảo bạn import đúng đường dẫn module

def main():
    # Bước 1: Lấy URL kênh YouTube từ người dùng
    # if len(sys.argv) < 2:
    #     print("Vui lòng cung cấp URL kênh YouTube.")
    #     sys.exit(1)

    # channel_url = sys.argv[1]  # Lấy URL kênh từ đối số dòng lệnh

    # channel_url = input("Nhập vào link channel youtube : ")

    channel_url = 'https://www.youtube.com/c/CoComelon/videos'

    # Bước 2: Xác định thư mục gốc (base directory)
    base_dir = os.path.dirname(os.path.abspath(__file__))  # Thư mục hiện tại chứa script

    base_dir = os.path.join(base_dir, 'collections')

    # Bước 3: Khởi tạo đối tượng YouTubeDownload
    yt_download = YouTubeDownload(channel_url, base_dir)

    # Bước 4: Chạy chương trình
    yt_download.downloadFromListFile('/Users/namtrandev/Project/MyApp/ShellyLearnEnglish/Resource/collections/data.json')

if __name__ == '__main__':
    main()
