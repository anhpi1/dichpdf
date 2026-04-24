import os
import re
import glob

def remove_special_lines(input_path, output_path, temp_output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    with open(output_path, 'w', encoding='utf-8') as file, \
         open(temp_output_path, 'w', encoding='utf-8') as temp_file:
        for line in lines:
            # Kiểm tra xem dòng có chứa bất kỳ ký tự đặc biệt nào không
            # Lưu ý: Chỉ cần kiểm tra '$' là đã bao gồm cả '/ $' và '$$'
            if '![' in line or '<table' in line or '$' in line:
                temp_file.write(line)
                continue  # Bỏ qua không ghi dòng này vào file mới
                
            # Lọc các dòng không có văn bản (chỉ chứa mã số dòng -[i]- và khoảng trắng)
            text_part = re.sub(r'^-\[\d+\]-', '', line).strip()
            if not text_part:
                temp_file.write(line)
                continue
                
            file.write(line)
            
    print(f"Đã xử lý xong.\n- Kết quả được lưu tại: {output_path}\n- Các dòng bị bỏ được lưu tại: {temp_output_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step3.md')):
        base_name = os.path.basename(input_file).replace('_step3.md', '')
        output_file = os.path.join(temp_dir, f"{base_name}_step4.md")
        temp_file = os.path.join(temp_dir, f"{base_name}_step4_removed.md")
        remove_special_lines(input_file, output_file, temp_file)
