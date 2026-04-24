import re
import os
import glob

def process_inline_math(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Xử lý các công thức inline $...$
    # (?<!\$)\$(?!\$) đảm bảo chỉ match dấu $ đơn lẻ, [ \t]* bắt các khoảng trắng/tab xung quanh
    inline_pattern = r'[ \t]*(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)[ \t]*'
    processed_content = re.sub(inline_pattern, r'\n/$\1$\n/', content)

    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(processed_content)
    print(f"Đã xử lý xong công thức inline. Kết quả được lưu tại: {output_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step1.md')):
        base_name = os.path.basename(input_file).replace('_step1.md', '')
        output_file = os.path.join(temp_dir, f"{base_name}_step2.md")
        process_inline_math(input_file, output_file)