import os
import re
import glob

def merge_and_sort_files(file4, file6, file7, output_path):
    combined_lines = {}
    
    # Hàm phụ để đọc file và trích xuất dữ liệu
    def process_file(filepath):
        if not os.path.exists(filepath):
            print(f"Cảnh báo: Không tìm thấy file {filepath}")
            return
            
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                # Bắt số dòng và nội dung thực tế phía sau (bỏ qua khoảng trắng nếu có)
                match = re.match(r'^-\[(\d+)\]-[ \t]*(.*)', line, flags=re.DOTALL)
                if match:
                    line_num = int(match.group(1))
                    content = match.group(2)
                    
                    # Đảm bảo kết thúc bằng dấu xuống dòng
                    if not content.endswith('\n'):
                        content += '\n'
                        
                    combined_lines[line_num] = content

    # Đọc cả 3 file
    process_file(file4)
    process_file(file6)
    process_file(file7)
    
    # Ghi ra file mới theo thứ tự số dòng tăng dần
    with open(output_path, 'w', encoding='utf-8') as out_f:
        for line_num in sorted(combined_lines.keys()):
            out_f.write(combined_lines[line_num])
            
    print(f"Đã gộp, sắp xếp và làm sạch thành công {len(combined_lines)} dòng!\nKết quả được lưu tại: {output_path}")

if __name__ == "__main__":
    temp_dir = r'c:\Users\k\Documents\2025.2\python\dichpdf\temp md'
    
    for file4 in glob.glob(os.path.join(temp_dir, '*_step4_removed.md')):
        base_name = os.path.basename(file4).replace('_step4_removed.md', '')
        file6 = os.path.join(temp_dir, f"{base_name}_step6_trans.md")
        file7 = os.path.join(temp_dir, f"{base_name}_step7_trans.md")
        output_file = os.path.join(temp_dir, f"{base_name}_step8.md")
        merge_and_sort_files(file4, file6, file7, output_file)