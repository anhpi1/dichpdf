import os
import re
import glob

def split_by_word_count(input_path, small_out_path, big_out_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    with open(small_out_path, 'w', encoding='utf-8') as small_file, \
         open(big_out_path, 'w', encoding='utf-8') as big_file:
         
        for line in lines:
            # Loại bỏ tạm thời phần mã số dòng -[i]- để đếm số lượng từ thực tế cho chính xác
            text_part = re.sub(r'^-\[\d+\]-', '', line).strip()
            word_count = len(text_part.split())
            
            if word_count < 10:
                small_file.write(line)
            else:
                big_file.write(line)
                
    print(f"Đã lọc xong.\n- Dòng < 10 từ lưu tại: {small_out_path}\n- Dòng >= 10 từ lưu tại: {big_out_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step4.md')):
        base_name = os.path.basename(input_file).replace('_step4.md', '')
        small_out = os.path.join(temp_dir, f"{base_name}_step5_small.md")
        big_out = os.path.join(temp_dir, f"{base_name}_step5_big.md")
        split_by_word_count(input_file, small_out, big_out)