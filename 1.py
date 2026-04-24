import re
import os
import glob

def process_markdown_math(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        content = file.read()

    def flatten_match(match):
        inner_math = match.group(1)
        # Xóa dòng trống, khoảng trắng thừa ở đầu/cuối dòng và gộp tất cả thành một dòng
        flattened = ' '.join(line.strip() for line in inner_math.splitlines() if line.strip())
        return f"$${flattened}$$"

    # Pattern tìm các khối $$...$$ (sử dụng re.DOTALL để có thể khớp qua nhiều dòng)
    processed_content = re.sub(r'\$\$\s*(.*?)\s*\$\$', flatten_match, content, flags=re.DOTALL)

    # Xử lý các công thức inline $...$
    # (?<!\$)\$(?!\$) đảm bảo chỉ match dấu $ đơn lẻ, [ \t]* bắt các khoảng trắng/tab xung quanh
    inline_pattern = r'[ \t]*(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)[ \t]*'
    processed_content = re.sub(inline_pattern, r'\n$\1$\n', processed_content)

    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(processed_content)
    print(f"Đã xử lý xong. Kết quả được lưu tại: {output_path}")

if __name__ == "__main__":
    input_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\input md'
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    os.makedirs(temp_dir, exist_ok=True)

    for input_file in glob.glob(os.path.join(input_dir, '*.md')):
        base_name = os.path.basename(input_file)
        name_only = os.path.splitext(base_name)[0]
        output_file = os.path.join(temp_dir, f"{name_only}_step1.md")
        process_markdown_math(input_file, output_file)