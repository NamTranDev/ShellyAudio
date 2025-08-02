import os
from moviepy import VideoFileClip

def convert_mp4_to_mp3(input_folder, output_folder):
    # Kiểm tra nếu thư mục đích không tồn tại, tạo thư mục
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Lặp qua tất cả các tệp trong thư mục đầu vào
    for filename in os.listdir(input_folder):
        if filename.endswith(".mp4"):  # Kiểm tra nếu tệp là MP4
            mp4_path = os.path.join(input_folder, filename)
            mp3_filename = filename.replace(".mp4", ".mp3")
            mp3_path = os.path.join(output_folder, mp3_filename)

            # Mở video bằng moviepy và lấy âm thanh
            video = VideoFileClip(mp4_path)
            audio = video.audio

            # Xuất âm thanh dưới dạng MP3 mà không xóa tệp MP4
            audio.write_audiofile(mp3_path)

            print(f"Converted {mp4_path} to {mp3_path}")

# Đường dẫn tới thư mục chứa các tệp MP4
input_folder = "/Users/namtrandev/Project/MyApp/ShellyLearnEnglish/Resource/collections/short_story/videos"
# Đường dẫn tới thư mục đích để lưu tệp MP3
output_folder = "/Users/namtrandev/Project/MyApp/ShellyLearnEnglish/Resource/collections/short_story/mp3"

# Gọi hàm để chuyển đổi tất cả các tệp MP4 trong thư mục đầu vào thành MP3 và sao chép chúng sang thư mục đích
convert_mp4_to_mp3(input_folder, output_folder)
