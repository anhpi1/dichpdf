import os
import glob

def add_line_numbers(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    with open(output_path, 'w', encoding='utf-8') as file:
        for i, line in enumerate(lines, start=1):
            # Chèn -[số_dòng]- vào đầu mỗi dòng
            file.write(f"-[{i}]-{line}")
            
    print(f"Đã chèn mã số dòng thành công. Kết quả được lưu tại: {output_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for input_file in glob.glob(os.path.join(temp_dir, '*_step2.md')):
        base_name = os.path.basename(input_file).replace('_step2.md', '')
        output_file = os.path.join(temp_dir, f"{base_name}_step3.md")
        add_line_numbers(input_file, output_file)