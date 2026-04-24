import os
import re
from deep_translator import GoogleTranslator
from tqdm import tqdm
import time
import glob

def translate_short_lines(input_path, output_path):
    print("Đang khởi tạo Google Translate (yêu cầu kết nối Internet)...")
    translator = GoogleTranslator(source='en', target='vi')
    
    with open(input_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    # Gom các dòng thành từng cụm sao cho tổng số ký tự mỗi cụm sát mức 4500 (an toàn dưới ngưỡng 5000 của Google)
    batches = []
    current_batch = ""
    for line in lines:
        if len(current_batch) + len(line) > 4500:
            batches.append(current_batch)
            current_batch = line
        else:
            current_batch += line
    if current_batch:
        batches.append(current_batch)

    print(f"Bắt đầu dịch {len(lines)} dòng (chia thành {len(batches)} cụm). Xử lý bằng Google Dịch...")
    with open(output_path, 'w', encoding='utf-8') as file:
        for text_to_translate in tqdm(batches, desc="Tiến trình dịch", unit="cụm"):
            # Chỉ gọi API nếu trong cụm có chữ cái
            if re.search(r'[a-zA-Z]', text_to_translate):
                max_retries = 3
                for attempt in range(max_retries):
                    try:
                        translated_text = translator.translate(text_to_translate)
                        # Tạm nghỉ 0.5s theo yêu cầu
                        time.sleep(1)
                        
                        # Đảm bảo kết thúc bằng \n để không bị dính dòng tiếp theo
                        if not translated_text.endswith('\n'):
                            translated_text += '\n'
                            
                        file.write(translated_text)
                        break
                    except Exception:
                        if attempt < max_retries - 1:
                            time.sleep(5)
                        else:
                            file.write(text_to_translate)
            else:
                file.write(text_to_translate)
            
    print(f"Đã dịch xong! Kết quả được lưu tại: {output_path}")


if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step5_small.md')):
        base_name = os.path.basename(input_file).replace('_step5_small.md', '')
        output_file = os.path.join(temp_dir, f"{base_name}_step6_trans.md")
        translate_short_lines(input_file, output_file)