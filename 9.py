import os
import re
import glob

def merge_split_lines(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Tìm dấu xuống dòng (\n) theo ngay sau là ký tự '/' và các khoảng trắng
    # Thay thế toàn bộ cụm này bằng một dấu cách ' ' để nối dòng với từ phía trước
    processed_content = re.sub(r'\n/[ \t]*', ' ', content)

    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(processed_content)
        
    print(f"Đã xóa ký tự '/' và nối dòng thành công!\nKết quả cuối cùng được lưu tại: {output_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    out_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\output md'
    os.makedirs(out_dir, exist_ok=True)
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step8.md')):
        base_name = os.path.basename(input_file).replace('_step8.md', '')
        output_file = os.path.join(out_dir, f"{base_name}_final.md")
        merge_split_lines(input_file, output_file)