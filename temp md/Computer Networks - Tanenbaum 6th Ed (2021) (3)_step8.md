# Mạng máy tính

Tanenbaum • Feamster • Wetherall

PHIÊN BẢN THỨ SÁU

# Mạng máy tính

Tanenbaum • Feamster • Wetherall

PHIÊN BẢN THỨ SÁU

![](images/0588837f1d32d1f5b55a52e02d6bdd74c83d93394a36fff703eb2b10a7246955.jpg)

# MẠNG MÁY TÍNH

PHIÊN BẢN THỨ SÁU

Trang này được cố ý để trống

# MẠNG MÁY TÍNH

PHIÊN BẢN THỨ SÁU

Phiên bản toàn cầu

# ANDREW S. TANENBAUM

Vrije Đại học
Amsterdam, Hà Lan

# NICK FEAMSTER

Đại học Chicago
Chicago, IL

# DAVID WETHERALL

Google

Công ty TNHH Giáo Dục Pearson

KAO Hai

KAO Park

Hockham Way

Harlow

CM17 9SR

Vương quốc Anh

và các công ty liên kết trên toàn thế giới

Ghé thăm chúng tôi trên World Wide Web tại: www.pearsonglobaleditions.com

© Pearson Education Limited, 2021

Quyền của Andrew S. Tanenbaum, Nick Feamster và David Wetherall được xác định là tác giả của tác phẩm này đã được họ khẳng định theo Đạo luật Bản quyền, Thiết kế và Bằng sáng chế năm 1988.

Bản chuyển thể được ủy quyền từ phiên bản Hoa Kỳ, mang tên Computer Networks, Phiên bản thứ 6, ISBN 978-0-13-676405-2 của Andrew S. Tanenbaum, Nick Feamster và David Wetherall, được xuất bản bởi Pearson Education ?? 2020.

Tất cả các quyền được bảo lưu. Không phần nào của ấn phẩm này có thể được sao chép, lưu trữ trong hệ thống truy xuất, hoặc truyền dưới bất kỳ hình thức nào hoặc bằng bất kỳ phương tiện nào, điện tử, cơ khí, sao chép, ghi âm hoặc bằng cách nào khác, mà không có sự cho phép bằng văn bản trước của nhà xuất bản hoặc giấy phép cho phép sao chép hạn chế tại Vương quốc Anh do Cơ quan Cấp phép Bản quyền, Saffron House, 6-10 Kirby Street, London EC 1N 8TS cấp.

Tất cả các nhãn hiệu được sử dụng trong sách này đều là tài sản của chủ sở hữu. Việc sử dụng bất kỳ nhãn hiệu nào trong văn bản này không trao cho tác giả hoặc nhà xuất bản quyền sở hữu nhãn hiệu đó, cũng như việc sử dụng các nhãn hiệu đó không hàm ý bất kỳ liên kết hoặc xác nhận nào của chủ sở hữu đó đối với cuốn sách này. Để biết thông tin về quyền, mẫu đơn yêu cầu và các liên hệ phù hợp trong bộ phận Quyền và Quyền hạn Toàn cầu của Pearson Education, vui lòng truy cập www.pearsoned.com/permissions.

Cuốn sách điện tử này là một sản phẩm độc lập, có thể bao gồm hoặc không bao gồm tất cả các tài sản là một phần của bản in. Nó cũng không cung cấp quyền truy cập vào các sản phẩm kỹ thuật số Pearson khác như MyLab và Mastering. Nhà xuất bản có quyền loại bỏ bất kỳ tài liệu nào trong cuốn sách điện tử này bất cứ lúc nào.

# Dữ liệu Biên mục trong Xuất bản của Thư viện Anh

Một bản ghi danh mục cho cuốn sách này có sẵn từ Thư viện Anh

ISBN 10: 1-292-37406-3

ISBN 13: 978-1-292-37406-2

Sách điện tử ISBN 13: 9781292374017

Gửi Suzanne, Barbara, Daniel, Aron, Nathan, Marvin, Matilde, Olivia và Mirte (AST)

Gửi Marshini, Mila và Kira (NF)

Gửi Katrin, Lucy và Pepper (DJW)

Trang này được cố ý để trống

# NỘI DUNG

# MỞ ĐẦU

# xix

#1 GIỚI THIỆU

# 1

1.1 CÔNG DỤNG MẠNG MÁY TÍNH 1

1.1.1 Tiếp cận thông tin 2   
1.1.2 Giao tiếp giữa người với người 5   
1.1.3 Thương mại điện tử 6   
1.1.4 Giải trí 6   
1.1.5 Internet vạn vật 7

1.2 CÁC LOẠI MẠNG MÁY TÍNH 7

1.2.1 Mạng truy cập băng thông rộng 8   
1.2.2 Mạng truy cập di động và không dây 8   
1.2.3 Mạng Nhà cung cấp Nội dung 11   
1.2.4 Mạng lưới chuyển tuyến 12   
1.2.5 Mạng doanh nghiệp 13

1.3 CÔNG NGHỆ MẠNG, TỪ ĐỊA PHƯƠNG ĐẾN TOÀN CẦU 15

1.3.1 Mạng khu vực cá nhân 15   
1.3.2 Mạng cục bộ 16   
1.3.3 Mạng gia đình 18   
1.3.4 Mạng khu vực đô thị 20   
1.3.5 Mạng diện rộng 21   
1.3.6 Internetworks 25

# 1.4 VÍ DỤ VỀ MẠNG 26

1.4.1 Internet 26   
1.4.2 Mạng di động 36   
1.4.3 Mạng không dây (WiFi) 43

# 1.5 GIAO THỨC MẠNG 47

1.5.1 Mục tiêu thiết kế 47   
1.5.2 Phân lớp giao thức 49   
1.5.3 Kết nối và độ tin cậy 53   
1.5.4 Nguyên thủy dịch vụ 56   
1.5.5 Mối quan hệ của dịch vụ với giao thức 58

# 1.6 MÔ HÌNH THAM KHẢO 59

1.6.1 Mô hình tham chiếu OSI 59   
1.6.2 Mô hình tham chiếu TCP/IP 61   
1.6.3. Phê bình mô hình SCTD và Nghị định thư 64
1.6.4. Phê bình mô hình tham chiếu TCP/IP và Nghị định thư 66
1.6.5 Mô hình được sử dụng trong cuốn sách này 67

# 1.7 TIÊU CHUẨN 68

1.7.1 Tiêu chuẩn hóa và Nguồn mở 68   
1.7.2 Ai Là Ai Trong Thế Giới Viễn Thông 69   
1.7.3 Ai Là Ai Trong Tiêu Chuẩn Quốc Tế Thế Giới 71   
1.7.4 Ai là ai trong Tiêu chuẩn Internet Thế giới 72

# 1.8 CÁC VẤN ĐỀ CHÍNH SÁCH, PHÁP LÝ VÀ XÃ HỘI 75

1.8.1 Bài phát biểu trực tuyến 75   
1.8.2 Tính trung lập ròng 76   
1.8.3 Bảo mật 77   
1.8.4 Quyền riêng tư 78   
1.8.5 Thông tin sai lệch 79

# 1,9 ĐƠN VỊ SỐ 80

# 1.10 TRÌNH TỰ NGHỈ SÁCH 81

# 1.11 TÓM TẮT 82

# 2 LỚP VẬT LÝ

# 2.1 PHƯƠNG TIỆN TRUYỀN CÓ HƯỚNG DẪN 90

2.1.1 Lưu trữ liên tục 90   
2.1.2 Xoắn Đôi 91   
2.1.3 Cáp Đồng Trục 93   
2.1.4 Đường dây 94   
2.1.5 Sợi quang 95

# 2.2 TRUYỀN KHÔNG DÂY 100

2.2.1 Phổ điện từ 101   
2.2.2 Trải phổ nhảy tần 103   
2.2.3 Trải phổ chuỗi trực tiếp 103   
2.2.4 Truyền thông siêu băng rộng 104

# 2.3 SỬ DỤNG PHỔ ĐỂ TRUYỀN 104

2.3.1 Truyền sóng vô tuyến 104   
2.3.2 Truyền vi sóng 106   
2.3.3 Truyền hồng ngoại 107   
2.3.4 Truyền ánh sáng 108

# 2.4 TỪ DẠNG SÓNG ĐẾN BITS 109

2.4.1 Cơ sở lý thuyết về truyền dữ liệu 110   
2.4.2 Tốc độ dữ liệu tối đa của kênh 114   
2.4.3 Điều chế kỹ thuật số 115   
2.4.4 Ghép kênh 123

# 2.5 MẠNG ĐIỆN THOẠI CÔNG CỘNG 131

2.5.1 Cấu trúc hệ thống điện thoại 131   
2.5.2 Các đường vòng nội hạt: Modem điện thoại, ADSL, sợi 134
2.5.3 Đường trục và ghép kênh 143   
2.5.4 Chuyển mạch 149

# 2.6 MẠNG DI ĐỘNG 154

2.6.1 Các khái niệm phổ biến: Ô, Chuyển giao, Phân trang 155   
2.6.2 Công nghệ thế hệ thứ nhất (1G): Giọng nói Analog 156   
2.6.3 Công nghệ thế hệ thứ hai (2G): Giọng nói kỹ thuật số 158   
2.6.4 GSM: Hệ thống thông tin di động toàn cầu 159   
2.6.5 Công nghệ thế hệ thứ ba (3G): Dữ liệu và thoại kỹ thuật số 162
2.6.6 Công nghệ thế hệ thứ tư (4G): Chuyển mạch gói 166   
2.6.7 Công nghệ thế hệ thứ năm (5G) 168

2.7 MẠNG CÁP 169

2.7.1 Lịch sử mạng cáp: Truyền hình ăng ten cộng đồng 170
2.7.2 Truy cập Internet băng thông rộng qua cáp: Mạng HFC 170   
2.7.3 DOCSIS 173   
2.7.4 Chia sẻ tài nguyên trong mạng DOCSIS: Các nút và các Minislots 174

2.8 VỆ TINH TRUYỀN THÔNG 176

2.8.1 Vệ tinh địa tĩnh 177   
2.8.2 Vệ tinh quỹ đạo Trái đất trung bình 181   
2.8.3 Vệ tinh quỹ đạo Trái đất thấp 181

2.9 SO SÁNH CÁC MẠNG TRUY CẬP KHÁC NHAU 184

2.9.1 Mạng truy cập mặt đất: Cáp, cáp quang và ADSL 184   
2.9.2 Vệ tinh so với mạng mặt đất 186

2.10 CHÍNH SÁCH TẠI LỚP VẬT LÝ 187

2.10.1 Phân bổ phổ 187   
2.10.2 Mạng di động 190   
2.10.3 Mạng Điện Thoại 192

2.11 TÓM TẮT 194

# 3 LỚP LIÊN KẾT DỮ LIỆU

201

3.1 VẤN ĐỀ THIẾT KẾ LỚP LIÊN KẾT DỮ LIỆU 202

3.1.1 Dịch vụ được cung cấp cho Lớp mạng 203   
3.1.2 Đóng khung 205   
3.1.3 Kiểm soát lỗi 208   
3.1.4 Kiểm soát luồng 209

3.2 PHÁT HIỆN VÀ SỬA LỖI 210

3.2.1 Mã sửa lỗi 212   
3.2.2 Mã phát hiện lỗi 217

3.3 GIAO THỨC LIÊN KẾT DỮ LIỆU CƠ BẢN 223

3.3.1 Giả định đơn giản hóa ban đầu 223   
3.3.2 Truyền và nhận cơ bản 224   
3.3.3 Giao thức lớp liên kết đơn giản 228

# 3.4 NÂNG CAO HIỆU QUẢ 234

3.4.1 Mục tiêu: Truyền hai chiều, Nhiều khung hình trong Chuyến bay 234   
3.4.2 Ví dụ về Giao thức cửa sổ trượt, song công hoàn toàn 238

# 3.5 GIAO THỨC LIÊN KẾT DỮ LIỆU TRONG THỰC HÀNH 252

3.5.1 Gói qua SONET 253   
3.5.2 ADSL (Vòng thuê bao kỹ thuật số không đối xứng) 256   
3.5.3 Đặc tả giao diện dịch vụ dữ liệu qua cáp (DOCSIS) 259

# 3.6 TÓM TẮT 261

# 4 LỚP PHỤ KIỂM SOÁT TRUY CẬP TRUNG BÌNH 267

# 4.1 VẤN ĐỀ PHÂN PHỐI KÊNH 268

4.1.1 Phân bổ kênh tĩnh 268   
4.1.2 Giả định về phân bổ kênh động 270

# 4.2 GIAO THỨC TRUY CẬP NHIỀU 271

4.2.1 ALOHA 272   
4.2.2 Giao thức đa truy cập của Carrier Sense 276   
4.2.3 Giao thức không va chạm 279   
4.2.4 Giao thức tranh chấp giới hạn 283   
4.2.5 Giao thức mạng LAN không dây 287

# 4.3 ETHERNET 290

4.3.1 Lớp vật lý Ethernet cổ điển 290   
4.3.2 Giao thức lớp con MAC Ethernet cổ điển 292   
4.3.3 Hiệu suất Ethernet 296   
4.3.4 Chuyển mạch Ethernet 297   
4.3.5 Fast Ethernet 300   
4.3.6 Gigabit Ethernet 302   
4.3.7 10-Gigabit Ethernet 306   
4.3.8 Ethernet 307 40 và 100 Gigabit   
4.3.9 Hồi tưởng về Ethernet 308

# 4.4 MẠNG LAN KHÔNG DÂY 309

4.4.1 Ngăn xếp giao thức và kiến trúc 802.11 310   
4.4.2 Lớp vật lý 802.11 311

4.4.3 Giao thức lớp con MAC 802.11 314   
4.4.4 Cấu trúc khung 802.11 321   
4.4.5 Dịch vụ 322

# 4.5 BLUETOOTH 324

4.5.1 Kiến trúc Bluetooth 325   
4.5.2 Ứng dụng Bluetooth 326   
4.5.3 Ngăn xếp giao thức Bluetooth 327   
4.5.4 Lớp vô tuyến Bluetooth 328   
4.5.5 Lớp liên kết Bluetooth 329   
4.5.6 Cấu trúc khung Bluetooth 330   
4.5.7 Bluetooth 5 331

# 4.6 DOCSIS 332

4.6.1 Tổng quan 332   
4.6.2 Khoảng 333   
4.6.3 Phân bổ băng thông kênh 333

# 4.7 CHUYỂN ĐỔI LỚP LIÊN KẾT DỮ LIỆU 334

4.7.1 Công dụng của cầu 335   
4.7.2 Cầu nối học tập 336   
4.7.3 Cầu cây nhịp 339   
4.7.4 Bộ lặp, Hub, Cầu nối, Bộ chuyển mạch, Bộ định tuyến và Cổng 342   
4.7.5 Mạng LAN ảo 345

# 4.8 TÓM TẮT 351

# 5 LỚP MẠNG

359

# 5.1 CÁC VẤN ĐỀ THIẾT KẾ LỚP MẠNG 360

5.1.1 Chuyển mạch gói lưu trữ và chuyển tiếp 360   
5.1.2 Dịch vụ được cung cấp cho Lớp vận chuyển 361   
5.1.3 Triển khai Dịch vụ không kết nối 362   
5.1.4 Triển khai Dịch vụ hướng kết nối 363   
5.1.5 So sánh Mạng mạch ảo và mạng Datagram 365

# 5.2 Thuật toán định tuyến trong một mạng duy nhất 366

5.2.1 Nguyên lý tối ưu 368   
5.2.2 Thuật toán đường đi ngắn nhất 370

5.2.3 Lũ lụt 372

5.2.4 Định tuyến vectơ khoảng cách 374

5.2.5 Định tuyến trạng thái liên kết 377

5.2.6 Định tuyến phân cấp trong Mạng 382

5.2.7 Định tuyến phát sóng 384

5.2.8 Định tuyến đa hướng 386

5.2.9 Định tuyến Anycast 389

# 5.3 QUẢN LÝ GIAO THÔNG TẠI LỚP MẠNG 390

5.3.1 Sự cần thiết phải quản lý giao thông: Tắc nghẽn 390

5.3.2 Các phương pháp quản lý giao thông 393

# 5.4 CHẤT LƯỢNG DỊCH VỤ VÀ ỨNG DỤNG QOE 406

5.4.1 Yêu cầu QoS của ứng dụng 406

5.4.2 Cung cấp quá mức 409

5.4.3 Lập kế hoạch gói 410

5.4.4 Dịch vụ tích hợp 417

5.4.5 Dịch vụ khác biệt 420

# 5.5 INTERNETWORK 423

5.5.1 Internetworks: Tổng quan 423

5.5.2 Mạng khác nhau như thế nào 424

5.5.3 Kết nối các mạng không đồng nhất 425

5.5.4 Kết nối các điểm cuối trên các mạng không đồng nhất 428

5.5.5 Định tuyến Internetwork: Định tuyến qua nhiều mạng 430

5.5.6 Hỗ trợ các kích cỡ gói khác nhau: Phân mảnh gói 431

# 5.6 MẠNG ĐƯỢC XÁC ĐỊNH PHẦN MỀM 435

5.6.1 Tổng quan 435

5.6.2 SDN Control Plane: Kiểm soát phần mềm tập trung một cách hợp lý

5.6.3 Mặt phẳng dữ liệu SDN: Phần cứng có thể lập trình 438

5.6.4 Đo từ xa mạng có thể lập trình 440

# 5.7 LỚP MẠNG TRÊN INTERNET 441

5.7.1 Giao thức IP Phiên bản 4 444

5.7.2 Địa chỉ IP 448

5.7.3 IP Phiên bản 6 461

5.7.4 Giao thức điều khiển Internet 470

5.7.5 Chuyển mạch nhãn và MPLS 476

5.7.6 OSPF—Giao thức định tuyến cổng nội bộ 479

5.7.7 BGP—Giao thức định tuyến cổng bên ngoài 484

5.7.8 Internet Multicasting 491

5.8 CHÍNH SÁCH TẠI LỚP MẠNG 492

5.8.1 Tranh chấp ngang hàng 492

5.8.2 Ưu tiên lưu lượng 493

5.9 TÓM TẮT 494

# 6 LỚP VẬN CHUYỂN

# 501

6.1 DỊCH VỤ VẬN TẢI 501

6.1.1 Dịch vụ được cung cấp cho các lớp trên 502

6.1.2 Dịch vụ vận tải nguyên thủy 504

6.1.3 Ổ cắm Berkeley 506

6.1.4 Một ví dụ về lập trình ổ cắm: Máy phục vụ tập tin Internet

6.2 CÁC YẾU TỐ CỦA GIAO THỨC VẬN CHUYỂN 513

6.2.1 Đánh địa chỉ 514

6.2.2 Thiết lập kết nối 517

6.2.3 Phiên bản kết nối 523

6.2.4 Kiểm soát lỗi và Kiểm soát luồng 528

6.2.5 Ghép kênh 533

6.2.6 Phục hồi sự cố 533

6.3 KIỂM SOÁT TẮC TẮC 536

6.3.1 Phân bổ băng thông mong muốn 536

6.3.2 Điều chỉnh tốc độ gửi 540

6.3.3 Sự cố không dây 544

6.4 GIAO THỨC VẬN CHUYỂN INTERNET: UDP 546

6.4.1 Giới thiệu về UDP 547

6.4.2 Thủ tục từ xa Gọi 549

6.4.3 Giao thức truyền tải thời gian thực 552

6.5 GIAO THỨC VẬN CHUYỂN INTERNET: TCP 557

6.5.1 Giới thiệu về TCP 558

6.5.2 Mô hình dịch vụ TCP 558

6.5.3 Giao thức TCP 561

6.5.4 Tiêu đề phân đoạn TCP 562

6.5.5 Thiết lập kết nối TCP 565

6.5.6 Phiên bản kết nối TCP 567

# NỘI DUNG

6.5.7 Mô hình quản lý kết nối TCP 567

6.5.8 Cửa sổ trượt TCP 570

6.5.9 Quản lý bộ định thời TCP 573

6.5.10 Kiểm soát tắc nghẽn TCP 576

6.5.11 TCP CUBIC 586

6.6 GIAO THỨC VẬN CHUYỂN VÀ KIỂM SOÁT TẮC TẮC 587

6.6.1 QUIC: Kết nối Internet UDP nhanh 587

6.6.2 BBR: Kiểm soát tắc nghẽn dựa trên băng thông cổ chai 588

6.6.3 Tương lai của TCP 590

6.7 VẤN ĐỀ HIỆU SUẤT 590

6.7.1 Các vấn đề về hiệu suất trong mạng máy tính 591

6.7.2 Đo hiệu suất mạng 592

6.7.3 Đo thông lượng mạng truy cập 593

6.7.4 Đo lường Chất lượng Trải nghiệm 594

6.7.5 Thiết kế máy chủ cho mạng nhanh 595

6.7.6 Xử lý phân đoạn nhanh 598

6.7.7 Nén tiêu đề 601

6.7.8 Giao thức cho mạng lưới dài 603

6.8 TÓM TẮT 607

# 7 LỚP ỨNG DỤNG

613

7.1 HỆ THỐNG TÊN MIỀN (DNS) 613

7.1.1 Lịch sử và Tổng quan 614

7.1.2 Quá trình tra cứu DNS 614

7.1.3 Không gian tên DNS và hệ thống phân cấp 617

7.1.4 Truy vấn và phản hồi DNS 620

7.1.5 Tên Độ phân giải 627

7.1.6 Bắt tay với DNS 629

7.1.7 Quyền riêng tư DNS 629

7.1.8 Tranh Chấp Tên 631

7.2 THƯ ĐIỆN TỬ 632

7.2.1 Kiến trúc và Dịch vụ 633

7.2.2 Tác nhân người dùng 635

7.2.3 Định dạng tin nhắn 637

7.2.4 Truyền tin nhắn 642

7.2.5 Giao hàng cuối cùng 647

# 7.3 TRÊN WEB THẾ GIỚI 650

7.3.1 Tổng quan về kiến trúc 651   
7.3.2 Đối tượng web tĩnh 659   
7.3.3 Trang web động và ứng dụng web 660   
7.3.4 HTTP và HTTPS 664   
7.3.5 Quyền riêng tư trên web 676

# 7.4 ÂM THANH VÀ VIDEO 680

7.4.1 Âm thanh kỹ thuật số 682   
7.4.2 Video kỹ thuật số 684   
7.4.3 Truyền phát phương tiện lưu trữ 687
7.4.4 Truyền phát theo thời gian thực 694

# 7.5 GIAO HÀNG NỘI DUNG 703

7.5.1 Nội dung và lưu lượng truy cập Internet 705   
7.5.2 Cụm máy chủ và proxy web 707   
7.5.3 Mạng phân phối nội dung 711   
7.5.4 Mạng ngang hàng 715   
7.5.5 Sự phát triển của Internet 721

# 7.6 TÓM TẮT 725

#8 AN NINH MẠNG

# 8.1 CƠ BẢN VỀ AN NINH MẠNG 733

8.1.1 Nguyên tắc bảo mật cơ bản 734   
8.1.2 Nguyên tắc tấn công cơ bản 736   
8.1.3 Từ mối đe dọa đến giải pháp 738

# 8.2 THÀNH PHẦN CỐT LÕI CỦA MỘT CUỘC TẤN CÔNG 739

8.2.1 Trinh sát 739   
8.2.2 Ngửi và ngửi (với một chút đánh lừa)
8.2.3 Giả mạo (ngoài ARP) 744   
8.2.4 Gián đoạn 755

8.3 HỆ THỐNG PHÁT HIỆN TƯỜNG CHÁY VÀ XÂM NHẬP 759

8.3.1 Tường lửa 760

8.3.2 Phát hiện và ngăn chặn xâm nhập 762

8.4 MẬT MÃ 766

8.4.1 Giới thiệu về Mật mã học 767

8.4.2 Hai nguyên tắc mật mã cơ bản 769

8.4.3 Mật mã thay thế 771

8.4.4 Mã chuyển vị 773

8.4.5 Miếng đệm một lần 774

8.5 THUỐC TÍNH KHÓA ĐỐI XỨC 779

8.5.1 Chuẩn Mã Hóa Dữ Liệu 780

8.5.2 Tiêu chuẩn mã hóa nâng cao 781

8.5.3 Chế độ mã hóa 783

8.6 Thuật toán KHÓA CÔNG CỘNG 787

8.6.1 RSA 788

8.6.2 Các thuật toán khóa công khai khác 790

8.7 CHỮ KÝ SỐ 791

8.7.1 Chữ ký khóa đối xứng 791

8.7.2 Chữ ký khóa công khai 793

8.7.3 Thông báo tóm tắt 795

8.7.4 Cuộc tấn công sinh nhật 797

8.8 QUẢN LÝ KHÓA CÔNG CỘNG 799

8.8.1 Chứng chỉ 799

8.8.2 X.509 801

8.8.3 Cơ sở hạ tầng khóa công khai 802

8.9 GIAO THỨC XÁC THỰC 805

8.9.1 Xác thực dựa trên Khóa bí mật chung 806

8.9.2. Thiết lập một khóa chung: Trao đổi khóa Diffie-Hellman 811

8.9.3 Xác thực bằng Trung tâm phân phối khóa 813

8.9.4 Xác thực bằng Kerberos 816

8.9.5 Xác thực bằng mật mã khóa công khai 819

8.10 AN NINH TRUYỀN THÔNG 819

8.10.1 IPsec 820

8.10.2 Mạng riêng ảo 824

8.10.3 Bảo mật không dây 825

8.11 BẢO MẬT EMAIL 829

8.11.1 Quyền riêng tư khá tốt 829

8.11.2 S/MIME 833

8.12 BẢO MẬT WEB 834

8.12.1 Mối đe dọa 834

8.12.2 Đặt tên an toàn và DNSSEC 835

8.12.3 Bảo mật lớp vận chuyển 838

8.12.4 Chạy mã không đáng tin cậy 842

8.13 CÁC VẤN ĐỀ XÃ HỘI 844

8.13.1 Thông tin liên lạc bí mật và ẩn danh 844

8.13.2 Tự do ngôn luận 847

8.13.3 Copyright 851

8.14 TÓM TẮT 854

# 9 DANH SÁCH ĐỌC VÀ THƯ VIỆN

863

9.1 GỢI Ý ĐỌC THÊM 863

9.1.1 Giới thiệu và Tác phẩm chung 864

9.1.2 Lớp vật lý 865

9.1.3 Lớp liên kết dữ liệu 866

9.1.4 Lớp con kiểm soát truy cập trung bình 867

9.1.5 Lớp Mạng 868

9.1.6 Lớp vận chuyển 869

9.1.7 Lớp ứng dụng 870

9.1.8 An ninh mạng 871

9.2 THƯ VIỆN CHỮ CÁI 872

INDEX

891

# MỞ ĐẦU

Cuốn sách này đã được tái bản lần thứ sáu. Mỗi lần tái bản đều có sự thay đổi trong cách sử dụng mạng máy tính. Khi lần đầu xuất bản vào năm 1980, mạng là một sự tò mò của giới học thuật. Khi lần thứ hai xuất bản vào năm 1988, mạng được sử dụng bởi các trường đại học và các doanh nghiệp lớn. Khi lần thứ ba xuất bản vào năm 1996, mạng máy tính, đặc biệt là Internet, đã trở thành hiện thực hàng ngày của hàng triệu người. Đến lần thứ tư, vào năm 2003, mạng không dây và máy tính di động đã trở nên phổ biến để truy cập Web và Internet. Đến lần thứ năm, mạng là để phân phối nội dung (đặc biệt là video sử dụng CDN và mạng ngang hàng) và điện thoại di động. Đến lần thứ sáu, ngành công nghiệp tập trung vào hiệu suất cao, với mạng di động 5G, Ethernet 100-gigabit và WiFi 802.11ax với tốc độ lên tới 11 Gbps.

# Mới trong ấn bản thứ sáu

Trong số nhiều thay đổi trong cuốn sách này, thay đổi quan trọng nhất là việc bổ sung GS. Nick Feamster làm đồng tác giả. GS. Feamster có bằng tiến sĩ từ M.I.T.và hiện là giáo sư chính thức tại Đại học Chicago.

Một thay đổi quan trọng khác là Chương 8 (về an ninh) đã được Giáo sư Herbert Bos của Đại học Vrije ở Amsterdam sửa đổi rất nhiều. Trọng tâm đã chuyển từ mật mã học sang an ninh mạng. Các vấn đề về hack, tấn công DoS và nhiều vấn đề khác đang là chủ đề chính trên các bản tin gần như hàng ngày, vì vậy chúng tôi rất biết ơn Giáo sư Bos đã sửa đổi chương này để giải quyết chi tiết những vấn đề quan trọng này. Chương này thảo luận về các lỗ hổng, cách khắc phục chúng, cách các tin tặc phản ứng với các bản sửa chữa, cách những người bảo vệ phản ứng, và vân vân. Tài liệu về mật mã học đã được giảm bớt phần nào để dành chỗ cho một lượng lớn tài liệu mới về an ninh mạng.

Tất nhiên, cuốn sách cũng có nhiều thay đổi khác để theo kịp thế giới không ngừng thay đổi của mạng máy tính. Danh sách những thay đổi chính sẽ được liệt kê theo từng chương.

Chương 1 có chức năng giới thiệu tương tự như các ấn bản trước, nhưng nội dung đã được sửa đổi và cập nhật. Các cập nhật cụ thể bao gồm thêm các cuộc thảo luận về Internet vạn vật và kiến trúc tế bào hiện đại, bao gồm mạng 4G và 5G. Phần lớn các cuộc thảo luận về chính sách Internet cũng đã được cập nhật, đặc biệt là thảo luận về tính trung lập của Internet.

Chương 2 đã cập nhật thảo luận về các phương tiện vật lý phổ biến hơn trong mạng truy cập như DOCSIS và kiến trúc sợi. Xử lý kiến trúc và công nghệ mạng di động hiện đại cũng được bổ sung, phần về mạng vệ tinh cũng được cập nhật đáng kể. Các công nghệ mới nổi như ảo hóa cũng được bổ sung, bao gồm thảo luận về các nhà khai thác mạng ảo di động và cắt mạng di động. Thảo luận chính sách được tổ chức lại và cập nhật để bao gồm thảo luận về các câu hỏi chính sách trong lĩnh vực không dây như quang phổ.

Chương 3 đã được cập nhật để bao gồm DOCSIS như một ví dụ về giao thức, vì nó là một công nghệ truy cập được sử dụng rộng rãi. Phần lớn các mã sửa lỗi, tất nhiên, không ngừng thay đổi.

Chương 4 đã được cập nhật, với vật liệu mới trên Ethernet 40 và 100-giga-bit, 802.11.ac, 802.11ad và 802.11ax. Vật liệu mới đã được thêm vào trên DOCSIS, giải thích lớp phụ MAC trong mạng cáp. Vật liệu trên 802.16 đã bị loại bỏ vì có vẻ như công nghệ này sẽ mất đi cho các công nghệ 4G và 5G của tế bào. Phần trên RFID cũng đã bị loại bỏ để tạo

Chương 5 đã được cập nhật để làm rõ và hiện đại hóa các cuộc thảo luận về quản lý ùn tắc. Các phần về quản lý giao thông đã được cập nhật và làm rõ, các thảo luận về định hình giao thông và kỹ thuật giao thông cũng được cập nhật. Chương này cũng có một phần hoàn toàn mới về mạng được xác định bằng phần mềm (SDN ), bao gồm OpenFlow và phần cứng có thể lập trình được (ví dụ Tofino ). Chương này cũng thảo luận về các ứng dụng mới của SDN như đo lường từ xa mạng trong băng tần.

Chương 6 đã được biên tập rộng rãi để bao gồm các tài liệu mới về các giao thức vận tải hiện đại, bao gồm TCP CUBIC, QUIC và BBR. Tài liệu về đo lường hiệu suất đã được viết lại hoàn toàn để tập trung vào đo lường thông lượng trong mạng máy tính, bao gồm thảo luận rộng rãi về những thách thức trong việc đo lường mạng truy cập khi tốc độ truy cập của các ISP tăng lên. Chương này cũng bao gồm tài liệu mới về đo lường chất lượng kinh nghiệm người dùng, một lĩnh vực mới nổi trong đo

Chương 7 đã được biên tập rất nhiều. Hơn 60 trang tài liệu không còn phù hợp với một cuốn sách về mạng máy tính đã bị xóa. Tài liệu về DNS gần như đã được viết lại hoàn toàn để phản ánh những phát triển hiện đại trong DNS, bao gồm các xu hướng mã hóa DNS và cải thiện các đặc tính bảo mật của nó. Các giao thức mới nổi như DNS-over-HTTPS và các kỹ thuật bảo vệ quyền riêng tư khác cho DNS cũng được thảo luận. Thảo luận về Web đã được cập nhật rộng rãi

Chương này bao gồm một phần hoàn toàn mới về quyền riêng tư của Web, các cuộc thảo luận sâu rộng hơn về công nghệ phân phối nội dung hiện đại (ví dụ: mạng phân phối nội dung) và thảo luận mở rộng về mạng ngang hàng. Phần về sự phát triển của Internet cũng đã được chỉnh sửa để phản ánh xu hướng đối với các dịch vụ đám mây phân tán.

Chương 8 đã được đại tu hoàn toàn. Trong các ấn bản trước, trọng tâm của chương bảo mật hầu như chỉ tập trung vào bảo mật thông tin bằng mật mã. Tuy nhiên, mật mã chỉ là một khía cạnh của an ninh mạng, và nếu chúng ta nhìn nhận sự cố an ninh trên thực tế, thì đó không phải là khía cạnh gây ra vấn đề. Để khắc phục điều này, chúng tôi bổ sung nội dung mới về các nguyên tắc bảo mật, kỹ thuật tấn công cơ bản, phòng thủ và một loạt các vấn đề an ninh liên quan đến hệ thống. Ngoài ra, chúng tôi cập nhật các phần hiện có bằng cách bỏ đi một số kỹ thuật mã hóa đã lỗi thời và giới thiệu các phiên bản giao thức và tiêu chuẩn hiện đại hơn.

Chương 9 chứa một danh sách mới các bài đọc được đề xuất và một thư mục toàn diện.

Ngoài ra, hàng chục bài tập mới và hàng chục tài liệu tham khảo mới đã được thêm vào.

# Danh sách từ viết tắt

Sách máy tính chứa đầy những từ viết tắt. Quyển sách này cũng không ngoại lệ. Khi bạn đọc xong, những từ sau sẽ được đánh dấu: AES, AMI, ARP, ARQ, ASK, BGP, BSC, CCK, CDM, CDN, CRL, DCF, DES, DIS, DMT, DMZ, DNS, EAP, EDE, EPC, FDD, FDM, FEC, FSK, GEO, GSM, HFC, HLR, HLS, HSS, IAB, IDS, IGP, IKE, IPS, ISM, ISO, ISP, ITU, IXC, IXP, KDC, LAN, LCP, LEC, LEO, LLD, LSR, LTE, MAN, MEO, MFJ, MGW, MIC, MME, MPD, MSC, MSS, MTU, NAP, NAT, NAV, NCP, NFC, NIC, NID, NRZ, ONF, OSI, PAR, PCF, PCM, PCS, PGP, PHP, PIM, PKI, POP, PPP, PSK, RAS, RCP, RED, RIP, RMT, RNC, RPC, RPR, RTO, RTP, SCO, SDH, SDN, TCM, TCP, TDM, TLS, TPM, URL, USB, UTP, UWB, VLR, VPN, W3C, WAF, WAN, WDM, WEP, WFQ và WPA. Nhưng đừng lo lắng. Mỗi từ sẽ được in đậm và được xác định cẩn thận trước khi sử dụng. Để thử xem bạn có thể nhận diện được bao nhiêu từ trước khi đọc sách, hãy viết số vào lề, sau đó thử lại sau khi đọc xong.

# Tài liệu dành cho giảng viên

Tài liệu tài nguyên của các giảng viên được bảo vệ sau đây có sẵn trên trang web của nhà xuất bản tại www.pearsonglobaleditions.com. Đối với tên người dùng và mật khẩu, vui lòng liên hệ với đại diện Pearson địa phương của bạn.

- Hướng dẫn giải   
- Slide bài giảng PowerPoint

# Tài liệu học sinh

Tài nguyên cho sinh viên có sẵn thông qua trang web đồng hành truy cập mở trên www.pearsonglobaleditions.com, bao gồm

$ Các số liệu, bảng biểu và chương trình trong sách   
$ Bản thử nghiệm kỹ thuật Steganography   
- Trình mô phỏng giao thức

# Lời cảm ơn

Trong ấn bản thứ sáu, chúng tôi đã nhận được nhiều sự giúp đỡ từ nhiều người. Chúng tôi đặc biệt muốn cảm ơn Phyllis Davis (Đại học Cộng đồng St. Louis), Farah Kandah (Đại học Tennessee, Chattanooga), Jason Livingood (Comcast), Louise Moser (Đại học California, Santa Barbara), Jennifer Rexford (Princeton), Paul Schmitt (Princeton), Doug Sicker (CMU), Wenye Wang (Đại học bang North Carolina) và Greg White (Cable Labs)

Một số sinh viên của giáo sư Tanenbaum đã đưa ra phản hồi có giá trị về bản thảo, bao gồm: Ece Doganer, Yael Goede, Bruno Hoevelaken, Elena Ibi, Oskar Klonowski, Johanna Snger, Theresa Schantz, Karlis Svilans, Mascha van der Marel, Anthony Wilkes, vì đã cung cấp ý tưởng và phản hồi.

Jesse Donkervliet (Vrije Universiteit) nghĩ ra nhiều bài tập cuối chương mới để thách thức người đọc.

Paul Nagin (Chimborazo Publishing, Inc.) đã sản xuất các slide Power Point cho các giảng viên.

Tracy Johnson, biên tập viên của chúng tôi tại Pearson, là một người luôn giúp đỡ chúng tôi trên nhiều phương diện lớn nhỏ. Nếu không có lời khuyên, động lực và sự kiên trì của Tracy, ấn bản này có thể sẽ không bao giờ được xuất bản. Cảm ơn Tracy. Chúng tôi thực sự đánh giá cao sự giúp đỡ của cô.

Cuối cùng, chúng ta sẽ đến với những người quan trọng nhất. Suzanne đã trải qua chuyện này 23 lần và vẫn luôn kiên nhẫn và yêu thương tôi vô hạn. Barbara và Marvin giờ đã biết sự khác nhau giữa những cuốn sách giáo khoa hay và sách giáo khoa dở và luôn là nguồn cảm hứng để tôi viết những cuốn sách tốt. Daniel và Matilde là những người bổ sung tuyệt vời cho gia đình chúng tôi. Aron, Nathan, Olivia và Mirte có lẽ sẽ không đọc cuốn sách này, nhưng họ truyền cảm hứng cho tôi và khiến tôi hy vọng về tương lai (AST ). Marshini, Mila và Kira: Mạng lưới yêu thích của tôi là mạng lưới mà chúng tôi đã cùng nhau xây dựng. Cảm ơn sự ủng hộ và tình yêu của các bạn (NF ). Katrin và Lucy luôn ủng hộ tôi vô hạn và luôn cố gắng giữ nụ cười trên khuôn mặt tôi. Cảm ơn (DJW).

ANDREW S. TANENBAUM

NICK FEAMSTER

DAVID J. WETHERALL

# 1

# GIỚI THIỆU

Mỗi thế kỷ qua đều bị thống trị bởi một công nghệ mới duy nhất. Thế kỷ 18 là kỷ nguyên của các hệ thống cơ khí vĩ đại đi kèm với Cách mạng Công nghiệp. Thế kỷ 19 là thời đại của động cơ hơi nước. Trong thế kỷ 20, công nghệ chủ chốt là thu thập, xử lý và phân phối thông tin. Trong số các phát triển khác, chúng ta đã chứng kiến sự triển khai mạng điện thoại trên toàn thế giới, phát minh ra đài phát thanh và truyền hình, sự ra đời và phát triển chưa từng có của ngành công nghiệp máy tính, phóng vệ tinh truyền

Nhờ sự phát triển nhanh chóng của công nghệ, các lĩnh vực này đang hội tụ nhanh chóng trong thế kỷ 21, và sự khác biệt giữa thu thập, vận chuyển, lưu trữ và xử lý thông tin nhanh chóng biến mất. Các tổ chức với hàng trăm văn phòng trải rộng trên một khu vực địa lý rộng thường mong đợi có thể kiểm tra tình trạng hiện tại của ngay cả những địa điểm xa xôi nhất chỉ bằng một cú nhấn nút. Khi khả năng thu thập, xử lý và phân phối thông tin của chúng ta tăng lên, nhu cầu xử lý thông tin phức tạp hơn thậm chí còn tăng nhanh hơn.

# 1.1 SỬ DỤNG MẠNG MÁY TÍNH

Mặc dù ngành công nghiệp máy tính vẫn còn trẻ so với các ngành công nghiệp kỹ thuật khác như ô tô và vận tải hàng không, máy tính đã có những tiến bộ ngoạn mục trong một thời gian ngắn.

Hệ thống máy tính được tập trung cao độ, thường chỉ trong một phòng. Thường thì phòng này có cửa sổ kính, qua đó du khách có thể trố mắt nhìn vào kỳ quan điện tử vĩ đại bên trong. Một công ty hoặc trường đại học cỡ trung bình có thể có một hoặc hai máy tính, trong khi các tổ chức lớn có nhiều nhất vài chục. Ý tưởng cho rằng trong vòng năm mươi năm, máy tính mạnh hơn rất nhiều, nhỏ hơn cả tem bưu chính, sẽ được sản xuất hàng tỷ lần chỉ là khoa học viễn tưởng.

Sự hội tụ của máy tính và truyền thông đã có ảnh hưởng sâu sắc đến tổ chức của các hệ thống máy tính. Khái niệm " trung tâm máy tính ", một căn phòng với một máy tính lớn duy nhất để người dùng xử lý, đã lỗi thời (mặc dù các trung tâm dữ liệu chứa hàng trăm nghìn máy chủ Internet là phổ biến).

Xuyên suốt cuốn sách, chúng ta sẽ sử dụng thuật ngữ "mạng máy tính" để chỉ một tập hợp các thiết bị tính toán tự động, có liên kết với nhau. Hai máy tính được cho là có thể liên kết với nhau nếu chúng có thể trao đổi thông tin. Việc liên kết có thể diễn ra trên nhiều phương tiện truyền tải khác nhau, bao gồm dây đồng, cáp quang và sóng vô tuyến (ví dụ như vi sóng, hồng ngoại, vệ tinh liên lạc).

# 1.1.1 Truy cập thông tin

Truy cập thông tin có nhiều hình thức. Một phương pháp phổ biến để truy cập thông tin qua Internet là sử dụng trình duyệt web, cho phép người dùng truy cập thông tin từ nhiều trang web khác nhau, bao gồm các trang mạng xã hội ngày càng phổ biến. Các ứng dụng di động trên điện thoại thông minh cũng cho phép người dùng truy cập thông tin từ xa. Các chủ đề bao gồm nghệ thuật, kinh doanh, nấu ăn, chính phủ, sức khỏe, lịch sử, sở thích, giải trí, khoa học, thể thao, du lịch và nhiều chủ đề khác. Quá nhiều cách thú vị để đề cập, và một số cách tốt hơn

Các tổ chức tin tức phần lớn đã chuyển sang trực tuyến, thậm chí một số còn ngừng hoàn toàn hoạt động in ấn. Khả năng tiếp cận thông tin, bao gồm cả tin tức, ngày càng trở nên cá nhân hóa. Một số ấn phẩm trực tuyến thậm chí còn cho phép bạn nói với họ rằng bạn quan tâm đến các chính trị gia tham nhũng, các vụ hỏa hoạn lớn, các vụ bê bối liên quan đến người nổi tiếng và dịch bệnh, nhưng không phải bóng đá, cảm ơn. Xu hướng này chắc chắn đe dọa việc làm của các cậu bé giấy 12 tuổi, nhưng việc phân phối tin tức trực tuyến đã cho phép việc phân phối tiếp cận với lượng khán giả ngày càng lớn hơn.

Càng ngày, tin tức cũng đang được quản lý bởi các nền tảng truyền thông xã hội, nơi người dùng có thể đăng và chia sẻ nội dung tin tức từ nhiều nguồn khác nhau, và nơi tin tức mà bất kỳ người dùng nào nhìn thấy được ưu tiên và cá nhân hoá dựa trên cả người dùng rõ ràng

Các ưu tiên và các thuật toán học máy phức tạp dự đoán ưu tiên của người dùng dựa trên lịch sử của người dùng. Xuất bản trực tuyến và quản lý nội dung trên các nền tảng truyền thông xã hội hỗ trợ một mô hình tài trợ phụ thuộc phần lớn vào quảng cáo hành vi được nhắm mục tiêu cao, điều này nhất thiết ngụ ý thu thập dữ liệu về hành vi của từng người dùng. Thông tin này đôi khi đã bị lạm dụng.

Thư viện số trực tuyến và các trang bán lẻ hiện lưu trữ các phiên bản số của nội dung từ tạp chí học thuật đến sách. Nhiều tổ chức chuyên nghiệp, như ACM (www.acm.org) và Hiệp hội Máy tính IEEE (www.computer.org), đã có tất cả các tạp chí và các cuộc họp trực tuyến. Các máy đọc sách điện tử và thư viện trực tuyến một ngày nào đó có thể khiến sách in trở nên lỗi thời. Những người hoài nghi nên lưu ý đến ảnh hưởng của báo in lên bản thảo được chiếu sáng thời trung cổ.

Nhiều thông tin trên Internet được truy cập bằng mô hình client-server, trong đó một client yêu cầu rõ ràng thông tin từ một máy chủ lưu trữ thông tin đó, như được minh họa trong Hình 1-1.

![](images/4e90d3740f4fd10fe5ed5cacb6ea562ad8df89c163c33c4758d4e47ceb00accb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Khách hàng"] --> C["Mạng"]
B["Khách hàng"] --> C["Mạng"]
C --> D["Server"]
```
</details>

Hình 1-1. Một mạng lưới với hai máy khách và một máy chủ.

Mô hình client-server được sử dụng rộng rãi và là nền tảng cho nhiều hoạt động mạng lưới. Ứng dụng Web được áp dụng phổ biến nhất, khi máy chủ tạo trang web dựa trên cơ sở dữ liệu của nó để đáp ứng yêu cầu cập nhật cơ sở dữ liệu của khách hàng. Mô hình client-server không chỉ áp dụng khi máy khách và máy chủ cùng ở trong một tòa nhà (và thuộc cùng một công ty) mà còn khi chúng cách xa nhau. Ví dụ, khi một người ở nhà truy cập một trang trên World Wide Web, mô hình này cũng được áp dụng, với máy chủ Web từ xa là máy chủ và máy tính cá nhân của người dùng là khách hàng. Trong hầu hết các điều kiện, một máy chủ có thể xử lý một số lượng lớn khách hàng (hàng trăm hoặc hàng nghìn) cùng một lúc.

Nếu chúng ta nhìn vào mô hình client-server, để có được xấp xỉ đầu tiên, chúng ta thấy rằng có hai quá trình (chương trình đang chạy) có liên quan, một trên máy khách và một trên máy chủ. Giao tiếp có dạng quá trình khách gửi một

quá trình khách sau đó chờ một tin nhắn trả lời. Khi quá trình máy chủ nhận được yêu cầu, nó thực hiện công việc được yêu cầu hoặc tìm kiếm dữ liệu được yêu cầu và gửi trả lời. Những tin nhắn này được hiển thị trong Hình 1-2.

![](images/f36f91a69e324799b47a6213843211e7335fb6d6785b84214333c23da772c4ff.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Quy trình khách hàng"] -->|Yêu cầu| B["Mạng"]
B -->|Trả lời| C["Quy trình máy chủ"]
C --> D["Máy khách"]
D -->|Yêu cầu| B
B -->|Trả lời| C
```
</details>

Hình 1-2. Mô hình client-server bao gồm các yêu cầu và phản hồi.

Một mô hình phổ biến khác để truy cập thông tin là giao tiếp ngang hàng (Parameswaran et al., 2001 ). Trong hình thức này, các cá nhân tạo thành một nhóm lỏng lẻo có thể giao tiếp với những người khác trong nhóm, như được thể hiện trong Hình 1-3. Về nguyên tắc, mọi người đều có thể giao tiếp với một hoặc nhiều người khác; không có sự phân chia cố định thành khách hàng và máy chủ.

![](images/594655fa59321970a4c4effdd3e70a2a25d73a9e9e981aa26fbb10deb8a130fc.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Người dùng"] --> B["Máy tính"]
B --> C["Server"]
C --> D["Máy tính"]
D --> E["Server"]
E --> F["Máy tính"]
F --> G["Server"]
G --> H["Máy tính"]
H --> I["Server"]
Tôi --> J["Máy Tính"]
J --> K["Server"]
K --> L["Máy tính"]
L --> M["Server"]
M --> N["Máy tính"]
N --> O["Server"]
O --> P["Máy tính"]
P --> Q["Server"]
Q --> R["Máy tính"]
R --> S["Server"]
S --> T["Máy tính"]
T --> U["Server"]
U --> V["Máy tính"]
V --> W["Server"]
W --> X["Máy tính"]
X --> Y["Server"]
Y --> Z["Máy tính"]
```
</details>

Hình 1-3. Trong một hệ thống ngang hàng, không có máy khách và máy chủ cố định.

Nhiều hệ thống ngang hàng, như BitTorrent (Cohen, 2003), không có cơ sở dữ liệu nội dung trung tâm. Thay vào đó, mỗi người dùng duy trì cơ sở dữ liệu nội dung cục bộ, cũng như danh sách các thành viên khác của hệ thống. Sau đó, người dùng mới có thể đến bất kỳ thành viên hiện tại nào để xem anh ta có gì và lấy tên của các thành viên khác để kiểm tra thêm nội dung và tên. Quá trình tra cứu này có thể được lặp lại vô thời hạn để xây dựng cơ sở dữ liệu cục bộ lớn về những gì ngoài đó. Đó là một hoạt động tẻ nhạt đối với mọi người, nhưng máy tính rất giỏi việc này.

Giao tiếp ngang hàng thường được sử dụng để chia sẻ nhạc và video. Nó thực sự đã tạo nên một bước ngoặt lớn vào khoảng năm 2000 với một dịch vụ chia sẻ nhạc có tên Napster, đã bị đóng cửa sau một vụ vi phạm bản quyền nghiêm trọng (Lam và Tan, 2001; và Macedonia, 2000 ). Các ứng dụng pháp lý cho giao tiếp ngang hàng hiện đã tồn tại. Chúng bao gồm người hâm mộ chia sẻ nhạc thuộc phạm vi công cộng, gia đình chia sẻ ảnh và phim, và người dùng tải xuống các gói phần mềm

# 1.1.2 Giao tiếp giữa người với người

Giao tiếp trực tiếp là câu trả lời của thế kỷ 21 cho chiếc điện thoại của thế kỷ 19. Email đã được hàng triệu người trên khắp thế giới sử dụng hàng ngày và việc sử dụng nó đang phát triển nhanh chóng. Nó đã thường xuyên chứa âm thanh, video cũng như văn bản và hình ảnh. Mùi hương có thể mất một thời gian.

Nhiều người dùng Internet hiện nay dựa vào một số hình thức nhắn tin tức thời để giao tiếp với những người khác trên Internet.Cơ sở này, bắt nguồn từ chương trình trò chuyện UNIX được sử dụng từ khoảng năm 1970, cho phép hai người gõ tin nhắn vào nhau trong thời gian thực.Cũng có các dịch vụ nhắn tin đa người, chẳng hạn như dịch vụ Twitter, cho phép mọi người gửi tin nhắn ngắn (có thể bao gồm video) được gọi là "tweets" cho nhóm bạn bè hoặc những người theo dõi khác hoặc toàn thế giới.

Internet có thể được sử dụng bởi các ứng dụng để truyền tải âm thanh (ví dụ: đài phát thanh Internet, dịch vụ âm nhạc trực tuyến) và video (ví dụ: Netflix, YouTube).

Giữa giao tiếp trực tiếp và truy cập thông tin là các ứng dụng mạng xã hội. Trong các ứng dụng này, dòng thông tin được thúc đẩy bởi các mối quan hệ mà mọi người tuyên bố giữa nhau. Một trong những trang mạng xã hội phổ biến nhất là Facebook. Nó cho phép mọi người tạo và cập nhật hồ sơ cá nhân của họ và chia sẻ các cập nhật với những người khác mà họ tuyên bố là bạn bè của họ. Các ứng dụng mạng xã hội khác có thể giới thiệu thông qua bạn bè của bạn bè, gửi tin nhắn tin tức cho bạn bè, chẳng hạn như Twitter ở trên, và nhiều hơn nữa.

Thậm chí, một cách lỏng lẻo hơn, các nhóm người có thể làm việc cùng nhau để tạo ra nội dung. Ví dụ, wiki là một trang web hợp tác mà các thành viên của cộng đồng chỉnh sửa. Wiki nổi tiếng nhất là Wikipedia, một bách khoa toàn thư mà bất cứ ai cũng có thể đọc hoặc chỉnh sửa, nhưng có hàng ngàn trang wiki khác.

# 1.1.3 Thương mại điện tử

Mua sắm trực tuyến đã phổ biến; người dùng có thể duyệt qua danh mục trực tuyến của hàng ngàn công ty và có sản phẩm được giao ngay tại ngưỡng cửa. Sau khi khách hàng mua một sản phẩm điện tử nhưng không thể tìm ra cách sử dụng, có thể tham khảo hỗ trợ kỹ thuật trực tuyến.

Một lĩnh vực khác mà thương mại điện tử được sử dụng rộng rãi là tiếp cận các tổ chức tài chính. Nhiều người đã thanh toán hóa đơn, quản lý tài khoản ngân hàng và thậm chí xử lý các khoản đầu tư của họ bằng điện tử. Công nghệ tài chính hoặc các ứng dụng "fintech" cho phép người dùng thực hiện nhiều giao dịch tài chính trực tuyến, bao gồm chuyển tiền giữa các tài khoản ngân hàng hoặc thậm chí giữa bạn bè.

Đấu giá trực tuyến hàng cũ đã trở thành một ngành công nghiệp lớn. Không giống như thương mại điện tử truyền thống, theo mô hình máy chủ khách hàng, đấu giá trực tuyến là ngang hàng theo nghĩa người tiêu dùng có thể vừa là người mua vừa là người bán, mặc dù có một máy chủ trung tâm lưu trữ cơ sở dữ liệu về sản phẩm để bán.

Một số trong những hình thức thương mại điện tử này đã có được những thẻ nhỏ dễ thương dựa trên thực tế là "to" và "2" được phát âm giống nhau. Những thẻ phổ biến nhất được liệt kê trong Hình 1-4.

<table><tr><td>Tag</td><td>Full name</td><td>Example</td></tr><tr><td>B2C</td><td>Business-to-consumer</td><td>Ordering books online</td></tr><tr><td>B2B</td><td>Business-to-business</td><td>Car manufacturer ordering tires from a supplier</td></tr><tr><td>G2C</td><td>Government-to-consumer</td><td>Government distributing tax forms electronically</td></tr><tr><td>C2C</td><td>Consumer-to-consumer</td><td>Auctioning second-hand products online</td></tr><tr><td>P2P</td><td>Peer-to-peer</td><td>Music or file sharing; Skype</td></tr></table>

Hình 1-4. Một số hình thức thương mại điện tử.

# 1.1.4 Giải trí

Loại thứ tư của chúng ta là giải trí. Trong những năm gần đây, giải trí đã có những bước tiến lớn trong gia đình, với việc phân phối nhạc, chương trình phát thanh, truyền hình và phim ảnh qua Internet bắt đầu cạnh tranh với các cơ chế truyền thống. Người dùng có thể tìm, mua và tải các bài hát MP3 và phim có độ phân giải cao và thêm chúng vào bộ sưu tập cá nhân của mình. Các chương trình truyền hình hiện đã đến được nhiều gia đình thông qua hệ thống IPTV (Truyền hình IP) dựa trên công nghệ IP thay vì truyền hình cáp hoặc truyền thanh. Các ứng dụng phát trực tuyến cho phép người dùng điều chỉnh các đài phát thanh Internet hoặc xem các tập gần đây của các chương trình truyền hình hoặc phim yêu thích của họ. Đương nhiên, tất cả nội dung này có thể được di chuyển quanh nhà giữa các thiết bị, màn hình và loa khác nhau, thường là qua mạng không dây.

Chẳng bao lâu, bạn có thể tìm kiếm bất kỳ bộ phim hay chương trình truyền hình nào từng được làm, ở bất kỳ quốc gia nào, và hiển thị nó trên màn hình của bạn ngay lập tức.

có thể trở thành tương tác, nơi người dùng thỉnh thoảng được nhắc nhở về hướng câu chuyện (Macbeth nên giết vua hay chỉ chờ thời cơ?) với các kịch bản thay thế được cung cấp cho tất cả các trường hợp.Truyền hình trực tiếp cũng có thể trở thành tương tác, với khán giả tham gia các chương trình đố vui, lựa chọn giữa các thí sinh, v.v.

Một hình thức giải trí khác là chơi trò chơi. Chúng ta đã có các trò chơi mô phỏng thời gian thực nhiều người, như trốn tìm trong một hầm ngục ảo, và mô phỏng bay với các cầu thủ trong một đội cố gắng bắn hạ các cầu thủ của đội đối phương. Thế giới ảo cung cấp một thiết lập kiên định trong đó hàng ngàn người dùng có thể trải nghiệm một thực tế được chia sẻ với đồ họa ba chiều.

# 1.1.5 Internet vạn vật

Công nghệ tính toán phổ biến đòi hỏi phải có tính toán, và nó đã được ứng dụng trong cuộc sống hằng ngày, như trong quan điểm của Mark Weiser (1991 ). Nhiều ngôi nhà đã được kết nối với hệ thống an ninh bao gồm cảm biến cửa ra vào và cửa sổ. Ngoài ra, còn có nhiều cảm biến khác có thể được lắp vào màn hình thông minh trong nhà, chẳng hạn như mức tiêu thụ năng lượng. Đồng hồ đo điện, gas và nước thông minh báo cáo mức sử dụng qua mạng. Chức năng này giúp tiết kiệm tiền cho công ty vì sau đó không cần phải cử người đến đọc đồng hồ. Máy dò khói có thể gọi cho đội cứu hỏa thay vì tạo ra tiếng ồn lớn (điều này chẳng có mấy giá trị nếu không có ai ở nhà).

Ngày càng có nhiều thiết bị điện tử tiêu dùng được kết nối mạng. Ví dụ, một số máy ảnh cao cấp đã có khả năng kết nối mạng không dây và sử dụng nó để gửi hình ảnh đến màn hình gần đó để xem. Các nhiếp ảnh gia thể thao chuyên nghiệp cũng có thể gửi hình ảnh của họ đến các biên tập viên của họ trong thời gian thực, đầu tiên không dây đến một điểm truy cập sau đó qua Internet. Các thiết bị như TV cắm vào tường có thể sử dụng mạng lưới điện để gửi thông tin khắp nhà qua các dây dẫn mang điện. Có thể không quá ngạc nhiên khi có những đối tượng này trong mạng lưới, nhưng những đối tượng mà chúng ta không nghĩ là máy tính có thể cảm nhận và truyền thông tin. Ví dụ, vòi sen của bạn có thể ghi lại lượng nước sử dụng, cho bạn phản hồi trực quan trong khi tắm, và báo cáo cho một ứng dụng giám sát môi trường tại nhà khi bạn hoàn thành để giúp tiết kiệm hóa đơn tiền nước.

# 1.2 LOẠI MẠNG MÁY TÍNH

Có nhiều loại mạng máy tính khác nhau. Phần này sẽ giới thiệu khái quát về một số loại mạng, bao gồm mạng chúng ta thường sử dụng để truy cập Internet (mạng di động và băng thông rộng); mạng chứa dữ liệu và mạng lưới truy cập Internet.

Các ứng dụng chúng ta sử dụng hàng ngày (mạng trung tâm dữ liệu); những ứng dụng kết nối mạng truy cập đến trung tâm dữ liệu (mạng quá cảnh); và những ứng dụng chúng ta sử dụng trong khuôn viên trường, tòa nhà văn phòng hoặc tổ chức khác (mạng doanh nghiệp).

# 1.2.1 Mạng truy cập băng thông rộng

Năm 1977, Ken Olsen là chủ tịch của Digital Equipment Corporation, lúc đó là nhà cung cấp máy tính số 2 thế giới (sau IBM ). Khi được hỏi tại sao Digital không theo đuổi thị trường máy tính cá nhân, ông nói: "Không có lý do gì để một cá nhân có máy tính trong nhà cả." Lịch sử cho thấy điều ngược lại và Digital không còn tồn tại. Mọi người ban đầu mua máy tính để xử lý văn bản và chơi game. Giờ đây, lý do phổ biến để mua máy tính gia đình là để truy cập Internet. Nhiều thiết bị điện tử như hộp đựng đồ chơi, máy chơi game, tivi, thậm chí khóa cửa đều có máy tính nhúng để truy cập mạng máy tính, đặc biệt là mạng không dây. Mạng gia đình được sử dụng rộng rãi để giải trí, bao gồm nghe, xem và tạo nhạc, ảnh và video.

Truy cập Internet cho phép người dùng gia đình kết nối với máy tính từ xa. Cũng như các công ty, người dùng gia đình có thể truy cập thông tin, giao tiếp với người khác, mua sản phẩm và dịch vụ. Lợi ích chính hiện nay đến từ việc kết nối các thiết bị này với các điểm đến khác bên ngoài ngôi nhà. Bob Metcalfe, người phát minh ra Ethernet, đưa ra giả thuyết rằng giá trị của mạng tỷ lệ thuận với bình phương số người dùng vì đây gần bằng số kết nối khác nhau có thể được tạo ra (Gilder, 1993)

Ngày nay, mạng truy cập băng thông rộng đang phát triển nhanh chóng. Ở nhiều nơi trên thế giới, truy cập băng thông rộng được chuyển đến nhà qua cáp đồng (ví dụ: đường dây điện thoại), cáp đồng trục (ví dụ: cáp) hoặc cáp quang. Tốc độ truy cập Internet băng thông rộng cũng tiếp tục tăng, với nhiều nhà cung cấp truy cập băng thông rộng ở các nước phát triển cung cấp một gigabit mỗi giây cho từng nhà riêng lẻ. Ở một số nơi trên thế giới, đặc biệt là ở các khu vực đang phát triển, phương thức truy cập Internet chủ

# 1.2.2 Mạng truy cập di động và không dây

Máy tính di động, như laptop, máy tính bảng và điện thoại thông minh, là một trong những phân khúc phát triển nhanh nhất của ngành công nghiệp máy tính. Doanh số của chúng đã vượt qua doanh số của máy tính để bàn. Tại sao lại có người muốn một chiếc? Những người đang di chuyển thường muốn sử dụng thiết bị di động của mình để đọc và gửi email, tweet, xem phim, tải nhạc, chơi trò chơi, xem bản đồ hoặc đơn giản là lướt web để tìm thông tin hoặc vui thú. Họ muốn làm tất cả những gì họ làm ở nhà và văn phòng. Đương nhiên, họ muốn làm điều đó ở bất cứ đâu trên đất liền, trên biển hoặc trên không.

Khả năng kết nối Internet cho phép nhiều ứng dụng di động này có thể kết nối được. Vì không thể kết nối có dây trong xe hơi, thuyền và máy bay, nên mạng không dây được quan tâm rất nhiều. Mạng di động do các công ty điện thoại vận hành là một loại mạng không dây quen thuộc, phủ kín vùng phủ sóng của điện thoại di động. Các điểm nóng không dây dựa trên tiêu chuẩn 802.11 là một loại mạng không dây khác dành cho máy tính di động và các thiết bị di động như điện thoại và máy tính bảng. Chúng xuất hiện ở mọi nơi mọi người đến, tạo ra một vùng phủ sóng ở các quán cà phê, khách sạn, sân bay, trường học, tàu hỏa và máy bay. Bất cứ ai có thiết bị di động và modem không dây đều có thể bật máy tính lên và kết nối Internet qua điểm phát như thể máy tính được cắm vào mạng có dây.

Mạng không dây có giá trị lớn đối với các đội xe tải, taxi, xe giao hàng và thợ sửa chữa vì chúng giữ liên lạc với nhà. Ví dụ, ở nhiều thành phố, tài xế taxi là doanh nhân độc lập, chứ không phải nhân viên của công ty taxi. Ở một số thành phố, taxi có màn hình để tài xế có thể nhìn thấy. Khi khách hàng gọi đến, một nhân viên điều độ trung tâm sẽ gõ vào điểm đến và điểm đến. Thông tin này sẽ được hiển thị trên màn hình của tài xế và phát ra tiếng bíp. Tài xế đầu tiên nhấn nút trên màn hình sẽ nhận được cuộc gọi. Sự phát triển của mạng di động và mạng không dây cũng dẫn đến một cuộc cách mạng trong giao thông đường bộ, với " nền kinh tế chia sẻ " cho phép tài xế sử dụng điện thoại như một thiết bị điều phối, cũng như với các công ty chia sẻ xe như Uber và Lyft.

Mạng không dây cũng rất quan trọng đối với quân đội. Nếu bạn phải có khả năng chiến đấu ở bất cứ đâu trên Trái đất trong thời gian ngắn, việc sử dụng cơ sở hạ tầng mạng cục bộ có lẽ không phải là một ý tưởng hay. Tốt hơn là nên mang theo mạng của riêng bạn.

Mặc dù mạng không dây và điện toán di động thường có liên quan với nhau, nhưng chúng không giống nhau, như Hình 1-5. Ở đây, chúng ta thấy sự khác biệt giữa mạng không dây cố định và mạng không dây di động. Ngay cả máy tính xách tay đôi khi cũng có dây. Ví dụ, nếu một du khách cắm laptop vào giắc cắm mạng có dây trong phòng khách sạn, anh ta có thể di chuyển mà không cần mạng không dây. Sự phổ biến ngày càng tăng của mạng không dây khiến tình trạng này ngày càng hiếm gặp, mặc dù đối với hiệu suất cao, mạng

<table><tr><td>Wireless</td><td>Mobile</td><td>Typical applications</td></tr><tr><td>No</td><td>No</td><td>Desktop computers in offices</td></tr><tr><td>No</td><td>Yes</td><td>A laptop computer used in a hotel room</td></tr><tr><td>Yes</td><td>No</td><td>Networks in unwired buildings</td></tr><tr><td>Yes</td><td>Yes</td><td>Store inventory with a handheld computer</td></tr></table>

Hình 1-5. Sự kết hợp của mạng không dây và điện toán di động.

Ngược lại, một số máy tính không dây không phải là di động. Trong nhà, văn phòng hoặc khách sạn thiếu cáp phù hợp, việc kết nối máy tính để bàn hoặc máy nghe nhạc không dây thuận tiện hơn là lắp đặt dây. Việc cài đặt một máy tính không dây sẽ giúp bạn dễ dàng sử dụng hơn.

Có thể bạn sẽ phải mua một hộp nhỏ có một số thiết bị điện tử bên trong, tháo ra và cắm điện. Giải pháp này có thể rẻ hơn nhiều so với việc các công nhân lắp đặt cáp để nối mạng trong tòa nhà.

Cuối cùng, cũng có những ứng dụng di động, không dây thực sự, chẳng hạn như người ta đi quanh các cửa hàng với máy tính cầm tay để ghi lại hàng tồn kho. Tại nhiều sân bay bận rộn, nhân viên trả hàng thuê xe làm việc trong bãi đậu xe với máy tính di động không dây. Họ quét mã vạch hoặc chip RFID của những chiếc xe trả hàng, và thiết bị di động của họ, có máy in tích hợp, gọi cho máy tính chính, lấy thông tin cho thuê và in hóa đơn ngay tại chỗ.

Điện thoại di động là một trong những ứng dụng chủ chốt của điện thoại di động. Sự hội tụ giữa điện thoại và Internet đang thúc đẩy sự phát triển của các ứng dụng di động. Điện thoại thông minh, chẳng hạn như iPhone của Apple và Galaxy của Samsung, kết hợp các khía cạnh của điện thoại di động và máy tính di động. Những chiếc điện thoại này cũng kết nối với các điểm nóng không dây và tự động chuyển đổi giữa các mạng để chọn lựa lựa chọn tốt nhất cho người dùng. Nhắn tin hoặc nhắn tin (hay dịch vụ tin nhắn ngắn được biết đến bên ngoài nước Mỹ) qua mạng di động đã rất phổ biến từ khi bắt đầu. Nó cho phép người dùng điện thoại di động gõ một tin nhắn ngắn và sau đó được mạng di động chuyển đến một thuê bao di động khác. Nhắn tin cực kỳ có lợi vì nó chỉ tốn của nhà mạng một phần nhỏ trong một xu để chuyển tiếp tin nhắn, một dịch vụ mà họ phải trả nhiều tiền hơn. Đánh máy tin nhắn ngắn trên điện thoại di động đã từng là một cách kiếm tiền lớn cho các nhà mạng di động. Ngày nay, nhiều lựa chọn thay thế sử dụng gói dữ liệu di động của điện thoại hoặc mạng không dây, bao gồm WhatsApp, Signal và Facebook Messenger, đã vượt qua SMS.

Các thiết bị điện tử tiêu dùng khác cũng có thể sử dụng mạng di động và điểm truy cập để kết nối với máy tính từ xa. Máy tính bảng và máy đọc sách điện tử có thể tải xuống một cuốn sách mới mua hoặc phiên bản tiếp theo của tạp chí hoặc báo ngày hôm nay bất cứ nơi nào chúng đi lang thang. Khung hình ảnh điện tử có thể cập nhật màn hình của chúng theo gợi ý với những hình ảnh mới.

Điện thoại di động thường biết vị trí của chính mình. GPS (Hệ thống Định vị Toàn cầu) có thể trực tiếp định vị một thiết bị và điện thoại di động cũng thường xuyên định vị tam giác giữa các điểm phát Wi-Fi với các vị trí đã biết để xác định vị trí của chúng. Một số ứng dụng phụ thuộc vào vị trí. Bản đồ và hướng dẫn di động là một ứng cử viên rõ ràng vì điện thoại và xe hơi có GPS có thể có ý tưởng tốt hơn về vị trí của bạn. Cũng vậy, các tìm kiếm về hiệu sách gần đó hoặc nhà hàng Trung Quốc hoặc dự báo thời tiết địa phương cũng vậy. Các dịch vụ khác có thể ghi lại vị trí, chẳng hạn như chú thích hình ảnh và video với nơi chúng được tạo ra. Chú thích này được gọi là gắn thẻ địa lý.

Điện thoại di động đang ngày càng được sử dụng nhiều trong thương mại điện tử (m-commerce) ( San, 2000). tin nhắn văn bản ngắn từ điện thoại được sử dụng để ủy quyền thanh toán cho thực phẩm trong máy bán hàng tự động, vé xem phim và các vật dụng nhỏ khác thay vì tiền mặt và thẻ tín dụng. Phí sau đó xuất hiện trên hóa đơn điện thoại di động. Khi được trang bị NFC (Gần Truyền thông trường), công nghệ điện thoại di động có thể hoạt động như thẻ thông minh RFID và tương tác với đầu

Những người đứng sau hiện tượng này là các nhà sản xuất thiết bị di động và các nhà khai thác mạng, những người đang cố gắng tìm ra cách để có được một phần của chiếc bánh thương mại điện tử. Từ quan điểm của cửa hàng, kế hoạch này có thể tiết kiệm cho họ phần lớn phí của công ty thẻ tín dụng, có thể lên tới vài phần trăm. Tất nhiên, kế hoạch này có thể phản tác dụng, vì khách hàng trong cửa hàng có thể sử dụng RFID hoặc thiết bị đọc mã vạch trên thiết bị di động của họ để kiểm tra giá của đối thủ cạnh tranh trước khi mua và sử dụng chúng để có được báo cáo chi tiết về những nơi khác có thể mua hàng gần đó và với mức giá nào.

Một điều lớn lao mà thương mại điện tử mang lại là người dùng điện thoại di động đã quen với việc trả tiền cho mọi thứ (trái ngược với người dùng Internet, những người luôn mong đợi mọi thứ đều miễn phí ). Nếu một trang web trên Internet tính phí để khách hàng thanh toán bằng thẻ tín dụng, người dùng sẽ gào thét dữ dội. Tuy nhiên, nếu một nhà mạng cho phép khách hàng thanh toán trong cửa hàng bằng cách vẫy điện thoại ở quầy tính tiền và sau đó tính một khoản phí nhỏ để tiện lợi hơn, thì có lẽ họ sẽ chấp nhận như bình thường. Thời gian sẽ nói cho bạn biết.

Việc sử dụng máy tính di động và không dây sẽ phát triển nhanh chóng trong tương lai khi kích thước máy tính thu hẹp, có lẽ theo những cách mà bây giờ không ai có thể dự đoán được. Hãy xem xét nhanh một số khả năng. Mạng cảm biến có các nút thu thập và chuyển tiếp thông tin mà chúng cảm nhận được về trạng thái của thế giới vật lý. Các nút có thể được nhúng trong các thiết bị quen thuộc như ô tô hoặc điện thoại, hoặc chúng có thể là các thiết bị nhỏ riêng biệt. Ví dụ, xe của bạn có thể thu thập dữ liệu về vị trí,

Mạng cảm biến đang cách mạng hoá khoa học bằng cách cung cấp một lượng lớn dữ liệu về hành vi mà trước đây không thể quan sát được. Một ví dụ là theo dõi sự di chuyển của từng con ngựa vằn riêng lẻ bằng cách đặt một cảm biến nhỏ trên mỗi con vật (Juang et al., 2002). Các nhà nghiên cứu đã đóng gói một máy tính không dây thành một milimet khối vuông (Warneke et al., 2001). Với máy tính di động, con vật nhỏ này, thậm chí cả chim, gặm nhấm

Wireless parking meters can accept credit or debit card payments with instant verification over the wireless link. They can also report when they are in use, which can let drivers download a recent parking map to their car so they can find an available spot more easily. Of course, when a meter expires, it might also check for the presence of a car (by bouncing a signal off it) and report the expiration to parking enforcement. It has been estimated that city governments in the U.S. alone could collect an additional \$10 billion this way (Harte et al., 2000).

# 1.2.3 Mạng nhà cung cấp nội dung

Nhiều dịch vụ Internet hiện được phục vụ từ "dịch vụ đám mây", hoặc một mạng trung tâm dữ liệu.Các mạng trung tâm dữ liệu hiện đại có hàng trăm nghìn hoặc hàng triệu máy chủ ở một vị trí duy nhất, thường là trong một cấu hình rất dày đặc của các hàng kệ

Trong các toà nhà có thể dài hơn một km.Các mạng trung tâm dữ liệu phục vụ nhu cầu ngày càng tăng của điện toán đám mây và được thiết kế để di chuyển một lượng lớn dữ liệu giữa các máy chủ trong trung tâm dữ liệu, cũng như giữa trung tâm dữ liệu và phần còn lại của Internet.

Ngày nay, nhiều ứng dụng và dịch vụ bạn sử dụng, từ các trang web bạn truy cập đến trình chỉnh sửa tài liệu đám mây để ghi chú, lưu trữ dữ liệu trong mạng trung tâm dữ liệu. Các mạng trung tâm dữ liệu phải đối mặt với thách thức về quy mô, cả về thông lượng mạng và sử dụng năng lượng. Một trong những thách thức chính về thông lượng mạng là " băng thông mặt cắt ngang ", tức tốc độ dữ liệu có thể được truyền giữa bất kỳ hai máy chủ nào trong mạng. Các thiết kế mạng trung tâm dữ liệu ban đầu dựa trên cấu trúc liên kết cây

Nhiều dịch vụ Internet phổ biến cần phải cung cấp nội dung cho người dùng trên toàn thế giới. Để làm được điều này, nhiều trang web và dịch vụ trên Internet sử dụng CDN (Content Delivery Network-Mạng phân phối nội dung ). CDN là một tập hợp lớn các máy chủ được phân bố theo địa lý sao cho nội dung được đặt càng gần người dùng đang yêu cầu càng tốt. Các nhà cung cấp nội dung lớn như Google, Facebook và Netflix vận hành CDN riêng của họ. Một số CDN, như Akamai và Cloudflare, cung cấp dịch vụ lưu trữ cho các dịch vụ nhỏ hơn không có CDN riêng.

Nội dung người dùng muốn truy cập, từ tập tin tĩnh đến video phát trực tuyến, có thể được sao chép ở nhiều vị trí trên một CDN. Khi người dùng yêu cầu nội dung, CDN phải quyết định bản sao nào nên phục vụ cho người dùng đó. Quá trình này phải xem xét khoảng cách từ mỗi bản sao đến máy khách, tải trên mỗi máy chủ CDN, tải lưu lượng và tắc nghẽn trên chính mạng.

# 1.2.4 Mạng chuyển tuyến

Mạng Internet di chuyển qua nhiều mạng được vận hành độc lập. Mạng do nhà cung cấp dịch vụ Internet của bạn vận hành thường không phải là mạng chứa nội dung cho các trang web mà bạn thường truy cập. Thông thường, nội dung và ứng dụng được lưu trữ trong các mạng trung tâm dữ liệu và bạn có thể truy cập nội dung đó từ mạng truy cập. Do đó, nội dung phải đi qua Internet từ trung tâm dữ liệu đến mạng truy cập và cuối cùng đến thiết bị của bạn.

Khi nhà cung cấp nội dung và nhà cung cấp dịch vụ Internet không kết nối trực tiếp với nhau, họ thường phụ thuộc vào mạng trung chuyển để truyền lưu lượng giữa hai bên. Mạng trung chuyển thường tính phí cả nhà cung cấp nội dung lẫn nhà cung cấp nội dung để truyền lưu lượng từ đầu này sang đầu kia. Nếu mạng lưu trữ nội dung và mạng truy cập trao đổi đủ lưu lượng giữa hai bên, họ có thể quyết định kết nối trực tiếp. Một ví dụ phổ biến về kết nối trực tiếp là giữa các nhà cung cấp nội dung lớn và các nhà cung cấp nội dung lớn, như Google hay Netflix. Trong trường hợp này, nhà cung cấp nội dung và nhà cung cấp nội dung phải xây dựng và duy trì cơ sở hạ tầng mạng để tạo điều kiện cho việc kết nối trực tiếp, thường ở nhiều địa điểm.

Các mạng vận chuyển theo truyền thống được gọi là mạng xương sống bởi vì chúng đóng vai trò vận chuyển giao thông giữa hai điểm cuối. Nhiều năm trước, các mạng vận chuyển đã mang lại lợi nhuận khổng lồ vì mọi mạng lưới khác đều dựa vào chúng (và trả tiền cho chúng) để kết nối với phần còn lại của Internet.

Tuy nhiên, thập kỷ vừa qua chứng kiến hai xu hướng. Xu hướng thứ nhất là hợp nhất nội dung trong một số nhà cung cấp nội dung lớn, xuất phát từ sự phát triển của dịch vụ lưu trữ đám mây và mạng truyền tải nội dung lớn. Xu hướng thứ hai là mở rộng phạm vi truy cập của từng mạng ISP: trong khi các ISP truy cập từng có quy mô nhỏ và mang tính khu vực, nhiều ISP truy cập có phạm vi quốc gia (thậm chí quốc tế ), điều này làm tăng phạm vi địa lý kết nối với các mạng khác cũng như cơ sở thuê bao. Khi quy mô (và sức mạnh đàm phán) của mạng truy cập và mạng cung cấp nội dung tiếp tục tăng, các mạng lớn dần ít dựa vào mạng trung chuyển để truyền tải lưu lượng, thay vào đó, kết nối trực tiếp và chỉ dựa vào mạng trung chuyển để dự phòng.

# 1.2.5 Mạng doanh nghiệp

Hầu hết các tổ chức (ví dụ: công ty, trường đại học) có nhiều máy tính.Mỗi nhân viên có thể sử dụng máy tính để thực hiện các nhiệm vụ khác nhau, từ thiết kế sản phẩm đến bảng lương.Trong trường hợp phổ biến, các máy này được kết nối trên một mạng chung, cho phép nhân viên chia sẻ dữ liệu, thông tin và tính toán tài nguyên với nhau.

Chia sẻ tài nguyên giúp các chương trình, thiết bị và đặc biệt là dữ liệu có sẵn cho những người dùng khác trên mạng mà không cần quan tâm đến vị trí vật lý của tài nguyên hoặc người dùng. Một ví dụ phổ biến là có một nhóm nhân viên văn phòng chia sẻ một máy in chung. Nhiều nhân viên không cần máy in riêng và máy in mạng có dung lượng lớn thường rẻ hơn, nhanh hơn và dễ bảo trì hơn một bộ sưu tập lớn các máy in riêng lẻ.

Có lẽ, thậm chí còn quan trọng hơn cả việc chia sẻ tài nguyên vật chất như máy in và hệ thống sao lưu là chia sẻ thông tin. Hầu hết các công ty đều có hồ sơ khách hàng, thông tin sản phẩm, hàng tồn kho, báo cáo tài chính, thông tin thuế và nhiều thông tin trực tuyến khác. Nếu tất cả máy tính của họ đột nhiên bị hỏng, một ngân hàng không thể hoạt động quá năm phút. Một nhà máy sản xuất hiện đại, với dây chuyền lắp ráp được điều khiển bằng máy tính, sẽ không hoạt động quá năm giây. Ngay cả một đại lý du lịch nhỏ hoặc một công ty luật ba người hiện nay cũng phụ thuộc rất nhiều vào mạng máy tính để cho phép nhân viên truy cập thông tin và tài liệu liên quan ngay lập tức.

Đối với các công ty nhỏ hơn, máy tính có thể được đặt trong một văn phòng, thậm chí là một tòa nhà; trong trường hợp của các công ty lớn hơn, máy tính và nhân viên có thể nằm rải rác trên hàng chục văn phòng và nhà máy ở nhiều quốc gia. Tuy nhiên, một nhân viên bán hàng ở New York đôi khi có thể cần truy cập vào cơ sở dữ liệu hàng tồn kho ở Singapore. Các mạng được gọi là VPN (Mạng riêng ảo) kết nối với các nhà cung cấp dịch vụ của VPN.

Nói cách khác, chỉ riêng việc một người dùng cách dữ liệu của anh ta 15.000 km cũng không thể ngăn anh ta sử dụng dữ liệu như thể chúng là dữ liệu cục bộ. Mục tiêu này có thể được tóm tắt bằng cách nói rằng đó là một nỗ lực để chấm dứt "sự chuyên chế của địa lý".

Theo cách đơn giản nhất, chúng ta có thể hình dung hệ thống thông tin của một công ty bao gồm một hoặc nhiều cơ sở dữ liệu với thông tin của công ty và một số nhân viên cần truy cập từ xa. Trong mô hình này, dữ liệu được lưu trữ trên các máy tính mạnh mẽ được gọi là máy chủ. Thông thường, chúng được đặt ở trung tâm và được duy trì bởi một quản trị viên hệ thống. Ngược lại, nhân viên có những máy đơn giản hơn, được gọi là máy khách, trên bàn làm việc của họ, nơi họ truy cập dữ liệu từ xa, ví dụ, để đưa vào bảng tính mà họ đang xây dựng. (Đôi khi, chúng ta sẽ đề cập đến người sử dụng máy khách là "khách hàng", nhưng trong ngữ cảnh, chúng ta nên hiểu rõ liệu chúng ta đang nói đến máy tính hay người sử dụng nó.) Máy khách và máy chủ được kết nối bằng mạng, như được minh hoạ trong Hình 1-1. Lưu ý rằng, chúng ta đã chỉ ra mạng là một hình bầu dục đơn giản, không có chi tiết nào. Chúng ta sẽ sử dụng dạng này khi nói đến mạng theo nghĩa trừu tượng nhất. Khi cần chi tiết hơn, nó sẽ được cung cấp.

Mục tiêu thứ hai của việc thiết lập mạng máy tính doanh nghiệp là phải liên quan đến con người hơn là thông tin hay thậm chí là máy tính. Mạng máy tính có thể cung cấp phương tiện truyền thông mạnh mẽ cho nhân viên. Hầu như mọi công ty có hai hoặc nhiều máy tính đều có thư điện tử (thư điện tử) mà nhân viên thường sử dụng để giao tiếp hàng ngày. Trên thực tế, một câu hỏi phổ biến xung quanh máy làm mát nước là mọi người phải xử lý bao nhiêu thư điện tử, phần lớn là vô nghĩa bởi các ông chủ đã phát hiện ra rằng họ có thể gửi cùng một tin nhắn (thường không có nội dung) cho tất cả cấp dưới của mình chỉ bằng một cú nhấn nút.

Các cuộc gọi giữa các nhân viên có thể được thực hiện bởi mạng máy tính thay vì bởi công ty điện thoại. Công nghệ này được gọi là IP telephony hoặc VoIP (Loa trên IP) khi sử dụng công nghệ Internet. Micro và loa ở mỗi đầu có thể thuộc về điện thoại có hỗ trợ VoIP hoặc máy tính của nhân viên. Các công ty nhận thấy đây là một cách tuyệt vời để tiết kiệm hóa đơn điện thoại.

Một phương thức giao tiếp khác cũng được thực hiện nhờ mạng máy tính. Video có thể được thêm vào âm thanh để nhiều nhân viên ở những nơi xa nhau có thể nhìn và nghe thấy nhau khi họ tổ chức họp. Kỹ thuật này là một công cụ hữu hiệu để loại bỏ chi phí và thời gian trước đây dành cho việc đi lại. Chia sẻ trên máy tính cho phép các nhân viên ở xa nhìn và tương tác với màn hình máy tính đồ hoạ. Điều này giúp hai hoặc nhiều người làm việc xa nhau dễ dàng đọc và viết bảng đen chung hoặc cùng nhau viết báo cáo. Khi một nhân viên thay đổi tài liệu trực tuyến, những người khác có thể thấy sự thay đổi ngay lập tức, thay vì chờ đợi vài ngày để nhận thư. Sự tăng tốc như vậy giúp việc hợp tác giữa các nhóm người ở xa trở nên dễ dàng hơn, điều mà trước đây không thể. Các hình thức phối hợp từ xa đầy tham vọng hơn như y tế từ xa chỉ mới bắt đầu được sử dụng (ví dụ, theo dõi bệnh nhân từ xa) nhưng có thể trở nên quan trọng hơn nhiều. Nó là một phương thức giao tiếp hiệu quả, có thể thực hiện được trong nhiều lĩnh vực.

Đôi khi người ta nói rằng giao thông và vận tải đang có một cuộc đua, và dù chiến thắng nào sẽ làm cho cái còn lại trở nên lỗi thời.

Mục tiêu thứ ba của nhiều công ty là kinh doanh điện tử, đặc biệt là với khách hàng và nhà cung cấp. Các hãng hàng không, hiệu sách và các nhà bán lẻ khác đã phát hiện ra rằng nhiều khách hàng thích sự tiện lợi khi mua sắm tại nhà. Do đó, nhiều công ty cung cấp danh mục hàng hóa và dịch vụ trực tuyến và nhận đơn đặt hàng trực tuyến. Các nhà sản xuất ô tô, máy bay, máy tính,... mua các hệ thống phụ từ nhiều nhà cung cấp và lắp ráp chúng. Sử dụng mạng máy tính, các nhà sản xuất có thể đặt hàng điện tử khi cần. Điều này giúp giảm nhu cầu hàng tồn kho và tăng hiệu quả kinh doanh.

# 1.3 CÔNG NGHỆ MẠNG, TỪ ĐỊA PHƯƠNG ĐẾN TOÀN CẦU

Mạng có thể từ nhỏ và cá nhân đến lớn và toàn cầu. Trong phần này, chúng ta sẽ khám phá các công nghệ mạng khác nhau, chúng triển khai mạng ở các quy mô và quy mô khác nhau.

# 1.3.1 Mạng khu vực cá nhân

PAN (Personal Area Networks) cho phép các thiết bị giao tiếp trong phạm vi của một người. Một ví dụ phổ biến là mạng không dây kết nối máy tính với các thiết bị ngoại vi của nó. Các ví dụ khác bao gồm mạng kết nối tai nghe không dây và đồng hồ của bạn với điện thoại thông minh. Nó cũng thường được sử dụng để kết nối tai nghe với điện thoại di động mà không cần dây, và nó có thể cho phép trình phát nhạc kỹ thuật số của bạn kết nối với xe hơi của bạn chỉ được đưa vào phạm vi.

Hầu hết các máy tính đều có màn hình, bàn phím, chuột và máy in được gắn kèm. Nếu không sử dụng mạng không dây, việc kết nối này phải được thực hiện bằng cáp. Nhiều người dùng mới gặp khó khăn trong việc tìm đúng cáp và cắm chúng vào đúng lỗ nhỏ (mặc dù chúng thường có hình dạng và mã màu) đến nỗi hầu hết các nhà cung cấp máy tính đều đưa ra tùy chọn gửi kỹ thuật viên đến nhà người dùng để thực hiện. Để giúp đỡ những người dùng này, một số công ty đã cùng nhau thiết kế một mạng không dây tầm ngắn gọi là Bluetooth để kết nối các thành phần này mà không cần dây. Ý tưởng là nếu thiết bị của bạn có Bluetooth, thì bạn không cần phải xử lý cáp. Bạn chỉ cần đặt chúng xuống, bật chúng lên và họ bắt đầu giao tiếp. Đối với nhiều người, sự dễ dàng vận hành này là một lợi thế lớn.

Ở dạng đơn giản nhất, mạng Bluetooth sử dụng mô hình chủ-tớ như trong Hình 1-6. Đơn vị hệ thống (máy tính) thường là chủ, nói chuyện với chuột hoặc bàn phím như nô lệ. Chủ sẽ cho nô lệ biết địa chỉ cần sử dụng, khi nào họ có thể truyền, truyền trong bao lâu, tần số nào họ có thể sử dụng, v. v. Chúng ta sẽ thảo luận chi tiết hơn về Bluetooth trong Chương 4.

Mạng PAN cũng có thể được xây dựng với nhiều công nghệ khác nhau để giao tiếp trong phạm vi ngắn, như chúng ta sẽ thảo luận trong Chương 4.

![](images/21117acce8e1c260d4bbbc0c76606b5c12dfbcc489534b74cb946b10ac9b0e58.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Minh hoạ của một thiết lập máy tính để bàn với màn hình, bàn phím, chuột và máy in (không có văn bản hoặc ký hiệu)
</details>

Hình 1-6. Cấu hình Bluetooth PAN.

# 1.3.2 Mạng cục bộ

Mạng LAN (Local Area Network - Mạng cục bộ) là một mạng riêng hoạt động trong và gần một toà nhà như nhà ở, văn phòng hoặc nhà máy.Mạng LAN được sử dụng rộng rãi để kết nối máy tính cá nhân và thiết bị điện tử tiêu dùng để chia sẻ tài nguyên (ví dụ: máy in) và trao đổi thông tin.

Mạng LAN không dây ngày càng phổ biến. Ban đầu, chúng được sử dụng rộng rãi trong các gia đình, các tòa nhà văn phòng cũ, căng tin và những nơi mà việc lắp đặt cáp tốn kém. Trong các hệ thống này, mỗi máy tính đều có modem vô tuyến và ăng ten để liên lạc với các máy tính khác. Trong hầu hết các trường hợp, mỗi máy tính nói chuyện với một thiết bị gọi là AP (Access Point ), router không dây hoặc trạm gốc, như trong Hình 1-7 (a ). Thiết bị này truyền dữ liệu giữa các máy tính không dây và giữa chúng với Internet. Trở thành AP cũng giống như trở thành một đứa trẻ nổi tiếng ở trường vì mọi người đều muốn nói chuyện với bạn. Một kịch bản phổ biến khác đòi hỏi các thiết bị gần đó chuyển tiếp dữ liệu cho nhau trong một cấu hình mạng lưới. Trong một số trường hợp, các thiết bị chuyển tiếp là các nút giống như các điểm cuối; tuy nhiên, thông thường hơn, mạng lưới sẽ bao gồm một tập hợp các nút riêng biệt có trách nhiệm chuyển tiếp lưu lượng. Thiết lập mạng lưới rất phổ biến trong việc phát triển các khu vực, nơi triển khai kết nối qua một khu vực có thể cồng kềnh hoặc tốn kém. Chúng cũng ngày càng trở nên phổ biến đối với mạng gia đình, đặc biệt là trong các ngôi nhà lớn.

Có một tiêu chuẩn phổ biến cho mạng LAN không dây được gọi là IEEE 802.11, thường được gọi là WiFi. Nó chạy ở tốc độ từ 11 Mbps (802.11b) đến 7 Gbps (802.11ad ). Xin lưu ý rằng trong cuốn sách này chúng ta sẽ tuân theo truyền thống và đo tốc độ đường truyền theo megabits/giây, trong đó 1 Mbps là 1.000.000 bit/giây, và gigabits/giây, trong đó 1 Gbps là 1.000.000.000 bit/giây. Sức mạnh của 2 chỉ được dùng để lưu trữ, trong đó 1 MB bộ nhớ là

/$2^{20}$
/
hoặc 1.048.576 byte. Chúng ta sẽ thảo luận về 802.11 trong Chương 4.

![](images/d40866fa0b59f21fb025025084d647426ca485c3234f937cb1750cb7c8f731f3.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Điểm truy cập"] --> B["Tới mạng có dây"]
B --> C["Máy tính xách tay 1"]
B --> D["Máy tính xách tay 2"]
B --> E["Laptop 3"]
B --> F["Laptop 4"]
```
</details>

![](images/c92872891c69fec0ecc28694e18a5008e437954dafc437a2c61c7b836199029b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ethernet switch"] --> B["Ports"]
A --> C["Đến phần còn lại của mạng"]
A --> D["Máy tính 1"]
A --> E["Máy tính 2"]
A --> F["Máy tính 3"]
```
</details>

Hình 1-7. Mạng LAN không dây và có dây. (a) 802.11. (b) Ethernet có chuyển mạch.

Mạng LAN có dây sử dụng nhiều công nghệ truyền tải khác nhau; các chế độ truyền tải vật lý phổ biến là cáp đồng, cáp đồng trục và cáp quang. Các mạng LAN có kích thước giới hạn, có nghĩa là thời gian truyền tải trong trường hợp xấu nhất sẽ bị giới hạn và được biết trước. Biết được các giới hạn này sẽ giúp ích cho việc thiết kế giao thức mạng. Thông thường, mạng LAN có dây có thể chạy ở tốc độ từ 100 Mbps đến 40 Gbps. Chúng cũng có độ trễ thấp (không bao giờ quá 10 mil

Nhiều mạng LAN có dây bao gồm các liên kết có dây điểm-điểm. IEEE 802.3, thường được gọi là Ethernet, cho đến nay là loại mạng LAN có dây phổ biến nhất. Hình 1-7 (b) cho thấy một ví dụ về cấu trúc liên kết Ethernet chuyển mạch. Mỗi máy tính nói giao thức Ethernet và kết nối với một thiết bị gọi là bộ chuyển mạch có liên kết điểm-điểm. Công việc của bộ chuyển mạch là chuyển tiếp các gói tin giữa các máy tính được gắn vào nó, dùng địa chỉ trong mỗi gói tin để

Một bộ chuyển mạch có nhiều cổng, mỗi cổng có thể kết nối với một thiết bị khác, chẳng hạn như máy tính hoặc thậm chí một bộ chuyển mạch khác. Để xây dựng mạng LAN lớn hơn, các bộ chuyển mạch có thể được cắm vào nhau bằng cổng của chúng. Điều gì xảy ra nếu bạn cắm chúng lại với nhau trong một vòng lặp? Mạng sẽ vẫn hoạt động? May mắn thay, ai đó đã nghĩ ra trường hợp này, và bây giờ tất cả các bộ chuyển mạch trên thế giới đều sử dụng thuật toán chống lặp của cô ấy (Perlman, 1985 ). Giao thức là công việc để sắp xếp các đường dẫn gói tin nên đi theo để an toàn đến máy tính dự định. Chúng ta sẽ xem cách thức này hoạt động trong Chương 4.

Cũng có thể chia một mạng LAN vật lý lớn thành hai mạng LAN logic nhỏ hơn. Bạn có thể tự hỏi tại sao điều này lại hữu ích. Đôi khi, cách bố trí các thiết bị mạng không phù hợp với cấu trúc của tổ chức. Ví dụ, các phòng kỹ thuật và tài chính của một công ty có thể có các máy tính trên cùng một mạng LAN vật lý vì chúng nằm cùng một phía của tòa nhà, nhưng việc quản lý hệ thống sẽ dễ dàng hơn nếu phòng kỹ thuật và tài chính có cấu trúc logic riêng.

VLAN (LAN ảo) là mạng riêng. Trong thiết kế này, mỗi cổng được gắn thẻ với một "màu sắc", ví dụ màu xanh lá cây cho kỹ thuật và màu đỏ cho tài chính. Việc chuyển tiếp sau đó chuyển tiếp các gói tin để các máy tính gắn vào các cổng màu xanh lá được tách ra khỏi các máy tính gắn vào các cổng màu đỏ. Chẳng hạn, phát các gói tin được gửi trên một cổng màu đỏ sẽ không nhận được trên một cổng màu xanh lá cây, như thể có hai LAN vật lý riêng biệt. Chúng tôi sẽ bao quát các VLAN ở cuối Chương 4.

Ngoài ra còn có các topo LAN có dây khác. Trên thực tế, Ethernet chuyển mạch là một phiên bản hiện đại của thiết kế Ethernet nguyên thủy, phát tất cả các gói tin qua một sợi cáp tuyến tính duy nhất. Cùng một lúc, một máy có thể truyền thành công, và một cơ chế phân tán được sử dụng để giải quyết xung đột. Nó sử dụng một thuật toán đơn giản: máy tính có thể truyền bất cứ khi nào sợi cáp không hoạt động. Nếu hai hoặc nhiều gói tin va chạm, mỗi máy tính chỉ chờ một thời gian ngẫu nhiên và thử sau. Chúng tôi sẽ gọi phiên bản Ethernet cổ điển đó để làm rõ, và chắc chắn bạn sẽ biết về nó trong Chương 4.

Cả hai mạng LAN phát sóng không dây và có dây đều có thể phân bổ tài nguyên tĩnh hoặc động.Một phân bổ tĩnh điển hình sẽ là phân chia thời gian thành các khoảng thời gian riêng biệt và sử dụng thuật toán round-robin, cho phép mỗi máy phát sóng chỉ khi khoảng thời gian của nó xuất hiện.Phân bổ tĩnh lãng phí dung lượng kênh khi một máy không có gì để truyền hoặc nhận trong khoảng thời gian được phân bổ, vì vậy hầu hết các hệ thống cố gắng phân bổ kênh động (tức là theo yêu cầu).

Các phương pháp phân bổ động cho một kênh thông dụng có thể tập trung hoặc phi tập trung. Trong phương pháp phân bổ kênh tập trung, có một thực thể duy nhất, ví dụ như trạm cơ sở trong mạng di động, xác định ai sẽ đi tiếp. Nó có thể làm điều đó bằng cách chấp nhận nhiều gói tin và ưu tiên chúng theo một số thuật toán nội bộ. Trong phương pháp phân bổ kênh phi tập trung, không có thực thể trung tâm; mỗi máy phải tự quyết định có nên truyền hay không. Bạn có thể nghĩ rằng cách tiếp cận này sẽ dẫn đến sự hỗn loạn, nhưng sau đó chúng ta sẽ nghiên cứu nhiều thuật toán được thiết kế để mang lại trật tự từ sự hỗn loạn tiềm tàng-tất nhiên, với điều kiện là tất cả các máy đều tuân theo các quy tắc.

# 1.3.3 Mạng gia đình

Cần chú ý cụ thể đến mạng LAN tại nhà, hoặc mạng tại nhà.Mạng tại nhà là một loại mạng LAN; chúng có thể có một loạt các thiết bị kết nối Internet rộng lớn, đa dạng và phải đặc biệt dễ quản lý, đáng tin cậy và an toàn, đặc biệt là trong tay người dùng không có kỹ thuật.

Nhiều năm trước, mạng gia đình có lẽ chỉ bao gồm một vài máy tính xách tay chạy mạng LAN không dây. Ngày nay, mạng gia đình có thể bao gồm các thiết bị như điện thoại thông minh, máy in không dây, điều hòa nhiệt độ, báo động trộm, máy phát hiện khói, bóng đèn, máy ảnh, TV, dàn âm thanh nổi, loa thông minh, tủ lạnh, v. v... Sự phát triển nhanh chóng của các thiết bị kết nối Internet và thiết bị điện tử tiêu dùng, thường được gọi là Internet vạn vật, giúp kết nối bất kỳ thiết bị điện tử nào với nhau.

Các thiết bị (bao gồm nhiều loại cảm biến) kết nối với Internet. Quy mô lớn và sự đa dạng của các thiết bị kết nối Internet này đặt ra những thách thức mới cho việc thiết kế, quản lý và đảm bảo an toàn mạng lưới gia đình. Giám sát từ xa ngôi nhà đang ngày càng trở nên phổ biến, với các ứng dụng từ giám sát an ninh đến bảo trì đến tuổi già tại chỗ, vì nhiều trẻ em trưởng thành sẵn sàng chi một số tiền để giúp cha mẹ già của chúng sống an toàn trong chính ngôi nhà của họ.

Mặc dù mạng gia đình chỉ là một mạng LAN khác, nhưng trên thực tế, nó có nhiều đặc tính khác với các mạng LAN khác, vì nhiều lý do. Đầu tiên, thiết bị mà mọi người kết nối với mạng gia đình cần dễ cài đặt và bảo trì. Các bộ định tuyến không dây có thời điểm thường được trả lại cửa hàng vì mọi người mua chúng với kỳ vọng có một mạng không dây hoạt động "ngoài máy tính ", nhưng thay vào đó, họ phải đối mặt với viễn cảnh nhiều cuộc gọi hỗ trợ kỹ thuật. Các thiết bị cần phải dễ sử dụng và

Thứ hai, an ninh và độ tin cậy có lợi thế hơn vì sự bất an của các thiết bị có thể đưa ra những mối đe dọa trực tiếp đến sức khỏe và an toàn của người tiêu dùng. Mất một vài tập tin do virus email là một chuyện; để kẻ trộm gỡ bỏ hệ thống bảo mật khỏi điện thoại của mình và cướp phá nhà cửa là một chuyện hoàn toàn khác. Vài năm qua đã chứng kiến vô số ví dụ về sự bất an hoặc trục trặc của các thiết bị IoT, dẫn đến mọi thứ từ các đường ống đóng băng đến điều khiển từ xa các thiết bị thông qua các kịch bản của bên thứ ba độc hại. Việc thiếu an ninh nghiêm trọng trên nhiều thiết bị này đã khiến cho kẻ nghe trộm có thể quan sát chi tiết về hoạt động của người dùng trong nhà; ngay cả khi nội dung của giao tiếp được mã hóa, chỉ cần biết loại thiết bị đang giao tiếp và khối lượng và thời gian lưu lượng truy cập có thể tiết lộ rất nhiều về hành vi của người dùng riêng tư.

Thứ ba, mạng gia đình phát triển một cách hữu cơ, khi mọi người mua nhiều thiết bị điện tử tiêu dùng khác nhau và kết nối chúng với mạng. Kết quả là, trái ngược với mạng LAN doanh nghiệp đồng nhất hơn, tập hợp các công nghệ kết nối với mạng gia đình có thể đa dạng hơn nhiều. Tuy nhiên, bất chấp sự đa dạng này, mọi người mong đợi các thiết bị này có thể tương tác (ví dụ, họ muốn sử dụng trợ lý thoại do một nhà cung cấp sản xuất để điều khiển đèn từ nhà cung cấp khác).

Cuối cùng, biên lợi nhuận trong điện tử tiêu dùng rất nhỏ, nhiều thiết bị phải rẻ nhất có thể. Khi phải lựa chọn mua khung ảnh số kết nối Internet nào, nhiều người dùng có thể chọn cái rẻ hơn. Áp lực giảm chi phí thiết bị khiến việc đạt được mục tiêu trên càng khó khăn hơn. An ninh, độ tin cậy và khả năng tương tác cuối cùng đều tốn tiền. Trong một số trường hợp, nhà sản xuất hoặc người tiêu dùng có thể cần động lực mạnh mẽ để sản xuất và tuân theo các tiêu chuẩn đã được công nhận.

Mạng gia đình thường hoạt động qua mạng không dây. Sự thuận tiện và chi phí tạo thuận lợi cho mạng không dây vì không có đường dây để nối, hoặc tệ hơn, lắp thêm. Khi các thiết bị kết nối Internet ngày càng phổ biến, sẽ càng bất tiện hơn khi bỏ cổng mạng có dây ở khắp mọi nơi trong nhà, nơi có ổ cắm điện. Mạng không dây thuận tiện hơn và tiết kiệm chi phí hơn. Tuy nhiên, sự phụ thuộc vào mạng không dây trong nhà lại đặt ra những thách thức về hiệu suất và bảo mật. Đầu tiên, khi người dùng trao đổi lưu lượng truy cập trên mạng gia

Thứ hai, sóng vô tuyến không dây có thể truyền qua tường (trong băng tần 2.4 GHz phổ biến, nhưng ít hơn ở tần số 5 GHz ). Mặc dù an ninh không dây đã được cải thiện đáng kể trong thập kỷ qua, nó vẫn phải chịu nhiều cuộc tấn công cho phép nghe trộm, và một số khía cạnh của lưu lượng truy cập, chẳng hạn như địa chỉ phần cứng thiết bị và lưu lượng truy cập, vẫn không được mã hoá. Trong Chương 8, chúng tôi sẽ nghiên cứu cách mã hoá có thể được sử dụng để cung cấp bảo mật, nhưng nói dễ hơn làm với người dùng thiếu kinh nghiệm.

Mạng lưới điện cũng có thể cho phép các thiết bị cắm vào ổ cắm phát thông tin khắp nhà. Dù sao bạn cũng phải cắm TV vào, và bằng cách này nó có thể kết nối Internet cùng một lúc. Những mạng lưới này mang cả tín hiệu điện và dữ liệu cùng một lúc; một phần của giải pháp là chạy hai chức năng này trên các băng tần khác nhau.

# 1.3.4 Mạng khu vực đô thị

Mạng MAN (Metropolitan Area Network) bao phủ một thành phố. Ví dụ nổi tiếng nhất về mạng MAN là mạng truyền hình cáp. Những hệ thống này phát triển từ các hệ thống ăng ten cộng đồng trước đó được sử dụng ở những khu vực có khả năng thu truyền hình qua không trung kém. Trong những hệ thống ban đầu đó, một ăng ten lớn được đặt trên đỉnh một ngọn đồi gần đó và tín hiệu sau đó được truyền đến nhà thuê bao.

Ban đầu, các mạng lưới này được thiết kế đặc biệt cho từng địa phương. Sau đó, các công ty bắt đầu tham gia kinh doanh, ký hợp đồng với chính quyền địa phương để nối mạng toàn bộ thành phố. Bước tiếp theo là lập trình truyền hình và thậm chí là toàn bộ các kênh được thiết kế riêng cho truyền hình cáp. Thông thường, các kênh này được chuyên môn hóa cao, chẳng hạn như tin tức, thể thao, nấu ăn, làm vườn, v. v... Nhưng từ khi ra đời cho đến cuối những năm 1990, chúng chỉ được thiết kế để thu truyền hình.

Khi Internet bắt đầu thu hút lượng khán giả lớn, các nhà khai thác mạng truyền hình cáp bắt đầu nhận ra rằng với một số thay đổi trong hệ thống, họ có thể cung cấp dịch vụ Internet hai chiều ở những phần không sử dụng. Vào thời điểm đó, hệ thống truyền hình cáp bắt đầu biến đổi từ một cách đơn giản để phân phối truyền hình đến mạng lưới khu vực đô thị. Theo ước tính đầu tiên, một MAN có thể trông giống như hệ thống được trình bày trong Hình 1-8. Trong hình này, chúng ta thấy cả tín hiệu truyền hình và Internet được đưa vào đầu cáp tập trung (hoặc kết thúc cáp modem).

Chúng ta sẽ quay lại chủ đề này chi tiết hơn trong Chương 2.

![](images/a13d8a31f4ed7bcd13a959b50ac9a14a27ec116cce72979a68809e00cbdcfc42.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ăng-ten"] --> B["Đầu cuối"]
B --> C["Internet"]
B --> D["Hộp nối"]
D --> E["Nhà 1"]
D --> F["Nhà 2"]
D --> G["Nhà 3"]
D --> H["Nhà 4"]
D --> I["Nhà 5"]
D --> J["Nhà 6"]
D --> K["Nhà 7"]
D --> L["Nhà 8"]
D --> M["Nhà 9"]
D --> N["Nhà 10"]
```
</details>

Hình 1-8. Mạng lưới truyền hình cáp tại khu vực đô thị

Truyền hình cáp không phải là MAN duy nhất. Những phát triển gần đây trong việc truy cập Internet không dây tốc độ cao đã dẫn đến một MAN khác, đã được tiêu chuẩn hóa là IEEE 802.16 và được biết đến phổ biến là WiMAX. Tuy nhiên, nó dường như không được ưa chuộng. Các công nghệ không dây khác, LTE (Tiến hóa dài hạn) và 5G, cũng sẽ được đề cập ở đó.

# 1.3.5 Mạng diện rộng

Mạng WAN (Wide Area Network) trải dài trên một khu vực địa lý rộng lớn, thường là một quốc gia, một lục địa hoặc thậm chí nhiều lục địa.Mạng WAN có thể phục vụ một tổ chức tư nhân, như trong trường hợp của một WAN doanh nghiệp, hoặc nó có thể là một dịch vụ thương mại cung cấp, như trong trường hợp của một mạng vận chuyển.

Chúng ta sẽ bắt đầu thảo luận với mạng WAN có dây, lấy ví dụ về một công ty có văn phòng chi nhánh ở các thành phố khác nhau. Mạng WAN trong Hình 1-9 kết nối các văn phòng ở Perth, Melbourne và Brisbane. Mỗi văn phòng này đều có máy tính chạy các chương trình người dùng (ứng dụng ). Chúng ta sẽ theo cách sử dụng thông thường và gọi các máy chủ này là máy chủ. Phần còn lại của mạng kết nối các máy chủ này sau đó được gọi là mạng con giao tiếp, hay gọi tắt là mạng con. Mạng con mang tin nhắn từ máy chủ này sang máy chủ khác, giống như hệ thống điện thoại mang từ ngữ (thực sự chỉ là âm thanh) từ loa sang loa.

Trong hầu hết các WAN, mạng con bao gồm hai thành phần riêng biệt: đường truyền và các phần tử chuyển mạch.Đường truyền chuyển bit giữa các máy.

![](images/06c0e93b5cbbd96a64169fa3f4b872434ef1c0ef9e18b0efe9e67ce49f1e1049.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Perth["Perth"] -->|Bộ định tuyến| Trung tâm["Đường trung tâm"]
Melbourne["Melbourne"] -->|Subnet| Brisbane["Brisbane"]
Brisbane -->|Đường truyền| Mạng con
Mạng con -->|Đường truyền| Perth
Perth -->|Mạng con| Melbourne
Melbourne -->|Mạng con| Brisbane
Melbourne -->|Mạng con| Perth
```
</details>

Hình 1-9. Mạng WAN kết nối ba văn phòng chi nhánh tại Úc.

Chúng có thể được làm bằng dây đồng, cáp đồng trục, sợi quang hoặc liên kết vô tuyến. Hầu hết các tổ chức không có đường truyền dẫn, vì vậy họ sử dụng đường truyền từ một công ty viễn thông. Bộ chuyển mạch, hay bộ chuyển mạch, là thiết bị chuyên dụng kết nối hai hoặc nhiều đường truyền. Khi dữ liệu đến một đường truyền đến, bộ chuyển mạch phải chọn một đường truyền đi để chuyển tiếp chúng. Những máy tính chuyển mạch này đã được gọi bằng nhiều tên khác nhau trong quá khứ; tên bộ định tuyến hiện được sử dụng phổ biến nhất. Thật không may, một số người phát âm nó là "bộ chuyển mạch" trong khi những người khác lại vần với "bộ chuyển mạch." Xác định cách phát âm chính xác sẽ được xem như một bài tập cho người đọc. (Lưu ý: câu trả lời chính xác có thể phụ thuộc vào nơi bạn sống).

Trong hầu hết mạng WAN, mạng chứa nhiều đường truyền, mỗi đường truyền kết nối một cặp bộ định tuyến. Hai bộ định tuyến không dùng chung đường truyền phải làm như vậy qua các bộ định tuyến khác. Có thể có nhiều đường dẫn trong mạng kết nối hai bộ định tuyến này. Cách mạng quyết định đường dẫn nào nên dùng gọi là thuật toán định tuyến. Cách mỗi bộ định tuyến quyết định nơi gửi gói tin tiếp theo được gọi là thuật toán chuyển tiếp. Chúng ta sẽ nghiên cứu chi tiết một số trong cả hai loại trong Chương 5.

Ở đây, chúng ta sẽ bàn về thuật ngữ " mạng con ". Ban đầu, ý nghĩa duy nhất của nó là tập hợp các bộ định tuyến và đường truyền thông tin chuyển các gói tin từ máy chủ nguồn đến máy chủ đích. Độc giả nên biết rằng thuật ngữ này đã có một ý nghĩa thứ hai, gần đây hơn, kết hợp với địa chỉ mạng.

Chúng ta sẽ thảo luận ý nghĩa đó trong Chương 5 và bám sát ý nghĩa ban đầu (một tập hợp các đường và tuyến đường) cho đến lúc đó.

Mạng WAN như chúng ta đã mô tả trông giống như một mạng LAN có dây lớn, nhưng có một số khác biệt quan trọng vượt ra ngoài phạm vi các đường dây dài. Thông thường trong một mạng WAN, các máy chủ và mạng con được sở hữu và điều hành bởi những người khác nhau. Trong ví dụ của chúng ta, các nhân viên có thể chịu trách nhiệm về máy tính của riêng họ, trong khi bộ phận IT của công ty chịu trách nhiệm về phần còn lại của mạng. Chúng ta sẽ thấy ranh giới rõ ràng hơn trong các ví dụ tiếp theo, trong đó nhà cung cấp mạng hoặc công ty điện thoại vận hành mạng con. Việc tách biệt các khía cạnh truyền thông thuần túy của mạng (net con) khỏi các khía cạnh ứng dụng (máy chủ) sẽ đơn giản hóa rất nhiều thiết kế mạng tổng thể.

Điểm khác biệt thứ hai là các bộ định tuyến thường kết nối các loại công nghệ mạng khác nhau. Ví dụ, các mạng bên trong văn phòng có thể được chuyển đổi Ethernet, trong khi các đường truyền đường dài có thể là các liên kết SONET (chúng ta sẽ đề cập ở Chương 2 ). Một số thiết bị cần phải kết nối với chúng. Bạn đọc tinh tường sẽ nhận thấy điều này vượt ra ngoài định nghĩa của chúng ta về mạng. Điều này có nghĩa là nhiều WAN trên thực tế sẽ là các mạng internet, hoặc các mạng tổng hợp bao gồm nhiều hơn một mạng. Chúng ta sẽ nói thêm về các mạng internet trong phần tiếp theo.

Một sự khác biệt cuối cùng là những gì được kết nối với mạng con. Điều này có thể là các máy tính riêng lẻ, như trường hợp kết nối với mạng LAN, hoặc nó có thể là toàn bộ mạng LAN. Đây là cách các mạng lớn hơn được xây dựng từ các mạng nhỏ hơn. Đối với mạng con, nó làm công việc tương tự.

# Mạng riêng ảo và SD-WAN

Thay vì thuê đường truyền chuyên dụng, một tổ chức có thể dựa vào kết nối Internet để kết nối văn phòng. Điều này cho phép kết nối giữa các văn phòng dưới dạng các liên kết ảo sử dụng dung lượng cơ bản của Internet. Như đã đề cập trước đó, cách sắp xếp này được gọi là mạng riêng ảo. Trái ngược với mạng có các liên kết vật lý chuyên dụng, VPN có lợi thế ảo hóa, nghĩa là nó cho phép tái sử dụng tài nguyên linh hoạt (kết nối Internet ). VPN cũng có nhược điểm ảo hóa, đó là thiếu kiểm soát tài nguyên cơ bản. Với đường truyền

Các loại WAN khác sử dụng nhiều công nghệ không dây. Trong các hệ thống vệ tinh, mỗi máy tính trên mặt đất có một ăng-ten mà qua đó nó có thể trao đổi dữ liệu với vệ tinh trên quỹ đạo. Tất cả các máy tính đều có thể nghe thấy đầu ra từ vệ tinh, và trong một số trường hợp, chúng cũng có thể nghe thấy sự truyền đi lên của chúng.

![](images/1b109a6782b8b29bab4e44c7c993c526e3e8a2589c455152f73e8658afdb0dd4.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Perth"] --> B["Liên kết qua internet"]
C["Brisbane"] --> B
D["Melbourne"] --> B
B --> E["Internet"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#ccf,đột quỵ:#333
kiểu D điền:#cfc,đột quỵ:#333
kiểu E điền:#ffc,đột quỵ:#333
```
</details>

Hình 1-10. WAN sử dụng mạng riêng ảo.

Mạng lưới vệ tinh vốn đã được phát sóng và hữu ích nhất khi việc phát sóng là quan trọng hoặc không có cơ sở hạ tầng trên mặt đất (nghĩa là: các công ty dầu mỏ đang khám phá trong một sa mạc bị cô lập).

Mạng điện thoại di động là một ví dụ khác của mạng WAN sử dụng công nghệ không dây. Hệ thống này đã trải qua năm thế hệ. Thế hệ đầu tiên là analog và chỉ dành cho giọng nói. Thế hệ thứ hai là kỹ thuật số và chỉ dành cho giọng nói. Thế hệ thứ ba là kỹ thuật số và dành cho cả giọng nói và dữ liệu. Thế hệ thứ tư hoàn toàn là kỹ thuật số, ngay cả đối với giọng nói. Thế hệ thứ năm cũng hoàn toàn là kỹ thuật số và nhanh hơn nhiều so với thế hệ thứ tư, với độ trễ thấp hơn.

Mỗi trạm cơ sở di động bao phủ một khoảng cách lớn hơn nhiều so với mạng LAN không dây, với phạm vi đo bằng km thay vì hàng chục mét. Các trạm cơ sở được kết nối với nhau bởi một mạng trục chính thường có dây. Tốc độ dữ liệu của mạng di động thường ở mức 100 Mbps, nhỏ hơn nhiều so với mạng LAN không dây có thể lên tới 7 Gbps. Chúng ta sẽ có rất nhiều điều để nói về những mạng này trong chương 2.

Gần đây, các tổ chức phân bố trên các khu vực địa lý và cần kết nối các trang web đang thiết kế và triển khai cái gọi là WAN xác định bằng phần mềm hoặc SD-WAN, sử dụng các công nghệ bổ sung khác nhau để kết nối các trang web rời rạc nhưng cung cấp một SLA (Thoả thuận cấp dịch vụ) duy nhất trên mạng. Ví dụ: một mạng có thể sử dụng kết hợp các đường dây thuê riêng đắt tiền hơn để kết nối nhiều địa điểm từ xa và bổ sung,

![](images/aff2670014d5c2fd6e613c829a45a20e56a0ae7bd30dcb9f6773ac76d004070c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Perth["Perth"] -->|Mạng lưới khách hàng| ISP["Mạng ISP"]
Perth -->|Đường truyền| Melbourne["Melbourne"]
Melbourne -->|Brisbane| Brisbane["Brisbane"]
Brisbane -->|Đường truyền| Melbourne
Melbourne -->|Đường dây truyền tải| Perth
Perth -->|Đường truyền| Melbourne
Melbourne -->|Đường dây truyền tải| Brisbane
Brisbane -->|Đường truyền| Perth
```
</details>

Hình 1-11. WAN sử dụng mạng ISP.

Kết nối Internet hàng hóa ít tốn kém hơn để kết nối các địa điểm này. Logic được viết trong phần mềm lập trình lại các yếu tố chuyển mạch trong thời gian thực để tối ưu hóa mạng cho cả chi phí và hiệu suất. SD-WAN là một ví dụ về SDN (Mạng xác định phần mềm), một công nghệ đã có đà trong thập kỷ qua và thường mô tả kiến trúc mạng kiểm soát mạng bằng cách kết hợp các công tắc có thể lập trình được với logic điều khiển được triển khai như một chương trình phần mềm riêng biệt.

# 1.3.6 Internetwork

Trên thế giới có rất nhiều mạng và chúng sử dụng các công nghệ phần cứng và phần mềm khác nhau. Những người kết nối với một mạng thường muốn giao tiếp với những người gắn liền với một mạng khác. Để đạt được mong muốn này đòi hỏi phải kết nối các mạng khác nhau và thường không tương thích với nhau. Một tập hợp các mạng kết nối với nhau được gọi là mạng internet. Chúng tôi sẽ sử dụng những thuật ngữ này theo nghĩa chung, trái ngược với Internet toàn cầu (một Internet cụ thể) mà chúng tôi luôn tận dụng. Internet kết nối các nhà cung cấp nội dung, các mạng truy cập, mạng doanh nghiệp, mạng gia đình và nhiều mạng khác với nhau. Chúng ta sẽ xem xét Internet rất chi tiết trong phần sau của cuốn sách này.

Một mạng bao gồm sự kết hợp của một mạng con và các máy chủ của nó. Tuy nhiên, từ "mạng lưới" cũng thường được sử dụng theo nghĩa lỏng lẻo (và gây nhầm lẫn ). Một mạng con có thể được mô tả như một mạng, như trong trường hợp của "mạng ISP" của Hình 1-11.

Mạng internet cũng có thể được mô tả như một mạng, như trong trường hợp của WAN trong Hình 1-9. Chúng ta sẽ theo thực tế tương tự, và nếu chúng ta đang phân biệt một mạng với các cách sắp xếp khác, chúng ta sẽ tuân theo định nghĩa ban đầu của chúng ta về một tập hợp các máy tính được kết nối với nhau bởi một công nghệ duy nhất.

Mạng internet đòi hỏi phải kết nối các mạng riêng biệt, độc lập. Theo quan điểm của chúng tôi, kết nối một mạng LAN với một mạng WAN hoặc kết nối hai mạng LAN là cách thông thường để tạo thành mạng internet, nhưng có rất ít sự đồng thuận về thuật ngữ trong lĩnh vực này. Nói chung, nếu hai hoặc nhiều mạng độc lập trả tiền để kết nối, hoặc nếu hai hoặc nhiều mạng sử dụng công nghệ cơ bản khác nhau (ví dụ, sóng phát thanh so với điểm-đối-điểm và có dây so với không dây), có lẽ chúng

Thiết bị kết nối hai hay nhiều mạng và cung cấp dịch thuật cần thiết, cả về phần cứng lẫn phần mềm, là một cổng. Cổng được phân biệt bởi lớp mà chúng hoạt động trong hệ thống phân cấp giao thức. Chúng ta sẽ nói nhiều hơn về các lớp và phân cấp giao thức trong phần tiếp theo, nhưng lúc này hãy tưởng tượng rằng các lớp cao hơn gắn với các ứng dụng hơn, chẳng hạn như Web, và các lớp thấp hơn gắn với các liên kết truyền tải hơn, chẳng hạn như Ethernet. Vì lợi ích của việc tạo lập mạng internet là kết nối máy tính qua các mạng, chúng ta không muốn sử dụng một cổng ở mức quá thấp, nếu không chúng ta sẽ không thể kết nối giữa các loại mạng khác nhau. Chúng ta cũng không muốn sử dụng một cổng ở mức quá cao, nếu không kết nối sẽ chỉ hoạt động với các ứng dụng cụ thể. Mức ở giữa " vừa phải " thường được gọi là lớp mạng, và bộ định tuyến là một cổng chuyển các gói tin ở lớp mạng. Nói chung, một mạng internet sẽ được kết nối bằng các cổng ở lớp mạng, hay bộ định tuyến; tuy nhiên, ngay cả một mạng lớn cũng thường chứa nhiều bộ định tuyến.

# 1.4 VÍ DỤ VỀ MẠNG

Chủ đề mạng máy tính bao gồm nhiều loại mạng khác nhau, lớn và nhỏ, nổi tiếng và ít nổi tiếng. Chúng có mục tiêu, quy mô và công nghệ khác nhau. Trong các phần sau, chúng ta sẽ xem xét một số ví dụ để có ý tưởng về sự đa dạng trong lĩnh vực mạng máy tính.

Chúng ta sẽ bắt đầu với Internet, có lẽ là "mạng lưới" nổi tiếng nhất, và xem xét lịch sử, sự phát triển và công nghệ của nó. Sau đó, chúng ta sẽ xem xét mạng điện thoại di động. Về mặt kỹ thuật, nó khá khác với Internet. Tiếp theo, chúng ta sẽ giới thiệu IEEE 802.11, tiêu chuẩn thống trị cho mạng LAN không dây.

# 1.4.1 Internet

Internet là một tập hợp rộng lớn các mạng khác nhau sử dụng một số giao thức chung nhất định và cung cấp một số dịch vụ chung nhất định. Nó là một hệ thống khác thường ở chỗ nó không được lên kế hoạch bởi bất kỳ tổ chức nào và nó không được kiểm soát bởi bất kỳ tổ chức nào.

Để hiểu rõ hơn về Internet, chúng ta hãy bắt đầu từ đầu và xem nó đã phát triển như thế nào và tại sao. Để tìm hiểu lịch sử tuyệt vời về cách Internet phát triển, cuốn sách của John Naughton (2000) được đánh giá cao. Đó là một trong những cuốn sách hiếm hoi không chỉ thú vị để đọc mà còn có 20 trang của Ibid.'s và op. cit. dành cho các sử gia nghiêm túc. Một số tài liệu trong phần này dựa trên cuốn sách này. Để tìm hiểu lịch sử gần đây hơn, hãy thử đọc cuốn sách của Brian McCullough (2018).

Tất nhiên, vô số sách kỹ thuật đã được viết về Internet, lịch sử của nó, và các giao thức của nó. Để biết thêm thông tin, xem, ví dụ, Severance (2015).

# ARPANET

Câu chuyện bắt đầu vào cuối những năm 1950. Vào thời kỳ đỉnh cao của Chiến tranh Lạnh, Bộ Quốc phòng Mỹ (DoD) muốn có một mạng lưới chỉ huy và kiểm soát có thể tồn tại trong một cuộc chiến tranh hạt nhân. Vào thời điểm đó, tất cả các phương tiện liên lạc quân sự đều sử dụng mạng điện thoại công cộng, mạng lưới này được coi là dễ bị tổn thương. Lý do cho niềm tin này có thể được lượm lặt từ Hình 1-12 (a ). Ở đây, các chấm đen biểu thị các phòng chuyển mạch điện thoại

![](images/00cc1fa9d80cb5c397e378156676266f6d80fbeb2bb3328a708754c07f871f6e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Văn phòng chuyển mạch"] --> B["Node"]
C["Văn phòng thu phí"] --> D["Nút"]
B --> E["Nút"]
D --> F["Nút"]
E --> G["Nút"]
F --> H["Nút"]
G --> I["Nút"]
H --> J["Nút"]
Tôi --> K["Nút"]
J --> L["Nút"]
K --> M["Nút"]
L --> N["Nút"]
M --> O["Nút"]
N --> P["Nút"]
O --> Q["Nút"]
P --> R["Nút"]
Q --> S["Nút"]
R --> T["Nút"]
S --> U["Nút"]
T --> V["Nút"]
U --> W["Nút"]
V --> X["Nút"]
W --> Y["Nút"]
X --> Z["Nút"]
Y --> AA["Nút"]
Z --> AB["Nút"]
```
</details>

(a)

![](images/c969a514c846d3d666e35e6aa8c86fc4ba5288e756cfa5a9297b8dafc65f9265.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Hình học trừu tượng bao gồm các nút và dòng liên kết với nhau (không có văn bản hoặc ký hiệu)
</details>

(b)   
Hình 1-12. (a) Cấu trúc của hệ thống điện thoại. (b) Đề xuất của Baran.

Vào khoảng năm 1960, Bộ Quốc phòng trao một hợp đồng cho Tập đoàn RAND để tìm ra giải pháp. Một trong những nhân viên của họ, Paul Baran, đã đưa ra giải pháp phân phối cao.

Baran đã viết một số báo cáo cho Bộ Quốc phòng Mỹ mô tả chi tiết ý tưởng của mình (Baran, 1964 ). Các quan chức Lầu Năm Góc thích ý tưởng này và yêu cầu A T&T, lúc đó là công ty độc quyền điện thoại quốc gia của Mỹ, xây dựng một mẫu thử nghiệm. A T&T đã gạt bỏ ý tưởng của Baran. Tập đoàn lớn nhất và giàu nhất thế giới không cho phép một số người trẻ tuổi ăn chơi (ở California, không kém-A T&T lúc đó là một công ty ở bờ Đông) chỉ cho họ cách xây dựng một hệ thống điện thoại. Họ nói mạng của Baran không thể xây dựng được và ý tưởng đó bị dập tắt.

Nhiều năm trôi qua, nhưng Bộ Quốc phòng vẫn không có được một hệ thống chỉ huy và điều khiển tốt hơn. Để hiểu được điều gì xảy ra tiếp theo, chúng ta phải quay trở lại tận tháng 10 năm 1957, khi Liên Xô đánh bại Mỹ trong không gian bằng việc phóng vệ tinh nhân tạo đầu tiên, Sputnik. Khi Tổng thống Dwight Eisenhower cố gắng tìm ra ai đang ngủ gật ở công tắc, ông đã rất kinh hoàng khi thấy quân đội, hải quân và không quân đang tranh chấp về ngân sách nghiên cứu của Lầu Năm Góc. Phản ứng tức thời của ông là thành lập một tổ chức nghiên cứu quốc phòng duy nhất, ARPA, Cơ quan các dự án nghiên cứu cao cấp. ARPA không có các nhà khoa học hay phòng thí nghiệm; trên thực tế, nó chẳng có gì ngoài một văn phòng và một ngân sách nhỏ (theo tiêu chuẩn của Lầu Năm Góc ). Nó đã làm việc của mình bằng cách cấp các khoản tài trợ và hợp đồng cho các trường đại học và các công ty có ý tưởng đầy hứa hẹn.

Trong vài năm đầu tiên, ARPA đã cố gắng tìm ra sứ mệnh của mình. Năm 1967, Larry Roberts, một giám đốc chương trình tại ARPA, người đang cố gắng tìm ra cách cung cấp quyền truy cập từ xa vào máy tính, đã chú ý đến mạng. Ông đã liên lạc với nhiều chuyên gia khác nhau để quyết định phải làm gì. Một trong số họ, Wesley Clark, đề xuất xây dựng một mạng con chuyển mạch gói, kết nối mỗi máy chủ với bộ định tuyến riêng của nó.

Sau một vài hoài nghi ban đầu, Roberts đã tin vào ý tưởng này và trình bày một bài báo hơi mơ hồ về nó tại Hội nghị chuyên đề ACM SIGOPS về nguyên lý hệ điều hành tổ chức tại Gatlinburg, Tennessee vào cuối năm 1967 (Roberts, 1967 ). Trước sự ngạc nhiên của Roberts, một bài báo khác tại hội nghị đã mô tả một hệ thống tương tự không chỉ được thiết kế mà còn được triển khai đầy đủ dưới sự chỉ đạo của Donald Davies tại Phòng thí nghiệm Vật lý Quốc gia Anh. Hệ thống NPL không phải là hệ thống quốc gia. Nó chỉ kết nối một số máy tính trong khuôn viên NPL. Tuy nhiên, nó đã thuyết phục Roberts rằng có thể thực hiện chuyển mạch gói để hoạt động. Hơn nữa, nó trích dẫn công trình trước đó của Baran. Roberts rời Gatlinburg và quyết tâm xây dựng cái mà sau này được gọi là ARPANET.

Theo kế hoạch được phát triển, mạng con sẽ bao gồm các máy tính mini được gọi là IMP (Bộ xử lý tin nhắn mặt đất) được kết nối bằng các đường truyền 56kbps hiện đại. Để có độ tin cậy cao, mỗi IMP sẽ được kết nối với ít nhất hai IMP khác. Mỗi gói tin được gửi qua mạng con sẽ chứa địa chỉ đích đầy đủ, vì vậy nếu một số dòng và IMP bị phá hủy, các gói tin tiếp theo có thể được tự động định tuyến lại theo các con đường thay thế.

Mỗi nút của mạng bao gồm một IMP và một máy chủ, trong cùng một phòng, được kết nối bằng một dây ngắn. Một máy chủ có thể gửi các tin nhắn lên đến 8063 bit đến IMP của nó, sau đó sẽ chia chúng thành các gói tối đa 1008 bit và chuyển tiếp chúng độc lập về đích. Mỗi gói tin được nhận toàn bộ trước khi được chuyển tiếp, vì vậy mạng con là mạng chuyển đổi gói tin lưu trữ và chuyển tiếp điện tử đầu tiên.

Sau đó, ARPA đã đưa ra một hồ sơ dự thầu xây dựng mạng con. Mười hai công ty đã bỏ vốn để xây dựng nó. Sau khi đánh giá tất cả các đề xuất, ARPA đã chọn BBN, một công ty tư vấn có trụ sở tại Cambridge, Massachusetts, và vào tháng 12 năm 1968, họ đã ký hợp đồng xây dựng mạng con và viết phần mềm cho mạng con. BBN đã chọn sử dụng các máy tính mini Honeywell DDP-316 được sửa đổi đặc biệt với bộ nhớ lõi từ tính 12K 16bit làm IMP. IMP không có đĩa vì các bộ phận chuyển động được xem là không đáng tin cậy. IMP được kết nối với nhau bằng các đường truyền 56kbps thuê từ các công ty điện thoại. Mặc dù 56kbps hiện nay là lựa chọn duy nhất của người dân ở vùng nông thôn, nhưng thời đó, đó là cách tốt nhất để mua.

Phần mềm được chia thành hai phần: subnet và host. Phần mềm subnet bao gồm đầu IMP của kết nối host-IMP, giao thức IMP-IMP và giao thức IMP nguồn đến đích được thiết kế để cải thiện độ tin cậy. Thiết kế ARPANET ban đầu được hiển thị trong Hình 1-13.

![](images/7fdf562e5ad5a3b132722de26bc7ffbc117c9ec69b7143deff08e40f050676bb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Giao thức Host-IMP"] --|IMP nguồn đến giao thức IMP đích| B["Máy chủ"]
B --> C["Giao thức IMP-IMP"]
C --> D["Giao thức IMP-IMP"]
D --> E["Mạng con"]
E --> F["IMP"]
F --> G["Giao thức máy chủ-máy chủ"]
G --> H["Giao thức Host-IMP"]
```
</details>

Hình 1-13. Thiết kế ARPANET ban đầu.

Bên ngoài mạng con, phần mềm cũng cần thiết, cụ thể là đầu máy chủ của kết nối IMP máy chủ, giao thức máy chủ-máy chủ và phần mềm ứng dụng.Ngay sau đó đã trở nên rõ ràng rằng BBN có ý kiến rằng khi nó đã chấp nhận một tin nhắn trên dây IMP máy chủ và đặt nó trên dây IMP máy chủ tại đích đến, công việc của nó đã được thực hiện.

Tuy nhiên, Roberts gặp phải một vấn đề: các máy chủ cũng cần phần mềm. Để giải quyết vấn đề này, ông triệu tập một cuộc họp của các nhà nghiên cứu mạng, chủ yếu là các sinh viên sau đại học, tại Snowbird, Utah, vào mùa hè năm 1969. Các sinh viên sau đại học mong đợi một số mạng lưới nào đó sẽ được phát triển.

Họ đã bị sốc khi không có chuyên gia mạng lưới và không có một thiết kế lớn nào. Họ phải tự tìm ra cách làm.

Tuy nhiên, bằng cách nào đó, một mạng lưới thử nghiệm đã hoạt động trực tuyến vào tháng 12/1969 với bốn nút mạng: tại UCLA, UCSB, SRI và Đại học Utah. Bốn nút mạng này được chọn vì tất cả đều có số lượng lớn hợp đồng ARPA, và tất cả đều có các máy chủ khác nhau và hoàn toàn không tương thích (chỉ để cho vui hơn).

![](images/b43a9281614465fd127efecf26ae306ea7db56e1a90fb8d2ecfefb95c3ad72de.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
UCSB --> SRI
UCSB --> UCLA
SRI --> UTAH
```
</details>

(a)

![](images/05b248961cdfe05fe47520a9c6c2d44366f7f1792fa72ff3a8b33cc11a7085ca.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
UCSB --> SRI
UCSB --> UCLA
UCLA --> RAND
RAND --> BBN
RAND --> SDC
SRC --> UTAH
SRC --> MIT
SRI --> MIT
UCLA --> MIT
RAND --> MIT
BBN --> MIT
```
</details>

(b)

![](images/e02be2025f231224f15d1ed54fe6bf0ad334acd992c821988cff1690a44b89fd.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
UCSB -->|STAN| UCLA
UCLA --> RAND
RAND --> BBN
BBN --> HARVARD
HARVARD --> BURROUGHS
BURROUGHS --> CARN
SRI --> UTAH
UTAH --> ILLINOIS
ILLINOIS --> MIT
MIT --> LINCOLN
LINCOLN --> TRƯỜNG HỢP
RAND --> SDC
```
</details>

(c)

![](images/c7d663e41e4323a7a9a8fba24a2b0bbe2039bd7ac67a291f04b826e3990ac1d6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["UCLA"] --> B["RAND"]
B --> C["TINKER"]
C --> D["BBN"]
D --> E["Harvard"]
E --> F["NBS"]
G["STAN O"] --> H["USC"]
I["UCSB"] --> J["AMES O"]
K["SRI"] --> L["UTAH"]
M["NCAR"] --> N["ILLINOIS"]
O["GWC"] --> P["MIT"]
Q["LINC"] --> R["RADC"]
S["CARN"] --> T["CASE"]
U["ETAC"] --> V["MITRE"]
W["MCCLLELLAN"] --> X["LINE"]
Y["UNICOLN"] --> Z["LINE"]
kiểu A điền:#f9f,đột quỵ:#333
tô màu kiểu B:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu D điền:#f9f,đột quỵ:#333
kiểu E điền:#f9f,đột quỵ:#333
tô màu kiểu F:#f9f,đột quỵ:#333
kiểu G tô:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
kiểu tôi điền:#f9f,đột quỵ:#333
kiểu J điền:#f9f,đột quỵ:#333
kiểu K điền:#f9f,đột quỵ:#333
tô màu kiểu L:#f9f,đột quỵ:#333
kiểu M điền:#f9f,đột quỵ:#333
kiểu N điền:#f9f,đột quỵ:#333
kiểu O điền:#f9f,đột quỵ:#333
kiểu P điền:#f9f,đột quỵ:#333
kiểu Q điền:#f9f,đột quỵ:#333
kiểu R điền:#f9f,đột quỵ:#333
kiểu S tô màu:#f9f,đột quỵ:#333
kiểu T điền:#f9f,đột quỵ:#333
kiểu chữ U điền:#f9f,đột quỵ:#333
tô màu kiểu V:#f9f,đột quỵ:#333
```
</details>

(d)

![](images/94cc2b5ecef7f71a0c40ca8255478ae80bb9185d4e98d937a403f802e016d413.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
SRI --> LBL
LBL --> MCCLELLAN
MCCLELLAN --> UTAH
UTAH --> ILLINOIS
ILLINOIS --> MIT
MIT --> CCA
CCA --> BBN
BBN --> HARVARD
HARVARD --> LINC
X-PARC --> MẸO AMES
X-PARC --> AMES IMP
X-PARC --> STANFORD
STANFORD --> RAND
RAND --> TINKER
TINKER --> ETAC
ETAC --> NBS
NBS --> HARVARD
HARVARD --> BERN
BERN --> LINC
LINC --> RADC
RADC --> SAAC
SAAC --> BELVOIR
BELVOIR --> CMU
CMU --> TRƯỜNG HỢP
TRƯỜNG HỢP --> GWC
GWC --> NOAA
NOAA --> USC
USC --> UCLA
UCLA --> UCSD
UCSD --> UCSB
UCSB --> FNVCC
FNVCC --> X-PARC
```
</details>

(e)   
Hình 1-14. Sự tăng trưởng của ARPANET. (a) Tháng 12 năm 1969. (b) Tháng 7 năm 1970.
(c) Tháng 3 năm 1971. (d) Tháng 4 năm 1972. (e) Tháng 9 năm 1972.

Ngoài việc giúp ARPANET phát triển, ARPA còn tài trợ cho nghiên cứu về việc sử dụng mạng vệ tinh và mạng vô tuyến gói di động. Trong một cuộc biểu tình nổi tiếng hiện nay, một chiếc xe tải lớn chạy quanh California đã sử dụng mạng vô tuyến gói để gửi tin nhắn đến SRI, sau đó được chuyển tiếp qua ARPANET đến Bờ Đông, nơi chúng được chuyển đến Đại học College

Điều này cho phép một nhà nghiên cứu trên xe tải sử dụng một máy tính ở London trong khi lái xe vòng quanh California.

Thí nghiệm này cũng chứng minh rằng các giao thức ARPANET hiện tại không phù hợp để chạy trên các mạng khác nhau.Quan sát này dẫn đến nhiều nghiên cứu hơn về các giao thức, đỉnh cao là phát minh ra các giao thức TCP/IP (Cerf và Kahn, 1974). TCP/IP được thiết kế đặc biệt để xử lý giao tiếp qua các mạng internet, một cái gì đó ngày càng trở nên quan trọng khi ngày càng nhiều mạng được kết nối với ARPANET.

Để khuyến khích việc áp dụng các giao thức mới này, ARPA đã trao một số hợp đồng để triển khai TCP/IP trên các nền tảng máy tính khác nhau, bao gồm các hệ thống IBM, DEC và HP, cũng như cho Berkeley UNIX. Các nhà nghiên cứu tại Đại học California tại Berkeley đã viết lại TCP/IP với một giao diện lập trình mới gọi là sockets cho bản phát hành 4.2BSD sắp tới của Berkeley UNIX. Họ cũng đã viết nhiều ứng dụng, tiện ích và chương trình quản lý để cho thấy sự thuận tiện khi sử dụng mạng với các sockets.

Thời điểm đã rất hoàn hảo. Nhiều trường đại học vừa mua một máy tính VAX thứ hai hoặc thứ ba và một mạng LAN để kết nối, nhưng họ không có phần mềm kết nối mạng. Khi 4.2BSD ra đời, cùng với TCP/IP, ổ cắm và nhiều tiện ích mạng khác, gói hoàn chỉnh đã được áp dụng ngay lập tức. Hơn nữa, với TCP/IP, mạng LAN có thể dễ dàng kết nối với ARPANET, và nhiều trường đã làm được. Kết quả là, việc sử dụng TCP/IP tăng lên nhanh chóng vào giữa những năm 1970.

#NSFNET

Cuối thập niên 1970, NSF (Quỹ Khoa học Quốc gia Hoa Kỳ) nhận thấy ARPANET có tác động to lớn đến nghiên cứu của các trường đại học, cho phép các nhà khoa học trên khắp đất nước chia sẻ dữ liệu và hợp tác trong các dự án nghiên cứu. Tuy nhiên, để được tham gia ARPANET, một trường đại học phải có hợp đồng nghiên cứu với Bộ Quốc phòng. Nhiều trường không có hợp đồng. Phản ứng ban đầu của NSF là tài trợ cho CSNET (Mạng Khoa học Máy tính) vào năm 1981. Nó kết nối các khoa khoa học máy tính và phòng thí nghiệm nghiên cứu công nghiệp với ARPANET thông qua đường dây quay số và thuê. Cuối thập niên 1980, NSF đi xa hơn và quyết định thiết kế một hệ thống kế thừa ARPANET mở cửa cho tất cả các nhóm nghiên cứu của trường đại học.

Để bắt đầu một cách cụ thể, NSF quyết định xây dựng một mạng lưới xương sống để kết nối sáu trung tâm siêu máy tính của mình, ở San Diego, Boulder, Champaign, Pittsburgh, Ithaca và Princeton. Mỗi siêu máy tính được trao cho một em trai, bao gồm một máy vi tính LSI-11 gọi là fuzzball (bóng lông vũ ). Các bóng lông vũ được kết nối với các đường dây thuê 56kbps và tạo thành mạng con, cùng một công nghệ phần cứng mà ARPANET sử dụng. Tuy nhiên, công nghệ phần mềm thì khác: các bóng lông vũ nói TCP/IP ngay từ đầu, biến nó thành mạng TCP/IP đầu tiên.

NSF cũng tài trợ một số (cuối cùng khoảng 20) mạng khu vực kết nối với xương sống để cho phép người dùng tại hàng ngàn trường đại học, phòng thí nghiệm nghiên cứu, thư viện,

Một trong những điều thú vị về một mạng lưới toàn cầu là nó có thể truy cập vào bất kỳ siêu máy tính nào và giao tiếp với nhau. Mạng lưới hoàn chỉnh, bao gồm cả mạng trục và mạng khu vực, được gọi là NSFNET (National Science Foundation Network-Mạng lưới Quỹ Khoa học Quốc gia ). Nó kết nối với ARPANET thông qua một liên kết giữa một IMP và một cái bóng mờ trong phòng máy Carnegie-Mellon. Trục đầu tiên của NSFNET được minh họa trong Hình 1-15 được đặt chồng lên bản đồ của Hoa Kỳ.

![](images/61e874082bed13278772389e7d57a0cd80085229ae9f742df08001f67e75dee4.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trung tâm siêu máy tính NSF"] --> B["Mạng trung cấp NSF"]
B --> C["Cả hai"]
D["NSF Mạng cấp trung"] --> E["Tất cả"]
F["Trung tâm siêu máy tính NSF"] --> G["All"]
H["NSF Mạng cấp trung"] --> I["All"]
J["Tất cả"] --> K["Tất cả"]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
kiểu G điền:#fff,đột quỵ:#000
kiểu H điền:#fff,đột quỵ:#000
kiểu tôi điền:#fff,đột quỵ:#000
kiểu J điền:#fff,đột quỵ:#000
kiểu K điền:#fff,đột quỵ:#000
```
</details>

Hình 1-15. Đường trục NSFNET vào năm 1988.

NSFNET là một thành công tức thì và đã bị quá tải. NSF ngay lập tức bắt đầu lên kế hoạch cho kế hoạch kế nhiệm và ký hợp đồng với tập đoàn MERIT có trụ sở tại Michigan để vận hành nó. Các kênh truyền hình cáp quang 448 kb/g được thuê từ MCI (được Verizon mua lại vào năm 2006) để cung cấp phiên bản 2. Các PC-RT của IBM được sử dụng làm bộ định tuyến. Điều này cũng nhanh chóng bị quá tải, và đến năm 1990, hệ thống thứ hai được nâng cấp lên 1,5 Mbps.

Khi sự phát triển tiếp diễn, NSF nhận ra chính phủ không thể tiếp tục tài trợ cho mạng lưới mãi mãi. Hơn nữa, các tổ chức thương mại muốn tham gia nhưng bị cấm sử dụng mạng do NSF trả tiền. Do đó, NSF khuyến khích MERIT, MCI, và IBM thành lập một tập đoàn phi lợi nhuận, ANS (Advanced Networks and Services), như bước đầu tiên trên con đường thương mại hóa. Năm 1990, ANS tiếp quản NSFNET và nâng cấp các liên kết 1,5-Mbps lên 45 Mbps để tạo thành ANSNET. Mạng lưới này hoạt động 5 năm và sau đó được bán cho America Online. Nhưng đến lúc đó, nhiều công ty khác nhau đang cung cấp dịch vụ IP thương mại và rõ ràng chính phủ nên rời khỏi ngành kinh doanh mạng lưới.

Để dễ dàng chuyển đổi và đảm bảo rằng mọi mạng khu vực có thể giao tiếp với mọi mạng khu vực khác, NSF đã trao hợp đồng cho bốn nhà khai thác mạng khác nhau để thiết lập một NAP (Điểm truy cập mạng).

là PacBell (San Francisco), Ameritech (Chicago), MFS (Washington, DC) và Sprint (New York City, nơi mà với mục đích NAP, Pennsauken, New Jersey được tính là New York City). mọi nhà điều hành mạng muốn cung cấp dịch vụ xương sống cho các mạng khu vực NSF phải kết nối với tất cả các NAP.

Sự sắp xếp này có nghĩa là gói tin có nguồn gốc từ bất kỳ mạng khu vực nào đều có thể lựa chọn các nhà mạng xương sống để đi từ NAP của mình đến NAP của điểm đến. Do đó, các nhà mạng xương sống buộc phải cạnh tranh trong kinh doanh mạng khu vực trên cơ sở giá cả và dịch vụ, tất nhiên đó là ý tưởng. Kết quả là khái niệm về một xương sống mặc định duy nhất được thay thế bằng một cơ sở hạ tầng cạnh tranh thương mại. Nhiều người chỉ trích chính phủ liên bang vì không sáng tạo, nhưng trong lĩnh vực mạng, Bộ Quốc phòng và NSF đã tạo ra cơ sở hạ tầng làm nền tảng cho Internet và sau đó chuyển giao cho ngành công nghiệp vận hành. Điều này xảy ra vì khi Bộ Quốc phòng yêu cầu A T&T xây dựng ARPANET, họ không thấy giá trị trong mạng máy tính và từ chối.

Trong những năm 1990, nhiều quốc gia và khu vực khác cũng xây dựng các mạng nghiên cứu quốc gia, thường theo mô hình ARPANET và NSFNET. Chúng bao gồm EuropaNET và EBONE ở châu Âu, bắt đầu với các dòng 2-Mbps và sau đó nâng cấp lên 34-Mbps. Cuối cùng, cơ sở hạ tầng mạng ở châu Âu cũng được chuyển giao cho ngành công nghiệp.

Internet đã thay đổi rất nhiều kể từ những ngày đầu tiên đó. Nó bùng nổ về quy mô với sự xuất hiện của World Wide Web (WWW) vào đầu những năm 1990. Dữ liệu gần đây từ Hiệp hội Hệ thống Internet cho thấy số lượng máy chủ Internet có thể nhìn thấy ở mức hơn 600 triệu. Phỏng đoán này chỉ là ước tính thấp, nhưng nó vượt xa vài triệu máy chủ có mặt khi hội nghị đầu tiên về WWW được tổ chức tại CERN vào năm 1994.

Cách chúng ta sử dụng Internet cũng thay đổi hoàn toàn. Ban đầu, các ứng dụng như email dành cho học viên, nhóm tin tức, đăng nhập từ xa và truyền tải tập tin chiếm ưu thế. Sau đó, nó chuyển sang email dành cho mọi người, sau đó là Web và phân phối nội dung ngang hàng, như Napster ngày nay đang bị quấy rầy. Giờ đây, phân phối truyền thông thời gian thực và truyền thông xã hội (ví dụ Twitter, Facebook) là những nền tảng chính. Hình thức lưu lượng chủ đạo trên Internet hiện nay là video phát trực tuyến (ví dụ Netflix và YouTube).

# Kiến trúc Internet

Kiến trúc của Internet cũng thay đổi rất nhiều khi nó bùng nổ. Trong phần này, chúng tôi sẽ cố gắng khái quát ngắn gọn về hình ảnh của Internet ngày nay. Bức tranh phức tạp do những biến động liên tục trong kinh doanh của các công ty điện thoại (telcos ), cáp và ISP, khiến người ta khó nhận ra ai đang làm gì. Một trong những nguyên nhân của những biến động này là sự hội tụ trong các doanh nghiệp.

Trong ngành công nghiệp viễn thông, một mạng lưới được sử dụng cho những mục đích khác nhau trước đó. Ví dụ, trong "trò chơi ba người ", một công ty bán cho bạn dịch vụ điện thoại, truyền hình và Internet qua cùng một kết nối mạng với mức giá thấp hơn so với giá của ba dịch vụ riêng lẻ. Do đó, mô tả ở đây sẽ là một phiên bản đơn giản hóa của thực tế. Và những gì đúng ngày hôm nay có thể không đúng ngày mai.

Hình 1-16 cho thấy tổng quan cấp cao về kiến trúc Internet. Hãy xem xét từng mảnh hình này, bắt đầu với một máy tính ở nhà (ở mép của hình ). Để kết nối Internet, máy tính được kết nối với một nhà cung cấp dịch vụ Internet mà người dùng mua quyền truy cập Internet. Điều này cho phép máy tính trao đổi các gói tin với tất cả các máy chủ khác có thể truy cập Internet. Có nhiều loại truy cập Internet, và chúng thường được phân biệt bởi băng thông cung cấp và chi phí, nhưng thuộc tính quan trọng nhất là khả năng kết nối.

![](images/a4e7689cf4f341ff3b24b32828ff3d55cf2ccb17b8a200268a7415404fb534ab.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["DSL"] -->|modem DSL| B["Sợi (FTTX)"]
A -->|DSLAM| C["Trung tâm dữ liệu"]
A -->|Điểm hiện diện (POP)| D["Mạng phân phối nội dung/Đám mây phân tán"]
A -->|Kết nối (Peering)| E["Nhà cung cấp dịch vụ Internet"]
A -->|Đường dẫn dữ liệu| F["Cáp"]
A --> G["CMTS"]
A --> H["Modem cáp"]
A --> I["Thiết Bị Di Động"]
A --> J["Mạng đường trục"]
A --> K["Bộ định tuyến"]
```
</details>

Hình 1-16. Tổng quan về kiến ​​trúc Internet.

Một phương pháp phổ biến để kết nối Internet từ nhà là gửi tín hiệu qua cơ sở hạ tầng truyền hình cáp. Mạng cáp, đôi khi được gọi là mạng HFC (Hybrid Fiber-Coaxial ), là một cơ sở hạ tầng tích hợp duy nhất sử dụng phương tiện vận chuyển dựa trên gói gọi là DOCSIS (Data Over Cable Service Interface Specification) để truyền nhiều dịch vụ dữ liệu, bao gồm các kênh truyền hình, dữ liệu tốc độ cao và thoại. Thiết bị ở đầu cuối nhà được gọi là modem cáp, và thiết bị ở đầu cáp

Các mạng truy cập bị giới hạn bởi băng thông của "dặm cuối cùng" hoặc chặng truyền cuối cùng.Trong thập kỷ qua, tiêu chuẩn DOCSIS đã cải tiến để cho phép truy cập vào các mạng không dây.

Một lựa chọn khác cho việc triển khai đường truyền dài nhất là chạy cáp quang đến các khu dân cư bằng công nghệ FTTH (Fiber to the Home ). Đối với các doanh nghiệp trong các khu vực thương mại, có thể thuê đường truyền tốc độ cao chuyên dụng từ văn phòng đến nhà mạng gần nhất. Tại các thành phố lớn ở một số nơi trên thế giới, đường truyền lên đến 10 Gbps có sẵn; tốc độ thấp hơn cũng có sẵn. Ví dụ, đường truyền T3 chạy với tốc độ khoảng 45 Mbps. Ở các nơi khác trên thế giới, đặc biệt là ở các vùng đang phát triển, không có cáp hay cáp; một số vùng đang nhảy thẳng đến mạng không dây hoặc di động tốc độ cao hơn như là phương tiện truy cập Internet chủ yếu. Chúng tôi sẽ trình bày tổng quan về truy cập Internet di động trong phần tiếp theo.

Giờ đây chúng ta có thể di chuyển các gói tin giữa nhà và ISP. Chúng ta gọi vị trí mà tại đó các gói tin của khách hàng vào mạng ISP để phục vụ là POP (điểm hiện diện) của ISP. Tiếp theo chúng ta sẽ giải thích cách các gói tin được di chuyển giữa các POP của các ISP khác nhau. Từ thời điểm này trở đi, hệ thống hoàn toàn là kỹ thuật số và các gói tin được chuyển đổi.

Mạng ISP có thể thuộc khu vực, quốc gia hay quốc tế. Chúng ta đã thấy kiến trúc của chúng bao gồm đường truyền đường dài kết nối các bộ định tuyến tại các khu vực công cộng ở các thành phố khác nhau mà ISP phục vụ. Thiết bị này được gọi là xương sống của ISP. Nếu gói tin được dành cho máy chủ do ISP phục vụ trực tiếp, gói tin đó được định tuyến trên xương sống và được gửi đến máy chủ. Nếu không, nó phải được chuyển cho ISP khác.

Các ISP kết nối mạng của họ với trao đổi lưu lượng tại các điểm IXP (Internet eXchange Points ). Các ISP được kết nối được cho là tương tác với nhau. Có rất nhiều IXP tại các thành phố trên thế giới. Chúng được vẽ theo chiều dọc trong Hình 1-16 vì các mạng ISP chồng chéo lên nhau về mặt địa lý. Về cơ bản, một IXP là một tòa nhà đầy các bộ định tuyến, ít nhất một bộ cho mỗi ISP. Một mạng LAN quang học rất nhanh trong phòng kết nối tất cả các bộ định tuyến, do đó các gói tin có thể được chuyển tiếp từ bất kỳ trục ISP nào sang bất kỳ trục ISP nào khác. IXP có thể là cơ sở lớn và thuộc sở hữu độc lập, cạnh tranh với nhau để kinh doanh. Một trong những cơ sở lớn nhất là Amsterdam Internet Exchange (AMS-IX ), nơi có hơn 800 ISP kết nối và trao đổi lưu lượng lưu lượng trên 4.000 gigabit mỗi giây.

Việc tìm kiếm các IXP phụ thuộc vào mối quan hệ kinh doanh giữa các ISP. Có rất nhiều mối quan hệ khả dĩ. Ví dụ, một ISP nhỏ có thể trả cho một ISP lớn hơn để kết nối Internet đến các máy chủ ở xa, cũng giống như khách hàng mua dịch vụ từ nhà cung cấp Internet. Trong trường hợp này, ISP nhỏ trả tiền cho việc vận chuyển. Ngoài ra, hai ISP lớn có thể quyết định trao đổi lưu lượng để mỗi ISP có thể cung cấp một số lưu lượng cho ISP kia mà không phải trả tiền vận chuyển. Một trong nhiều nghịch lý của Internet là các ISP công khai cạnh tranh với nhau để có khách hàng, thường hợp tác riêng để tìm kiếm (Metz, 2001).

Đường dẫn một gói tin đi qua Mạng phụ thuộc vào sự chọn ngó của nhà mạng. Nếu nhà mạng đang gửi gói tin ngang hàng với nhà mạng đích, nó có thể gửi gói tin trực tiếp đến người ngang hàng của nó. Nếu không, nó có thể định tuyến gói tin đến

là nơi gần nhất mà nó kết nối với một nhà cung cấp dịch vụ vận chuyển trả phí để nhà cung cấp có thể cung cấp gói tin. Hai đường dẫn ví dụ qua các ISP được hiển thị trong Hình 1-16. Thông thường, đường dẫn một gói tin sẽ không phải là đường ngắn nhất qua Internet. Nó có thể là đường dẫn ít bị tắc nghẽn nhất hoặc rẻ nhất cho các ISP.

Một số ít các nhà cung cấp dịch vụ quá cảnh, bao gồm A T&T và Level 3, vận hành các mạng xương sống quốc tế lớn với hàng ngàn bộ định tuyến được kết nối bằng các liên kết cáp quang băng thông rộng. Các ISP này không trả tiền cho quá cảnh. Chúng thường được gọi là ISP cấp 1 và được cho là tạo thành xương sống của Internet, vì mọi người khác phải kết nối với chúng để có thể tiếp cận toàn bộ Internet.

Companies that provide lots of content, such as Facebook and Netflix, locate their servers in data centers that are well-connected to the rest of the Internet. These data centers are designed for computers, not humans, and may be filled with rack upon rack of machines. Such an installation is called a server farm. Colocation or hosting data centers let customers put equipment such as servers at ISP POPs so that short, fast connections can be made between the servers and the ISP backbones. The Internet hosting industry has become increasingly virtualized so that it is now common to rent a virtual machine that is run on a server farm instead of installing a physical computer. These data centers are so large (hundreds of thousands or millions of machines) that electricity is a major cost, so data centers are sometimes built in areas where electricity is cheap. For example, Google built a \$2 billion data center in The Dalles, Oregon, because it is close to a huge hydroelectric dam on the mighty Columbia River that supplies it with cheap green electric power.

Theo thông lệ, kiến trúc Internet được xem như một hệ thống phân cấp, với các nhà cung cấp cấp 1 ở trên cùng và các mạng khác ở dưới, tùy thuộc vào việc họ là mạng khu vực lớn hay mạng truy cập nhỏ hơn, như trong Hình 1-17. Tuy nhiên, trong thập kỷ qua, hệ thống phân cấp này đã phát triển và " san bằng " đáng kể, như trong Hình 1-18. Động lực cho sự thay đổi này là sự gia tăng của các nhà cung cấp nội dung " siêu lớn ", bao gồm Google, Netflix, Twitch và Amazon, cũng như các CDN lớn được phân phối trên toàn cầu như Akamai, Limelight và Cloudflare. Họ đã thay đổi kiến trúc Internet một lần nữa. Trong khi trước đây, các nhà cung cấp nội dung này phải dựa vào các mạng trung chuyển để cung cấp nội dung cho các ISP truy cập cục bộ, thì cả ISP truy cập và nhà cung cấp nội dung đều tăng lên và trở nên lớn đến mức kết nối trực tiếp với nhau ở nhiều địa điểm khác nhau. Trong nhiều trường hợp, đường dẫn Internet chung sẽ được chuyển trực tiếp từ ISP truy cập của bạn đến nhà cung cấp nội dung. Trong một số trường hợp, nhà cung cấp nội dung thậm chí còn lưu trữ các máy chủ bên trong mạng của ISP truy cập.

# 1.4.2 Mạng di động

Các mạng di động có hơn năm tỷ thuê bao trên toàn thế giới. Để đặt con số này trong bối cảnh, nó gần như

/$65\%$
/
Nhiều, nếu không muốn nói là hầu hết, trong số những thuê bao này có quyền truy cập Internet bằng thiết bị di động của họ (ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU, ITU,

![](images/0216c880ee70e94c5eb6a5e3c8aabf019d4784ad1a0656fa0dc97b9384792fa8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nhà khai thác đường trục quốc gia"] --> B["Nhà cung cấp đường trục"]
A --> C["ISP khu vực"]
A --> D["ISP khu vực"]
A --> E["ISP khu vực"]
B --> F["ISP 1"]
B --> G["ISP 2"]
C --> H["ISP 3"]
C --> I["ISP 4"]
D --> J["..."]
E --> K["..."]
L["Nhà cung cấp dịch vụ truy cập cục bộ"] --> M["ISP 1"]
L --> N["ISP 2"]
L --> O["ISP 3"]
L --> P["ISP 4"]
L --> Q["..."]
R["Mạng IP của Khách hàng"] --> S["..."]
kiểu A điền:#f9f,đột quỵ:#333
kiểu L điền:#ccf,đột quỵ:#333
kiểu R điền:#cfc,đột quỵ:#333
kiểu S điền:#fcc,đột quỵ:#333
kiểu T điền:#ffc,đột quỵ:#333
kiểu chữ U điền:#cfc,đột quỵ:#333
tô màu kiểu V:#cfc,đột quỵ:#333
kiểu W điền:#cfc,đột quỵ:#333
kiểu X điền:#cfc,đột quỵ:#333
kiểu Y điền:#cfc,đột quỵ:#333
kiểu Z điền:#cfc,đột quỵ:#333
```
</details>

Hình 1-17. Kiến trúc Internet trong những năm 1990 tuân theo một cấu trúc phân cấp.

Năm 2016). trong năm 2018, lưu lượng Internet di động đã trở thành hơn một nửa lưu lượng trực tuyến toàn cầu. Do đó, nghiên cứu hệ thống điện thoại di động là tiếp theo.

# Kiến trúc mạng di động

Kiến trúc mạng điện thoại di động rất khác so với Internet. Nó có nhiều phần, như được trình bày trong phiên bản đơn giản hóa của kiến trúc 4G LTE trong Hình 1-19. Đây là một trong những tiêu chuẩn mạng di động phổ biến hơn và sẽ tiếp tục cho đến khi được thay thế bằng 5G, mạng thế hệ thứ năm. Chúng ta sẽ thảo luận ngắn gọn về lịch sử của các thế hệ khác nhau.

Đầu tiên, có E-UTRAN (Mạng truy cập vô tuyến mặt đất UMTS đang phát triển) là một cái tên lạ mắt cho giao thức liên lạc vô tuyến được sử dụng trên không giữa thiết bị di động (ví dụ điện thoại di động) và trạm cơ sở di động, hiện được gọi là eNodeB. UMTS (Hệ thống viễn thông di động toàn cầu) là tên chính thức cho mạng điện thoại di động. Những tiến bộ trong giao diện không khí trong nhiều thập kỷ qua đã làm tăng đáng kể tốc độ dữ liệu không

![](images/7a4fd6e89d5bfae2b78c3f2b624c541539fa983da694ad39bffcd3a01fba38b0.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
tiểu mục "Các nhà khai thác xương sống quốc gia"
A["Nhà cung cấp xương sống"] --> B["Nhà cung cấp xương sống"]
C["ISP khu vực"] --> D["ISP khu vực"]
E["ISP khu vực"] --> F["ISP khu vực"]
kết thúc

tiểu mục "Nhà cung cấp quyền truy cập khu vực"
G["ISP Quốc gia"] --> H["ISP khu vực"]
I["ISP khu vực"] --> J["ISP khu vực"]
kết thúc

tiểu mục "Mạng IP của khách hàng"
K["Peering"] --> L["Người tiêu dùng và khách hàng doanh nghiệp"]
M["Transit"] --> N["Người tiêu dùng và khách hàng doanh nghiệp"]
kết thúc

A -.-> G
A -.-> Tôi
A -.-> K
B -.-> G
B -.-> Tôi
B -.-> M
B -.-> N
C -.-> G
C -.-> Tôi
C -.-> M
C -.-> N
D -.-> G
D -.-> Tôi
D -.-> M
D -.-> N
E -.-> G
E -.-> Tôi
E -.-> M
E -.-> N
F -.-> G
F -.-> Tôi
F -.-> M
F -.-> N
G -.-> K
G -.-> L
G -.-> M
H -.-> K
H -.-> L
H -.-> M
Tôi -.-> K
Tôi -.-> L
Tôi -.-> M
J -.-> K
J -.-> L
J -.-> M
K -.-> L
L -.-> M
```
</details>

Hình 1-18. Làm phẳng hệ thống phân cấp Internet.

Trạm cơ sở di động cùng với bộ điều khiển của nó tạo thành mạng truy cập vô tuyến. Phần này là phía không dây của mạng điện thoại di động. Nút điều khiển hoặc RNC (Điều khiển mạng vô tuyến) kiểm soát cách sử dụng phổ. Trạm cơ sở thực hiện giao diện không khí.

Phần còn lại của mạng điện thoại di động mang lưu lượng truy cập vô tuyến. Nó được gọi là mạng lõi. Trong mạng 4G, mạng lõi chuyển đổi gói tin, và bây giờ được gọi là EPC (Evolved Packet Core ). Mạng lõi 3G UMTS phát triển từ mạng lõi được sử dụng cho hệ thống 2G GSM trước đó; 4G EPC hoàn thành quá trình chuyển đổi thành mạng lõi chuyển đổi gói hoàn toàn. Hệ thống 5G cũng hoàn toàn số hóa. Không thể quay lại được nữa. Tương tự, analog cũng chết y như chim

Dịch vụ dữ liệu đã trở thành một phần quan trọng hơn nhiều của mạng điện thoại di động so với trước đây, bắt đầu với tin nhắn văn bản và các dịch vụ dữ liệu gói ban đầu như GPRS (Dịch vụ phát thanh gói tổng hợp) trong hệ thống GSM.Các dịch vụ dữ liệu cũ hơn chạy ở tốc độ hàng chục kb/g, nhưng người dùng muốn tốc độ cao hơn nữa..Mạng điện thoại di động mới hơn hỗ trợ tốc độ nhiều Mbps.Để so sánh, một cuộc gọi thoại được thực hiện với tốc độ danh nghĩa là 64 kb/g, thường ít hơn 3-4x với nén.

Để mang tất cả các dữ liệu này, các nút mạng lõi UMTS kết nối trực tiếp với mạng chuyển mạch gói.S-GW (Serving Network Gateway) và P-GW (Packet Data Network Gateway) cung cấp các gói dữ liệu đến và từ điện thoại di động và giao diện đến các mạng gói bên ngoài như Internet.

Hình 1-19. Kiến trúc mạng 4G LTE được đơn giản hóa.

Quá trình chuyển đổi này sẽ tiếp tục trong các mạng điện thoại di động trong tương lai. Các giao thức Internet thậm chí còn được sử dụng trên điện thoại di động để thiết lập kết nối cho các cuộc gọi thoại qua mạng dữ liệu gói, theo cách gọi qua IP. IP và gói tin được sử dụng từ đường truyền vô tuyến đến mạng lõi. Tất nhiên, cách thiết kế mạng IP cũng đang thay đổi để hỗ trợ chất lượng dịch vụ tốt hơn. Nếu không, các vấn đề với âm thanh cắt nhỏ và video giật sẽ không gây ấn tượng với khách hàng trả tiền. Chúng ta sẽ quay lại chủ đề này trong Chương 5.

Một điểm khác biệt nữa giữa mạng điện thoại di động và Internet thông thường là tính di động. Khi người dùng di chuyển ra khỏi phạm vi của một trạm cơ sở di động và vào phạm vi của một trạm cơ sở di động khác, dòng dữ liệu phải được định tuyến lại từ trạm cơ sở di động cũ đến trạm cơ sở di động mới. Kỹ thuật này được gọi là chuyển giao hoặc chuyển giao, và nó được minh họa trong Hình 1-20.

![](images/8779c8198fc8b74df8609cfd5a93ff0e8a847dedb6e40050071d17fc8bad157f.jpg)

<chi tiết>
<summary>text_image</summary>

Sơ đồ cho thấy truyền tải điện giữa một ngôi nhà và người đi xe máy với hai tuabin và một người đi xe đạp, được kết nối bằng các đường dây.
</details>

(a)

![](images/ee8ed56f5630a1308a906b2da3f806b4dcc1337411f57505bbb0dc4824beb2e1.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Sơ đồ cho thấy truyền tải điện giữa một ngôi nhà và hai tuabin gió, với một chiếc xe máy bên dưới.
</details>

(b)   
Hình 1-20. Bàn giao điện thoại di động (a) trước đây. (b) sau đó.

Thiết bị di động hoặc trạm gốc có thể yêu cầu bàn giao khi chất lượng tín hiệu giảm.Trong một số mạng di động, thường là những mạng dựa trên CDMA

Công nghệ cho phép kết nối với trạm gốc mới trước khi ngắt kết nối với trạm gốc cũ. Điều này giúp cải thiện chất lượng kết nối cho điện thoại di động vì không có sự gián đoạn trong dịch vụ; điện thoại di động thực sự được kết nối với hai trạm gốc trong một thời gian ngắn. Cách thực hiện bàn giao này được gọi là bàn giao mềm để phân biệt với bàn giao cứng, trong đó điện thoại di động ngắt kết nối với trạm gốc cũ trước khi kết nối với trạm mới.

Một vấn đề liên quan là làm thế nào để tìm thấy một điện thoại di động ngay từ đầu khi có cuộc gọi đến. Mỗi mạng điện thoại di động có một HSS (Home Subscriber Server) trong mạng lõi biết vị trí của từng thuê bao, cũng như các thông tin hồ sơ khác được sử dụng để xác thực và ủy quyền. Bằng cách này, mỗi điện thoại di động có thể được tìm thấy bằng cách liên hệ với HSS.

Một lĩnh vực cuối cùng cần thảo luận là an ninh. Trong lịch sử, các công ty điện thoại đã coi trọng an ninh hơn nhiều so với Internet vì họ cần tính phí cho dịch vụ và tránh gian lận (thanh toán ). Thật không may, điều đó không nói lên nhiều. Tuy nhiên, trong quá trình phát triển từ công nghệ 1G đến 5G, các công ty điện thoại đã có thể triển khai một số cơ chế bảo mật cơ bản cho điện thoại di động.

Bắt đầu với hệ thống 2G GSM, điện thoại di động được chia thành một thiết bị cầm tay và một chip có thể tháo rời chứa danh tính và thông tin tài khoản của thuê bao. Con chip được gọi một cách không chính thức là thẻ SIM, viết tắt của Mô-đun nhận dạng thuê bao. Thẻ SIM có thể được chuyển sang các thiết bị cầm tay khác nhau để kích hoạt chúng và chúng cung cấp cơ sở cho bảo mật. Khi khách hàng GSM đi du lịch đến các quốc gia khác trong kỳ nghỉ hoặc công việc, họ thường mang theo thiết bị cầm tay nhưng mua thẻ SIM mới với giá vài đô la khi đến để thực hiện các cuộc gọi nội địa mà không phải trả phí chuyển vùng.

Để giảm gian lận, thông tin trên thẻ SIM cũng được mạng điện thoại di động sử dụng để xác thực thuê bao và kiểm tra xem họ có được phép sử dụng mạng hay không. Với UMTS, điện thoại di động cũng sử dụng thông tin trên thẻ SIM để kiểm tra xem nó có đang nói chuyện với mạng hợp pháp hay không.

Quyền riêng tư là một yếu tố quan trọng khác. Tín hiệu không dây được phát tới tất cả các máy thu gần đó, do đó, để khó nghe trộm các cuộc trò chuyện, các khóa mật mã trên thẻ SIM được sử dụng để mã hóa các truyền dẫn. Cách tiếp cận này mang lại sự riêng tư tốt hơn nhiều so với các hệ thống 1G, dễ dàng được khai thác, nhưng không phải là thuốc chữa bách bệnh do các điểm yếu trong phương pháp mã hóa.

# Chuyển mạch gói và chuyển mạch

Từ khi bắt đầu mạng, một cuộc chiến đã nổ ra giữa những người hỗ trợ mạng chuyển mạch gói (không kết nối) và những người hỗ trợ mạng chuyển mạch (hướng kết nối ). Những người đề xuất chính của chuyển mạch gói đến từ cộng đồng Internet. Trong một thiết kế không kết nối, mọi gói tin được định tuyến độc lập với mọi gói tin khác. Kết quả là, nếu một số bộ định tuyến bị hỏng trong một phiên, sẽ không có hại gì nếu hệ thống có thể tự động cấu hình lại để các gói tin tiếp theo có thể tìm ra một số lộ trình khác đến đích, ngay cả khi nó khác với lộ trình đã được định tuyến.

gói tin trước được dùng. Trong mạng chuyển đổi gói tin, nếu quá nhiều gói tin đến bộ định tuyến trong một khoảng thời gian nào đó, bộ định tuyến sẽ bị nghẽn và có lẽ mất gói tin. Cuối cùng người gửi sẽ nhận ra điều này và gửi lại dữ liệu, nhưng chất lượng dịch vụ có thể kém trừ khi ứng dụng giải thích cho sự thay đổi này.

Trại chuyển mạch đến từ thế giới của các công ty điện thoại. Trong hệ thống điện thoại, người gọi phải quay số của bên được gọi và chờ kết nối trước khi nói hoặc gửi dữ liệu. Thiết lập kết nối này thiết lập một tuyến đường thông qua hệ thống điện thoại được duy trì cho đến khi cuộc gọi chấm dứt. Tất cả các từ hoặc gói tin đều theo cùng một tuyến đường. Nếu một đường dây hoặc công tắc trên đường đi bị tắt, cuộc gọi sẽ bị hủy bỏ, khiến nó ít chịu lỗi hơn so với thiết kế không kết nối.

Chuyển mạch có thể hỗ trợ chất lượng dịch vụ dễ dàng hơn. Bằng cách thiết lập trước một kết nối, mạng con có thể dành riêng băng thông liên kết, không gian bộ đệm chuyển mạch, và thời gian CPU. Nếu một cố gắng được thực hiện để thiết lập một cuộc gọi và không đủ tài nguyên, cuộc gọi bị từ chối và người gọi nhận được một loại tín hiệu bận. Bằng cách này, một khi một kết nối đã được thiết lập, kết nối sẽ nhận được dịch vụ tốt.

Điều ngạc nhiên ở Hình 1-19 là mạng lõi có cả thiết bị chuyển mạch gói và mạch. Điều này cho thấy mạng di động đang trong giai đoạn chuyển tiếp, các công ty điện thoại có thể thực hiện một hoặc đôi khi cả hai phương án thay thế. Các mạng di động cũ sử dụng lõi chuyển mạch theo kiểu mạng điện thoại truyền thống để thực hiện cuộc gọi thoại. Di sản này được thấy trong mạng UMTS với các thành phần MSC (Trung tâm chuyển mạch di động), GMSC (Trung tâm chuyển mạch di động Gateway) và M

# Mạng di động thế hệ đầu: 1G, 2G và 3G

Kiến trúc mạng di động đã thay đổi rất nhiều trong 50 năm qua cùng với sự phát triển vượt bậc của nó. Hệ thống điện thoại thế hệ đầu tiên truyền cuộc gọi thoại dưới dạng tín hiệu (tương tự) thay vì chuỗi bit (kỹ thuật số ). AMPS (Hệ thống điện thoại di động tiên tiến) được triển khai tại Mỹ năm 1982, là hệ thống thế hệ đầu tiên được sử dụng rộng rãi. Hệ thống điện thoại thế hệ thứ hai chuyển sang truyền cuộc gọi thoại dưới dạng kỹ thuật số để tăng dung lượng, cải thiện an ninh và

Thế hệ thứ ba, hay 3G, được triển khai lần đầu tiên vào năm 2001, cung cấp cả dịch vụ thoại kỹ thuật số và dữ liệu số băng thông rộng. Chúng cũng có rất nhiều thuật ngữ và tiêu chuẩn khác nhau để lựa chọn. 3G được ITU (một cơ quan tiêu chuẩn quốc tế mà chúng ta sẽ thảo luận sau trong chương này) định nghĩa là cung cấp tốc độ ít nhất 2 Mbps cho người dùng di động hoặc đi bộ và 384 kb/g trong phương tiện di chuyển. UMTS là hệ thống 3G chính được triển khai

Các phiên bản trong tương lai sẽ sử dụng nhiều ăng-ten và radio để cung cấp tốc độ cao hơn nữa cho người dùng.

The scarce resource in 3G systems, as in 2G and 1G systems before them, is radio spectrum. Governments license the right to use parts of the spectrum to the mobile phone network operators, often using a spectrum auction in which network operators submit bids. Having a piece of licensed spectrum makes it easier to design and operate systems, since no one else is allowed to transmit on that spectrum, but it often costs a serious amount of money. In the United Kingdom in 2000, for example, five 3G licenses were auctioned for a total of about \$40 billion.

Chính sự khan hiếm sóng phổ đã dẫn đến thiết kế mạng di động được mô tả trong Hình 1-21, hiện nay được sử dụng cho mạng điện thoại di động. Để kiểm soát nhiễu sóng vô tuyến giữa người dùng, vùng phủ sóng được chia thành các ô. Trong một ô, người dùng được chỉ định các kênh không gây nhiễu lẫn nhau và không gây nhiễu quá nhiều cho các ô lân cận. Điều này cho phép tái sử dụng sóng phổ hoặc tần số ở các ô lân cận, làm tăng dung lượng của mạng. Trong các hệ thống 1G, mang mỗi cuộc gọi trên một dải tần số cụ thể, tần số được lựa chọn cẩn thận để không xung đột với các ô lân cận. Bằng cách này, một tần số nhất định chỉ có thể được tái sử dụng một lần trong một số ô. Các hệ thống 3G hiện đại cho phép mỗi ô sử dụng tất cả tần số, nhưng theo cách có thể gây nhiễu ở mức độ chấp nhận được đối với các ô lân cận. Có nhiều biến thể trong thiết kế di động, bao gồm việc sử dụng ăng-ten định hướng hoặc có rãnh trên tháp di động để giảm nhiễu hơn nữa, nhưng ý tưởng cơ bản là như nhau.

![](images/568f1045edc6edb4d3dc8bbb0ef0d4e95b165a661aeb8ffc6d958280c5292d06.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ô"] --> B["Ô 1"]
B --> C["Ô 2"]
C --> D["Ô 3"]
D --> E["Ô 4"]
E --> F["Ô 5"]
F --> G["Ô 6"]
G --> H["Ô 7"]
H --> I["Ô 8"]
I --> J["Trạm cơ sở"]
```
</details>

Hình 1-21. Thiết kế mạng di động của mạng điện thoại di động.

# Mạng di động hiện đại: 4G và 5G

Mạng điện thoại di động được định sẵn sẽ đóng một vai trò lớn trong các mạng trong tương lai.Hiện nay chúng liên quan nhiều hơn đến các ứng dụng băng thông rộng di động (ví dụ: truy cập Web từ điện thoại) hơn là các cuộc gọi thoại, và điều này có ý nghĩa lớn đối với các giao diện không khí, cốt lõi

4G, sau này là 4G (Long Term Evolution) công nghệ cung cấp tốc độ nhanh hơn, xuất hiện vào cuối những năm 2000.

Mạng 4G LTE nhanh chóng trở thành phương thức truy cập Internet di động chủ yếu vào cuối những năm 2000, vượt xa các đối thủ cạnh tranh như 802.16, đôi khi còn được gọi là WiMAX. Các công nghệ 5G hứa hẹn tốc độ nhanh hơn-lên đến 10 Gbps-và hiện đang được triển khai trên diện rộng vào đầu những năm 2020. Một trong những điểm khác biệt chính giữa các công nghệ này là phổ tần số mà chúng dựa vào. Ví dụ, 4G sử dụng dải tần số lên đến 20 MHz; ngược lại, 5G được thiết kế để hoạt động ở dải tần số cao hơn nhiều, lên đến 6 GHz. Thách thức khi chuyển sang tần số cao hơn là tín hiệu tần số cao hơn không truyền đi xa như tần số thấp hơn, vì vậy công nghệ này phải tính đến sự suy giảm tín hiệu, nhiễu và lỗi sử dụng các thuật toán và công nghệ mới hơn, bao gồm các mảng ăng-ten nhiều đầu vào và nhiều đầu ra (MIMO ). Các sóng vi ba ngắn ở tần số này cũng dễ dàng bị nước hấp thụ, đòi hỏi phải nỗ lực đặc biệt để chúng hoạt động khi trời mưa.

# 1.4.3 Mạng không dây (WiFi)

Gần như ngay khi máy tính xách tay xuất hiện, nhiều người mơ ước được bước vào văn phòng và kỳ diệu thay máy tính xách tay của họ được kết nối với Internet. Nhiều nhóm khác nhau đã làm việc trong nhiều năm để đạt được mục tiêu này. Cách tiếp cận thực tế nhất là trang bị cho cả văn phòng và máy tính xách tay các máy phát và thu phát vô tuyến tầm ngắn để cho phép họ nói chuyện.

Công việc trong lĩnh vực này nhanh chóng dẫn đến việc các mạng LAN không dây được nhiều công ty tiếp thị. Vấn đề là không có hai trong số chúng tương thích. Sự gia tăng của các tiêu chuẩn có nghĩa là một máy tính được trang bị một thương hiệu

/$X$
/
radio sẽ không hoạt động trong một căn phòng được trang bị một thương hiệu

/$Y$
/
Vào giữa những năm 1990, ngành công nghiệp đã quyết định rằng một tiêu chuẩn LAN không dây có thể là một ý tưởng tốt, vì vậy Ủy ban IEEE đã tiêu chuẩn hóa các LAN có dây đã được giao nhiệm vụ xây dựng một tiêu chuẩn LAN không dây.

Quyết định đầu tiên dễ nhất: gọi nó là gì. Tất cả các chuẩn LAN khác được tạo ra bởi hội đồng tiêu chuẩn 802 của IEEE có các con số như 802.1, 802.2, và 802.3, lên đến 802.10, vì vậy chuẩn LAN không dây được đặt tên là 802.11. Thật sự tuyệt vời. Một tên lóng phổ biến cho nó là WiFi, nhưng nó là một tiêu chuẩn quan trọng và xứng đáng được tôn trọng, vì vậy chúng tôi sẽ gọi nó bằng tên chính thức hơn, 802.11. Nhiều biến thể và phiên bản của tiêu chuẩn 802.11 đã xuất hiện và phát triển trong những năm qua.

Sau khi đã quyết định được cái tên, phần còn lại sẽ khó khăn hơn. Vấn đề đầu tiên là tìm ra một băng tần thích hợp, tốt nhất là trên toàn thế giới. Cách tiếp cận này trái ngược với cách được sử dụng trong mạng điện thoại di động. Thay vì sử dụng phổ được cấp phép đắt tiền, hệ thống 802.11 hoạt động trong các băng tần không được cấp phép như băng tần ISM (Công nghiệp, Khoa học và Y tế) được xác định bởi ITU-R (ví dụ 902-928 MHz

Tất nhiên, điều này có nghĩa là radio 802.11 có thể thấy mình cạnh tranh với điện thoại không dây, cửa gara mở, và lò vi sóng. Vì vậy, trừ khi các nhà thiết kế nghĩ rằng mọi người muốn gọi đến cửa gara của họ, điều quan trọng là phải làm đúng.

Mạng 802.11 có các khách hàng như laptop và điện thoại di động, cũng như cơ sở hạ tầng gọi là AP (điểm truy cập) được lắp đặt trong các tòa nhà. Các điểm truy cập đôi khi được gọi là trạm cơ sở. Các điểm truy cập kết nối với mạng có dây và mọi liên lạc giữa các khách hàng đều đi qua một điểm truy cập. Các khách hàng ở phạm vi radio cũng có thể nói chuyện trực tiếp, chẳng hạn như hai máy tính trong văn phòng không có điểm truy cập. Cách sắp xếp này được gọi là mạng ad hoc. Nó ít được

![](images/eb207c65cd06d64c8ad0474a19eee8dd1b67e2811c2b27cf712cf66d39d32991.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Điểm truy cập"] --> B["Laptop 1"]
A --> C["Laptop 2"]
A --> D["Laptop 3"]
B --> E["Liên kết không dây"]
C --> F["Liên kết không dây"]
D --> G["Liên kết không dây"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#ccf,đột quỵ:#333
kiểu D điền:#ccf,đột quỵ:#333
```
</details>

(a)

![](images/bf655efb138fa201427f4cc7d195a5c6652e60086d49ef6d9438d132650e86aa.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Laptop"] --> B["Laptop"]
B --> C["Máy tính xách tay"]
C --> D["Liên kết không dây"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

(b)   
Hình 1-22. (a) Mạng không dây có điểm truy cập. (b) Mạng Ad hoc.

Việc truyền tải 802.11 rất phức tạp bởi các điều kiện không dây thay đổi theo những thay đổi nhỏ trong môi trường. Ở tần số được sử dụng cho 802.11, tín hiệu vô tuyến có thể bị phản xạ khỏi các vật thể rắn để nhiều tiếng vang của một lần truyền có thể đến được một người nhận theo những con đường khác nhau. Những tiếng vang có thể triệt tiêu hoặc củng cố lẫn nhau, khiến tín hiệu nhận được dao động rất lớn. Hiện tượng này được gọi là mờ đi multipath, và nó được thể hiện trong Hình 1-23.

Ý tưởng chính để khắc phục các điều kiện không dây thay đổi là sự đa dạng đường dẫn, hay việc gửi thông tin theo nhiều đường dẫn độc lập. Bằng cách này, thông tin có thể được nhận ngay cả khi một trong các đường dẫn bị mờ đi. Những đường dẫn độc lập này thường được xây dựng trong sơ đồ điều chế số được dùng trong phần cứng. Các tùy chọn bao gồm sử dụng tần số khác nhau trên dải cho phép, theo các đường dẫn không gian khác nhau giữa các cặp ăng-ten khác nhau, hoặc lặp lại các bit trong các khoảng thời gian khác nhau.

Các phiên bản khác nhau của 802.11 đã sử dụng tất cả các kỹ thuật này. Tiêu chuẩn ban đầu (1997) xác định một mạng LAN không dây chạy ở 1 Mbps hoặc 2 Mbps bằng cách nhảy giữa các tần số hoặc truyền tín hiệu qua các phổ cho phép. Gần như ngay lập tức, mọi người phàn nàn rằng nó quá chậm, vì vậy công việc bắt đầu trên các tiêu chuẩn nhanh hơn. Thiết kế phổ lan truyền sau đó đã được mở rộng và trở thành các mạng LAN không dây.

![](images/ceb09f492e1a5cbc93699de53f021198c07b76a93621448a4fd1ad1f93822405.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bộ phát không dây"] -->|Nhiều đường dẫn| B["Phản xạ"]
A --> C["Tín hiệu không bị mờ"]
A --> D["Tín hiệu bị mờ"]
B --> E["Bộ thu không dây"]
C --> E
D --> E
```
</details>

Hình 1-23. Phai đa đường.

Tiêu chuẩn 802.11b (1999) chạy với tốc độ lên đến 11 Mbps. Tiêu chuẩn 802.11a (1999) và 802.11g (2003) sau đó chuyển sang một chương trình điều chế khác gọi là OFDM (Orthogonal Frequency Division Multiplexing-Phân chia tần số trực giao). Nó chia một dải rộng của phổ thành nhiều lát hẹp trên đó các bit khác nhau được gửi song song. Chương trình cải tiến này, mà chúng ta sẽ nghiên cứu trong chương trình Chap. 2, tăng tốc độ bit 802.11a/g lên đến 54 Mbps. Đó là một sự gia tăng đáng kể, nhưng mọi người vẫn muốn có nhiều thông lượng hơn để hỗ trợ những nhu cầu sử dụng cao hơn. Các phiên bản gần đây của tiêu chuẩn cung cấp tốc độ dữ liệu cao hơn. 802.11ac được triển khai phổ biến có thể chạy ở 3.5 Gbps. 802.11ad mới hơn có thể chạy ở 7 Gbps, nhưng chỉ trong nhà trong một phòng vì sóng vô tuyến ở tần số nó sử dụng không xuyên qua tường được tốt lắm.

Vì không dây vốn là phương tiện truyền dẫn, radio 802.11 cũng phải giải quyết vấn đề nhiều tín hiệu truyền đi cùng lúc sẽ va chạm với nhau, gây cản trở cho việc thu nhận. Để giải quyết vấn đề này, 802.11 sử dụng sơ đồ CSMA (Carrier Sense Multiple Access-Sự tiếp cận đa chiều của sóng mang) dựa trên ý tưởng từ Ethernet có dây cổ điển, trớ trêu thay, sơ đồ này lại được rút ra từ mạng không dây thời kỳ đầu được phát triển ở Hawaii có tên ALOHA. Các máy tính đợi một khoảng thời gian ngẫu nhiên ngắn trước khi truyền tín hiệu và trì hoãn truyền tín hiệu nếu chúng nghe thấy ai đó đang truyền tín hiệu. Sơ đồ này khiến hai máy tính ít có khả năng truyền tín hiệu cùng lúc. Tuy nhiên, sơ đồ này không hoạt động tốt như trong trường hợp mạng có dây. Để hiểu tại sao, hãy xem Hình 1-24. Giả sử máy tính đó đang truyền tín hiệu từ một máy tính khác, thì có thể nó sẽ không truyền được tín hiệu từ máy tính khác.

/$A$
/
đang truyền tới máy tính

/$B$
/
, nhưng phạm vi vô tuyến của

/$A$
/
bộ phát của nó quá ngắn để có thể kết nối với máy tính

/$C$
/
. Nếu

/$C$
/
muốn truyền tới

/$B$
/
Nó có thể nghe trước khi bắt đầu, nhưng việc nó không nghe thấy gì không có nghĩa là việc truyền dẫn sẽ thành công.

/$C$
/
để nghe

/$A$
/
Trước khi bắt đầu gây ra một số va chạm. Sau bất kỳ va chạm nào, người gửi sau đó chờ đợi một sự chậm trễ ngẫu nhiên, dài hơn và truyền lại gói tin. Mặc dù điều này và một số vấn đề khác, sơ đồ hoạt động đủ tốt trong thực tế.

Mobility cũng đặt ra một thách thức khác. Nếu một khách hàng di động được di chuyển ra khỏi điểm truy cập mà nó đang sử dụng và vào phạm vi của một điểm truy cập khác, bằng một cách nào đó

![](images/bb77217d830a18eb5b36d45346b0f7ee41469de8927612bd9a90b665ab060eb9.jpg)

<chi tiết>
<summary>text_image</summary>

Phạm vi đài của A
A
B
C
Phạm vi đài của C
</details>

Hình 1-24. Phạm vi của một radio đơn lẻ có thể không bao trùm toàn bộ hệ thống.

Giải pháp là một mạng 802.11 có thể bao gồm nhiều ô, mỗi ô có một điểm truy cập riêng và một hệ thống phân phối kết nối các ô. Hệ thống phân phối thường là Ethernet chuyển mạch, nhưng nó có thể sử dụng bất kỳ công nghệ nào. Khi khách hàng di chuyển, họ có thể tìm một điểm truy cập khác với tín hiệu tốt hơn điểm hiện đang sử dụng và thay đổi liên kết của họ. Từ bên ngoài, toàn bộ hệ thống trông giống như một mạng LAN có dây duy nhất.

Tính di động của 802.11 có giá trị hạn chế so với tính di động của mạng điện thoại di động. Thông thường, 802.11 được sử dụng bởi khách du lịch đi từ địa điểm cố định này sang địa điểm cố định khác, thay vì được sử dụng khi di chuyển. Tính di động không thực sự cần thiết cho việc di chuyển. Ngay cả khi tính di động của 802.11 được sử dụng, nó vẫn mở rộng trên một mạng 802.11, có thể bao phủ nhiều nhất một tòa nhà lớn. Các kế hoạch trong tương lai sẽ cần phải cung cấp tính di động trên các mạng khác nhau và trên các công nghệ khác nhau (ví dụ, 802.21, liên quan đến việc bàn giao giữa mạng có dây và không dây).

Cuối cùng, có một vấn đề về bảo mật. Vì truyền dẫn không dây được phát sóng, nên các máy tính gần đó dễ dàng nhận được các gói thông tin không dành cho chúng. Để ngăn chặn điều này, tiêu chuẩn 802.11 bao gồm một chương trình mã hóa được gọi là WEP (Bảo mật tương đương có dây ). Ý tưởng là làm cho bảo mật không dây giống như bảo mật có dây. Đó là một ý tưởng hay, nhưng thật không may, chương trình này thiếu sót và sớm bị phá vỡ (Borisov và cộng sự, 2001).

802.11 đã tạo ra một cuộc cách mạng trong mạng không dây và sẽ còn tiếp diễn. Ngoài các tòa nhà, nó hiện đang phổ biến trong tàu hỏa, máy bay, thuyền và ô tô để mọi người có thể lướt Internet bất cứ nơi nào họ đến. Điện thoại di động và mọi hình thức khác

Trong chương 4, chúng ta sẽ bàn về các công nghệ điện tử tiêu dùng, từ máy chơi game đến máy ảnh kỹ thuật số, có thể giao tiếp với nó. Thậm chí, 802.11 còn hội tụ với các loại công nghệ di động khác; một ví dụ nổi bật về hội tụ này là LTE-Unlicensed (LTE-U), một bản chuyển thể của công nghệ mạng di động LTE 4G cho phép nó hoạt động trong phổ không được cấp phép, thay thế cho WiFi "điểm nóng" do ISP sở hữu

# 1.5 GIAO THỨC MẠNG

Chúng ta sẽ bắt đầu phần này bằng thảo luận về mục tiêu thiết kế của các giao thức mạng khác nhau. Sau đó, chúng ta sẽ khám phá một khái niệm trung tâm trong thiết kế giao thức mạng: phân lớp. Sau đó, chúng ta sẽ nói về các dịch vụ định hướng kết nối so với không kết nối, cũng như các nguyên thủy dịch vụ cụ thể hỗ trợ các dịch vụ này.

# 1.5.1 Mục tiêu thiết kế

Các giao thức mạng thường có chung một tập hợp các mục tiêu thiết kế, bao gồm độ tin cậy (khả năng phục hồi sau các lỗi, lỗi hoặc lỗi); phân bổ tài nguyên (chia sẻ quyền truy cập vào một tài nguyên chung, hạn chế); khả năng phát triển (cho phép triển khai từng bước các cải tiến giao thức theo thời gian); và bảo mật (bảo vệ mạng chống lại nhiều loại tấn công khác nhau).

# Độ tin cậy

Một số vấn đề thiết kế chính xảy ra trong mạng máy tính sẽ xuất hiện trong lớp này qua lớp khác. Dưới đây, chúng tôi sẽ đề cập ngắn gọn những vấn đề quan trọng hơn.

Độ tin cậy là vấn đề thiết kế để tạo ra một mạng lưới hoạt động chính xác ngay cả khi nó bao gồm một tập hợp các bộ phận không đáng tin cậy. Hãy nghĩ về các bit của một gói dữ liệu di chuyển qua mạng. Có khả năng một số bit này sẽ bị hỏng (bị đảo ngược) do nhiễu điện ngẫu nhiên, tín hiệu không dây ngẫu nhiên, lỗi phần cứng, lỗi phần mềm, v. v. Làm thế nào để chúng ta có thể tìm ra và sửa chữa những lỗi này?

Một cơ chế tìm lỗi trong thông tin nhận được dùng mã để phát hiện lỗi. Thông tin nhận không chính xác sau đó có thể được truyền lại cho đến khi nhận chính xác. Các mã mạnh hơn cho phép sửa lỗi, trong đó thông điệp chính xác được phục hồi từ các bit có thể không chính xác ban đầu nhận được. Cả hai cơ chế này hoạt động bằng cách thêm thông tin dư thừa. Chúng được dùng ở các lớp thấp, để bảo vệ các gói tin được gửi qua các liên kết riêng lẻ, và các lớp cao, để kiểm tra xem nội dung đúng đã được nhận hay chưa.

Một vấn đề khác về độ tin cậy là tìm ra một con đường làm việc thông qua một mạng lưới.Thông thường, có nhiều con đường giữa một nguồn và đích đến, và trong một mạng lưới lớn,

Có thể có một số liên kết hoặc bộ định tuyến bị hỏng. Ví dụ, giả sử mạng bị tắt ở Berlin. Gói tin gửi từ London đến Rome qua Berlin sẽ không được thông qua, nhưng chúng ta có thể gửi gói tin từ London đến Rome qua Paris. Mạng sẽ tự động đưa ra quyết định này. Chủ đề này được gọi là định tuyến.

# Phân bổ tài nguyên

Vấn đề thiết kế thứ hai là phân bổ nguồn lực. Khi mạng lưới trở nên lớn hơn, các vấn đề mới sẽ xuất hiện. Các thành phố có thể bị ùn tắc giao thông, thiếu số điện thoại và dễ bị lạc đường. Không nhiều người gặp phải những vấn đề này trong khu phố của họ, nhưng toàn thành phố có thể là một vấn đề lớn. Các thiết kế tiếp tục hoạt động tốt khi mạng lưới lớn hơn được cho là có thể mở rộng. Mạng cung cấp dịch vụ cho các máy chủ bằng cách sử dụng các nguồn lực cơ bản của họ, chẳng hạn như dung lượng của đường truyền. Để làm tốt điều này, họ cần cơ chế phân chia nguồn lực để máy chủ này không can thiệp quá nhiều vào máy chủ khác.

Nhiều thiết kế chia sẻ băng thông mạng một cách động, theo nhu cầu ngắn hạn của các máy chủ, thay vì cho mỗi máy chủ một phần băng thông cố định mà nó có thể hoặc không thể sử dụng. Thiết kế này được gọi là ghép kênh thống kê, có nghĩa là chia sẻ dựa trên thống kê nhu cầu. Nó có thể được áp dụng ở các lớp thấp cho một liên kết đơn lẻ, hoặc ở các lớp cao cho mạng hoặc thậm chí các ứng dụng sử dụng mạng.

Vấn đề phân bổ xảy ra ở mọi cấp độ là làm thế nào để giữ cho người gửi nhanh không làm dữ liệu bị xáo trộn bởi người nhận chậm. Phản hồi từ người nhận đến người gửi thường được sử dụng. Chủ đề này được gọi là kiểm soát luồng. Đôi khi vấn đề là mạng bị quá tải bởi vì quá nhiều máy tính muốn gửi quá nhiều lưu lượng, và mạng không thể cung cấp tất cả. Sự quá tải này của mạng được gọi là tắc nghẽn. Một chiến lược là mỗi máy tính phải giảm nhu cầu về tài nguyên (ví dụ, băng thông) khi gặp tắc nghẽn. Nó cũng có thể được sử dụng trong tất cả các lớp.

Thật thú vị khi thấy mạng lưới có nhiều nguồn lực hơn băng thông đơn thuần. Đối với các mục đích như truyền video trực tiếp, tính kịp thời của việc truyền tải rất quan trọng. Hầu hết các mạng lưới phải cung cấp dịch vụ cho các ứng dụng muốn truyền tải theo thời gian thực này đồng thời cung cấp dịch vụ cho các ứng dụng muốn có thông lượng cao. Chất lượng dịch vụ là tên gọi của các cơ chế dung hòa các nhu cầu cạnh tranh này.

# Khả năng tiến hóa

Một vấn đề thiết kế khác liên quan đến sự phát triển của mạng lưới. Theo thời gian, mạng lưới phát triển lớn hơn và những thiết kế mới xuất hiện cần được kết nối với mạng lưới hiện tại. Gần đây, chúng ta đã thấy cơ chế cấu trúc chính được sử dụng để hỗ trợ thay đổi bằng cách phân chia vấn đề tổng thể và ẩn chi tiết thực hiện: phân lớp giao thức. Có nhiều chiến lược khác dành cho các nhà thiết kế.

Vì có nhiều máy tính trên mạng, mỗi lớp cần một cơ chế để xác định người gửi và người nhận có liên quan đến một thông điệp cụ thể.Cơ chế này được gọi là địa chỉ hoặc đặt tên, tương ứng, trong các lớp thấp và cao.

Một khía cạnh của sự phát triển là các công nghệ mạng khác nhau thường có những hạn chế khác nhau. Ví dụ, không phải tất cả các kênh truyền thông đều giữ nguyên thứ tự các tin nhắn được gửi trên chúng, dẫn đến các giải pháp đánh số tin nhắn. Một ví dụ khác là sự khác biệt về kích thước tối đa của một tin nhắn mà mạng có thể truyền đi. Điều này dẫn đến các cơ chế để tháo rời, truyền đi và sau đó lắp ráp lại các tin nhắn. Chủ đề tổng thể này được gọi là kết nối mạng.

# Bảo mật

Vấn đề thiết kế quan trọng cuối cùng là bảo vệ mạng lưới bằng cách bảo vệ nó trước nhiều loại mối đe dọa khác nhau. Một trong những mối đe dọa mà chúng tôi đã đề cập trước đây là nghe trộm thông tin liên lạc. Cơ chế bảo mật sẽ bảo vệ chống lại mối đe dọa này và được sử dụng trong nhiều lớp. Cơ chế xác thực ngăn ai đó mạo danh người khác. Chúng có thể được sử dụng để phân biệt các trang web ngân hàng giả với các trang web thật, hoặc để mạng di động kiểm tra xem cuộc gọi thực sự đến từ điện thoại của bạn để bạn thanh toán hóa đơn. Các cơ chế khác để bảo vệ tính toàn vẹn ngăn chặn những thay đổi lén lút đối với tin nhắn, chẳng hạn như thay đổi " ghi nợ tài khoản của tôi ".

/$10” to “debit my account \$
/
Tất cả các thiết kế này đều dựa trên mật mã học, mà chúng ta sẽ nghiên cứu trong Chương 8.

# 1.5.2 Phân lớp giao thức

Để giảm thiểu sự phức tạp trong thiết kế, hầu hết các mạng được tổ chức thành một chồng các lớp hoặc các cấp, mỗi lớp được xây dựng trên lớp bên dưới nó. Số lượng lớp, tên của mỗi lớp, nội dung của mỗi lớp và chức năng của mỗi lớp khác nhau giữa các mạng. Mục đích của mỗi lớp là cung cấp các dịch vụ nhất định cho các lớp cao hơn trong khi che chắn các lớp đó khỏi các chi tiết về cách các dịch vụ được cung cấp thực sự được thực hiện. Theo một nghĩa nào đó, mỗi lớp là một loại máy ảo, cung cấp các dịch vụ nhất định cho lớp phía trên nó.

Khái niệm này thực sự là một khái niệm quen thuộc và được sử dụng trong suốt khoa học máy tính, nơi nó được biết đến với nhiều tên khác nhau như che giấu thông tin, các loại dữ liệu trừu tượng, đóng gói dữ liệu và lập trình hướng đối tượng.Ý tưởng cơ bản là một phần mềm (hoặc phần cứng) cụ thể cung cấp dịch vụ cho người dùng nhưng giữ các chi tiết về trạng thái bên trong và các thuật toán ẩn khỏi họ.

Khi lớp

/$n$
/
trên một máy thực hiện cuộc trò chuyện với lớp

/$n$
/
trên một máy khác, các quy tắc và quy ước được sử dụng trong cuộc trò chuyện này được gọi chung là lớp

/$n$
/
Về cơ bản, giao thức là một thỏa thuận giữa các bên liên lạc về cách thức tiến hành giao tiếp. Tương tự, khi một người phụ nữ được giới thiệu với một người đàn ông, cô ta có thể chọn chìa tay ra. Người đó, đến lượt mình, sẽ đưa ra một lời khuyên.

- Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết.

Một mạng lưới năm lớp được minh họa trong Hình 1-25. Các thực thể bao gồm các lớp tương ứng trên các máy khác nhau được gọi là các đồng nghiệp. Các đồng nghiệp có thể là các quy trình phần mềm, thiết bị phần cứng hoặc thậm chí là con người. Nói cách khác, đó là các đồng nghiệp giao tiếp bằng cách sử dụng giao thức để nói chuyện với nhau.

![](images/78c65272a23bcc34953ccb66c58e7c002f71ab736abbf064ec77f60f816c6726.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
sơ đồ con Host_1
A["Lớp 5"] -->|Giao diện lớp 4/5| B["Lớp 4"]
B --> C["Lớp 3"]
C --> D["Lớp 2"]
D --> E["Lớp 1"]
kết thúc

sơ đồ con Host_2
F["Lớp 5"] -->|Giao thức lớp 4| G["Lớp 4"]
G --> H["Lớp 3"]
H --> I["Lớp 2"]
Tôi --> J["Lớp 1"]
kết thúc

C <-->|Giao thức lớp 3| H
D <-->|Giao thức lớp 2| tôi
E <-->|Giao thức lớp 1| J
kiểu Host_1 điền:#f9f,đột quỵ:#333
kiểu Host_2 điền:#f9f,đột quỵ:#333
lưu ý bên phải của H "Giao thức lớp 3"
lưu ý bên phải của I "Giao thức lớp 1"
lưu ý bên phải của J "Giao thức lớp 1"
lưu ý bên phải phần I "Phương tiện vật lý"
```
</details>

Hình 1-25. Các lớp, giao thức và giao diện.

Trong thực tế, không có dữ liệu nào được truyền trực tiếp từ lớp n trên một máy đến lớp n trên một máy khác. Thay vào đó, mỗi lớp truyền dữ liệu và kiểm soát thông tin đến lớp ngay dưới nó, cho đến khi đạt đến lớp thấp nhất. Dưới lớp 1 là môi trường vật lý thông qua đó giao tiếp thực tế xảy ra. Trong Hình 1-25, giao tiếp ảo được thể hiện bằng các đường gạch và giao tiếp vật lý bằng các đường thẳng.

Giữa mỗi cặp lớp liền kề là một giao diện. Giao diện xác định hoạt động và dịch vụ nguyên thủy nào lớp dưới cung cấp cho lớp trên. Khi các nhà thiết kế mạng quyết định bao nhiêu lớp nên bao gồm trong mạng và mỗi lớp nên làm gì, một trong những cân nhắc quan trọng nhất là xác định giao diện sạch giữa các lớp. Để làm vậy, mỗi lớp phải thực hiện một tập hợp các chức năng được hiểu rõ. Ngoài việc giảm thiểu lượng thông tin phải truyền giữa các lớp, các lớp phải rõ ràng và dễ hiểu.

Giao diện cũng làm cho nó đơn giản hơn để thay thế một lớp với một giao thức hoặc thực hiện hoàn toàn khác.Ví dụ, tưởng tượng thay thế tất cả các đường dây điện thoại bằng các kênh vệ tinh bởi vì tất cả những gì được yêu cầu của giao thức mới hoặc thực hiện là nó cung cấp chính xác cùng một tập hợp các dịch vụ cho hàng xóm trên lầu của nó như cũ đã làm.Thông thường các máy chủ khác nhau sử dụng các triển khai khác nhau của cùng một giao thức (thường được viết bởi các công ty khác nhau) Trên thực tế, bản thân giao thức có thể thay đổi trong một số lớp mà không cần các lớp trên và dưới nó thậm chí nhận thấy.

Một tập hợp các lớp và giao thức được gọi là kiến trúc mạng. Đặc tả kỹ thuật của kiến trúc phải chứa đủ thông tin để cho phép một người thực thi viết chương trình hoặc xây dựng phần cứng cho mỗi lớp để nó tuân thủ đúng giao thức thích hợp. Tuy nhiên, cả chi tiết của việc thực thi và đặc tả kỹ thuật của các giao diện đều không phải là một phần của kiến trúc, vì chúng được giấu bên trong máy và không thể nhìn thấy từ bên ngoài. Thậm chí không cần thiết phải có các giao diện giống nhau trên tất cả các máy trong mạng, miễn là mỗi máy có thể sử dụng chính xác tất cả các giao thức. Danh sách các giao thức được sử dụng bởi một hệ thống nào đó, mỗi giao thức một lớp, được gọi là ngăn xếp giao thức. Kiến trúc mạng, ngăn xếp giao thức, và bản thân các giao thức là những chủ đề chính của cuốn sách này.

Một phép loại suy có thể giúp giải thích ý tưởng về giao tiếp đa tầng. Hãy tưởng tượng hai triết gia (các quá trình đồng đẳng ở lớp 3), một trong số họ nói tiếng Urdu và tiếng Anh, một trong số họ nói tiếng Trung và tiếng Pháp. Vì không có ngôn ngữ chung, mỗi người họ đều có một người phiên dịch (các quá trình đồng đẳng ở lớp 2), mỗi người lần lượt liên hệ với một thư ký (các quá trình đồng đẳng ở lớp 1).

Sau đó, người dịch chuyển tin nhắn cho thư ký để truyền đi, ví dụ, bằng fax (giao thức lớp 1 ). Khi tin nhắn đến thư ký kia, nó được chuyển cho người dịch địa phương, người này dịch sang tiếng Pháp và chuyển nó qua giao diện 2/3 cho triết gia thứ hai. Lưu ý rằng mỗi giao thức hoàn toàn độc lập với các giao thức khác miễn là các giao diện không thay đổi. Người dịch có thể tùy ý chuyển từ tiếng Hà Lan sang tiếng Phần Lan, miễn là cả hai đều đồng ý và không thay đổi giao diện của mình với lớp 1 hoặc lớp 3. Tương tự, thư ký có thể chuyển từ email sang điện thoại mà không làm phiền (hoặc thậm chí thông báo) các lớp khác. Mỗi quá trình có thể thêm một số thông tin chỉ dành cho đồng đẳng của nó. Thông tin này không được chuyển lên lớp trên.

Bây giờ hãy xem xét một ví dụ kỹ thuật hơn: làm thế nào để cung cấp thông tin liên lạc cho lớp trên cùng của mạng năm lớp trong Hình 1-27. Một tin nhắn, M, được tạo ra bởi một quá trình ứng dụng chạy trong lớp 5 và được đưa ra cho lớp 4 để truyền. Lớp 4 đặt một tiêu đề ở phía trước của tin nhắn để xác định tin nhắn và sau đó chuyển

![](images/f9b7dfa6eafc27d87cbad7d7fd1f943d90dad22612c6dde7c86ee74c8f8e8a30.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
subgraph_Location_A["Vị trí A"]
Tôi["Tôi thích thỏ"] --> Message["Message"]
L ["L: Dutch<br>Ik vind konijnen leuk"] - -> Thông tin ["Thông tin cho dịch giả từ xa"]
Fax ["# ---L: Dutch<br>Ik vind konijnen leuk"] --> Thông tin ["Thông tin cho thư ký từ xa"]
Tôi --> Triết gia["J'aime bien les lapins"]
L --> Translator["L: Dutch<br>Ik vind konijnen leuk"]
Fax --> Thư ký["Fax#---L: Dutch<br>Ik vind konijnen leuk"]
kết thúc
subgraph_Location_B["Vị trí B"]
J["'Triết gia'"] --> Người phiên dịch
L --> Trình dịch
Thư ký --> Thư ký
kết thúc
Tôi --> J["'Triết gia'"]
J --> L["'Triết gia'"]
L --> Scott["Thư ký"]
Scott --> Fax["Fax#---L: Dutch<br>Ik vind konijnen leuk"]
Scott --> Scott["Thư ký"]
Scott --> J["'Triết gia'"]
J --> J["'Triết gia'"]
kiểu Location_A điền:#f9f,đột quỵ:#333
kiểu Location_B điền:#bbf,đột quỵ:#333
```
</details>

Hình 1-26. Kiến trúc triết gia-dịch giả-thư ký.

kết quả cho lớp 3. Phần đầu bao gồm thông tin điều khiển, như địa chỉ, để cho phép lớp 4 trên máy đích gửi tin nhắn. Các ví dụ khác về thông tin điều khiển được dùng trong một số lớp là số thứ tự (trong trường hợp lớp dưới không bảo tồn thứ tự tin nhắn), kích cỡ, và thời gian.

Trong nhiều mạng, không có giới hạn nào được đặt trên kích thước của các tin nhắn được truyền trong giao thức lớp 4, nhưng gần như luôn luôn có một giới hạn áp đặt bởi giao thức lớp 3. Do đó, lớp 3 phải chia các tin nhắn đến thành các đơn vị nhỏ hơn, gói tin, đặt trước một header lớp 3 cho mỗi gói tin.Trong ví dụ này, M được chia thành hai phần,

/$M_{1}$
/
và

/$M_{2}$
/
, nó sẽ được truyền riêng.

Lớp 3 quyết định những dòng đi nào sẽ được sử dụng và chuyển các gói tin sang lớp 2. Lớp 2 thêm vào mỗi mảnh không chỉ một tiêu đề mà còn một trailer và đưa đơn vị kết quả cho lớp 1 để truyền vật lý. Tại máy nhận, thông điệp di chuyển lên trên, từ lớp này sang lớp khác, với các tiêu đề bị tước đi khi nó tiến triển. Không có tiêu đề nào cho các lớp dưới n được chuyển lên lớp n.

![](images/1423afb15f62736a2d78f0a98e2745bbb0733fb052f325ef80c5aa97b61030e5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy nguồn"] --> B["Lớp 1"]
A --> C["Lớp 2"]
A --> D["Lớp 3"]
A --> E["Lớp 4"]
A --> F["Lớp 5"]
B --> G["H2 H3 H4 M1 T2"]
C --> H["H2 H3 M2 T2"]
D --> I["H3 H4 M1"]
E --> J["H3 H4 M1 T2"]
F --> K["H3 M2"]
G --> L["H4 M1"]
H --> M["H4 M2"]
Tôi --> N["H4 M1"]
J --> O["H4 M2"]
K --> P["H4 M1"]
L --> Q["H4 M2"]
M --> R["H4 M1"]
N --> S["H4 M2"]
O --> T["H4 M1"]
P --> U["H4 M2"]
Q --> V["H4 M1"]
R --> W["H4 M2"]
S --> X["H4 M1"]
T --> Y["H4 M2"]
U --> Z["H4 M1"]
V --> AA["H4 M2"]
W --> AB["H4 M1"]
X --> AC["H4 M2"]
Y --> AD["H4 M1"]
Z --> AE["H4 M2"]
```
</details>

Hình 1-27. Ví dụ về luồng thông tin hỗ trợ giao tiếp ảo trong lớp 5.

Điều quan trọng cần hiểu về Hình 1-27 là mối quan hệ giữa giao tiếp ảo và thực tế và sự khác biệt giữa các giao thức và giao diện. Các quy trình ngang hàng trong lớp 4, ví dụ, về mặt khái niệm nghĩ về giao tiếp của họ là "theo chiều ngang", sử dụng giao thức lớp 4. Mỗi người có thể có các thủ tục được gọi là một cái gì đó như SendToOtherSide và GetFromOtherSide, mặc dù các thủ tục này thực sự giao tiếp với các lớp thấp hơn trên giao diện 3/4, và

Sự trừu tượng hóa quy trình ngang hàng rất quan trọng đối với tất cả các thiết kế mạng. Sử dụng nó, nhiệm vụ không thể quản lý được là thiết kế mạng hoàn chỉnh có thể được chia thành nhiều vấn đề thiết kế nhỏ hơn, có thể quản lý được, cụ thể là thiết kế của từng lớp riêng lẻ. Kết quả là, tất cả các mạng thực đều sử dụng phân lớp.

Cần chỉ ra rằng các lớp thấp hơn của một phân cấp giao thức thường được thực hiện trong phần cứng hoặc firmware.Tuy nhiên, các thuật toán giao thức phức tạp có liên quan, ngay cả khi chúng được nhúng (toàn bộ hoặc một phần) trong phần cứng.

# 1.5.3 Kết nối và độ tin cậy

Các lớp cung cấp hai loại dịch vụ cho các lớp phía trên chúng: định hướng kết nối và không kết nối.Chúng cũng có thể cung cấp các mức độ tin cậy khác nhau.

# Dịch vụ hướng kết nối

Dịch vụ định hướng kết nối được mô phỏng theo hệ thống điện thoại. Để nói chuyện với ai đó, bạn nhấc điện thoại, nhấn phím số, nói chuyện, và sau đó cúp máy. Tương tự, để sử dụng dịch vụ mạng định hướng kết nối, người dùng dịch vụ trước tiên thiết lập kết nối, sử dụng kết nối, và sau đó giải phóng kết nối. Khía cạnh thiết yếu của kết nối là nó hoạt động như một ống: người gửi đẩy các đối tượng (bit) vào một đầu, và người nhận đưa chúng ra ở đầu kia. Trong hầu hết các trường hợp, thứ tự được bảo tồn để các bit đến theo thứ tự chúng được gửi đi.

Trong một số trường hợp khi một kết nối được thiết lập, người gửi, người nhận và mạng con tiến hành đàm phán về các thông số sẽ được sử dụng, chẳng hạn như kích thước tin nhắn tối đa, chất lượng dịch vụ cần thiết và các vấn đề khác. Thông thường, một bên đưa ra đề xuất và bên kia có thể chấp nhận, từ chối hoặc đưa ra đề xuất ngược lại. Mạch là một tên khác cho kết nối với các tài nguyên liên quan, chẳng hạn như băng thông cố định. Điều này có từ mạng điện thoại trong đó mạch là một đường dẫn trên dây đồng mang theo cuộc trò chuyện điện thoại.

# Dịch vụ không kết nối

Trái với dịch vụ hướng kết nối, dịch vụ không kết nối được mô hình hóa theo hệ thống bưu điện. Mỗi thư mang địa chỉ đích đến đầy đủ, và mỗi thư được định tuyến qua các nút trung gian bên trong hệ thống, độc lập với tất cả các thư tiếp theo. Có những tên khác nhau cho các thư trong những bối cảnh khác nhau; một gói tin là một thư ở lớp mạng. Khi các nút trung gian nhận được một thư đầy đủ trước khi gửi nó đến nút tiếp theo, điều này được gọi là chuyển mạch lưu trữ và chuyển tiếp. Một cách khác, trong đó việc truyền tiếp một thư tại một nút bắt đầu trước khi nó được nút tiếp nhận hoàn toàn, được gọi là chuyển mạch cắt qua. Thông thường, khi hai thư được gửi đến cùng một đích, thư đầu tiên được gửi sẽ là thư đầu tiên đến. Tuy nhiên, có thể thư đầu tiên được gửi có thể bị trì hoãn để thư thứ hai đến trước.

Không phải ứng dụng nào cũng yêu cầu kết nối.Ví dụ: những kẻ gửi thư rác gửi thư điện tử đến nhiều người nhận.Dịch vụ không đáng tin cậy (có nghĩa là không được thừa nhận) thường được gọi là dịch vụ dữ liệu (datagram ), tương tự như dịch vụ điện tín, cũng không trả lại sự xác nhận cho người gửi.

# Độ tin cậy

Các dịch vụ hướng đến kết nối và không kết nối có thể được đặc trưng bởi độ tin cậy của chúng. Một số dịch vụ đáng tin cậy theo nghĩa là chúng không bao giờ mất dữ liệu. Thông thường, một dịch vụ đáng tin cậy được thực hiện bằng cách để người nhận biết việc nhận được mỗi tin nhắn để người gửi chắc chắn rằng nó đã đến. Quá trình xác nhận có chi phí và sự chậm trễ, thường đáng giá nhưng đôi khi giá phải trả cho độ tin cậy là quá cao.

Một tình huống điển hình khi một dịch vụ hướng đến kết nối đáng tin cậy là thích hợp là truyền tập tin. Chủ sở hữu tập tin muốn chắc chắn rằng tất cả các bit đến đúng và theo cùng một thứ tự chúng được gửi đi. Rất ít khách hàng truyền tập tin thích một dịch vụ thỉnh thoảng làm xáo trộn hoặc mất một vài bit, ngay cả khi nó nhanh hơn nhiều.

Dịch vụ định hướng kết nối đáng tin cậy có hai biến thể nhỏ: chuỗi thông điệp và luồng byte. Trong biến thể thứ nhất, ranh giới thông điệp được bảo tồn. Khi hai thông điệp 1024 byte được gửi đi, chúng đến dưới dạng hai thông điệp 1024 byte riêng biệt, không bao giờ dưới dạng một thông điệp 2048 byte. Trong biến thể thứ hai, kết nối chỉ là một luồng byte, không có ranh giới thông điệp. Khi byte 2048 đến máy nhận, không có cách nào để biết chúng được gửi dưới dạng một thông điệp 2048 byte, hai thông điệp 1024 byte, hay thông điệp 1 byte 2048. Nếu các trang sách được gửi qua mạng đến bộ sắp chữ ảnh dưới dạng các thông điệp riêng rẽ, có lẽ cần phải bảo tồn ranh giới thông điệp. Mặt khác, để tải phim, chỉ cần một luồng byte từ máy phục vụ đến máy tính người dùng. Ranh giới thông điệp (các cảnh khác nhau) bên trong phim là không thích đáng.

Trong một số trường hợp, bạn sẽ thấy thuận tiện hơn khi không cần thiết lập kết nối để gửi một tin nhắn, nhưng độ tin cậy là điều cần thiết. Dịch vụ dữ liệu-gram được công nhận có thể được cung cấp cho các ứng dụng này. Nó giống như gửi thư đã đăng ký và yêu cầu giấy biên nhận. Khi giấy biên nhận được trả lại, người gửi hoàn toàn chắc chắn rằng thư đã được gửi đến bên muốn gửi và không bị mất trên đường đi. Tin nhắn văn bản trên điện thoại di động là một ví dụ.

Thoạt đầu, khái niệm sử dụng giao tiếp không đáng tin có thể gây nhầm lẫn. Xét cho cùng, tại sao lại có người thực sự thích giao tiếp không đáng tin cậy hơn giao tiếp đáng tin cậy? Trước hết, giao tiếp đáng tin cậy (theo nghĩa của chúng ta, tức là được thừa nhận) có thể không có sẵn trong một lớp nhất định. Ví dụ, Ethernet không cung cấp giao tiếp đáng tin cậy. Gói tin đôi khi có thể bị hỏng khi vận chuyển. Để khắc phục vấn đề này, phải có mức giao thức cao hơn. Đặc biệt, nhiều dịch vụ đáng tin cậy được xây dựng dựa trên dịch vụ dữ liệuagram không đáng tin cậy. Thứ hai, sự chậm trễ vốn có trong việc cung cấp dịch vụ đáng tin cậy có thể không thể chấp nhận được, đặc biệt là trong các ứng dụng thời gian thực như đa phương tiện. Vì những lý do này, cả giao tiếp đáng tin cậy và không đáng tin cậy đều cùng tồn tại.

Trong một số ứng dụng, sự chậm trễ quá cảnh do lời cảm ơn là không thể chấp nhận được. Một ứng dụng như vậy là lưu lượng thoại số hóa (VoIP ). Người dùng VoIP nghe một chút nhiễu trên đường dây nhiều lúc ít gây phiền toái hơn là trải qua sự chậm trễ chờ đợi lời cảm ơn. Tương tự, khi truyền một hội nghị video, việc có vài điểm ảnh sai không thành vấn đề, nhưng hình ảnh giật khi dòng chảy dừng lại và bắt đầu sửa lỗi, hoặc phải chờ lâu hơn để một luồng video hoàn hảo đến, thật khó chịu.

Vẫn còn dịch vụ khác là dịch vụ trả lời yêu cầu. Trong dịch vụ này, người gửi truyền một dữ liệuagram chứa yêu cầu; trả lời chứa câu trả lời. Trả lời yêu cầu thường được dùng để thực hiện liên lạc trong mô hình máy phục vụ khách: máy khách đưa ra yêu cầu, rồi máy phục vụ trả lời. Lấy thí dụ, một máy phục vụ khách gửi một yêu cầu, sau đó máy phục vụ trả lời nó.

Máy khách điện thoại di động có thể gửi truy vấn đến máy chủ bản đồ yêu cầu danh sách các nhà hàng Trung Quốc gần đó, với máy chủ gửi danh sách.

Hình 1-28 tóm tắt các loại dịch vụ đã thảo luận ở trên.

![](images/e4ac29e03b5f4f9e9271f61395c62543f9167923a8c3cecc58e431c4846e2da6.jpg)

<chi tiết>
<summary>text_image</summary>

Dịch vụ
Luồng tin nhắn đáng tin cậy
Luồng byte đáng tin cậy
Kết nối không đáng tin cậy
Gói dữ liệu không đáng tin cậy
Gdatagram được xác nhận
Yêu cầu-trả lời
Ví dụ
Trình tự các trang
Tải phim
Thoại qua IP
Thư rác điện tử
Tin nhắn văn bản
Truy vấn cơ sở dữ liệu
</details>

Hình 1-28. Sáu loại dịch vụ khác nhau.

# 1.5.4 Nguyên thủy dịch vụ

Một dịch vụ được xác định chính thức bởi một tập hợp các nguyên thuỷ (hoạt động) sẵn sàng cho người dùng tiến trình để truy cập dịch vụ. Những nguyên thuỷ này bảo dịch vụ thực hiện một số hành động hoặc báo cáo về một hành động được thực hiện bởi một thực thể ngang hàng. Nếu ngăn xếp giao thức nằm trong hệ điều hành, như thường lệ, các nguyên thuỷ thường là các lời gọi hệ thống. Những lời gọi này gây ra một cái bẫy vào chế độ hạt nhân, sau đó chuyển quyền điều khiển máy sang hệ điều hành để gửi các gói cần thiết.

Tập hợp các nguyên thủy sẵn có phụ thuộc vào bản chất của dịch vụ được cung cấp. Các nguyên thủy cho dịch vụ hướng kết nối khác với các nguyên thủy cho dịch vụ không kết nối. Để lấy một ví dụ tối thiểu về các nguyên thủy dịch vụ có thể cung cấp một luồng byte đáng tin cậy, hãy xem các nguyên thủy được liệt kê trong Hình 1-29. Chúng sẽ quen thuộc với các fan của giao diện ổ cắm Berkeley, vì các nguyên thủy là phiên bản đơn giản hóa của giao diện đó.

Những nguyên thủy này có thể được dùng cho một tương tác yêu cầu-phản hồi trong môi trường máy phục vụ khách. Để minh họa, chúng ta phác thảo một giao thức đơn giản thực hiện dịch vụ bằng cách sử dụng các sơ đồ dữ liệu được thừa nhận.

Đầu tiên, máy phục vụ thực hiện LISTEN để ngụ ý nó sẵn sàng chấp nhận kết nối đến. Một cách thông thường để thực hiện LISTEN là làm cho nó thành một cuộc gọi chặn hệ thống. Sau khi thực hiện nguyên bản, tiến trình phục vụ bị chặn (bị đóng) cho đến khi có yêu cầu kết nối xuất hiện.

Tiếp theo, tiến trình khách thực hiện kết nối để thiết lập kết nối với máy phục vụ. Cuộc gọi kết nối cần xác định ai cần kết nối, vì vậy nó có thể có tham số cho địa chỉ của máy phục vụ. Hệ điều hành sau đó thường gửi một

<table><tr><td>Primitive</td><td>Meaning</td></tr><tr><td>LISTEN</td><td>Block waiting for an incoming connection</td></tr><tr><td>CONNECT</td><td>Establish a connection with a waiting peer</td></tr><tr><td>ACCEPT</td><td>Accept an incoming connection from a peer</td></tr><tr><td>RECEIVE</td><td>Block waiting for an incoming message</td></tr><tr><td>SEND</td><td>Send a message to the peer</td></tr><tr><td>DISCONNECT</td><td>Terminate a connection</td></tr></table>

Hình 1-29. Sáu dịch vụ nguyên thủy cung cấp dịch vụ hướng kết nối đơn giản.

Gói tin tới đối tác ngang hàng yêu cầu nó kết nối, như được hiển thị bởi (1) trong Hình 1-30. Quá trình khách bị tạm dừng cho đến khi có phản hồi.

![](images/135deea2d622eec22b7d5154bb0a2bd105ed388b64197e1365364d79d497a75d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy khách"] --|Yêu cầu kết nối| B["Máy chủ"]
A -->|Chấp nhận phản hồi| B
A -->|Yêu cầu dữ liệu| B
A -->|Trả lời| B
A -->|Ngắt kết nối| B
A -->|Ngắt kết nối| B
C["Hệ điều hành"] --> D["Hạt nhân"]
C --> E["Ngăn xếp giao thức"]
C --> F["Trình điều khiển"]
G["Quy trình hệ thống"] --> H["Hạt nhân"]
G --> I["Ngăn xếp giao thức"]
G --> J["Trình điều khiển"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
```
</details>

Hình 1-30. Một tương tác giữa máy khách và máy chủ đơn giản bằng cách sử dụng các gói dữ liệu được xác nhận.

Khi gói tin đến máy phục vụ, hệ điều hành thấy gói tin đang yêu cầu kết nối. Nó kiểm tra xem có một bộ lắng nghe không, và nếu có, nó bỏ chặn bộ lắng nghe. Tiến trình phục vụ có thể thiết lập kết nối với cuộc gọi ACCEPT. Nó gửi một đáp ứng (2) trở lại tiến trình khách để chấp nhận kết nối. Đáp ứng này đến, sau đó giải phóng trình khách. Lúc này, cả trình khách và máy phục vụ đều đang chạy và đã thiết lập kết nối.

Một sự tương tự rõ ràng giữa giao thức này và đời sống thực tế là một khách hàng (khách hàng) gọi cho giám đốc dịch vụ khách hàng của một công ty. Vào đầu ngày, người quản lý dịch vụ ngồi cạnh điện thoại phòng khi nó đổ chuông. Sau đó, một khách hàng gọi điện. Khi người quản lý nhấc điện thoại lên, kết nối được thiết lập.

Bước tiếp theo là để máy phục vụ thực hiện TIẾP NHẬN để chuẩn bị chấp nhận yêu cầu đầu tiên. Bình thường, máy phục vụ làm điều này ngay khi được giải phóng khỏi DANH-SÁCH, trước khi sự xác nhận có thể trở lại với máy khách. Cuộc gọi TIẾP NHẬN chặn máy phục vụ.

Sau đó trình khách thực hiện GỬI để truyền yêu cầu của nó (3 ), theo sau là thực hiện TIẾP NHẬN để nhận đáp ứng. Sự đến của gói tin yêu cầu tại máy phục vụ giải phóng máy phục vụ để nó có thể xử lý yêu cầu. Sau khi nó đã làm xong,

máy phục vụ dùng GỠ GỎI để trả lời cho ứng dụng khách (4).

Khi trình khách hoàn tất, nó thực hiện kết nối để kết thúc kết nối (5 ). Thông thường, kết nối ban đầu là cuộc gọi chặn, ngừng trình khách, và gửi gói tin cho máy phục vụ nói kết nối không còn cần thiết nữa. Khi máy phục vụ nhận gói tin, nó cũng phát hành kết nối riêng của nó, ghi nhận trình khách và nhả kết nối (6 ). Khi gói tin của máy phục vụ trở về máy khách, tiến trình trình khách được nhả và kết nối bị hỏng. Tóm lại, đây là cách giao tiếp hướng kết nối hoạt động.

Tất nhiên, cuộc sống không đơn giản như vậy. Nhiều thứ có thể xảy ra ở đây. Thời điểm có thể không đúng (ví dụ, kết nối được thực hiện trước khi có danh sách), các gói tin có thể bị mất, và nhiều vấn đề khác nữa. Chúng ta sẽ xem xét những vấn đề này rất chi tiết sau, nhưng tạm thời, Hình 1-30 tóm tắt ngắn gọn cách thức giao tiếp giữa máy chủ khách hàng với các biểu đồ dữ liệu được thừa nhận để chúng ta có thể bỏ qua các gói tin bị mất.

Vì cần sáu gói để hoàn thành giao thức này, người ta có thể tự hỏi tại sao không dùng giao thức không kết nối thay thế. Câu trả lời là trong một thế giới hoàn hảo, nó có thể là như vậy, trong trường hợp đó chỉ cần hai gói: một cho yêu cầu và một cho câu trả lời. Tuy nhiên, khi đối mặt với những tin nhắn lớn theo cả hai hướng (ví dụ một tập tin megabyte), lỗi truyền dẫn, và các gói tin bị mất, tình hình thay đổi. Nếu câu trả lời bao gồm hàng trăm gói tin, một số trong đó có thể bị mất trong quá trình truyền, làm sao khách hàng biết được liệu có thiếu một số gói nào đó không? Làm sao khách hàng biết liệu gói tin cuối cùng nhận được có thực sự là gói tin cuối cùng được gửi đi hay không? Giả sử khách hàng muốn một tập tin thứ hai. Làm sao khách hàng có thể nhận ra gói tin thứ nhất từ tập tin thứ hai từ một gói tin thứ nhất bị mất từ tập tin thứ nhất đột nhiên tìm được đường đến với khách hàng? Nói tóm lại, trong thế giới thực, một giao thức đáp-yêu cầu đơn giản trên một mạng không đáng tin cậy thường không đủ. Trong Chương 3, chúng ta sẽ nghiên cứu chi tiết nhiều giao thức có thể khắc phục những vấn đề này và các vấn đề khác. Lúc này, chỉ cần nói rằng có một luồng byte đáng tin cậy, có thứ tự giữa các tiến trình đôi khi lại rất thuận tiện.

# 1.5.5 Mối quan hệ của dịch vụ với giao thức

Dịch vụ và giao thức là những khái niệm riêng biệt. Sự khác biệt này quan trọng đến mức chúng ta cần nhấn mạnh lại ở đây. Dịch vụ là tập hợp các nguyên thủy (thao tác) mà một lớp cung cấp cho lớp bên trên nó. Dịch vụ xác định những thao tác mà lớp đó có thể thực hiện thay mặt người dùng, nhưng nó không nói gì về cách thực hiện các thao tác này. Dịch vụ liên quan đến giao diện giữa hai lớp, với lớp dưới là nhà cung cấp dịch vụ và lớp trên là người dùng dịch vụ. Dịch vụ sử dụng lớp dưới để cho phép lớp trên thực hiện công việc của nó.

Ngược lại, giao thức là một tập hợp các quy tắc điều chỉnh định dạng và ý nghĩa của các gói tin hoặc tin nhắn được trao đổi bởi các thực thể ngang hàng trong một lớp.Các thực thể sử dụng các giao thức để thực hiện các định nghĩa dịch vụ của họ.Các giao thức này miễn phí.

Thay đổi giao thức theo ý muốn, miễn là họ không thay đổi dịch vụ hiển thị cho người dùng của họ. Bằng cách này, dịch vụ và giao thức được tách rời hoàn toàn. Đây là một khái niệm quan trọng mà bất kỳ nhà thiết kế mạng nào cũng nên hiểu rõ.

Để lặp lại điểm quan trọng này, các dịch vụ liên quan đến giao diện giữa các lớp, như được minh họa trong Hình 1-31. Ngược lại, các giao thức liên quan đến các gói tin được gửi giữa các thực thể ngang hàng trên các máy khác nhau. Điều rất quan trọng là không nhầm lẫn hai thứ này.

![](images/1b5ed590885c47075739e101c6d6bca76e9f829b5ed7ebcf5beb2df5164a257a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Lớp k"] -->|Dịch vụ được cung cấp bởi lớp k| B ["Lớp k + 1"]
B -->|Giao thức| C["Lớp k"]
C -->|Dịch vụ được cung cấp bởi lớp k| A
A -->|Dịch vụ theo lớp k| D ["Lớp k-1"]
D -->|Cung cấp dịch vụ theo lớp k| A
```
</details>

Hình 1-31. Mối quan hệ giữa một dịch vụ và một giao thức.

Một sự tương tự với ngôn ngữ lập trình là đáng để làm. Một dịch vụ giống như một kiểu dữ liệu trừu tượng hoặc một đối tượng trong ngôn ngữ hướng đối tượng. Nó xác định các thao tác có thể được thực hiện trên một đối tượng nhưng không xác định cách thực hiện các thao tác này. Ngược lại, một giao thức liên quan đến việc thực hiện dịch vụ và vì vậy người dùng dịch vụ không thể nhìn thấy.

Nhiều giao thức cũ không phân biệt dịch vụ và giao thức. Trên thực tế, một lớp điển hình có thể có một GÓI ĐÓNG dịch vụ nguyên thuỷ với người dùng cung cấp con trỏ đến gói tin được lắp ráp hoàn toàn. Sự sắp xếp này có nghĩa là mọi thay đổi về giao thức sẽ được người dùng nhìn thấy ngay lập tức. Hầu hết các nhà thiết kế mạng hiện nay coi thiết kế như thế là một sai lầm nghiêm trọng.

# 1.6 MÔ HÌNH THAM KHẢO

Thiết kế giao thức nhiều lớp là một trong những khái niệm trừu tượng chính trong thiết kế mạng. Một trong những câu hỏi chính là xác định chức năng của mỗi lớp và sự tương tác giữa chúng. Hai mô hình phổ biến là mô hình tham chiếu TCP/IP và mô hình tham chiếu OSI. Chúng ta sẽ thảo luận về từng mô hình dưới đây, cũng như mô hình chúng ta sử dụng cho phần còn lại của cuốn sách này, mô hình này tạo ra một khoảng giữa giữa chúng.

# 1.6.1 Mô hình tham chiếu OSI

Mô hình OSI (trừ môi trường vật lý) được thể hiện trong Hình 1-32. Mô hình này dựa trên đề xuất của Tổ chức Tiêu chuẩn Quốc tế (ISO) như là bước đầu tiên hướng tới tiêu chuẩn hóa quốc tế các giao thức được sử dụng.

Nó được gọi là mô hình tham chiếu ISO OSI (Open Systems Interconnection) vì nó liên quan đến việc kết nối các hệ thống mở-nghĩa là các hệ thống mở để giao tiếp với các hệ thống khác. Chúng ta sẽ gọi nó là mô hình OSI.

![](images/2baadebf37d9403d7159670b2f000751c4069baa44917caeef970b142fb3e362.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1: Máy chủ vật lý A"] --> B["2: Liên kết dữ liệu"]
B --> C["3: Mạng"]
C --> D["4: Vận chuyển"]
D --> E["5: Phiên"]
E --> F["6: Trình bày"]
F --> G["7: Ứng dụng"]

Lớp sơ đồ con
H["Mạng"] --> I["Liên kết dữ liệu"]
kết thúc

sơ đồ con Host_A
J["Máy chủ vật lý A"] --> K["Liên kết dữ liệu"]
kết thúc

sơ đồ con Host_B
L["Bộ định tuyến vật lý"] --> M["Liên kết dữ liệu"]
kết thúc

N["Giao thức mạng con nội bộ"] --> O["Mạng"]
O --> P["Liên kết dữ liệu"]
P --> Q["Liên kết dữ liệu"]
Q --> R["Mạng"]
R --> S["Vận chuyển"]
S --> T["SPDU"]
T --> U["PPDU"]
U --> V["APDU"]

kiểu A điền:#f9f,đột quỵ:#333
tô màu kiểu B:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
tô màu kiểu D:#f9f,đột quỵ:#333
kiểu E điền:#f9f,đột quỵ:#333
tô màu kiểu F:#f9f,đột quỵ:#333
kiểu G tô:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
kiểu tôi điền:#f9f,đột quỵ:#333
kiểu J điền:#f9f,đột quỵ:#333
kiểu K điền:#f9f,đột quỵ:#333
tô màu kiểu L:#f9f,đột quỵ:#333
kiểu M điền:#f9f,đột quỵ:#333
kiểu N điền:#f9f,đột quỵ:#333
tô màu kiểu O:#f9f,đột quỵ:#333
kiểu P điền:#f9f,đột quỵ:#333
kiểu Q điền:#f9f,đột quỵ:#333
kiểu R điền:#f9f,đột quỵ:#333
kiểu S tô màu:#f9f,đột quỵ:#333
kiểu T điền:#f9f,đột quỵ:#333
kiểu chữ U điền:#f9f,đột quỵ:#333
tô màu kiểu V:#f9f,đột quỵ:#333
```
</details>

Hình 1-32. Mô hình tham chiếu OSI

Mô hình OSI có bảy lớp.Các nguyên tắc đã được áp dụng để đạt được bảy lớp có thể được tóm tắt ngắn gọn như sau:

1. Một lớp nên được tạo ra khi cần một trừu tượng khác.
2. Mỗi lớp phải thực hiện một chức năng được xác định rõ ràng.   
3. Chức năng của từng lớp phải được lựa chọn theo hướng xác định các giao thức chuẩn quốc tế.
4. Ranh giới lớp nên được chọn để giảm thiểu tối đa luồng thông tin qua các giao diện.

5. Số lượng các lớp phải đủ lớn để các chức năng riêng biệt không cần phải được ném lại với nhau trong cùng một lớp do sự cần thiết và đủ nhỏ để kiến trúc không trở nên cồng kềnh.

Ba khái niệm trọng tâm của mô hình OSI:

1. Dịch vụ.   
2. Giao diện.   
3. Giao thức.

Có lẽ, đóng góp lớn nhất của mô hình OSI là nó làm rõ sự khác biệt giữa ba khái niệm này.Mỗi lớp thực hiện một số dịch vụ cho lớp phía trên nó.Định nghĩa dịch vụ cho biết lớp làm gì, không phải cách các thực thể phía trên nó truy cập nó hoặc cách lớp hoạt động.

Mô hình TCP/IP ban đầu không phân biệt rõ ràng giữa các dịch vụ, giao diện và giao thức, mặc dù mọi người đã cố gắng trang bị thêm nó sau thực tế để làm cho nó giống OSI hơn.

# 1.6.2 Mô hình tham chiếu TCP/IP

Mô hình tham chiếu TCP/IP được sử dụng trong tổ tiên của tất cả các mạng máy tính diện rộng, ARPANET, và mạng Internet toàn cầu kế nhiệm. Như mô tả trước đó, ARPANET là mạng nghiên cứu được tài trợ bởi Bộ Quốc phòng Hoa Kỳ. Cuối cùng, nó kết nối hàng trăm trường đại học và cơ sở của chính phủ, sử dụng đường dây điện thoại thuê. Khi mạng vệ tinh và vô tuyến được thêm vào sau đó, các giao thức hiện tại gặp khó khăn khi tương tác với chúng, vì vậy cần

DoD lo ngại rằng một số máy chủ, bộ định tuyến và cổng kết nối mạng quý giá của họ có thể bị nổ tung ngay khi có một cuộc tấn công từ Liên Xô, một mục tiêu quan trọng khác là mạng có thể tồn tại được khi phần cứng mạng con bị mất, mà không bị ngắt các cuộc hội thoại hiện có. Nói cách khác, DoD muốn các kết nối vẫn nguyên vẹn miễn là các máy nguồn và máy đích vẫn hoạt động, ngay cả khi một số máy hoặc đường truyền giữa chúng đột nhiên bị ngừng hoạt động. Hơn nữa, vì các ứng dụng với các yêu cầu khác nhau đã được hình dung, từ truyền tệp đến truyền giọng nói thời gian thực, nên cần có một kiến trúc linh hoạt.

# Lớp liên kết

Những yêu cầu này dẫn đến việc lựa chọn một mạng chuyển mạch gói dựa trên một lớp không kết nối chạy trên các mạng khác nhau. Lớp thấp nhất trong mô hình, lớp liên kết, mô tả các liên kết như đường dây nối tiếp và Ethernet cổ điển phải làm gì để đáp ứng các nhu cầu của lớp internet không kết nối này. Nó không thực sự là một lớp, theo nghĩa thông thường của thuật ngữ, mà đúng hơn là một giao diện giữa các máy chủ và các liên kết truyền dẫn. Các tài liệu ban đầu về mô hình TCP/IP đã bỏ qua nó.

# Lớp Internet

Lớp Internet là sợi dây kết nối toàn bộ kiến trúc với nhau. Nó được minh họa trong Hình 1-33. Công việc của nó là cho phép các máy chủ tiêm các gói tin vào bất kỳ mạng nào và cho phép chúng di chuyển độc lập đến đích (có thể trên một mạng khác).

![](images/2b79c1cb282675ac52752d4366ca0decfa8936d46ed38725a77bdf9d5a792c6f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
đồ thị con OSI
A["Ứng dụng"] --> B["Trình bày"]
C["Phiên"] --> D["Vận chuyển"]
E["Mạng"] --> F["Liên kết dữ liệu"]
G["Vật lý"] --> H["Liên kết"]
kết thúc
sơ đồ con TCP/IP
I["Ứng dụng"] --> J["Giao thông vận tải"]
K["Internet"] --> L["Liên kết"]
kết thúc
kiểu điền OSI:#f9f,đột quỵ:#333
kiểu điền TCP/IP:#ccf,đột quỵ:#333
lưu ý bên phải của J: Không có trong mô hình
```
</details>

Hình 1-33. Mô hình tham chiếu TCP/IP

Sự tương tự ở đây là với hệ thống thư tín (hình ảnh ). Một người có thể bỏ một chuỗi thư quốc tế vào một hòm thư ở một quốc gia và với một chút may mắn, hầu hết chúng sẽ được chuyển đến đúng địa chỉ ở quốc gia đó. Các lá thư có thể sẽ đi qua một hoặc nhiều cổng thư quốc tế trên đường đi, nhưng điều này là rõ ràng đối với người dùng. Hơn nữa, thực tế là mỗi quốc gia (tức là mỗi mạng lưới) có tem riêng, kích thước phong bì ưa thích và quy tắc chuyển phát bị giấu kín khỏi người dùng.

Lớp internet định nghĩa một định dạng gói tin chính thức và một giao thức gọi là IP (Giao thức Internet), cộng với một giao thức đồng hành gọi là ICMP (Giao thức tin nhắn kiểm soát Internet) giúp nó hoạt động. Công việc của lớp internet là phân phối gói tin IP đến nơi chúng cần đến. Định tuyến gói tin rõ ràng là một vấn đề lớn.

Vấn đề định tuyến phần lớn đã được giải quyết, nhưng tắc nghẽn chỉ có thể được xử lý với sự giúp đỡ từ các lớp cao hơn.

# Lớp vận chuyển

Lớp bên trên lớp mạng trong mô hình TCP/IP bây giờ thường được gọi là lớp vận chuyển. Nó được thiết kế để cho phép các thực thể ngang hàng trên máy chủ nguồn và đích thực hiện một cuộc hội thoại, giống như trong lớp vận chuyển OSI. Ở đây có hai giao thức vận chuyển đầu-cuối đã được định nghĩa. Giao thức đầu tiên, TCP (Giao thức điều khiển truyền tải), là một giao thức định hướng kết nối đáng tin cậy cho phép một luồng byte có nguồn gốc trên một máy được gửi đi mà không gặp lỗi trên bất kỳ máy nào khác trên mạng. Nó phân đoạn luồng byte đến thành các thông điệp riêng lẻ và chuyển mỗi thông điệp vào lớp mạng. Tại đích đến, tiến trình TCP nhận kết hợp các thông điệp nhận được vào luồng đầu ra. TCP cũng xử lý điều khiển luồng để đảm bảo một người gửi nhanh không thể trộn một người nhận chậm với nhiều thông điệp hơn khả năng xử lý.

Giao thức thứ hai trong lớp này, UDP (Giao thức Datagram Người dùng), là một giao thức không đáng tin cậy, không có kết nối, cho các ứng dụng không muốn điều khiển chuỗi hay dòng của TCP và muốn cung cấp riêng cho chúng (nếu có ). Nó cũng được dùng rộng rãi cho các truy vấn một lần, kiểu máy chủ khách hàng-yêu cầu-phản hồi, và các ứng dụng trong đó việc gửi nhanh quan trọng hơn việc gửi chính xác, như truyền lời nói hay video. Quan hệ giữa IP, TCP và UD

![](images/7437e69370d86d76ee426f579e4137a12d1f465e53d018ff37e25cdcdc7cc9f2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ứng dụng"] --> B["HTTP"]
A --> C["SMTP"]
A --> D["RTP"]
A --> E["DNS"]
F["Transport"] --> G["TCP"]
F --> H["UDP"]
Tôi["Internet"] --> J["IP"]
Tôi --> K["ICMP"]
L["Link"] --> M["DSL"]
L --> N["SONET"]
L --> O["802.11"]
L --> P["Ethernet"]
Q["Giao thức"] --> R["HTTPS"]
Q --> S["SMTP"]
Q --> T["RTP"]
Q --> U["DNS"]
```
</details>

Hình 1-34. Mô hình TCP/IP với một số giao thức chúng ta sẽ nghiên cứu.

# Lớp ứng dụng

Mô hình TCP/IP không có các lớp phiên hoặc trình bày. Không cần chúng được nhận ra. Thay vào đó, các ứng dụng chỉ đơn giản bao gồm bất kỳ chức năng phiên và trình bày nào mà chúng yêu cầu. Kinh nghiệm đã chứng minh quan điểm này đúng: các lớp này ít được sử dụng cho hầu hết các ứng dụng nên về cơ bản chúng biến mất mãi mãi.

Trên cùng của lớp vận chuyển là lớp ứng dụng. Nó chứa tất cả các giao thức cấp cao hơn. Những giao thức ban đầu bao gồm thiết bị đầu cuối ảo (TELNET), truyền tệp (FTP) và thư điện tử (SMTP).

# 1.6.3. Phê bình mô hình và nghị định thư OSI

Cả mô hình OSI và các giao thức của nó lẫn mô hình TCP/IP đều không hoàn hảo. Có khá nhiều lời chỉ trích có thể và đã nhắm vào cả hai mô hình này. Trong phần này và phần tiếp theo, chúng ta sẽ xem xét một số lời chỉ trích này. Sau đó, chúng ta sẽ bắt đầu với OSI và kiểm tra TCP/IP.

Vào thời điểm ấn bản thứ hai của cuốn sách này được xuất bản (1989), nhiều chuyên gia trong lĩnh vực này cho rằng mô hình OSI và các giao thức của nó sẽ chiếm lĩnh thế giới và đẩy mọi thứ khác ra khỏi con đường của họ. Điều này đã không xảy ra. Tại sao? Hãy nhìn lại một số lý do có thể hữu ích. Chúng có thể được tóm tắt là: thời gian, thiết kế, triển khai tồi, và chính trị tồi.

# Thời điểm không hợp lệ

Trước hết, chúng ta hãy xem xét lý do thứ nhất: sai thời điểm. Thời điểm một tiêu chuẩn được thiết lập là cực kỳ quan trọng đối với sự thành công của nó. David Clark của MIT có một lý thuyết về các tiêu chuẩn mà ông gọi là ngày tận thế của hai con voi, được minh họa trong Hình 1-35.

![](images/536dc6bbbe9a680923817220141c34a2725003869b45d6b323ecfed3630741dc.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Điểm thời gian | Hoạt động |
| ---------- | -------- |
| Nghiên cứu | Cao |
| Tiêu chuẩn | Thấp |
| Đầu tư tỷ đô | Cao |
</details>

Hình 1-35. Ngày tận thế của hai con voi.

Con số này cho thấy số lượng hoạt động xung quanh một chủ đề mới. Khi chủ đề mới được phát hiện, có một sự bùng nổ lớn của hoạt động nghiên cứu dưới hình thức

Sau một thời gian, hoạt động này lắng xuống, các tập đoàn khám phá ra chủ đề, và làn sóng đầu tư hàng tỷ đô la đổ vào.

Điều cốt yếu là các tiêu chuẩn phải được viết ở giữa hai con voi. Nếu chúng được viết quá sớm (trước khi kết quả nghiên cứu được xác minh rõ ràng), chủ đề có thể vẫn chưa được hiểu rõ; kết quả là một tiêu chuẩn tồi. Nếu chúng được viết quá muộn, rất nhiều công ty có thể đã đầu tư lớn vào nhiều cách làm khác nhau khiến các tiêu chuẩn bị bỏ qua. Nếu khoảng cách giữa hai con voi rất ngắn (vì mọi người đều vội bắt đầu), những người phát triển các tiêu chuẩn có thể bị nghiền nát.

Giờ đây, dường như các giao thức OSI tiêu chuẩn đã bị nghiền nát. Các giao thức TCP/IP cạnh tranh đã được các trường đại học nghiên cứu sử dụng rộng rãi khi các giao thức OSI xuất hiện. Trong khi làn sóng đầu tư hàng tỷ đô-la chưa đến, thị trường học thuật đã đủ lớn để nhiều nhà cung cấp bắt đầu thận trọng chào bán các sản phẩm TCP/IP. Khi OSI xuất hiện, họ không muốn hỗ trợ ngăn xếp giao thức thứ hai cho đến khi bị buộc phải làm vậy, vì vậy không có chào bán ban đầu nào. Mỗi công ty đều chờ đợi mọi công ty khác đi trước, không có công ty nào đi trước và OSI không bao giờ xảy ra.

# Thiết kế tồi

Lý do thứ hai mà OSI không bao giờ nắm bắt được là cả mô hình và các giao thức đều thiếu sót.Sự lựa chọn bảy lớp là chính trị hơn kỹ thuật, và hai trong số các lớp (buổi và trình bày) gần như trống rỗng, trong khi hai lớp khác (liên kết dữ liệu và mạng) là quá đầy đủ.

Mô hình OSI, cùng với các định nghĩa và giao thức dịch vụ liên quan, cực kỳ phức tạp. Khi chất đống, các tiêu chuẩn in chỉ chiếm một phần đáng kể trong một mét giấy. Chúng cũng rất khó thực hiện và hoạt động không hiệu quả. Trong bối cảnh này, một câu đố do Paul Mockapetris đặt ra và Rose (1993) đưa ra chợt hiện ra trong đầu tôi: '

Hỏi: Ông sẽ nhận được gì khi vượt qua một tên cướp với một tiêu chuẩn quốc tế?

Đáp: Một người đưa ra đề nghị mà bạn không thể hiểu.

Ngoài việc không thể hiểu được, một vấn đề khác với OSI là một số chức năng, chẳng hạn như địa chỉ, điều khiển dòng chảy và điều khiển sai số, xuất hiện lại nhiều lần trong mỗi lớp.Saltzer et al. (1984), ví dụ, đã chỉ ra rằng để có hiệu quả, điều khiển sai số phải được thực hiện ở lớp cao nhất, do đó lặp đi lặp lại nó nhiều lần trong mỗi lớp thấp hơn thường không cần thiết và không hiệu quả.

# Triển khai kém

Với sự phức tạp to lớn của mô hình và các giao thức, sẽ không có gì ngạc nhiên khi các triển khai ban đầu rất lớn, khó sử dụng và chậm. Tất cả những người thử chúng đều bị đốt cháy. Không mất nhiều thời gian để mọi người liên kết "OSI" với "OSI".

Mặc dù các sản phẩm được cải thiện theo thời gian, hình ảnh vẫn bị mắc kẹt. Một khi mọi người nghĩ rằng có gì đó không tốt, con ngỗng của nó sẽ bị nấu chín.

Ngược lại, một trong những triển khai đầu tiên của TCP/IP là một phần của Berkeley UNIX và khá tốt (không đề cập đến, miễn phí ). Mọi người bắt đầu sử dụng nó nhanh chóng, dẫn đến một cộng đồng người dùng lớn, dẫn đến những cải tiến và dẫn đến một cộng đồng thậm chí còn lớn hơn. Ở đây, vòng xoắn ốc đi lên thay vì đi xuống.

# Chính trị tồi tệ

Về việc thực hiện ban đầu, nhiều người, đặc biệt là trong giới học thuật, nghĩ về TCP/IP như là một phần của UNIX, và UNIX trong những năm 1980 trong giới học thuật không giống như làm cha mẹ (sau đó gọi không chính xác là làm mẹ) và bánh táo.

OSI, mặt khác, được cho là sinh vật của các bộ viễn thông châu Âu, Cộng đồng châu Âu và sau đó là Chính phủ Hoa Kỳ. Niềm tin này chỉ đúng một phần, nhưng ý tưởng về một loạt các quan chức chính phủ cố gắng đẩy một tiêu chuẩn kỹ thuật kém xuống họng của các nhà nghiên cứu và lập trình viên nghèo trong các chiến hào phát triển mạng máy tính thực sự không hỗ trợ cho OSI. Một số người xem sự phát triển này theo cùng một cách như IBM tuyên bố vào những năm 1960 rằng PL/I là ngôn ngữ của tương lai, hoặc Bộ Quốc phòng sửa chữa điều này sau đó bằng cách tuyên bố rằng đó thực sự là Ada.

# 1.6.4. Phê bình mô hình tham chiếu TCP/IP và nghị định thư

Mô hình TCP/IP và các giao thức cũng có vấn đề. Đầu tiên, mô hình không phân biệt rõ ràng các khái niệm dịch vụ, giao diện và giao thức. Thực hành kỹ thuật phần mềm tốt đòi hỏi phải phân biệt giữa đặc tả kỹ thuật và thực hiện, điều mà OSI thực hiện rất cẩn thận, nhưng TCP/IP thì không. Do đó, mô hình TCP/IP không phải là hướng dẫn để thiết kế mạng mới sử dụng công nghệ mới.

Thứ hai, mô hình TCP/IP không phải là tổng quát và không phù hợp để mô tả bất kỳ ngăn xếp giao thức nào khác ngoài TCP/IP. Thử sử dụng mô hình TCP/IP để mô tả Bluetooth, ví dụ, là hoàn toàn không thể.

Thứ ba, lớp liên kết không thực sự là một lớp theo nghĩa thông thường của thuật ngữ được sử dụng trong bối cảnh các giao thức phân lớp. Nó là một giao diện (giữa các lớp liên kết mạng và dữ liệu).

Thứ tư, mô hình TCP/IP không phân biệt giữa các lớp liên kết vật lý và dữ liệu. Chúng hoàn toàn khác nhau. Lớp vật lý phải làm việc với các đặc tính truyền dẫn của dây đồng, cáp quang, và truyền thông không dây. Công việc của lớp liên kết dữ liệu là phân định đầu và cuối của các khung và đưa chúng từ bên này sang bên kia với độ tin cậy mong muốn. Một mô hình thích hợp nên bao gồm cả hai như là các lớp riêng biệt. Mô hình TCP/IP không làm điều này.

Cuối cùng, mặc dù các giao thức IP và TCP đã được suy nghĩ cẩn thận và thực hiện tốt, nhiều giao thức ban đầu khác là ad hoc, thường được sản xuất

Một số trong đó hiện nay có chút rắc rối. Ví dụ, giao thức thiết bị đầu cuối ảo, TELNET được thiết kế cho một thiết bị đầu cuối cơ khí Teletype 10 ký tự/giây. Nó không biết gì về giao diện đồ họa người dùng và chuột. Tuy nhiên, nó vẫn được sử dụng 50 năm sau đó.

# 1.6.5 Mô hình được sử dụng trong cuốn sách này

Như đã đề cập trước đó, sức mạnh của mô hình tham chiếu OSI chính là bản thân mô hình (trừ lớp trình bày và lớp phiên) đã được chứng minh là đặc biệt hữu ích trong việc thảo luận về mạng máy tính. Ngược lại, sức mạnh của mô hình tham chiếu TCP/IP là các giao thức đã được sử dụng rộng rãi trong nhiều năm. Vì các nhà khoa học máy tính cũng thích ăn bánh, chúng ta sẽ sử dụng mô hình lai của Hình 1-36 làm khung cho cuốn sách này.

<table><tr><td>5</td><td>Application</td></tr><tr><td>4</td><td>Transport</td></tr><tr><td>3</td><td>Network</td></tr><tr><td>2</td><td>Link</td></tr><tr><td>1</td><td>Physical</td></tr></table>

Hình 1-36. Mô hình tham khảo được sử dụng trong cuốn sách này.

Mô hình này có 5 lớp, chạy từ lớp vật lý lên qua các lớp liên kết, mạng và vận chuyển đến lớp ứng dụng. Lớp vật lý chỉ định cách truyền bit qua các loại phương tiện khác nhau như tín hiệu điện (hoặc tương tự khác ). Lớp liên kết liên quan đến cách gửi thông điệp có độ dài hữu hạn giữa các máy tính được kết nối trực tiếp với các mức độ tin cậy được chỉ định. Ethernet và 802.11 là các ví dụ về giao thức lớp liên kết.

Lớp mạng liên quan đến cách kết hợp nhiều liên kết vào mạng, và mạng của mạng, thành các mạng internet để chúng ta có thể gửi gói tin giữa các máy tính ở xa. Điều này bao gồm nhiệm vụ tìm đường dẫn để gửi gói tin. IP là giao thức ví dụ chính mà chúng ta sẽ nghiên cứu cho lớp này. Lớp vận chuyển củng cố các đảm bảo giao hàng của lớp Mạng, thường với độ tin cậy tăng lên, và cung cấp các trừu tượng giao hàng, chẳng hạn như luồng byte đáng tin cậy, phù hợp với nhu cầu của các ứng dụng khác nhau. T

Cuối cùng, lớp ứng dụng chứa các chương trình sử dụng mạng. Nhiều ứng dụng, nhưng không phải tất cả, có giao diện người dùng, như trình duyệt Mạng. Tuy nhiên, mối quan tâm của chúng tôi là phần của chương trình sử dụng mạng. Đây là giao thức HTTP trong trường hợp trình duyệt Mạng. Cũng có các giao thức HTTP khác trong trường hợp trình duyệt Mạng.

Các chương trình hỗ trợ quan trọng trong lớp ứng dụng, chẳng hạn như DNS, được sử dụng bởi nhiều ứng dụng.Những phần mềm này tạo thành keo làm cho chức năng mạng.

Trình tự chương của chúng tôi dựa trên mô hình này. Bằng cách này, chúng tôi giữ lại giá trị của mô hình OSI để hiểu kiến trúc mạng, nhưng tập trung chủ yếu vào các giao thức quan trọng trong thực tế, từ TCP/IP và các giao thức liên quan đến các giao thức mới hơn như 802.11, SONET và Bluetooth.

# 1.7 TIÊU CHUẨN HÓA

Đổi mới công nghệ Internet thường phụ thuộc nhiều vào các vấn đề chính sách và pháp lý cũng như bản thân công nghệ. Theo truyền thống, các giao thức Internet đã tiến bộ thông qua một quá trình tiêu chuẩn hóa, mà bây giờ chúng ta sẽ khám phá.

# 1.7.1 Tiêu chuẩn hóa và mã nguồn mở

Có rất nhiều nhà cung cấp và nhà cung cấp mạng, mỗi người đều có ý tưởng riêng về cách thức thực hiện. Nếu không có sự phối hợp, mọi thứ sẽ hỗn loạn, và người dùng sẽ chẳng làm được gì. Cách duy nhất là thống nhất một số tiêu chuẩn mạng. Các tiêu chuẩn tốt không chỉ cho phép các máy tính khác nhau giao tiếp, mà còn tăng thị phần cho các sản phẩm tuân thủ các tiêu chuẩn. Thị trường lớn hơn dẫn đến sản xuất hàng loạt, quy mô kinh tế trong sản xuất, triển khai tốt hơn, và các lợi ích khác làm giảm giá và tăng sự chấp nhận.

Trong phần này, chúng ta sẽ xem xét nhanh thế giới tiêu chuẩn hóa quốc tế quan trọng nhưng ít được biết đến. Nhưng trước hết, chúng ta hãy thảo luận về những gì thuộc về một tiêu chuẩn. Một người có lý lẽ có thể cho rằng một tiêu chuẩn sẽ cho bạn biết một giao thức nên hoạt động như thế nào để bạn có thể thực hiện tốt nó. Người đó sẽ sai.

Tiêu chuẩn xác định điều cần thiết cho khả năng tương tác: không nhiều hơn, không ít hơn. Điều đó cho phép thị trường lớn hơn xuất hiện và cho phép các công ty cạnh tranh trên cơ sở sản phẩm của họ tốt như thế nào. Ví dụ, tiêu chuẩn 802.11 xác định nhiều tốc độ truyền nhưng không nói khi nào người gửi nên sử dụng tốc độ nào, đó là yếu tố quan trọng cho hiệu suất tốt. Điều đó tùy thuộc vào người sản xuất sản phẩm. Thường thì khả năng tương tác theo cách này rất khó, vì có nhiều lựa chọn và tiêu chuẩn thường xác định nhiều tùy chọn. Đối với 802.11, có quá nhiều vấn đề đến nỗi, trong một chiến lược đã trở thành thông lệ, một nhóm thương mại gọi là Liên minh WiFi đã bắt đầu làm việc về khả năng tương tác trong tiêu chuẩn 802.11. Trong bối cảnh mạng được xác định bằng phần mềm, ONF (Open Networking Foundation) nhằm phát triển cả tiêu chuẩn và phần mềm mã nguồn mở để đảm bảo khả năng tương tác của các giao thức để điều khiển các bộ chuyển mạch mạng có thể lập trình được.

Một tiêu chuẩn giao thức xác định giao thức qua dây nhưng không phải là giao diện dịch vụ bên trong hộp, ngoại trừ để giúp giải thích giao thức. Giao diện dịch vụ thực sự là

Ví dụ, cách TCP giao tiếp với IP trong một máy tính không quan trọng để nói chuyện với một máy chủ từ xa. Nó chỉ quan trọng là máy chủ từ xa nói TCP/IP. Trong thực tế, TCP và IP thường được thực hiện cùng nhau mà không có bất kỳ giao diện khác biệt. Đó nói, giao diện dịch vụ tốt, giống như API tốt (giao diện lập trình ứng dụng) có giá trị để nhận các giao thức được sử dụng, và những người tốt nhất (như Berkeley sockets) có thể trở nên rất phổ biến.

Các tiêu chuẩn được chia thành hai loại: de facto (thực tế) và de jure (chính thức ). De facto (tiếng Latin nghĩa là " từ thực tế ") là những tiêu chuẩn vừa mới xuất hiện, không có kế hoạch chính thức nào. HTTP, giao thức chạy trên Web, bắt đầu như một tiêu chuẩn thực tế. Nó là một phần của các trình duyệt WWW đầu tiên do Tim Berners-Lee phát triển tại CERN, và việc sử dụng nó đã phát triển cùng với sự phát triển của Web. Bluetooth là một ví dụ khác. Ban đầu nó được Ericsson phát triển nhưng hiện nay mọi người đều sử dụng nó.

Ngược lại, các tiêu chuẩn de jure (tiếng Latin nghĩa là "theo luật pháp ") được thông qua các quy tắc của một số cơ quan tiêu chuẩn hoá chính thức. Các cơ quan tiêu chuẩn hoá quốc tế thường được chia thành hai lớp: những cơ quan được thành lập theo hiệp ước giữa các chính phủ quốc gia và những cơ quan bao gồm các tổ chức tự nguyện, không theo hiệp ước. Trong lĩnh vực tiêu chuẩn mạng máy tính, có một số tổ chức thuộc mỗi loại, đáng chú ý là ITU, ISO, IETF và IEEE,

Trên thực tế, mối quan hệ giữa các tiêu chuẩn, công ty và các cơ quan tiêu chuẩn hóa rất phức tạp. Các tiêu chuẩn thực tế thường phát triển thành các tiêu chuẩn pháp lý, đặc biệt nếu chúng thành công. Điều này xảy ra với HTTP, một công ty nhanh chóng được IETF lựa chọn. Các cơ quan tiêu chuẩn thường phê chuẩn tiêu chuẩn của nhau, giống như vỗ lưng nhau để tăng thị phần cho một công nghệ. Ngày nay, nhiều liên minh kinh doanh đặc biệt được hình thành xung quanh các công nghệ cụ thể cũng đóng vai trò quan trọng trong việc phát triển và hoàn thiện các tiêu chuẩn mạng. Ví dụ, 3GPP (Dự án Đối tác thế hệ thứ ba) là sự hợp tác giữa các hiệp hội viễn thông thúc đẩy tiêu chuẩn điện thoại di động UMTS 3G.

# 1.7.2 Ai là ai trong thế giới viễn thông

Tình trạng pháp lý của các công ty điện thoại trên thế giới thay đổi đáng kể theo từng quốc gia. Một trong những điểm cực đoan là Hoa Kỳ, nơi có rất nhiều công ty điện thoại tư nhân (chủ yếu là rất nhỏ ). Một vài công ty khác đã được thêm vào với sự tan rã của A T&T vào năm 1984 (khi đó là tập đoàn lớn nhất thế giới, cung cấp dịch vụ điện thoại cho khoảng 80% điện thoại của Mỹ) và Đạo luật Viễn thông năm 1996 đã đại tu các quy định để thúc đẩy cạnh tranh. Tuy nhiên, ý tưởng thúc đẩy cạnh tranh không diễn ra như dự kiến. Các công ty điện thoại lớn đã mua lại các công ty điện thoại nhỏ hơn cho đến khi hầu hết các khu vực chỉ còn lại một (hoặc nhiều nhất là hai) công ty.

Ở một thái cực khác là những nước mà chính phủ có toàn quyền pháp lý trong tất cả các phương tiện liên lạc, bao gồm thư tín, điện tín,

Trong một số trường hợp, cơ quan viễn thông là một công ty quốc hữu hóa, trong những trường hợp khác, nó đơn giản chỉ là một nhánh của chính phủ, thường được gọi là PTT (Post, Telegraph & Telephone Administration-cơ quan quản lý bưu điện, điện báo và điện thoại ). Trên toàn thế giới, xu hướng này là tự do hóa, cạnh tranh và thoát khỏi sự độc quyền của chính phủ. Hầu hết các nước châu Âu hiện đã tư nhân hóa (một phần) các PTT của họ, nhưng ở những nơi khác quá trình này vẫn đang dần dần tăng tốc.

Với tất cả các nhà cung cấp dịch vụ khác nhau, rõ ràng là cần phải cung cấp khả năng tương thích trên phạm vi toàn cầu để đảm bảo rằng mọi người (và máy tính) ở một quốc gia có thể gọi cho đối tác của họ ở một quốc gia khác. Trên thực tế, nhu cầu này đã tồn tại từ rất lâu. Năm 1865, đại diện từ nhiều chính phủ châu Âu đã gặp nhau để thành lập ITU (Liên minh Viễn thông Quốc tế) tiền thân của ITU ngày nay. Công việc của ITU là chuẩn hóa viễn thông quốc tế, mà ngày đó có nghĩa là điện báo.

Thậm chí sau đó, rõ ràng là nếu một nửa các quốc gia sử dụng mã Morse và nửa kia sử dụng một số mã khác, sẽ có vấn đề. Khi điện thoại được đưa vào dịch vụ quốc tế, ITU cũng đảm nhận công việc chuẩn hóa điện thoại (phát âm là chỉ te-LEF).

ITU có khoảng 200 thành viên chính phủ, bao gồm hầu hết mọi thành viên của Liên Hợp Quốc. Vì Hoa Kỳ không có PTT, nên ai đó khác phải đại diện cho nó trong ITU. Nhiệm vụ này thuộc về Bộ Ngoại giao, có lẽ với lý do ITU phải làm việc với nước ngoài, chuyên ngành của Bộ Ngoại giao. ITU cũng có hơn 700 thành viên khu vực và liên kết, bao gồm các công ty điện thoại (ví dụ A T&T, Vodafone, Sprint), nhà sản xuất thiết bị viễn thông (ví dụ Cisco, Nokia, Nortel), nhà cung cấp máy tính (ví dụ Microsoft, Dell, Toshiba), nhà sản xuất chip (ví dụ Intel, Motorola, TI) và các công ty quan tâm khác (ví dụ Boeing, CBS, VeriSign).

ITU có 3 lĩnh vực chính. Chúng ta sẽ tập trung chủ yếu vào ITU-T, lĩnh vực Tiêu chuẩn hóa Viễn thông, lĩnh vực liên quan đến hệ thống thông tin điện thoại và dữ liệu. Trước năm 1993, lĩnh vực này được gọi là CCITT, viết tắt của tên tiếng Pháp Comité Consultatif International Télégraphique et Téléphonique. ITU-R, lĩnh vực Thông tin vô tuyến điện, liên quan đến việc phối hợp sử dụng tần số vô tuyến điện của các nhóm lợi ích cạnh tranh

Nhiệm vụ của ITU-T là đưa ra các khuyến nghị kỹ thuật về giao diện điện thoại, điện báo và truyền dữ liệu. Những tiêu chuẩn này thường được quốc tế công nhận, mặc dù về mặt kỹ thuật, các khuyến nghị này chỉ là những đề xuất mà các chính phủ có thể áp dụng hoặc bỏ qua, tùy ý họ (vì các chính phủ giống như những cậu bé 13 tuổi-họ không vui vẻ gì khi được ra lệnh).

Một quốc gia muốn áp dụng một tiêu chuẩn điện thoại khác với tiêu chuẩn được sử dụng bởi phần còn lại của thế giới được tự do làm như vậy, nhưng với cái giá là tự cắt mình khỏi mọi người khác để không ai có thể gọi vào và không ai có thể gọi ra. Điều này có thể có hiệu quả đối với Bắc Triều Tiên, nhưng ở nơi khác nó sẽ là một vấn đề thực sự.

Công việc thực sự của ITU-T được thực hiện trong Nhóm Nghiên cứu. Hiện tại có 11 Nhóm Nghiên cứu, thường có quy mô 400 người, bao gồm các chủ đề từ hóa đơn điện thoại đến các dịch vụ đa phương tiện đến an ninh. Ví dụ, SG 15 chuẩn hóa kết nối cáp quang đến nhà. Điều này giúp các nhà sản xuất có thể sản xuất các sản phẩm hoạt động ở bất cứ đâu. Để hoàn thành bất cứ thứ gì, Nhóm Nghiên cứu được chia thành các bên làm việc, sau đó được chia thành các Nhóm chuyên gia, sau đó được chia thành các nhóm đặc biệt. Một khi đã là bộ máy quan liêu, thì luôn là bộ máy quan liêu.

Mặc dù tất cả những điều này, ITU-T thực sự đã làm được những điều. Kể từ khi thành lập, nó đã tạo ra hơn 3000 khuyến nghị, nhiều trong số đó được sử dụng rộng rãi trong thực tế. Ví dụ, Khuyến nghị H.264 (cũng là một tiêu chuẩn ISO được gọi là MPEG-4 AVC) được sử dụng rộng rãi cho nén video, và X.509 chứng nhận khóa công khai được sử dụng cho duyệt Web an toàn và email ký số.

Khi lĩnh vực viễn thông hoàn thành quá trình chuyển đổi bắt đầu từ những năm 1980 từ hoàn toàn quốc gia sang hoàn toàn toàn cầu, các tiêu chuẩn sẽ ngày càng trở nên quan trọng, và ngày càng nhiều tổ chức sẽ muốn tham gia vào việc thiết lập chúng.Để biết thêm thông tin về ITU, xem Irmer (1994).

# 1.7.3 Ai Là Ai Trong Thế Giới Tiêu Chuẩn Quốc Tế

Tiêu chuẩn quốc tế được sản xuất và xuất bản bởi ISO (Tổ chức Tiêu chuẩn Quốc tế

/$^{\dagger}$
/
), một tổ chức phi hiệp ước tự nguyện được thành lập vào năm 1946. Các thành viên của nó là các tổ chức tiêu chuẩn quốc gia của 161 quốc gia thành viên. Các thành viên này bao gồm ANSI (Mỹ), BSI (Anh), AFNOR (Pháp), DIN (Đức) và 157 quốc gia khác.

ISO đưa ra các tiêu chuẩn về một số lượng thực sự lớn các chủ đề, từ hạt và bu lông (theo nghĩa đen) đến lớp phủ cột điện thoại (chưa kể đến hạt ca cao (ISO 2451), lưới đánh cá (ISO 1530), đồ lót phụ nữ (ISO 4416) và khá nhiều chủ đề khác mà người ta có thể không nghĩ là phải tuân theo tiêu chuẩn hoá ). Về các vấn đề tiêu chuẩn viễn thông, ISO và ITU-T thường hợp tác (ISO

Hơn 21.000 tiêu chuẩn đã được ban hành, bao gồm các tiêu chuẩn OSI. ISO có hơn 200 Uỷ ban Kỹ thuật (TC), được đánh số theo thứ tự tạo ra, mỗi Uỷ ban xử lý một số chủ đề cụ thể. TC1 thực sự xử lý các đai ốc và bu lông (tiêu chuẩn hoá các độ cao sợi vít). JTC1 xử lý công nghệ thông tin, bao gồm mạng, máy tính và phần mềm. Đây là Uỷ ban Kỹ thuật chung đầu tiên (và duy nhất cho đến nay), được thành lập vào năm 1987 bằng cách hợp nhất TC97 với các hoạt động trong IEC, nhưng không có bất kỳ hoạt động nào liên quan đến TC97.

Mỗi TC có nhiều tiểu ban (SC) được chia thành các nhóm làm việc (WG).

Công việc thực sự được thực hiện phần lớn trong WG bởi hơn 100.000 tình nguyện viên trên toàn thế giới. Nhiều người trong số những "tình nguyện viên" này được chủ nhân của họ chỉ định làm việc về các vấn đề ISO, những người có sản phẩm đang được tiêu chuẩn hóa. Những người khác là các quan chức chính phủ quan tâm đến việc đưa cách làm của đất nước họ trở thành tiêu chuẩn quốc tế. Các chuyên gia học thuật cũng tích cực hoạt động trong nhiều WG.

Quy trình áp dụng tiêu chuẩn của ISO được thiết kế để đạt được sự đồng thuận rộng rãi nhất có thể. Quá trình bắt đầu khi một trong những tổ chức tiêu chuẩn quốc gia cảm thấy cần một tiêu chuẩn quốc tế trong một số lĩnh vực. Sau đó, một nhóm làm việc được thành lập để đưa ra một đĩa CD (Dự thảo của Ủy ban ). Đĩa CD sau đó được lưu hành đến tất cả các cơ quan thành viên, và có 6 tháng để phê bình nó. Nếu đa số tán thành, một tài liệu sửa đổi, được gọi là DIS (Dự thảo Tiêu chuẩn Quốc tế) được sản xuất và lưu hành để bình luận và bỏ phiếu. Dựa trên kết quả của vòng này, văn bản cuối cùng của IS (Tiêu chuẩn Quốc tế) được chuẩn bị, phê duyệt và xuất bản. Trong các lĩnh vực gây tranh cãi lớn, một đĩa CD hoặc DIS có thể phải trải qua nhiều phiên bản trước khi có đủ số phiếu bầu. Toàn bộ quá trình có thể mất nhiều năm.

NIST (Viện Tiêu chuẩn và Công nghệ Quốc gia) là một bộ phận của Bộ Thương mại Hoa Kỳ. Nó từng được gọi là Văn phòng Tiêu chuẩn Quốc gia. Nó ban hành các tiêu chuẩn bắt buộc đối với các giao dịch mua hàng do Chính phủ Hoa Kỳ thực hiện, ngoại trừ các tiêu chuẩn của Bộ Quốc phòng, nơi xác định các tiêu chuẩn riêng của mình.

Một thành viên quan trọng khác trong thế giới tiêu chuẩn là IEEE (Viện Kỹ sư Điện và Điện tử), tổ chức chuyên nghiệp lớn nhất thế giới. Ngoài việc xuất bản điểm số của các tạp chí và tổ chức hàng trăm hội thảo mỗi năm, IEEE còn có một nhóm tiêu chuẩn hóa để phát triển các tiêu chuẩn trong lĩnh vực kỹ thuật điện và điện toán. Ủy ban 802 của IEEE đã tiêu chuẩn hóa nhiều loại mạng LAN. Chúng ta sẽ nghiên cứu một số kết quả của nó sau trong cuốn sách này. Công việc thực tế được thực hiện bởi một tập hợp các nhóm làm việc, được liệt kê trong Hình 1-37. Tỷ lệ thành công của các nhóm 802 khác nhau là thấp; có số lượng 802.x không đảm bảo thành công. Tuy nhiên, tác động của những câu chuyện thành công (đặc biệt là 802.3 và 802.11) đối với ngành công nghiệp và thế giới là rất lớn.

# 1.7.4 Ai là ai trong thế giới tiêu chuẩn Internet

Internet trên toàn thế giới có cơ chế tiêu chuẩn hóa riêng, rất khác so với ITU-T và ISO. Sự khác biệt có thể được tóm tắt một cách thô thiển bằng cách nói rằng những người đến các cuộc họp tiêu chuẩn hóa ITU hoặc ISO mặc quần áo, trong khi những người đến các cuộc họp tiêu chuẩn hóa Internet mặc quần jean (trừ khi họ gặp nhau ở San Diego, khi họ mặc quần short và áo phông).

Các cuộc họp ITU-T và ISO được đông đảo các quan chức doanh nghiệp và công chức chính phủ, những người coi tiêu chuẩn hóa là công việc của họ. Họ coi tiêu chuẩn hóa là một công cụ hữu ích để cải thiện chất lượng công việc.

<table><tr><td>Number</td><td>Topic</td></tr><tr><td>802.1</td><td>Overview and architecture of LANs</td></tr><tr><td>802.2</td><td>Logical link control</td></tr><tr><td>802.3 *</td><td>Ethernet</td></tr><tr><td>802.4 †</td><td>Token bus (was briefly used in manufacturing plants)</td></tr><tr><td>802.5 †</td><td>Token ring (IBM&#x27;s entry into the LAN world)</td></tr><tr><td>802.6 †</td><td>Dual queue dual bus (early metropolitan area network)</td></tr><tr><td>802.7 †</td><td>Technical advisory group on broadband technologies</td></tr><tr><td>802.8 †</td><td>Technical advisory group on fiber-optic technologies</td></tr><tr><td>802.9 †</td><td>Isochronous LANs (for real-time applications)</td></tr><tr><td>802.10 †</td><td>Virtual LANs and security</td></tr><tr><td>802.11 *</td><td>Wireless LANs (WiFi)</td></tr><tr><td>802.12 †</td><td>Demand priority (Hewlett-Packard&#x27;s AnyLAN)</td></tr><tr><td>802.13</td><td>Unlucky number; nobody wanted it</td></tr><tr><td>802.14 †</td><td>Cable modems (defunct: an industry consortium got there first)</td></tr><tr><td>802.15 *</td><td>Personal area networks (Bluetooth, Zigbee)</td></tr><tr><td>802.16 †</td><td>Broadband wireless (WiMAX)</td></tr><tr><td>802.17 †</td><td>Resilient packet ring</td></tr><tr><td>802.18</td><td>Technical advisory group on radio regulatory issues</td></tr><tr><td>802.19</td><td>Technical advisory group on coexistence of all these standards</td></tr><tr><td>802.20</td><td>Mobile broadband wireless (similar to 802.16e)</td></tr><tr><td>802.21</td><td>Media independent handoff (for roaming over technologies)</td></tr><tr><td>802.22</td><td>Wireless regional area network</td></tr></table>

Hình 1-37. Nhóm công tác gồm 802 người. Những người quan trọng được đánh dấu bằng dấu \ *. Những người được đánh dấu bằng dấu

/$\dagger$
/
bỏ cuộc và dừng lại.

Trong khi đó, người dùng Internet lại thích sự hỗn loạn như một nguyên tắc. Tuy nhiên, với hàng trăm triệu người cùng làm việc riêng, rất ít giao tiếp có thể xảy ra. Do đó, các tiêu chuẩn đôi khi cần thiết, dù đáng tiếc. Trong bối cảnh này, David Clark của MIT đã từng đưa ra một nhận xét nổi tiếng về tiêu chuẩn hóa Internet bao gồm "sự đồng thuận thông qua và mã nguồn chạy ".

Khi ARPANET được thành lập, Bộ Quốc phòng đã thành lập một uỷ ban không chính thức để giám sát nó.Năm 1983, uỷ ban được đổi tên thành IAB (Internet Activities Board) và được giao một nhiệm vụ rộng hơn, cụ thể là, giữ cho các nhà nghiên cứu tham gia vào ARPANET và Internet ít nhiều theo cùng một hướng, một hoạt động không khác gì chăn mèo.Ý nghĩa của từ viết tắt "IAB" sau đó được đổi thành Internet Architecture Board.

Mỗi thành viên trong số khoảng mười thành viên của IAB đứng đầu một lực lượng đặc nhiệm về một số vấn đề quan trọng. IAB gặp gỡ vài lần một năm để thảo luận về kết quả và các vấn đề liên quan đến việc quản lý các hoạt động của IAB.

Khi cần một tiêu chuẩn (ví dụ: thuật toán định tuyến mới), các thành viên IAB sẽ nêu ra và sau đó thông báo thay đổi để sinh viên tốt nghiệp (những người đóng vai trò trung tâm trong nỗ lực phần mềm) có thể thực hiện. Việc truyền đạt được thực hiện bởi một loạt các báo cáo kỹ thuật có tên RFCs (Request For Comments).

Đến năm 1989, Internet đã phát triển quá lớn đến nỗi phong cách không chính thức này không còn hiệu quả. Nhiều nhà cung cấp đã đưa ra các sản phẩm TCP/IP và không muốn thay đổi chúng chỉ vì 10 nhà nghiên cứu đã nghĩ ra một ý tưởng tốt hơn. Mùa hè năm 1989, IAB được tổ chức lại. Các nhà nghiên cứu được chuyển đến IRTF (Internet Research Task Force-Lực lượng đặc nhiệm nghiên cứu Internet) - một công ty con của IAB, cùng với IETF (Internet Engineering Task Force-Lực lượng đặc nhiệm kỹ thuật Internet ). IAB có nhiều thành viên đại diện cho nhiều tổ chức hơn là chỉ là cộng đồng nghiên cứu. Ban đầu, IAB là một nhóm tự tồn tại, với các thành viên phục vụ trong nhiệm kỳ 2 năm và các thành viên mới được bổ nhiệm bởi những người cũ. Sau đó, Hiệp hội Internet được thành lập, tập hợp những người quan tâm đến Internet. Do đó, Hiệp hội Internet có thể so sánh với ACM hoặc IEEE. Nó được điều hành bởi những người được bầu, những người bổ nhiệm các thành viên của IAB.

Ý tưởng của sự phân chia này là để IETF tập trung vào nghiên cứu dài hạn trong khi IETF giải quyết các vấn đề kỹ thuật ngắn hạn. Bằng cách đó, họ sẽ tránh xa nhau. IETF được chia thành các nhóm làm việc, mỗi nhóm có một vấn đề cụ thể cần giải quyết. Chủ tịch của các nhóm làm việc này ban đầu gặp nhau như một ban chỉ đạo để chỉ đạo các nỗ lực kỹ thuật. Các chủ đề của nhóm làm việc bao gồm các ứng dụng mới, thông tin người dùng, tích hợp OSI, định tuyến và địa chỉ, bảo mật, quản lý mạng và các tiêu chuẩn. Cuối cùng, có rất nhiều nhóm làm việc được thành lập (hơn 70 nhóm) đến nỗi họ được nhóm lại thành các khu vực và chủ tịch khu vực gặp nhau như ban chỉ đạo.

Ngoài ra, một quy trình chuẩn hoá chính thức hơn đã được áp dụng, theo khuôn mẫu của các ISO. Để trở thành một tiêu chuẩn đề xuất, ý tưởng cơ bản phải được giải thích trong một RFC và có đủ sự quan tâm đến cộng đồng để đảm bảo xem xét. Để tiến tới giai đoạn Dự thảo tiêu chuẩn, việc thực hiện phải được kiểm tra chặt chẽ bởi ít nhất hai trang web độc lập trong ít nhất 4 tháng. Nếu IAB tin rằng ý tưởng là đúng đắn và phần mềm hoạt động tốt, họ có thể tuyên bố RFC là một Tiêu chuẩn Internet. Một số Tiêu chuẩn Internet đã trở thành tiêu chuẩn DoD (MIL-STD), bắt buộc đối với các nhà cung cấp DoD.

Đối với các tiêu chuẩn Web, Hiệp hội Web toàn cầu (W3C) phát triển các giao thức và hướng dẫn để tạo điều kiện cho sự phát triển lâu dài của Web. Hiệp hội này là một hiệp hội ngành công nghiệp do Tim Berners-Lee lãnh đạo và được thành lập vào năm 1994 khi Web thực sự bắt đầu cất cánh. W3C hiện có gần 500 công ty, trường đại học và các tổ chức khác là thành viên và đã đưa ra hơn 100 Khuyến nghị W3C, như các tiêu chuẩn của nó, bao gồm các chủ đề

# 1.8 CÁC VẤN ĐỀ CHÍNH SÁCH, PHÁP LUẬT VÀ XÃ HỘI

Giống như máy in 500 năm trước, mạng máy tính cho phép người dân bình thường phân phối và xem nội dung theo những cách mà trước đây không thể. Nhưng đi kèm với những điều tốt là những điều xấu, vì những khả năng mới này đi kèm với nhiều vấn đề xã hội, chính trị và đạo đức chưa được giải quyết. Trong phần này, chúng tôi sẽ cung cấp một khảo sát ngắn gọn; trong mỗi chương của cuốn sách, chúng tôi sẽ đưa ra một số chính sách, luật pháp và các vấn đề xã hội cụ thể liên quan đến các công nghệ cụ thể khi thích hợp.

# 1.8.1 Bài phát biểu trực tuyến

Các mạng xã hội, bảng tin, trang chia sẻ nội dung và một loạt các ứng dụng khác cho phép mọi người chia sẻ quan điểm của họ với những người có cùng suy nghĩ. Miễn là các chủ đề được giới hạn trong các chủ đề kỹ thuật hoặc sở thích như làm vườn, không có quá nhiều vấn đề sẽ phát sinh.

Vấn đề là ở những chủ đề mà mọi người thực sự quan tâm, như chính trị, tôn giáo hay tình dục. Những quan điểm được đăng tải công khai có thể gây xúc phạm sâu sắc cho một số người. Hơn nữa, ý kiến không cần phải giới hạn trong văn bản; mọi người có thể dễ dàng chia sẻ ảnh và video clip màu có độ phân giải cao trên các nền tảng này. Trong một số trường hợp, chẳng hạn như nội dung khiêu dâm trẻ em hoặc kích động khủng bố, bài phát biểu cũng có thể là bất hợp pháp.

Khả năng của mạng xã hội và các nền tảng nội dung do người dùng tạo ra trong việc dẫn dắt những bài phát biểu bất hợp pháp hoặc gây khó chịu đã đặt ra những câu hỏi quan trọng về vai trò của các nền tảng này trong việc kiểm duyệt nội dung được lưu trữ trên các nền tảng này. Trong một thời gian dài, các nền tảng như Facebook, Twitter, YouTube và các nền tảng nội dung do người dùng tạo khác được miễn truy tố khi nội dung được lưu trữ trên trang web của họ. Ví dụ, tại Hoa Kỳ, Điều 230 của Đạo luật về tính nghiêm ngặt trong truyền thông đã bảo vệ các nền tảng này khỏi bị truy tố hình sự nếu có bất kỳ nội dung bất hợp pháp nào được tìm thấy trên trang web của họ. Trong nhiều năm, các nền tảng mạng xã hội này đã tuyên bố rằng chúng chỉ là một nền tảng thông tin, giống như báo in và không nên chịu trách nhiệm về nội dung mà chúng lưu trữ. Tuy nhiên, khi các nền tảng này ngày càng sàng lọc, ưu tiên và cá nhân hóa nội dung hiển thị cho từng người dùng, lập luận cho rằng các trang web này chỉ là " nền tảng " bắt đầu bị xói mòn.

Ví dụ, ở cả Hoa Kỳ và Châu Âu, con lắc đang bắt đầu lắc, với các luật được thông qua sẽ giữ các nền tảng này chịu trách nhiệm về một số thể loại nội dung trực tuyến bất hợp pháp, chẳng hạn như liên quan đến buôn bán tình dục trực tuyến. Sự gia tăng của các thuật toán phân loại nội dung tự động, dựa trên học máy cũng dẫn đến một số người ủng hộ để giữ các nền tảng truyền thông xã hội chịu trách nhiệm về một phạm vi nội dung rộng hơn, vì các thuật toán này có ý định có thể

Nếu thuật toán của một nền tảng phân loại sai nội dung là xúc phạm hoặc bất hợp pháp và tự động gỡ bỏ, hành động này có thể được coi là kiểm duyệt hoặc xúc phạm tự do ngôn luận. Nếu luật pháp quy định các nền tảng thực hiện các hành động tự động này, thì cuối cùng chúng có thể đang tự động kiểm duyệt.

Ngành công nghiệp ghi âm và điện ảnh thường ủng hộ các luật yêu cầu sử dụng công nghệ kiểm duyệt nội dung tự động. Tại Mỹ, các đại diện của các ngành công nghiệp này thường xuyên đưa ra các thông báo về việc rút lại DMCA (sau Đạo luật Bản quyền Thiên niên kỷ Kỹ thuật số), đe doạ sẽ có hành động pháp lý nếu bên liên quan không có hành động và loại bỏ nội dung. Điều quan trọng là, ISP hoặc nhà cung cấp nội dung không phải chịu trách nhiệm về vi phạm bản quyền nếu họ chuyển thông báo rút lại cho người vi phạm. ISP hoặc nhà cung cấp nội dung không chủ động tìm kiếm nội dung vi phạm bản quyền-nghĩa vụ của họ là phụ thuộc vào người giữ bản quyền (ví dụ, hãng thu âm hoặc nhà sản xuất phim).

# 1.8.2 Tính trung lập ròng

Một trong những câu hỏi pháp lý và chính sách nổi bật trong 15 năm qua là mức độ mà các ISP có thể chặn hoặc ưu tiên nội dung trên mạng của chính họ. Khái niệm rằng các ISP nên cung cấp chất lượng dịch vụ như nhau cho một loại lưu lượng ứng dụng nhất định, bất kể ai đang gửi nội dung đó, thường được gọi là trung lập mạng (Wu, 2003).

Nguyên lý cơ bản của tính trung lập mạng bao gồm bốn quy tắc sau: (1) Không chặn, (2) Không hạn chế, (3) Không ưu tiên trả phí và (4) Minh bạch về các phương thức quản lý mạng hợp lý có thể bị coi là vi phạm bất kỳ quy tắc nào trong ba quy tắc đầu tiên. Lưu ý rằng tính trung lập mạng không ngăn cản ISP ưu tiên lưu lượng truy cập. Như chúng ta sẽ thấy trong các chương sau, trong một số trường hợp, ISP có thể ưu tiên lưu lượng thời gian thực (ví dụ: trò chơi và hội nghị truyền hình) hơn các lưu lượng không tương tác khác (ví dụ: sao lưu tập tin lớn).

Mặc dù ban đầu nguyên tắc trung lập có vẻ đơn giản, các sắc thái pháp lý và chính sách phức tạp hơn đáng kể, đặc biệt là với cách thức

Các luật và mạng lưới khác nhau giữa các quốc gia. Ví dụ, một trong những câu hỏi pháp lý ở Hoa Kỳ liên quan đến việc ai có thẩm quyền thực thi các quy tắc trung lập Internet. Ví dụ, nhiều phán quyết của tòa án trong thập kỷ qua đã cấp và sau đó thu hồi thẩm quyền của Ủy ban Truyền thông Liên bang (FCC) để thực thi các quy tắc trung lập Internet đối với các ISP. Phần lớn cuộc tranh luận ở Hoa Kỳ tập trung vào việc liệu một ISP có nên được phân loại là dịch vụ "nhà vận chuyển chung ", giống như một tiện ích công cộng, hay nó nên được coi là một dịch vụ thông tin, với những người như Google và Facebook. Vì nhiều công ty trong số này cung cấp sản phẩm trong một tập hợp thị trường ngày càng đa dạng, nên việc phân loại một công ty thành loại này hay loại khác ngày càng khó khăn hơn. Vào ngày 11 tháng 6 năm 2018, tính trung lập Internet đã bị bãi bỏ ở toàn bộ Hoa Kỳ theo lệnh của FCC. Tuy nhiên, một số tiểu bang có thể áp dụng các quy tắc trung lập Internet của riêng họ trên toàn tiểu bang.

Một chủ đề liên quan đến tính trung lập mạng lưới và nổi bật ở nhiều quốc gia trên thế giới là việc đánh giá bằng 0, theo đó ISP có thể tính phí thuê bao theo dữ liệu sử dụng nhưng miễn phí (tức là "tỷ lệ 0") cho một dịch vụ cụ thể.Ví dụ, ISP có thể tính phí thuê bao để xem Netflix, nhưng cho phép xem không giới hạn các dịch vụ video khác mà họ muốn quảng bá.Tại một số quốc gia, các nhà mạng di động sử dụng đánh giá 0 để làm khác biệt: ví dụ, một nhà mạng có thể đánh giá 0 Twitter như một chương trình quảng bá để cố gắng thu hút thuê bao từ các nhà mạng khác.Một ví dụ khác về đánh giá 0 là dịch vụ "Free Basics" của Facebook, cho phép thuê bao ISP truy cập miễn phí, không giới hạn vào một loạt các trang web và dịch vụ mà Facebook cung cấp như một phần của dịch vụ miễn phí.Nhiều bên thấy các dịch vụ này vi phạm tính trung lập mạng, vì họ cung cấp quyền truy cập ưu đãi vào một số dịch vụ và ứng dụng so với các dịch vụ khác.

# 1.8.3 Bảo mật

Internet được thiết kế sao cho bất cứ ai cũng có thể dễ dàng kết nối với nó và bắt đầu gửi lưu lượng. Thiết kế mở này không chỉ thúc đẩy một làn sóng đổi mới, mà còn biến Internet thành một nền tảng cho các cuộc tấn công với quy mô và phạm vi chưa từng có. Chúng ta sẽ tìm hiểu chi tiết về an ninh trong Chương 8.

Một trong những kiểu tấn công phổ biến và nguy hiểm nhất là tấn công DDoS (Distributed Denial of Service -Nguồn từ dịch vụ phân tán), theo đó nhiều máy trên mạng gửi lưu lượng truy cập đến máy nạn nhân nhằm cố gắng cạn kiệt nguồn lực của chúng. Có nhiều loại tấn công DDoS khác nhau. Hình thức tấn công DDoS đơn giản nhất là một cuộc tấn công mà một số lượng lớn máy bị xâm nhập, đôi khi được gọi là botnet, đều gửi lưu lượng truy cập đến một nạn nhân duy nhất. Các cuộc tấn công DDoS thường được thực hiện từ các máy có mục đích chung bị xâm nhập (ví dụ như máy tính xách tay và máy chủ), nhưng sự gia tăng của các thiết bị IoT không an toàn hiện nay đã tạo ra một vector mới để thực hiện các cuộc tấn công DDoS. Liệu một cuộc tấn công phối hợp bởi hàng triệu máy nướng thông minh được kết nối Internet có thể hạ gục Google? Thật không may, phần lớn ngành công nghiệp IoT không quan tâm đến an ninh phần mềm, và do đó, việc bảo vệ chống lại các cuộc tấn công từ các thiết bị không an toàn này hiện đang rơi vào tay các nhà khai thác mạng.

Các cơ cấu quy định hoặc khuyến khích mới có thể là cần thiết để ngăn cản người dùng kết nối các thiết bị IoT không an toàn với mạng.Nói chung, nhiều vấn đề an ninh Internet có liên quan đến các khuyến khích.

Email rác (hay thư điện tử không mong muốn) chiếm hơn 90% lưu lượng email, vì những kẻ gửi thư rác đã thu thập hàng triệu địa chỉ email và các nhà tiếp thị tương lai có thể gửi thư do máy tính tạo ra với giá rẻ. May mắn thay, phần mềm lọc có thể đọc và loại bỏ thư rác do các máy tính khác tạo ra. Phần mềm lọc thư rác ban đầu dựa chủ yếu vào nội dung thư để phân biệt thư rác không mong muốn với thư hợp pháp, nhưng những kẻ gửi thư rác nhanh chóng tìm ra cách vượt qua các bộ lọc này, vì nó tương đối dễ tạo ra 100 cách đánh vần Viagra. Mặt khác, các thuộc tính của thư email như địa chỉ IP của người gửi và người nhận, cũng như kiểu gửi email, hóa ra lại là những đặc điểm phân biệt hữu ích, giúp tránh né.

Một số email rác chỉ đơn giản là gây phiền toái. Mặt khác, các email khác có thể là những nỗ lực để thực hiện các vụ lừa đảo quy mô lớn hoặc đánh cắp thông tin cá nhân của bạn, chẳng hạn như mật khẩu hoặc thông tin tài khoản ngân hàng. Các tin nhắn lừa đảo giả mạo là có nguồn gốc từ một bên đáng tin cậy, ví dụ như ngân hàng của bạn, để cố gắng lừa bạn tiết lộ thông tin nhạy cảm, ví dụ như số thẻ tín dụng. Đánh cắp danh tính đang trở thành một vấn đề nghiêm trọng khi những kẻ trộm thu thập đủ thông tin về nạn nhân để có được thẻ tín dụng và các tài liệu khác mang tên nạn nhân.

# 1.8.4 Quyền riêng tư

Khi mạng máy tính và các thiết bị chúng ta kết nối với chúng ngày càng phổ biến, việc thu thập dữ liệu về cách mỗi người sử dụng mạng ngày càng dễ dàng hơn. Mạng máy tính giúp giao tiếp dễ dàng hơn, nhưng cũng giúp người điều hành mạng dễ dàng theo dõi lưu lượng truy cập hơn. Nhiều bên có thể thu thập dữ liệu về việc sử dụng Internet của bạn, bao gồm nhà cung cấp dịch vụ Internet, nhà mạng di động, ứng dụng, trang web, dịch vụ lưu trữ đám mây, mạng phân phối nội dung, nhà sản xuất thiết bị, nhà quảng cáo và nhà cung cấp phần mềm theo dõi web.

Một trong những cách thức nổi bật của nhiều trang web và nhà cung cấp ứng dụng là lập hồ sơ và theo dõi người dùng bằng cách thu thập dữ liệu về hành vi mạng của họ theo thời gian. Một cách mà nhà quảng cáo theo dõi người dùng là đặt các tập tin nhỏ gọi là cookie trên trình duyệt web trên máy tính của người dùng. Cookie cho phép nhà quảng cáo và công ty theo dõi theo dõi hành vi và hoạt động duyệt web của người dùng từ trang này sang trang khác. Các cơ chế theo dõi tinh vi hơn cũng được phát triển trong những năm gần đây, chẳng hạn như lấy vân tay trình duyệt; hóa ra cấu hình trình duyệt của bạn đủ độc đáo với bạn để một công ty có thể sử dụng mã trên trang web của mình để trích xuất cài đặt trình duyệt và xác định danh tính độc đáo của bạn với xác suất cao. Các công ty cung cấp dịch vụ dựa trên Web cũng duy trì lượng lớn thông tin cá nhân về người dùng, cho phép họ nghiên cứu người dùng và các hoạt động khác.

Trực tiếp tham gia các hoạt động. Ví dụ, Google có thể đọc email của bạn và hiển thị cho bạn các quảng cáo dựa trên sở thích của bạn nếu bạn sử dụng dịch vụ email Gmail của họ.

Sự phát triển của dịch vụ di động cũng khiến quyền riêng tư tại địa điểm trở thành mối lo ngại ngày càng tăng (Beresford và Stajano, 2003).

Nhiều công nghệ khác nhau, từ VPN đến phần mềm duyệt web ẩn danh như trình duyệt Tor, nhằm cải thiện tính riêng tư của người dùng bằng cách làm mờ nguồn lưu lượng truy cập. Mức độ bảo vệ mà mỗi hệ thống cung cấp phụ thuộc vào đặc tính của hệ thống. Ví dụ, nhà cung cấp VPN có thể ngăn chặn nhà mạng của bạn không nhìn thấy lưu lượng truy cập Internet không mã hóa, nhưng nhà điều hành dịch vụ VPN vẫn có thể nhìn thấy lưu lượng truy cập không mã hóa. Tor có thể cung cấp thêm một lớp bảo vệ, nhưng có nhiều đánh giá khác nhau về hiệu quả của nó, và nhiều nhà nghiên cứu đã nhận thấy những điểm yếu của nó, đặc biệt khi một thực thể duy nhất kiểm soát phần lớn cơ sở hạ tầng. Thông tin nặc danh có thể cung cấp cho sinh viên, nhân viên và công dân một cách để tố giác hành vi bất hợp pháp mà không sợ bị trả thù. Mặt khác, ở Hoa Kỳ và hầu hết các nền dân chủ khác, luật pháp đặc biệt cho phép một người bị buộc tội có quyền đối chất và thách thức người buộc tội anh ta trước tòa, do đó các cáo buộc ẩn danh không thể được sử dụng làm bằng chứng. Các mạng máy tính đặt ra các vấn đề pháp lý mới khi chúng tương tác với các luật cũ. Một câu hỏi pháp lý thú vị liên quan đến việc truy cập dữ liệu. Ví dụ, điều gì quyết định liệu một chính phủ có thể truy cập dữ liệu về công dân của mình hay không? Nếu dữ liệu nằm ở một quốc gia khác, dữ liệu đó có được bảo vệ khỏi tìm kiếm hay không? Nếu dữ liệu đi qua một quốc gia, nó sẽ phải tuân theo luật của quốc gia đó ở mức độ nào? Microsoft đã vật lộn với những câu hỏi này trong một vụ kiện của Toà án Tối cao, nơi chính phủ Mỹ đang cố gắng truy cập về công dân Mỹ trên các máy chủ của Microsoft đặt tại Ireland. Có khả năng bản chất "không biên giới" của Internet sẽ tiếp tục đặt ra những câu hỏi tại giao điểm của luật pháp và công nghệ trong nhiều năm tới.

# 1.8.5 Thông tin sai lệch

Internet giúp chúng ta có thể tìm kiếm thông tin một cách nhanh chóng, nhưng phần lớn trong số đó là thiếu cân nhắc, sai lệch hoặc hoàn toàn sai lầm. Lời khuyên y tế mà bạn rút ra từ Internet về cơn đau trong lồng ngực có thể đến từ một người đoạt giải Nobel hoặc một học sinh bỏ học trung học. Ngày càng có nhiều mối quan tâm về cách công dân trên khắp thế giới tìm kiếm thông tin về tin tức và sự kiện hiện tại. Ví dụ, cuộc bầu cử tổng thống năm 2016 tại Hoa Kỳ đã chứng kiến sự thay đổi đáng kể trong cách tìm kiếm thông

Các chiến dịch đánh lạc hướng thông tin đã đặt ra những thách thức mới cho các nhà khai thác mạng và nền tảng. Thứ nhất, làm thế nào để xác định thông tin sai lệch ngay từ đầu? Thứ hai, thông tin sai lệch có thể được phát hiện một cách đáng tin cậy không? Cuối cùng, một nhà khai thác mạng hoặc nền tảng nên làm gì với thông tin sai lệch khi nó được phát hiện?

# 1.9 ĐƠN VỊ METRIC

Để tránh nhầm lẫn, chúng ta nên nói rõ rằng trong cuốn sách này, cũng như trong khoa học máy tính nói chung, các đơn vị metric được sử dụng thay cho các đơn vị truyền thống của Anh (hệ thống furlong-stone-fortnight ). Các tiền tố metric chính được liệt kê trong Hình 1-38. Các tiền tố này thường được viết tắt bằng chữ cái đầu tiên, với các đơn vị lớn hơn 1 được viết hoa (KB, MB, v. v.) Một ngoại lệ (vì lý do lịch sử) là kb/g cho kilobit/gi

/$10^{6}$
/
bit/giây và đồng hồ 100 psec (hoặc 100 ps) tích tắc mỗi lần

/$10^{-10}$
/
Vì milli và micro đều bắt đầu bằng chữ "m" nên phải lựa chọn. Thông thường, "m" được dùng cho milli và "micro".

/$\mu$
/
” (chữ cái mu trong tiếng Hy Lạp) được dùng cho micro.

<table><tr><td>Exp.</td><td>Explicit</td><td>Prefix</td><td>Exp.</td><td>Explicit</td><td>Prefix</td></tr><tr><td>

/$10^{-3}$
/
</td><td>0,001</td><td>milli</td><td>

/$10^{3}$
/
</td><td>1.000</td><td>Kilô</td></tr><tr><td>

/$10^{-6}$
/
</td><td>0,000001</td><td>vi mô</td><td>

/$10^{6}$
/
</td><td>1.000.000</td><td>Mega</td></tr><tr><td>

/$10^{-9}$
/
</td><td>0,000000001</td><td>nano</td><td>

/$10^{9}$
/
</td><td>1.000.000.000</td><td>Giga</td></tr><tr><td>

/$10^{-12}$
/
</td><td>0,000000000001</td><td>pico</td><td>

/$10^{12}$
/
</td><td>1.000.000.000.000</td><td>Tera</td></tr><tr><td>

/$10^{-15}$
/
</td><td>0,0000000000000001</td><td>femto</td><td>

/$10^{15}$
/
</td><td>1.000.000.000.000.000</td><td>Peta</td></tr><tr><td>

/$10^{-18}$
/
</td><td>0,00000000000000000001</td><td>atto</td><td>

/$10^{18}$
/
</td><td>1.000.000.000.000.000.000</td><td>Exa</td></tr><tr><td>

/$10^{-21}$
/
</td><td>0,000000000000000000000001</td><td>zepto</td><td>

/$10^{21}$
/
</td><td>1.000.000.000.000.000.000.000</td><td>Zetta</td></tr><tr><td>

/$10^{-24}$
/
</td><td>0,00000000000000000000000001</td><td>yocto</td><td>

/$10^{24}$
/
</td><td>1.000.000.000.000.000.000.000.000</td><td>Yotta</td></tr></table>

Hình 1-38. Tiền tố số liệu chính.

Cũng đáng để chỉ ra rằng để đo kích thước bộ nhớ, đĩa, tệp và cơ sở dữ liệu, trong thực tế ngành công nghiệp thông thường, các đơn vị có ý nghĩa hơi khác nhau. Ở đó, kilo có nghĩa là

/$2^{10}$
/
(1024) chứ không phải

/$10^{3}$
/
(1000) bởi vì bộ nhớ luôn là một lũy thừa của hai. Vì vậy, bộ nhớ 1-KB chứa 1024 byte, không phải 1000 byte. Lưu ý rằng chữ viết hoa "B" trong cách sử dụng đó có nghĩa là "byte" (đơn vị tám bit), thay vì chữ viết thường "b" có nghĩa là "bit." Tương tự, bộ nhớ 1-MB chứa

/$2^{20}$
/
(1.048.576) byte, bộ nhớ 1 GB chứa

/$2^{30}$
/
(1.073.741.824) byte và cơ sở dữ liệu 1 TB chứa

/$2^{40}$
/
(1.099.511.627.776) byte. Tuy nhiên, một đường truyền 1kbps truyền 1000 bit mỗi giây và một mạng LAN 10Mbps chạy ở 10.000.000 bit/giây vì những tốc độ này không phải là lũy thừa của hai. Thật không may, nhiều người đã không thể sử dụng được các công nghệ này.

Để tránh sự mơ hồ, trong cuốn sách này, chúng ta sẽ sử dụng các ký hiệu KB, MB, GB, và TB cho các kích thước đĩa.

/$2^{10}$
/
,

/$2^{20}$
/
,

/$2^{30}$
/
, và

/$2^{40}$
/
byte, tương ứng, và các ký hiệu kb/g, Mbps, Gbps, và Tbps cho

/$10^{3}$
/
,

/$10^{6}$
/
,

/$10^{9}$
/
, và

/$10^{12}$
/
bit/giây tương ứng.

# 1.10 NỘI DUNG PHẦN PHẦN LẠI CỦA SÁCH

Cuốn sách này sẽ bàn về cả nguyên tắc và thực tiễn của mạng máy tính. Hầu hết các chương sẽ bắt đầu bằng việc thảo luận về các nguyên tắc liên quan, tiếp theo là một số ví dụ minh họa cho các nguyên tắc này. Các ví dụ này thường được lấy từ mạng Internet và mạng không dây như mạng điện thoại di động vì chúng vừa quan trọng vừa rất khác nhau. Các ví dụ khác sẽ được đưa ra khi có liên quan.

Cuốn sách được cấu trúc theo mô hình lai ghép của Hình 1-36. Bắt đầu với Chapyer 2, chúng ta sẽ bắt đầu leo lên hệ thống phân cấp giao thức bắt đầu từ dưới lên. Chúng tôi cung cấp một số kiến thức nền tảng trong lĩnh vực truyền dữ liệu bao gồm cả hệ thống truyền dẫn có dây và không dây. Tài liệu này liên quan đến cách cung cấp thông tin qua các kênh vật lý, mặc dù chúng tôi chỉ đề cập đến khía cạnh kiến trúc chứ không phải phần cứng. Một số ví dụ về lớp vật lý, chẳng hạn như mạng điện thoại chuyển mạch công

Chương 3 và 4 thảo luận về lớp liên kết dữ liệu thành hai phần. Chương 3 xem xét vấn đề làm thế nào để gửi gói tin qua liên kết, bao gồm cả phát hiện và sửa lỗi. Chúng ta xem DSL (được sử dụng để truy cập Internet băng thông rộng qua đường dây điện thoại) như một ví dụ thực tế về giao thức liên kết dữ liệu.

Trong Chương 4, chúng ta sẽ xem xét lớp con truy cập trung bình. Đây là phần của lớp liên kết dữ liệu liên quan đến cách chia sẻ kênh giữa nhiều máy tính. Các ví dụ chúng ta xem xét bao gồm mạng không dây, chẳng hạn như 802.11 và mạng LAN có dây như Ethernet. Các công tắc liên kết lớp kết nối mạng LAN, chẳng hạn như Ethernet đã chuyển mạch, cũng được thảo luận ở đây.

Chương 5 nói về lớp mạng, đặc biệt là định tuyến. Nhiều thuật toán định tuyến, cả tĩnh và động, được đề cập. Tuy nhiên, ngay cả với các thuật toán định tuyến tốt, nếu lưu lượng truy cập nhiều hơn khả năng xử lý của mạng, một số gói tin sẽ bị trì hoãn hoặc bị loại bỏ. Chúng ta thảo luận vấn đề này từ cách ngăn chặn tắc nghẽn đến cách đảm bảo chất lượng dịch vụ nhất định. Việc kết nối các mạng không đồng nhất để tạo thành các mạng Internet cũng dẫn đến nhiều vấn đề được thảo luận ở đây. Lớp mạng trong Internet được bao phủ rộng rãi.

Chương 6 đề cập đến lớp vận chuyển. Phần lớn trọng tâm là các giao thức hướng kết nối và độ tin cậy, vì nhiều ứng dụng cần những điều này. Cả hai giao thức vận chuyển Internet, UDP và TCP, đều được đề cập chi tiết, cũng như các vấn đề về hiệu suất của chúng, đặc biệt là TCP, một trong những giao thức chủ chốt của Internet.

Chương 7 đề cập đến lớp ứng dụng, các giao thức và các ứng dụng của nó. Chủ đề đầu tiên là DNS, danh bạ điện thoại của Internet. Tiếp theo là email, bao gồm thảo luận về các giao thức của nó. Sau đó, chúng ta chuyển sang Web, với các thảo luận chi tiết về nội dung tĩnh và động, và những gì xảy ra ở phía máy khách và máy chủ. Tiếp theo đó là đa phương tiện nối mạng, bao gồm phát trực tuyến âm thanh và video. Cuối cùng, chúng ta thảo luận về các mạng truyền tải nội dung, bao gồm công nghệ ngang hàng.

Chương 8 nói về an ninh mạng. Chủ đề này có các khía cạnh liên quan đến tất cả các lớp, vì vậy dễ dàng xử lý nó sau khi tất cả các lớp đã được giải thích kỹ lưỡng. Chương này bắt đầu bằng phần giới thiệu về mật mã học. Sau đó, chương này sẽ chỉ ra cách sử dụng mật mã để bảo mật giao tiếp, email và Web. Chương này kết thúc bằng thảo luận về một số lĩnh vực mà an ninh có thể va chạm với quyền riêng tư, tự do ngôn luận, kiểm duyệt và các vấn đề xã hội khác.

Chương 9 có danh sách chú giải các bài đọc được đề xuất, được sắp xếp theo chương. Chương này nhằm giúp độc giả có thể theo đuổi việc kết nối mạng lưới hơn nữa. Chương này cũng có danh mục theo thứ tự chữ cái của tất cả các tài liệu tham khảo được trích dẫn trong cuốn sách này.

Website của các tác giả:

https://www.pearsonhighered.com/tanenbaum (https://www.pearsonhighered.com/tanenbau

https://computernetworksbook.com

có thông tin bổ sung có thể được quan tâm.

# 1.11 TÓM TẮT

Mạng máy tính có nhiều công dụng, cho cả công ty và cá nhân, ở nhà và khi di chuyển. Các công ty dùng mạng máy tính để chia sẻ thông tin, thường là mô hình máy chủ khách hàng với máy tính để bàn của nhân viên đóng vai trò khách hàng truy cập vào máy chủ mạnh trong phòng máy. Đối với cá nhân, mạng cho phép truy cập nhiều nguồn thông tin và giải trí, cũng như mua bán sản phẩm và dịch vụ. Các cá nhân thường truy cập Internet qua điện thoại hoặc nhà cung cấp cáp ở nhà, mặc dù ngày càng có nhiều máy tính xách tay và điện thoại được truy cập không dây. Tiến bộ công nghệ cho phép các ứng dụng di động và mạng mới với máy tính được gắn vào các thiết bị gia dụng và thiết bị tiêu dùng khác. Tiến bộ này cũng gây ra các vấn đề xã hội như quyền riêng tư.

Nói chung, mạng có thể được chia thành mạng LAN, MAN, WAN và mạng internet. Mạng LAN thường bao phủ một toà nhà và hoạt động ở tốc độ cao. MAN thường bao phủ một thành phố. Một ví dụ là hệ thống truyền hình cáp, hiện được nhiều người sử dụng để truy cập Internet. Mạng WAN có thể bao phủ một quốc gia hoặc một lục địa. Một số công nghệ được sử dụng để xây dựng các mạng này là điểm-đến-điểm (ví dụ: cáp) trong khi những công nghệ khác được phát sóng (ví dụ: không dây). mạng có thể được kết nối với các bộ định tuyến để tạo thành các mạng internet, trong đó Internet là lớn nhất và lớn nhất.

Ví dụ, mạng không dây, ví dụ, mạng LAN 802.11 và điện thoại di động 4G, cũng đang trở nên cực kỳ phổ biến.

Phần mềm mạng được xây dựng dựa trên các giao thức, là những quy tắc mà các quá trình giao tiếp dựa trên đó. Hầu hết các mạng đều hỗ trợ hệ thống phân cấp giao thức, với mỗi lớp cung cấp dịch vụ cho lớp bên trên và cách ly chúng khỏi các chi tiết của giao thức được sử dụng ở các lớp bên dưới. Các chồng giao thức thường dựa trên mô hình OSI hoặc mô hình TCP/IP. Cả hai đều có các lớp liên kết, mạng, vận chuyển và ứng dụng, nhưng chúng khác nhau ở các lớp khác. Các vấn đề về thiết kế

Các mạng lưới cung cấp nhiều dịch vụ khác nhau cho người dùng. Các dịch vụ này có thể bao gồm từ việc cung cấp gói tin những nỗ lực tốt nhất không có kết nối đến việc đảm bảo kết nối. Trong một số mạng lưới, dịch vụ không có kết nối được cung cấp trong một lớp và dịch vụ hướng kết nối được cung cấp trong lớp bên trên.

Các mạng nổi tiếng bao gồm Internet, mạng điện thoại di động, và mạng LAN 802.11. Internet phát triển từ ARPANET, các mạng khác được thêm vào để tạo thành mạng Internet. Internet ngày nay thực sự là một tập hợp hàng ngàn mạng sử dụng giao thức TCP/IP. Mạng điện thoại di động cung cấp truy cập không dây và di động vào Internet với tốc độ nhiều Mbps, và tất nhiên, nó còn có thể truyền các cuộc gọi thoại. Mạng LAN không dây dựa trên chuẩn IEEE 802.11 được triển khai ở nhiều gia đình, khách sạn, sân bay, nhà hàng, và có thể cung cấp kết nối với tốc độ 1 Gbps hoặc hơn. Các mạng không dây cũng đang nhìn thấy một yếu tố hội tụ, như trong các đề xuất như LTE-U, cho phép các giao thức mạng di động hoạt động trong dải băng thông không giấy phép cùng với 802.11.

Cho phép nhiều máy tính để nói chuyện với nhau đòi hỏi một lượng lớn tiêu chuẩn hóa, cả trong phần cứng và phần mềm.Các tổ chức như ITU-T, ISO, IEEE, và IAB quản lý các phần khác nhau của quá trình tiêu chuẩn hóa.

# VẤN ĐỀ

1. Hãy tưởng tượng rằng bạn đã huấn luyện cho chiếc xe St. Bernard, Bernie, mang theo một hộp gồm ba băng 8mm thay vì một bình rượu brandy. (Khi đĩa của bạn đầy, bạn sẽ cho rằng đó là trường hợp khẩn cấp.) Những băng này chứa 10 GB. Con chó có thể đi bên cạnh bạn, bất cứ nơi nào bạn có thể, với tốc độ 18 km/giờ. Bernie có tốc độ truyền dữ liệu cao hơn đường truyền (không tính chi phí) là 150 Mbps? Câu trả lời của bạn sẽ thay đổi như thế nào nếu (i) tốc độ của Bernie tăng gấp đôi; (ii) dung lượng băng được tăng gấp đôi; (iii) tốc độ truyền dữ liệu của đường truyền tăng gấp đôi.
2. Một giải pháp thay thế mạng LAN đơn giản là một hệ thống chia sẻ thời gian lớn với các thiết bị đầu cuối cho tất cả người sử dụng. Có hai lợi thế của hệ thống máy chủ khách hàng sử dụng mạng LAN.
3. Hiệu suất của một hệ thống máy khách-máy chủ bị ảnh hưởng mạnh bởi hai đặc điểm mạng chính: băng thông của mạng (tức là, có bao nhiêu bit/giây nó có thể truyền) và độ trễ (tức là, mất bao nhiêu giây để bit đầu tiên đi từ máy khách đến máy chủ).

Hãy đưa ra ví dụ về mạng có băng thông cao nhưng độ trễ cao. Sau đó đưa ra ví dụ về mạng có cả băng thông thấp và độ trễ thấp.

4. Ngoài băng thông và độ trễ, cần có các thông số nào khác để đánh giá tốt chất lượng dịch vụ của mạng sử dụng cho (i) lưu lượng thoại số hóa? (ii) lưu lượng video? (iii) lưu lượng giao dịch tài chính?
5. Hệ thống chuyển mạch gói lưu trữ và chuyển tiếp có một yếu tố ảnh hưởng đến độ trễ là thời gian lưu trữ và chuyển tiếp gói tin qua bộ chuyển mạch. Nếu thời gian chuyển mạch là 0,5 giây thì thời gian chuyển mạch là 0,5 giây.

/$20 \mu sec$
/
?? Đây có phải là yếu tố chính trong phản ứng của hệ thống máy chủ khách hàng nơi máy khách ở New York và máy chủ ở California? Giả sử tốc độ lan truyền bằng đồng và sợi là 2/3 tốc độ ánh sáng trong chân không.
6. Hệ thống máy khách-máy chủ sử dụng mạng vệ tinh, với vệ tinh ở độ cao 40.000 km. Thời gian trễ trong trường hợp tốt nhất để đáp ứng yêu cầu là bao lâu?
7. Giờ đây hầu hết mọi người đều có máy tính ở nhà hoặc thiết bị di động kết nối mạng máy tính, việc trưng cầu dân ý ngay lập tức về những đạo luật quan trọng đang chờ ban hành sẽ trở nên khả thi. Cuối cùng, các cơ quan lập pháp hiện tại có thể bị loại bỏ, để ý chí của người dân được thể hiện trực tiếp. Những mặt tích cực của một nền dân chủ trực tiếp như vậy khá rõ ràng; hãy thảo luận một số mặt tiêu cực.
8. Năm bộ định tuyến sẽ được kết nối trong một mạng con điểm-điểm. Giữa mỗi cặp bộ định tuyến, các nhà thiết kế có thể đặt một đường truyền tốc độ cao, một đường truyền tốc độ trung bình, một đường truyền tốc độ thấp hoặc không có đường truyền. Nếu máy tính mất 50 ms để tạo và kiểm tra từng cấu trúc liên kết thì sẽ mất bao lâu để kiểm tra tất cả chúng?
9. Một nhóm

/$2^{n} - 1$
/
Bộ định tuyến i liên lạc với bộ định tuyến j bằng cách gửi một thông điệp đến gốc của cây. Gốc sau đó gửi thông điệp trở lại cho j. Lấy biểu thức gần đúng cho số bước nhảy trung bình trong mỗi thông điệp cho n lớn, giả sử rằng tất cả các cặp router đều có khả năng như nhau.
10. Một nhược điểm của mạng con phát sóng là dung lượng bị lãng phí khi nhiều máy chủ cố gắng truy cập kênh cùng một lúc. Lấy một ví dụ đơn giản, giả sử thời gian được chia thành các khe rời rạc, với mỗi khe trong số các khe này được chia thành các khe riêng biệt.

/$n$
/
máy chủ cố gắng sử dụng kênh có xác suất

/$p$
/
Vậy phần nào trong số các khe sẽ bị lãng phí do va chạm?
11. Hai lý do nào khiến chúng ta sử dụng các giao thức phân lớp? Một bất lợi có thể có của việc sử dụng các giao thức phân lớp là gì?
12. Khớp các lớp-Liên kết, Mạng lưới và Vận chuyển-với các đảm bảo mà mỗi lớp có thể cung cấp cho các lớp cao hơn.

<table><tr><td>Guarantee</td><td>Layer</td></tr><tr><td>Best effort delivery</td><td>Network</td></tr><tr><td>Reliable Delivery</td><td>Transport</td></tr><tr><td>In-order Delivery</td><td>Transport</td></tr><tr><td>Byte-stream abstraction</td><td>Transport</td></tr><tr><td>Point-to-point link abstraction</td><td>Data link</td></tr></table>

Giả sử hai điểm kết thúc mạng có thời gian khứ hồi là 100 mili giây, và người gửi truyền năm gói tin trong mỗi lần khứ hồi. Giả sử mỗi lần khứ hồi là 1500 byte, tốc độ truyền của người gửi sẽ là bao nhiêu? Hãy trả lời theo byte trên giây.
14. Chủ tịch của Tập đoàn Sơn đặc biệt (Specialty Paint Corp.) có ý tưởng làm việc với một nhà sản xuất bia địa phương để sản xuất một lon bia vô hình (như một biện pháp chống xả rác ). Chủ tịch nói với bộ phận pháp lý của mình xem xét nó, và họ lần lượt yêu cầu sự giúp đỡ của kỹ sư. Kết quả là, kỹ sư trưởng gọi cho người đồng cấp của mình tại nhà máy để thảo luận về các khía cạnh kỹ thuật của dự án. Các kỹ sư sau đó báo cáo lại với bộ phận pháp lý của họ, sau đó trao đổi qua điện thoại để sắp xếp các khía cạnh pháp lý. Cuối cùng, hai chủ tịch công ty thảo luận về khía cạnh tài chính của thỏa thuận. Cơ chế liên lạc này vi phạm nguyên tắc nào của giao thức nhiều tầng theo nghĩa của mô hình OSI?
15. Sự khác biệt chính giữa giao tiếp không kết nối và giao tiếp hướng kết nối là gì? Hãy đưa ra một ví dụ về một giao thức sử dụng (i) giao tiếp không kết nối; ( ii) giao tiếp hướng kết nối.
16. Hai mạng cung cấp dịch vụ định hướng kết nối đáng tin cậy. Một trong hai mạng cung cấp luồng byte đáng tin cậy và mạng còn lại cung cấp luồng tin nhắn đáng tin cậy. Chúng có giống nhau không? Nếu có, tại sao lại có sự khác biệt? Nếu không, hãy đưa ra ví dụ về sự khác biệt giữa chúng.
17. " Đàm phán" có nghĩa là gì khi thảo luận về các giao thức mạng? Hãy đưa ra một ví dụ.
18. Trong Hình 1-31, một dịch vụ được hiển thị. Có dịch vụ nào khác ẩn trong con số này không? Nếu có thì ở đâu? Nếu không thì tại sao?
19. Trong một số mạng, lớp liên kết dữ liệu xử lý các lỗi truyền bằng cách yêu cầu truyền lại các khung bị hỏng. Nếu xác suất khung bị hỏng là

/$p$
/
, số truyền trung bình cần thiết để gửi một khung là bao nhiêu? Giả sử rằng các lời xác nhận không bao giờ bị mất.
20. Lớp nào trong số các lớp OSI và lớp nào trong số các lớp TCP/IP xử lý từng loại sau:

(a) Chia luồng bit được truyền thành các khung.

(b) Xác định tuyến nào sẽ sử dụng qua mạng con.

21. Nếu đơn vị trao đổi ở cấp độ liên kết dữ liệu được gọi là một frame và đơn vị trao đổi ở cấp độ mạng được gọi là packet, thì liệu các frame có đóng gói packet hay gói tin đóng gói frame? Hãy giải thích câu trả lời của bạn.

22. Một hệ thống có một

/$n$
/
-phân cấp giao thức lớp. Ứng dụng tạo tin nhắn có độ dài

/$M$
/
byte. Tại mỗi lớp, một

/$h$
/
-byte header được thêm vào. Phần băng thông mạng nào được điền vào các header?

23. Liệt kê hai cách thức mà mô hình tham chiếu OSI và mô hình tham chiếu TCP/IP giống nhau. Bây giờ liệt kê hai cách thức mà chúng khác nhau.

24. Sự khác biệt chính giữa TCP và UDP là gì?

Hình 1-12 (b) : Mạng con của một mạng con được thiết kế để chống lại một cuộc chiến tranh hạt nhân. Cần bao nhiêu quả bom để phân chia các nút thành hai bộ không liên kết? Giả sử bất kỳ quả bom nào cũng quét sạch một nút và tất cả các liên kết nối với nó.

26. Internet đang tăng kích thước lên gấp đôi cứ sau 18 tháng. Mặc dù không ai thực sự biết chắc chắn, nhưng một ước tính cho thấy số lượng máy chủ trên đó là 1 tỷ vào năm 2018. Hãy sử dụng những dữ liệu này để tính toán số lượng máy chủ Internet dự kiến trong năm 2027. Bạn có tin điều này không? Hãy giải thích tại sao hoặc tại sao không.
Khi một tập tin được truyền đi giữa hai máy tính, có hai chiến lược nhận biết. Trong chiến lược thứ nhất, tập tin được chia nhỏ thành các gói tin, được người nhận nhận biết riêng lẻ, nhưng toàn bộ quá trình truyền tập tin không được nhận biết. Trong chiến lược thứ hai, các gói tin không được nhận biết riêng lẻ, nhưng toàn bộ tập tin được nhận biết khi nó đến. Hãy thảo luận về hai cách tiếp cận này.
28. Các nhà khai thác mạng điện thoại di động cần biết vị trí của điện thoại của thuê bao (do đó người dùng của họ).
29. Bao lâu thì bit nằm trong chuẩn 802.3 ban đầu về mét? Sử dụng tốc độ truyền 10 Mbps và giả định tốc độ truyền tín hiệu trong coax là

/$2/3$
/
tốc độ ánh sáng trong chân không.   
30. Một hình ảnh là

/$1600 \times 1200$
/
% s: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: % d: %
31. Ethernet và mạng không dây có một số điểm tương đồng và một số điểm khác biệt. Một đặc tính của Ethernet là chỉ một frame tại một thời điểm có thể được truyền đi trên Ethernet. Liệu 802.11 có chia sẻ đặc tính này với Ethernet không? Hãy thảo luận câu trả lời của bạn.
32. Mạng không dây dễ lắp đặt nên không tốn kém vì chi phí lắp đặt thường làm lu mờ chi phí thiết bị. Tuy nhiên, chúng cũng có một số nhược điểm. Hai trong số đó là :
33. Liệt kê hai ưu nhược điểm của việc có các tiêu chuẩn quốc tế về giao thức mạng.
34. Khi một hệ thống có một bộ phận cố định và một bộ phận tháo rời (như ổ đĩa CD-ROM và CD-ROM) thì điều quan trọng là hệ thống đó phải được tiêu chuẩn hóa, để các công ty khác nhau có thể tạo ra cả bộ phận cố định và tháo rời và mọi thứ vẫn hoạt động cùng nhau. Hãy đưa ra ba ví dụ bên ngoài ngành công nghiệp máy tính, nơi có các tiêu chuẩn quốc tế như vậy. Bây giờ hãy đưa ra ba lĩnh vực bên ngoài ngành công nghiệp máy tính, nơi chúng không tồn tại.
35. Giả sử các thuật toán được sử dụng để thực hiện các thao tác tại lớp

/$k$
/
đã thay đổi. Điều này tác động như thế nào đến hoạt động ở các lớp

/$k - 1$
/
và

/$k + 1$
/
?   
36. Giả sử có một sự thay đổi trong dịch vụ (bộ thao tác) được cung cấp bởi lớp k. Điều này ảnh hưởng như thế nào đến các dịch vụ tại các lớp k-1 và k-1?

/$\mathrm{k + 1}$
/
?   
37. Khớp từng giao thức có thể thấy trong Hình 1-0 với lớp đúng trong Hình 1-36. Giải thích các đáp án của bạn.
38. Lập danh sách các lý do tại sao thời gian trả lời của khách hàng có thể dài hơn thời gian trả lời trong trường hợp tốt nhất.

39. Tìm hiểu các mạng lưới được sử dụng tại trường hoặc nơi làm việc. Mô tả các loại mạng lưới, các cấu trúc liên kết và các phương pháp chuyển đổi được sử dụng tại đó.
Chương trình ping cho phép bạn gửi gói bài kiểm tra đến một địa điểm nhất định và xem mất bao lâu để đến đó và quay lại. Hãy thử sử dụng ping để xem mất bao lâu để đi từ địa điểm của bạn đến một số địa điểm đã biết. Từ những dữ liệu này, vẽ biểu đồ thời gian đi một chiều trên Internet như một hàm của khoảng cách. Tốt nhất là sử dụng các trường đại học vì vị trí của các máy chủ của họ được biết rất chính xác. Ví dụ, berkeley.edu ở Berkeley, California; mit.edu ở Cambridge, Massachusetts; vu. nl ở Amsterdam; Hà Lan; www.usyd.edu.au ở Sydney, Australia; và www.uct.ac.za ở Cape Town, Nam Phi.
41. Hãy truy cập vào trang web của IETF, www.ietf.org, để xem họ đang làm gì. Hãy chọn một dự án mà bạn thích và viết một báo cáo nửa trang về vấn đề và giải pháp được đề xuất.
42. Tiêu chuẩn hóa rất quan trọng trong thế giới mạng. ITU và ISO là những tổ chức tiêu chuẩn hóa chính thức. Hãy truy cập vào các trang web tương ứng của họ, www.itu.org và www.iso.org, và tìm hiểu về công việc tiêu chuẩn hóa của họ. Viết một báo cáo ngắn về những thứ họ đã tiêu chuẩn hóa.
43. Internet có một số lượng lớn các mạng lưới. Sự sắp xếp các mạng lưới này quyết định cấu trúc liên kết của Internet. Một lượng thông tin đáng kể về cấu trúc liên kết Internet có sẵn trên mạng. Hãy sử dụng một công cụ tìm kiếm để tìm hiểu thêm về cấu trúc liên kết Internet và viết một báo cáo tóm tắt các phát hiện của bạn.
44. Tìm kiếm trên Internet một số điểm nhìn quan trọng được sử dụng để định tuyến gói tin trên Internet hiện nay.
45. Viết một chương trình thực hiện luồng thông điệp từ lớp trên cùng đến lớp dưới cùng của mô hình giao thức 7 lớp. Chương trình của bạn nên bao gồm một hàm giao thức riêng cho mỗi lớp. Các tiêu đề giao thức là dãy tối đa 64 ký tự. Mỗi hàm giao thức có hai tham số: một thông điệp được truyền từ giao thức lớp cao hơn (bộ đệm ký tự) và kích cỡ của thông điệp. Hàm này gắn tiêu đề của nó trước thông điệp, in thông điệp mới trên đầu ra tiêu chuẩn, và sau đó gọi hàm giao thức của giao thức lớp thấp hơn. Đầu vào của chương trình là một thông điệp ứng dụng.

Trang này được cố ý để trống

# 2

# LỚP VẬT LÝ

Trong chương này, chúng ta sẽ xem xét lớp thấp nhất trong mô hình tham chiếu của chúng ta, lớp vật lý. Nó xác định các giao diện điện, thời gian và các giao diện khác mà theo đó các bit được gửi đi như tín hiệu qua các kênh. Lớp vật lý là nền tảng trên đó mạng được xây dựng. Các thuộc tính của các loại kênh vật lý khác nhau quyết định hiệu suất (ví dụ, thông lượng, độ trễ và tỷ lệ lỗi) vì vậy đây là một nơi tốt để bắt đầu hành trình của chúng ta vào vùng đất mạng.

Chúng tôi sẽ giới thiệu ba loại phương tiện truyền dẫn: có hướng dẫn hoặc có dây (ví dụ: cáp đồng, cáp đồng trục, cáp quang), không dây (vô tuyến mặt đất) và vệ tinh. Mỗi công nghệ này có những đặc tính khác nhau ảnh hưởng đến thiết kế và hiệu suất của mạng sử dụng chúng. Tài liệu này cung cấp thông tin nền về các công nghệ truyền dẫn chính được sử dụng trong các mạng hiện đại.

Sau đó chúng ta sẽ nghiên cứu một phân tích lý thuyết về truyền dữ liệu, chỉ để phát hiện ra rằng Mẹ (Bố mẹ?) Tự nhiên đặt ra một số giới hạn đối với những gì có thể được gửi qua một kênh truyền thông (tức là một phương tiện truyền vật lý được sử dụng để gửi bit).

Cuối cùng, chúng ta sẽ xem xét ba ví dụ về hệ thống truyền thông được sử dụng trong thực tế cho mạng máy tính diện rộng: hệ thống điện thoại (cố định ), hệ thống điện thoại di động và hệ thống truyền hình cáp. Mỗi hệ thống này đều quan trọng trong thực tế, vì vậy chúng ta sẽ dành một lượng không gian khá lớn cho mỗi hệ thống.

# 2.1 PHƯƠNG TIỆN TRUYỀN CÓ HƯỚNG DẪN

Mục đích của lớp vật lý là vận chuyển bit từ máy này sang máy khác. Có thể dùng nhiều môi trường vật lý khác nhau cho việc truyền dẫn thực tế. Môi trường truyền dẫn dựa vào cáp hoặc dây vật lý thường được gọi là môi trường truyền dẫn có hướng dẫn vì việc truyền tín hiệu được dẫn theo một đường bằng cáp hoặc dây vật lý. Môi trường truyền dẫn phổ biến nhất là cáp đồng (dưới dạng cáp đồng trục hoặc cặp xoắn) và cáp quang. Mỗi loại môi trường truyền dẫn có những sự cân bằng riêng về tần số, băng thông, độ trễ, chi phí, dễ lắp đặt và bảo trì. Băng thông là thước đo khả năng mang của môi trường. Băng thông được đo bằng Hz (hoặc MHz hoặc GHz ). Băng thông được đặt tên để vinh danh nhà vật lý người Đức Heinrich Hertz. Chúng ta sẽ thảo luận chi tiết về vấn đề này ở phần sau của chương này.

# 2.1.1 Lưu trữ liên tục

Một trong những cách phổ biến nhất để truyền dữ liệu từ thiết bị này sang thiết bị khác là ghi chúng vào bộ nhớ cố định, chẳng hạn như bộ nhớ từ tính hoặc trạng thái rắn (ví dụ: DVD có thể ghi), vận chuyển vật lý băng hoặc đĩa đến máy đích và đọc lại chúng.Mặc dù phương pháp này không phức tạp như sử dụng vệ tinh truyền thông địa đồng bộ, nhưng thường hiệu quả hơn về chi phí, đặc biệt đối với các ứng dụng mà tốc độ dữ liệu cao hoặc chi phí cho mỗi bit được vận chuyển là yếu tố chính.

Một phép tính đơn giản sẽ làm rõ điểm này. Một băng Ultrium tiêu chuẩn công nghiệp có thể chứa 30 terabyte. Một hộp

/$60 \times 60 \times 60$
/
cm có thể chứa khoảng 1000 băng, với tổng dung lượng 800 terabyte, hay 6400 terabyte. Một hộp băng có thể được chuyển đến bất cứ đâu ở Mỹ trong vòng 24 giờ bởi Federal Express và các công ty khác. Băng thông hiệu quả của việc truyền tải này là 6400 terabyte/86.400 giây, hay hơn 70 Gbps một chút. Nếu đích chỉ cách một giờ đi đường, băng thông được tăng lên hơn 1700 Gbps. Không mạng máy tính nào có thể tiếp cận điều này. Tất nhiên, các mạng đang trở nên nhanh hơn, nhưng mật độ băng cũng đang tăng lên.

Nếu bây giờ chúng ta nhìn vào chi phí, chúng ta có một bức tranh tương tự. Chi phí của băng Ultrium là khoảng \

/$40 when bought in bulk. A tape can be reused at least 10 times, so the tape cost is maybe \$
/
4000 mỗi hộp mỗi lần sử dụng. Thêm \ khác vào đây

/$1000 for shipping (probably much less), and we have a cost of roughly \$
/
5000 để vận chuyển 800 TB. Con số này lên tới 1 gigabyte với giá hơn nửa xu một chút. Không mạng nào có thể đánh bại con số đó. Bài học rút ra từ câu chuyện này là:

Đừng bao giờ đánh giá thấp băng thông của một chiếc xe trạm đầy băng tải trên đường cao tốc.

Để chuyển lượng dữ liệu lớn, đây thường là giải pháp tốt nhất. Amazon có cái gọi là "Snowmobile", một chiếc xe tải lớn chứa hàng ngàn dữ liệu.

Khi một công ty có một lượng dữ liệu khổng lồ cần chuyển đi, họ có thể cho xe tải đến cơ sở của mình và cắm vào mạng cáp quang của công ty, sau đó hút toàn bộ dữ liệu vào xe tải. Sau khi hoàn thành, xe tải sẽ chạy đến một địa điểm khác và nhả toàn bộ dữ liệu. Ví dụ, một công ty muốn thay thế trung tâm dữ liệu khổng lồ của mình bằng dịch vụ đám mây Amazon có thể sẽ quan tâm đến dịch vụ này. Đối với lượng dữ liệu khổng lồ, không có phương thức vận chuyển dữ liệu nào khác có thể tiếp cận được.

# 2.1.2 Cặp xoắn

Mặc dù đặc tính băng thông của việc lưu trữ liên tục là tuyệt vời, nhưng đặc tính trễ lại kém: Thời gian truyền được tính bằng giờ hay ngày, không phải mili-giây. Nhiều ứng dụng, bao gồm Web, hội nghị truyền hình và trò chơi trực tuyến, dựa vào việc truyền dữ liệu với độ trễ thấp. Một trong những phương tiện truyền tải cổ xưa nhất và vẫn còn phổ biến nhất là cáp xoắn đôi. Một cáp xoắn đôi gồm hai dây đồng cách điện, thường dày khoảng 1 mm. Hai dây được xoắn với nhau theo dạng xoắn, tương tự như một phân tử ADN. Hai dây song song tạo thành một ăng-ten tốt; khi hai dây xoắn, sóng từ các vòng xoắn khác nhau triệt tiêu nhau, vì vậy dây truyền kém hiệu quả hơn. Tín hiệu thường được mang theo như là sự chênh lệch điện áp giữa hai dây trong cặp. Truyền tín hiệu như là sự chênh lệch giữa hai mức điện áp, trái ngược với điện áp tuyệt đối, giúp miễn nhiễm tốt hơn với nhiễu bên ngoài, vì nhiễu có xu hướng ảnh hưởng đến điện áp truyền qua cả hai dây theo cùng một cách, để cho sự chênh lệch tương đối không thay đổi.

Ứng dụng phổ biến nhất của cặp xoắn là hệ thống điện thoại. Gần như tất cả các điện thoại đều được kết nối với văn phòng của công ty điện thoại (telco) bằng một cặp xoắn. Cả điện thoại và truy cập Internet ADSL đều chạy qua các đường dây này. Các cặp xoắn có thể chạy vài km mà không cần khuếch đại, nhưng với khoảng cách xa hơn tín hiệu trở nên quá yếu và cần có bộ lặp lại. Khi nhiều cặp xoắn chạy song song trong một khoảng cách đáng kể, chẳng hạn như tất cả các dây dẫn từ một tòa nhà chung cư đến văn phòng của công ty điện thoại, chúng được bó lại với nhau và bọc trong một vỏ bọc bảo vệ. Các cặp trong các bó này sẽ gây nhiễu lẫn nhau nếu không có sự xoắn. Ở những nơi trên thế giới, nơi các đường dây điện thoại chạy trên các cột trên mặt đất, người ta thường thấy các bó có đường kính vài centimet.

Các cặp xoắn có thể được sử dụng để truyền thông tin tương tự hoặc kỹ thuật số. Băng thông phụ thuộc vào độ dày của dây và khoảng cách di chuyển, nhưng hàng trăm megabit/giây có thể đạt được trong vài km, trong nhiều trường hợp, và nhiều hơn nữa khi sử dụng nhiều thủ thuật khác nhau. Do hiệu suất thích hợp, sẵn có rộng rãi và chi phí thấp, các cặp xoắn được sử dụng rộng rãi và có khả năng sẽ vẫn như vậy trong nhiều năm tới.

Cáp cặp xoắn có nhiều loại khác nhau. Một loại cáp cặp xoắn phổ biến hiện được triển khai trong nhiều tòa nhà được gọi là cáp loại 5e, hoặc

"Cat 5e." Một cặp xoắn loại 5e bao gồm hai dây cách điện xoắn nhẹ nhàng với nhau. Bốn cặp như vậy thường được nhóm lại trong một vỏ bọc nhựa để bảo vệ các dây và giữ chúng lại với nhau. Sự sắp xếp này được thể hiện trong Hình 2-1.

Cặp xoắn

![](images/659ed4ac51c8b990030bbc148435c34f8fc4bbee8e09a1839cea453b5e9ee6aa.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Vẽ đường gợn sóng đơn giản không có chữ, số hay ký hiệu
</details>

Hình 2-1. Cáp UTP loại 5e với bốn cặp xoắn. Những cáp này có thể dùng cho mạng cục bộ.

Các chuẩn LAN khác nhau có thể sử dụng các cặp xoắn khác nhau. Ví dụ, 100-Mbps Ethernet sử dụng hai (trong bốn) cặp, một cặp cho mỗi hướng. Để đạt được tốc độ cao hơn, 1-Gbps Ethernet sử dụng đồng thời cả bốn cặp theo cả hai hướng, điều này đòi hỏi bộ nhận phải loại trừ tín hiệu được truyền đi.

Một số thuật ngữ chung đã được sử dụng. Các liên kết có thể được sử dụng ở cả hai hướng cùng một lúc, như đường hai làn xe, được gọi là liên kết toàn bộ. Ngược lại, các liên kết có thể được sử dụng ở cả hai hướng, nhưng chỉ một chiều tại một thời điểm, như một tuyến đường sắt đơn, được gọi là liên kết nửa-phân-phân. Loại thứ ba bao gồm các liên kết cho phép giao thông chỉ theo một hướng, như một con đường một chiều. Chúng được gọi là liên kết đơn giản.

Trở lại với cặp xoắn, Cat 5 thay thế cáp loại 3 trước đó bằng cáp tương tự sử dụng cùng một đầu nối, nhưng có nhiều xoắn hơn mỗi mét. Nhiều xoắn hơn dẫn đến ít nhiễu xuyên âm hơn và tín hiệu chất lượng tốt hơn trên khoảng cách dài hơn, làm cho các cáp phù hợp hơn cho giao tiếp máy tính tốc độ cao, đặc biệt là mạng LAN Ethernet 100-Mbps và 1-Gbps.

Các đường dây mới có nhiều khả năng thuộc Nhóm 6 hoặc thậm chí Nhóm 7. Các nhóm này có các thông số kỹ thuật nghiêm ngặt hơn để xử lý các tín hiệu có băng thông lớn hơn. Một số dây cáp thuộc Nhóm 6 trở lên có thể hỗ trợ các liên kết 10-Gbps hiện đang được triển khai rộng rãi trong nhiều mạng, như trong các tòa nhà văn phòng mới. Các đường dây thuộc Nhóm 8 chạy với tốc độ cao hơn các nhóm thấp hơn, nhưng chỉ hoạt động ở khoảng cách ngắn khoảng 30 mét và do đó chỉ phù hợp trong các trung tâm dữ liệu. Tiêu chuẩn Nhóm 8 có hai lựa chọn: Loại I tương thích với Nhóm 6A; và Loại II tương thích với Nhóm 7A.

Thông qua loại 6, các loại dây này được gọi là UTP (Unshielded Twisted Pair) vì chúng chỉ bao gồm dây và chất cách điện.Ngược lại, cáp loại 7 có lớp bảo vệ trên từng cặp xoắn riêng lẻ, cũng như xung quanh toàn bộ cáp (nhưng bên trong vỏ bọc bảo vệ bằng nhựa ). Lớp bảo vệ làm giảm khả năng bị nhiễu và nhiễu xuyên âm với các cáp khác gần đó để đáp ứng các thông số kỹ thuật hiệu suất đòi hỏi.Các cáp này giống với cáp UTP (Unhielded Twisted Pair).

Cáp xoắn có chất lượng cao, cồng kềnh và đắt tiền được IBM giới thiệu vào đầu những năm 1980. Tuy nhiên, những loại cáp này không được ưa chuộng bên ngoài các thiết bị của IBM. Rõ ràng, đã đến lúc thử lại.

# 2.1.3 Cáp Đồng Trục

Một phương tiện truyền tải phổ biến khác là cáp đồng trục (được nhiều người gọi là " cáp đồng trục " và được phát âm là " cáp đồng trục ").

Cáp đồng trục bao gồm lõi bằng một sợi dây đồng cứng, được bao quanh bởi một vật liệu cách điện. Vật liệu cách điện được bao bọc bởi một dây dẫn hình trụ, thường là một lưới bện chặt chẽ. Dây dẫn bên ngoài được bao bọc trong một vỏ nhựa bảo vệ. Hình 2-2 cho thấy một cáp đồng trục được cắt ra từ lõi.

![](images/941df23ccaa86a344f04f3db4f91b37b5c58040271e317f30eae168f20a2c8c9.jpg)

<chi tiết>
<summary>text_image</summary>

Đồng
lõi
Cách điện
chất liệu
Bện
ngoài
dây dẫn
Bảo vệ
nhựa
bao phủ
</details>

Hình 2-2. Một cáp đồng trục.

Việc lắp đặt và che chắn cáp đồng trục là sự kết hợp tốt giữa băng thông cao và khả năng chống ồn tốt (ví dụ: từ các cửa gara, lò vi sóng...).

# 2.1.4 Đường dây điện

Mạng điện thoại và truyền hình cáp không phải là nguồn duy nhất có thể tái sử dụng để truyền dữ liệu. Có một loại dây dẫn phổ biến hơn: đường dây điện. Đường dây điện cung cấp điện cho các ngôi nhà, và dây dẫn điện trong nhà phân phối điện cho các ổ cắm điện.

Truyền thông dữ liệu là một ý tưởng cũ. Các công ty điện lực đã sử dụng đường dây điện để truyền tải thông tin tốc độ thấp như đo từ xa trong nhiều năm, cũng như trong nhà để điều khiển các thiết bị (ví dụ như tiêu chuẩn X10 ). Trong những năm gần đây, người ta lại quan tâm đến truyền thông tốc độ cao qua các đường dây này, cả trong nhà như mạng LAN và bên ngoài nhà để truy cập Internet băng thông rộng. Chúng ta sẽ tập trung vào kịch bản phổ biến nhất: sử dụng dây điện trong nhà.

Sự thuận tiện của việc sử dụng đường dây điện cho mạng lưới rất rõ ràng. Chỉ cần cắm TV và máy thu vào tường, dù sao bạn cũng phải làm vì chúng cần điện, và chúng có thể gửi và nhận phim qua dây điện. Cấu hình này được hiển thị trong Hình 2-3. Không có phích cắm hoặc radio nào khác. Tín hiệu dữ liệu được đặt chồng lên tín hiệu điện tần số thấp (trên dây hoạt động hoặc " nóng ") vì cả hai tín hiệu đều sử dụng dây đồng thời.

![](images/7c4101374eb2bb25052abe28803cef132013a07de23484cbb73f23493d12bb66.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Cáp điện"] --> B["Tín hiệu dữ liệu"]
B --> C["Tín hiệu nguồn"]
C --> D["Màn hình TV"]
```
</details>

Hình 2-3. Một mạng sử dụng hệ thống dây điện gia dụng.

Khó khăn khi sử dụng dây điện gia đình cho mạng lưới là nó được thiết kế để phân phối tín hiệu điện. Nhiệm vụ này khá khác với phân phối tín hiệu dữ liệu, tại đó dây điện gia đình thực hiện một công việc kinh khủng. Tín hiệu điện được gửi ở 50-60 Hz và dây điện làm suy giảm tín hiệu tần số cao hơn nhiều (MHz) cần thiết cho việc truyền dữ liệu tốc độ cao. Đặc tính điện của dây điện thay đổi từ nhà này sang nhà khác và thay đổi khi các thiết bị gia dụng được bật và tắt, khiến tín hiệu dữ liệu nảy

Mặc dù có những khó khăn này, nhưng thực tế là có thể gửi ít nhất 500 Mbps khoảng cách ngắn hơn so với đường dây điện điển hình trong hộ gia đình bằng cách sử dụng các chương trình truyền thông chống lại tần số bị suy giảm và sự bùng nổ của lỗi. Nhiều sản phẩm sử dụng các tiêu chuẩn độc quyền cho mạng điện thoại, nhưng các tiêu chuẩn đang được phát triển.

# 2.1.5 Sợi quang

Hơn một vài người trong ngành công nghiệp máy tính rất tự hào về tốc độ cải tiến của công nghệ máy tính khi nó tuân theo định luật Moore, dự đoán số lượng bóng bán dẫn trên mỗi chip tăng gấp đôi cứ sau 2 năm (Kuszyk và Hammoudeh, 2018).

Trong cùng thời gian đó, các đường truyền diện rộng đạt 45 Mbps (một đường truyền T3 trong hệ thống điện thoại) đến 100 Gbps (một đường truyền đường dài hiện đại ). Mức tăng này cũng ấn tượng không kém, hơn hệ số 2000, trong khi cùng lúc đó, tỷ lệ lỗi đi từ

/$10^{-5}$
/
Trong thập kỷ qua, các CPU đơn đã đạt đến giới hạn vật lý, đó là lý do tại sao số lượng lõi CPU trên mỗi chip đang tăng lên. Ngược lại, băng thông có thể đạt được với công nghệ sợi quang vượt quá 50.000 Gbps (50 Tbps) và chúng ta chưa bao giờ đạt được những giới hạn này. Giới hạn thực tế hiện tại khoảng 100 Gbps đơn giản là do chúng ta không thể chuyển đổi tín hiệu điện và quang nhanh hơn. Để xây dựng các liên kết có dung lượng cao hơn, nhiều kênh đơn giản được truyền song song trên một sợi quang.

Trong phần này, chúng ta sẽ nghiên cứu sợi quang để tìm hiểu cách thức hoạt động của công nghệ truyền dẫn. Trong cuộc đua giữa điện toán và truyền thông, truyền thông có thể chiến thắng nhờ mạng cáp quang. Điều này có nghĩa là băng thông vô hạn và một quan niệm thông thường rằng máy tính chậm đến vô vọng, do đó các mạng nên tránh tính toán bằng mọi giá, bất kể băng thông lãng phí bao nhiêu. Sự thay đổi này sẽ mất một thời gian để thấm nhuần vào một thế hệ các nhà khoa học máy tính và kỹ sư được dạy cách nghĩ về giới hạn truyền dẫn thấp do dây đồng áp đặt.

Tất nhiên, kịch bản này không nói lên toàn bộ câu chuyện vì nó không bao gồm chi phí. Chi phí lắp đặt cáp quang trong vòng một dặm cuối cùng để tiếp cận người tiêu dùng và vượt qua băng thông thấp của dây dẫn và sự hạn chế về phổ là rất lớn. Nó cũng tốn nhiều năng lượng để di chuyển bit hơn là để tính toán. Chúng ta luôn có những bất bình đẳng lớn, nơi mà tính toán hoặc giao tiếp về cơ bản là miễn phí. Ví dụ, ở rìa Internet, chúng ta áp dụng tính toán và lưu trữ cho vấn đề nén và lưu trữ nội dung, tất cả để sử dụng tốt hơn các đường dẫn truy cập Internet. Trong Internet, chúng ta có thể làm ngược lại, với các công ty như Google chuyển một lượng lớn dữ liệu qua mạng đến nơi rẻ hơn để thực hiện lưu trữ hoặc tính toán.

Sợi quang được sử dụng để truyền dẫn đường dài trong mạng xương sống, mạng LAN tốc độ cao (mặc dù cho đến nay, đồng đã thường cố gắng để bắt kịp),

Một hệ thống truyền dẫn quang học có ba thành phần chính: nguồn sáng, môi trường truyền dẫn và máy dò. Thông thường, một xung ánh sáng cho biết 1 bit và sự vắng mặt của ánh sáng cho biết 0 bit. Môi trường truyền dẫn là một sợi thủy tinh siêu mỏng. Máy dò tạo ra một xung điện khi ánh sáng rơi vào nó. Bằng cách gắn nguồn sáng vào một đầu của sợi quang và máy dò vào đầu kia, chúng ta có một hệ thống truyền dữ liệu một chiều (tức là đơn trục) chấp nhận tín hiệu điện, chuyển đổi và truyền đi tín hiệu đó bằng xung ánh sáng, sau đó chuyển đổi ngược đầu ra thành tín hiệu điện ở đầu nhận.

Hệ thống truyền dẫn này sẽ làm rò rỉ ánh sáng và vô ích trong thực tế nếu nó không phải là một nguyên lý thú vị của vật lý. Khi một tia sáng truyền từ môi trường này sang môi trường khác-ví dụ, từ silica (thuỷ tinh) nóng chảy vào không khí-mắt bị khúc xạ (góc cong) tại ranh giới silica/không khí, như được minh họa trong Hình 2-4 (a ). Ở đây chúng ta thấy một tia sáng chiếu vào ranh giới ở một góc.

/$\alpha_{1}$
/
nổi lên một góc

/$\beta_{1}$
/
. Lượng khúc xạ phụ thuộc vào tính chất của hai môi trường (đặc biệt là các chỉ số khúc xạ của chúng ). Đối với góc tới trên một giá trị tới hạn nhất định, ánh sáng bị khúc xạ trở lại vào silica; không có tia nào thoát ra không khí. Như vậy, một tia sáng tới ở hoặc trên góc tới hạn bị mắc kẹt bên trong sợi, như hình 2-4 (b) và có thể truyền đi nhiều km mà hầu như không bị tổn thất.

![](images/b0d09fac34188546141995919e00cbf111fad0b346c67b31d9f18256f2d80c54.jpg)  
Hình 2-4. (a) Ba ví dụ về một tia sáng từ bên trong một sợi silica tác động lên ranh giới không khí/silica ở các góc độ khác nhau. (b) Ánh sáng bị mắc kẹt bởi phản xạ toàn phần bên trong.

Hình 2-4 (b) phác thảo chỉ cho thấy một tia bị bẫy, nhưng vì bất kỳ tia sáng nào chiếu tới ranh giới trên góc tới hạn sẽ bị phản xạ bên trong, nhiều tia khác nhau sẽ nảy xung quanh ở các góc khác nhau. Mỗi tia được cho là có chế độ khác nhau, vì vậy một sợi có tính chất này được gọi là sợi đa chế độ. Nếu đường kính sợi được giảm xuống chỉ vài bước sóng ánh sáng (dưới 10 micron, trái ngược với hơn 50 micron đối với sợi đa chế độ), sợi này hoạt động như một ống dẫn

..., xa hơn so với các sợi đa chế độ. Hiện nay, các sợi đơn chế độ có thể truyền dữ liệu ở mức 100 Gbps cho 100 km mà không cần khuếch đại. Tốc độ truyền dữ liệu trong phòng thí nghiệm thậm chí còn cao hơn cho khoảng cách ngắn hơn. Việc lựa chọn giữa sợi đơn chế độ hay sợi đa chế độ phụ thuộc vào ứng dụng. Sợi đa chế độ có thể được sử dụng để truyền tải lên đến khoảng 15 km và có thể cho phép sử dụng các thiết bị sợi quang tương đối rẻ hơn. Mặt khác, băng thông của sợi đa

# Truyền ánh sáng qua sợi quang

Sợi quang được làm bằng thủy tinh, và thủy tinh được làm từ cát, một nguyên liệu thô rẻ tiền với số lượng không giới hạn. Người Ai Cập cổ đại biết đến việc làm thủy tinh, nhưng kính của họ phải dày không quá 1 mm hoặc ánh sáng không thể chiếu xuyên qua. Thủy tinh đủ trong suốt để sử dụng cho cửa sổ đã được phát triển trong thời Phục hưng. Loại kính được sử dụng cho sợi quang học hiện đại trong suốt đến mức nếu đại dương chứa đầy thủy tinh thay vì nước, đáy biển sẽ có thể nhìn thấy từ bề mặt giống như mặt đất nhìn từ máy bay vào một ngày quang đãng.

Sự suy giảm ánh sáng qua kính phụ thuộc vào bước sóng của ánh sáng (cũng như một số tính chất vật lý của kính).

/$10\log_{10}2 = 3$
/
dB. Chúng ta sẽ thảo luận ngắn gọn về decibel. Nói tóm lại, đó là một cách logarit để đo tỷ số công suất, với 3 dB có nghĩa là hệ số của tỷ số công suất. Hình vẽ cho thấy phần gần hồng ngoại của quang phổ, là những gì được sử dụng trong thực tế. Ánh sáng nhìn thấy có bước sóng ngắn hơn một chút, từ khoảng 0,4 đến 0,7 micron (1 micron là một phần của hệ số công suất ). (1 micron là một phần của hệ số công suất. )

/$10^{-6}$
/
( Các nhà tinh khiết số liệu thực sự sẽ đề cập đến các bước sóng này như

/$400~\mathrm{nm}$
/
đến

/$700~\mathrm{nm}$
/
, nhưng chúng tôi sẽ tiếp tục sử dụng cách sử dụng truyền thống.

Hiện nay, ba dải bước sóng được sử dụng phổ biến nhất cho truyền thông quang học. Chúng có trung tâm ở 0,85,1,30 và 1,55 micron. Cả ba dải đều rộng từ 25.000 đến 30.000 GHz. Dải 0,85 micron được sử dụng đầu tiên. Nó có độ suy giảm cao hơn và do đó được sử dụng cho khoảng cách ngắn hơn, nhưng ở bước sóng đó, laser và thiết bị điện tử có thể được làm từ cùng một vật liệu (gallium arsenide )

/$5\%$
/
Dải 1,55 micron hiện nay được sử dụng rộng rãi với các bộ khuếch đại kích thích erbi hoạt động trực tiếp trong lĩnh vực quang học.

Các xung ánh sáng truyền xuống một sợi trải dài khi chúng truyền. Sự trải dài này được gọi là sự tán sắc. Lượng của nó phụ thuộc vào bước sóng. Một cách để giữ cho các xung lan truyền này không chồng chéo lên nhau là tăng khoảng cách giữa chúng, nhưng điều này chỉ có thể được thực hiện bằng cách giảm tốc độ truyền tín hiệu. May mắn thay, người ta đã phát hiện ra rằng việc tạo ra các xung trong một hình dạng đặc biệt liên quan đến nghịch đảo của cosine hyperbol làm cho gần như tất cả các hiệu ứng tán sắc bị triệt tiêu, vì vậy bây giờ có thể gửi các xung trong hàng ngàn km mà không cần

![](images/4f882beca1df64f66004a440417d947bf0f1e7ae47f02f0587f65f3583b7e64d.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Bước sóng (microns) | Độ suy giảm (dB/km) |
| --------------------- | ------------------- |
| 0,85 | 2.0 |
| 1h30 | 0,7 |
| 1,55 | 0,2 |
</details>

Hình 2-5. Suy giảm ánh sáng qua sợi quang ở vùng hồng ngoại.

Những xung này được gọi là soliton. Chúng đang bắt đầu được sử dụng rộng rãi trong thực tế.

# Cáp quang

Cáp sợi quang tương tự như cáp trục, ngoại trừ không có bím tóc. Hình 2-6 (a) cho thấy một sợi đơn nhìn từ bên cạnh. Ở trung tâm là lõi thủy tinh mà qua đó ánh sáng truyền đi. Trong các sợi đa chế độ, lõi thường có đường kính khoảng 50 micron, khoảng độ dày của tóc người. Trong các sợi đơn chế độ, lõi có kích thước từ 8 đến 10 micron.

![](images/50dbb33be9e0f81a12901df08d2380a79f5f64791a6c4955e28cb176dbba4afe.jpg)

<chi tiết>
<summary>text_image</summary>

Core
(thủy tinh)
Tấm ốp
(thủy tinh)
Áo khoác
(nhựa)
(a)
</details>

![](images/747f27b22db665fbda5c550f70b97468ab3cc8e10be7949a1441d15c39463e0f.jpg)

<chi tiết>
<summary>text_image</summary>

Vỏ bọc
Áo khoác
Core
Tấm ốp
(b)
</details>

Hình 2-6. (a) Mặt bên của một sợi đơn. (b) Mặt cuối của một vỏ bọc với ba sợi.

Lõi được bao quanh bởi một lớp vỏ thuỷ tinh với chiết suất thấp hơn lõi, để giữ tất cả ánh sáng trong lõi. Tiếp theo là một lớp vỏ nhựa mỏng để

bảo vệ lớp phủ. Các sợi thường được nhóm lại thành bó, được bảo vệ bởi vỏ bọc bên ngoài. Hình 2-6 (b) cho thấy vỏ bọc có ba sợi.

Vỏ bọc sợi trên cạn thường được đặt dưới lòng đất trong phạm vi một mét bề mặt, nơi đôi khi chúng bị tấn công bởi những con chuột túi má. Gần bờ, vỏ bọc sợi xuyên đại dương được chôn trong các rãnh bởi một loại phao biển. Ở vùng nước sâu, chúng chỉ nằm ở dưới đáy, nơi chúng có thể bị các tàu đánh cá bắt được hoặc bị một con mực khổng lồ tấn công.

Sợi có thể kết nối theo ba cách khác nhau. Đầu tiên, chúng có thể kết thúc ở đầu nối và được cắm vào ổ cắm sợi. Đầu nối mất khoảng 10 đến 20 giây.

/$20\%$
/
Thứ hai, chúng có thể được nối bằng cơ học. Các mối nối cơ học chỉ cần đặt hai đầu cắt cẩn thận cạnh nhau trong một ống tay áo đặc biệt và kẹp chúng vào vị trí. Các mối nối có thể được cải thiện bằng cách truyền ánh sáng qua mối nối và sau đó thực hiện các điều chỉnh nhỏ để tối đa hóa tín hiệu. Các mối nối cơ học mất khoảng 5 phút và dẫn đến một kết quả là một hệ thống có thể được nối lại với nhau.

/$10\%$
/
Thứ ba, hai mảnh sợi có thể được hợp nhất (tan chảy) để tạo thành một kết nối rắn. Một mối nối hợp nhất gần như tốt như một sợi rút ra, nhưng ngay cả ở đây, một lượng suy giảm nhỏ xảy ra. Đối với cả ba loại mối nối, phản xạ có thể xảy ra tại điểm của mối nối và năng lượng phản xạ có thể can thiệp vào tín hiệu.

Có hai loại nguồn sáng thường được sử dụng để phát tín hiệu: đèn LED (Light Emitting Diodes) và laser bán dẫn. Chúng có những đặc tính khác nhau, như hình 2-7. Chúng có thể được điều chỉnh bước sóng bằng cách chèn giao thoa kế Fabry-Perot hoặc Mach-Zehnder giữa nguồn và sợi. Giao thoa kế Fabry-Perot là những khoang cộng hưởng đơn giản bao gồm hai gương song song. Ánh sáng vuông góc với gương. Chiều dài của khoang này sẽ chọn ra những bước sóng phù hợp với một số tích phân

<table><tr><td>Item</td><td>LED</td><td>Semiconductor laser</td></tr><tr><td>Data rate</td><td>Low</td><td>High</td></tr><tr><td>Fiber type</td><td>Multi-mode</td><td>Multi-mode or single-mode</td></tr><tr><td>Distance</td><td>Short</td><td>Long</td></tr><tr><td>Lifetime</td><td>Long life</td><td>Short life</td></tr><tr><td>Temperature sensitivity</td><td>Minor</td><td>Substantial</td></tr><tr><td>Cost</td><td>Low cost</td><td>Expensive</td></tr></table>

Hình 2-7. So sánh các loại đèn LED và đi-ốt bán dẫn làm nguồn sáng.

Đầu nhận của một sợi quang bao gồm một photodiode, phát ra một xung điện khi bị ánh sáng tác động. Thời gian đáp ứng của photodiodes, chuyển đổi tín hiệu từ quang sang miền điện, giới hạn tốc độ dữ liệu thành

Khoảng 100 Gbps. Tiếng ồn nhiệt cũng là một vấn đề, vì vậy một xung ánh sáng phải mang đủ năng lượng để được phát hiện. Bằng cách làm cho các xung đủ mạnh, tỷ lệ sai số có thể được thực hiện tùy ý nhỏ.

# So sánh sợi quang và dây đồng

So sánh sợi với đồng là một bài học. Sợi có nhiều ưu điểm. Ban đầu, nó có thể xử lý băng thông cao hơn nhiều so với đồng. Chỉ riêng điều này thôi cũng đòi hỏi phải sử dụng trong các mạng cao cấp. Do độ suy giảm thấp, cứ 50 km trên các đường dài thì cần có bộ lặp lại, so với 5 km đối với đồng, do đó tiết kiệm được chi phí lớn. Sợi cũng có ưu điểm là không bị ảnh hưởng bởi sự gia tăng điện năng, nhiễu điện từ hoặc sự cố điện. Nó cũng không bị ảnh hưởng bởi các hóa chất ăn mòn

Điều kỳ lạ là các công ty điện thoại lại thích sợi dây vì một lý do hoàn toàn khác: sợi dây mỏng và nhẹ. Nhiều ống dẫn cáp hiện tại đã đầy, do đó không còn chỗ để lắp thêm dung lượng mới. Việc loại bỏ toàn bộ đồng và thay thế bằng sợi dây sẽ làm rỗng ống dẫn, đồng sẽ có giá trị bán lại rất cao cho các nhà tinh chế đồng, những người coi nó là quặng cao cấp. Ngoài ra, sợi dây còn nhẹ hơn đồng rất nhiều. Một nghìn cặp xoắn dài 1 km nặng 8.000 kg. Hai sợi dây có dung tích lớn hơn và chỉ nặng 100 kg, do đó giảm nhu cầu về hệ thống hỗ trợ cơ khí đắt tiền cần phải duy trì. Đối với các tuyến đường mới, sợi dây sẽ chiến thắng vì chi phí lắp đặt thấp hơn nhiều. Cuối cùng, sợi dây không rò rỉ ánh sáng và khó chạm vào. Những đặc tính này giúp sợi dây đảm bảo an toàn trước thiết bị nghe trộm.

Mặt trái của sợi quang là một công nghệ ít quen thuộc hơn, đòi hỏi kỹ năng mà không phải kỹ sư nào cũng có, và sợi quang có thể dễ dàng bị hỏng do cong quá nhiều. Truyền dẫn quang vốn dĩ là một chiều, giao tiếp hai chiều đòi hỏi hai sợi hoặc hai dải tần trên một sợi. Cuối cùng, giao diện sợi tốn kém hơn giao diện điện. Tuy nhiên, tương lai của giao tiếp dữ liệu cố định trên những khoảng cách ngắn rõ ràng là nhờ sợi quang. Để thảo luận về nhiều khía cạnh của sợi quang và mạng lưới của chúng, xem Pearson (20

# 2.2 TRUYỀN KHÔNG DÂY

Nhiều người hiện có kết nối không dây với nhiều thiết bị, từ máy tính xách tay và điện thoại thông minh, đồng hồ thông minh và tủ lạnh thông minh. Tất cả các thiết bị này dựa vào giao tiếp không dây để truyền thông tin đến các thiết bị khác và các điểm cuối trên mạng.

Trong các phần sau, chúng ta sẽ xem xét truyền thông không dây nói chung, một ứng dụng quan trọng khác ngoài việc cung cấp kết nối cho người dùng muốn lướt Web từ bãi biển. Không dây có lợi thế cho cả thiết bị cố định trong một số trường hợp. Ví dụ, nếu việc chạy cáp đến toà nhà gặp khó khăn do địa hình (núi cao, rừng rậm, đầm lầy, v. v.), thì không dây có thể là một giải pháp tốt.

Trong một cuộc họp báo, tôi đã đề cập đến một vấn đề mà tôi cho là có thể giải quyết được. Tôi đã đề cập đến một vấn đề khác, đó là sự tương tác không dây số hóa, phù hợp hơn. Đáng chú ý là việc giao tiếp số không dây hiện đại bắt đầu như một dự án nghiên cứu của giáo sư Norman Abramson thuộc Đại học Hawaii vào những năm 1970, khi Thái Bình Dương tách biệt người dùng khỏi trung tâm máy tính của họ, và hệ thống điện thoại không đầy đủ. Chúng ta sẽ thảo luận về hệ thống này, ALOHA, trong Chương 4.

# 2.2.1 Quang phổ điện từ

Khi electron di chuyển, chúng tạo ra sóng điện từ có thể truyền qua không gian (thậm chí trong chân không). những sóng này được dự đoán bởi nhà vật lý người Anh James Clerk Maxwell năm 1865 và lần đầu tiên được quan sát bởi nhà vật lý người Đức Heinrich Hertz năm 1887. số lượng dao động trên giây của một sóng được gọi là tần số của nó,

/$f$
/
Khoảng cách giữa hai cực đại (hoặc cực tiểu) liên tiếp được gọi là bước sóng, được chỉ định phổ biến bởi chữ cái Hy Lạp

/$\lambda$
/
(lambda).

Khi một ăng-ten có kích thước thích hợp được gắn vào mạch điện, sóng điện từ có thể được phát hiệu quả và nhận bởi một bộ thu cách đó một khoảng cách.Tất cả các liên lạc không dây đều dựa trên nguyên tắc này.

Trong chân không, tất cả các sóng điện từ truyền đi với cùng một tốc độ, bất kể tần số của chúng là gì. Tốc độ này, thường được gọi là tốc độ ánh sáng,

/$c$
/
, xấp xỉ

/$3 \times 10^{8}$
/
m/giây, hay khoảng 1 foot (30 cm) trên một nano giây. (Một trường hợp có thể được thực hiện để xác định lại foot khi khoảng cách ánh sáng di chuyển trong chân không trong 1 nsec thay vì dựa trên kích thước giày của một số vua chết lâu.) Trong đồng hoặc sợi, tốc độ chậm lại khoảng 2/3 giá trị này và trở nên hơi phụ thuộc vào tần số. Tốc độ ánh sáng là giới hạn tốc độ tối đa của vũ trụ. Không có đối tượng hoặc tín hiệu nào có thể di chuyển nhanh hơn nó.

Mối quan hệ cơ bản giữa

/$f, \lambda$
/
, và

/$c$
/
(trong chân không) là

$$\lambda f = c \tag {2-1}$$

Vì

/$c$
/
là một hằng số, nếu chúng ta biết

/$f$
/
, chúng ta có thể tìm thấy

/$\lambda$
/
Như một quy tắc ngón tay cái, khi

/$\lambda$
/
được tính bằng mét và

/$f$
/
tính bằng MHz,

/$\lambda f \approx 300$
/
. Ví dụ: sóng 100 MHz dài khoảng 3m, sóng 1000 MHz dài 0,3m, sóng 0,1m có tần số 3000 MHz.

Phổ điện từ được thể hiện trong Hình 2-8. Các phần sóng vô tuyến, vi sóng, hồng ngoại và ánh sáng nhìn thấy được của phổ đều có thể được sử dụng để truyền thông tin bằng cách điều chỉnh biên độ, tần số hoặc pha của sóng. Tia cực tím, tia X và tia gamma sẽ tốt hơn, do tần số cao hơn của chúng, nhưng chúng khó tạo ra và điều chỉnh, không truyền tốt qua các tòa nhà và nguy hiểm cho các sinh vật sống.

Các dải được liệt kê ở dưới cùng của Fig. 2-8 là tên chính thức của ITU (Liên minh Viễn thông Quốc tế) và dựa trên các bước sóng, vì vậy dải LF đi từ 1 km đến 10 km (khoảng 30 kHz đến 300 kHz).

![](images/55b0c4ee01ffbab168578dd3249fdeb2239d117b9078345ee7abec0feb428b79.jpg)

<chi tiết>
<tóm tắt>bar_stacked</tóm tắt>

| Băng | Băng nhãn | Phạm vi tần số (Hz) |
|------|-------------------|----------------------|
| LF |               | 10^4 |
| MF |               | 10^5 |
| HF |               | 10^6 |
| VHF |               | 10^7 |
| UHF |               | 10^8 |
| SHF |               | 10^9 |
| EHF |               | 10^10 |
| THF |               | 10^11 |
| Sợi quang học |             | 10^12 |
| Ánh sáng nhìn thấy được |             | 10^13 |
| UV |               | 10^14 |
| X-quang |               | 10^15 |
| Tia gamma |             | 10^16 |
</details>

Hình 2-8. Phổ điện từ và các ứng dụng của nó trong truyền thông.

MF và HF là các nhóm tần số thấp, trung bình và cao. Rõ ràng, khi những cái tên được đặt ra, không ai mong đợi tần số cao hơn 10 MHz, vì vậy sau đó các ban nhạc cao hơn được đặt tên là các ban nhạc tần số cao rất, cực, siêu, cực kỳ và tột cùng. Ngoài ra, không có tên nào khác, nhưng thật tuyệt vời, thật kinh ngạc và cực kỳ cao tần (IHF, AHF và PHF) nghe có vẻ hay. Trên hết, các ban nhạc cao hơn được đặt tên theo thứ tự tần số cao nhất, tần số thấp nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất, tần số cao nhất

/$10^{12}$
/
Hz, chúng ta đi vào vùng hồng ngoại, nơi mà sự so sánh thường là với ánh sáng, không phải sóng vô tuyến.

Cơ sở lí thuyết cho truyền thông, mà chúng ta sẽ thảo luận sau trong chương này, cho chúng ta biết lượng thông tin mà một tín hiệu như sóng điện từ có thể mang theo phụ thuộc vào công suất nhận được và tỷ lệ với băng thông của nó. Từ Hình 2-8, giờ đây ta thấy rõ ràng tại sao người ta thích dùng cáp quang đến thế. Có nhiều băng thông GHz để có thể dùng để truyền dữ liệu trong băng vi sóng, và băng thông trong sợi quang còn có nhiều hơn nữa, vì nó nằm xa hơn về bên phải trong thang lôgarít của chúng ta. Chẳng hạn, ta xét băng thông 1,30 micron của Hình 2-5, có chiều rộng 0,17 micron. Nếu ta dùng phương trình (2-1) để tìm tần số đầu và cuối từ các bước sóng đầu và cuối, ta thấy dải tần số là khoảng 30.000 GHz. Với tỷ lệ tín hiệu/nhiễu hợp lí là 10 dB, thì đây là 300 Tbps.

Nói cách khác, hầu hết các truyền dẫn sử dụng một băng tần tương đối hẹp,

/$\Delta f/f \ll 1$
/
. Tập trung công suất tín hiệu trong băng hẹp này để sử dụng phổ hiệu quả và thu được tốc độ dữ liệu hợp lý bằng cách truyền tải với công suất đủ. Phần còn lại của phần này mô tả ba loại truyền tải khác nhau sử dụng băng tần rộng hơn.

# 2.2.2 Trải phổ nhảy tần

Trong phổ nhảy tần số, một máy phát nhảy từ tần số này sang tần số khác hàng trăm lần mỗi giây. Nó phổ biến trong liên lạc quân sự vì nó làm cho việc truyền dẫn khó phát hiện và gần như không thể bị nhiễu. Nó cũng có khả năng chống mờ đi do tín hiệu đi theo các con đường khác nhau từ nguồn đến đích và can thiệp sau khi tái kết hợp. Nó cũng có khả năng chống can thiệp băng hẹp vì đầu thu sẽ không bị mắc kẹt trên tần số bị suy giảm đủ lâu để tắt liên lạc. Sự mạnh mẽ này khiến nó hữu ích cho các phần đông đúc

Như một chú thích gây tò mò, kỹ thuật này được đồng phát minh bởi ngôi sao điện ảnh người Áo Hedy Lamarr, người nổi tiếng với vai diễn trong các bộ phim châu Âu vào những năm 1930 dưới cái tên Hedwig (Hedy) Kiesler. Người chồng đầu tiên của bà là một nhà sản xuất vũ khí giàu có, người đã nói với bà rằng việc chặn tín hiệu vô tuyến sau đó được sử dụng để điều khiển ngư lôi dễ dàng như thế nào. Khi phát hiện ra rằng ông ta đang bán vũ khí cho Hitler, bà đã kinh hoàng, cải trang thành người giúp việc để thoát khỏi ông ta, và trốn sang Hollywood để tiếp tục sự nghiệp diễn viên điện ảnh của mình. Trong thời gian rảnh rỗi, bà đã phát minh ra nhảy tần số để giúp đỡ nỗ lực chiến tranh của Đồng minh.

Đề án của cô sử dụng 88 tần số, số phím (và tần số) trên đàn piano. Đối với phát minh của họ, cô và bạn của mình, nhà soạn nhạc âm nhạc George Antheil, đã nhận bằng sáng chế của Hoa Kỳ 2.292.387. Tuy nhiên, họ không thể thuyết phục Hải quân Hoa Kỳ rằng phát minh của họ có bất kỳ ứng dụng thực tế nào và không bao giờ nhận được tiền bản quyền. Chỉ vài năm sau khi bằng sáng chế hết hạn, kỹ thuật này mới được phát hiện lại và sử dụng trong các thiết bị điện tử di động thay vì chặn tín hiệu ngư lôi trong thời chiến.

# 2.2.3 Phổ trải rộng chuỗi trực tiếp

Dạng thứ hai của phổ lan truyền, phổ lan truyền theo trình tự trực tiếp, sử dụng một trình tự mã để lan truyền tín hiệu dữ liệu trên một băng tần rộng hơn. Nó được sử dụng rộng rãi về mặt thương mại như một cách hiệu quả về phổ để nhiều tín hiệu có chung một băng tần. Những tín hiệu này có thể được đưa ra các mã khác nhau, một phương pháp gọi là truy cập đa phân chia mã mà chúng ta sẽ quay lại sau trong chương này. Phương pháp này được trình bày trái ngược với nhảy tần số trong Hình 2-9. Nó tạo nền tảng cho mạng điện thoại di động 3G

![](images/b956e77014eda570df1890f0e562c09a5a06a60878902253564fe6bcaae185e2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Lớp lót băng thông siêu rộng"] --> B["(Người dùng CDMA có mã khác)"]
B --> C["(Người dùng CDMA có mã khác)"]
C --> D["Trải phổ chuỗi trực tiếp"]
D --> E["Trải phổ nhảy tần"]
E --> F["Đầu ra"]
```
</details>

Hình 2-9. Truyền thông trải phổ và băng thông siêu rộng (UWB).

# 2.2.4 Giao tiếp băng thông siêu rộng

Truyền thông UWB (Ultra-WideBand) gửi một loạt các xung nhanh năng lượng thấp, thay đổi tần số sóng mang để truyền thông tin. Sự chuyển đổi nhanh dẫn đến tín hiệu được lan truyền mỏng trên một dải tần số rất rộng. UWB được định nghĩa là tín hiệu có băng thông ít nhất 500 MHz hoặc ít nhất 20% tần số trung tâm của băng tần. UWB cũng được hiển thị trong Hình 2-9. Với băng thông lớn như vậy, UWB có khả năng truyền ở tốc độ vài trăm megabit mỗi giây. Vì nó được lan truyền trên một dải tần số rộng, nó có thể chịu được một lượng đáng kể nhiễu tương đối mạnh từ các tín hiệu băng hẹp khác. Điều quan trọng là, vì UWB có rất ít năng lượng ở bất kỳ tần số nào khi được sử dụng để truyền dẫn tầm ngắn, nó không gây nhiễu có hại cho các tín hiệu vô tuyến băng hẹp khác. Trái ngược với truyền dẫn phổ lan rộng, UWB truyền theo cách không can thiệp vào tín hiệu sóng mang trong cùng một băng tần. Nó cũng có thể được sử dụng để chụp ảnh thông qua các vật thể rắn (mặt đất, tường và cơ thể) hoặc như một phần của hệ thống định vị chính xác. Công nghệ này phổ biến cho các ứng dụng trong nhà ở khoảng cách ngắn, cũng như chụp ảnh radar chính xác và công nghệ theo dõi vị trí.

# 2.3 SỬ DỤNG PHỔ ĐỂ TRUYỀN

Bây giờ chúng ta sẽ thảo luận về cách sử dụng các phần khác nhau của phổ điện từ của Hình 2-8, bắt đầu với sóng vô tuyến. Chúng ta sẽ giả định rằng tất cả các truyền dẫn đều sử dụng một dải tần số hẹp trừ khi có quy định khác.

#2.3.1 Truyền sóng vô tuyến

Sóng vô tuyến (RF) rất dễ tạo ra, có thể di chuyển khoảng cách xa, và có thể xuyên qua các toà nhà một cách dễ dàng, vì vậy chúng được sử dụng rộng rãi để liên lạc, cả trong nhà và ngoài trời.Sóng vô tuyến cũng là đa hướng, có nghĩa là

chúng di chuyển theo mọi hướng từ nguồn, vì vậy máy phát và máy thu không cần phải được căn chỉnh vật lý cẩn thận.

Đôi khi radio đa hướng là tốt, nhưng đôi khi lại là xấu. Vào những năm 1970, General Motors đã quyết định trang bị cho tất cả những chiếc Cadillac mới của họ một bộ phanh chống khóa do máy tính điều khiển. Khi người lái xe đạp lên bàn đạp phanh, máy tính sẽ bật và tắt phanh thay vì khóa chặt phanh. Một ngày đẹp trời, một cảnh sát tuần tra đường cao tốc ở Ohio bắt đầu sử dụng chiếc radio di động mới của mình để gọi về trụ sở, và đột nhiên chiếc Cadillac bên cạnh anh ta bắt đầu hành xử như một chiếc xe ngựa. Khi viên cảnh sát dừng xe lại, người lái xe tuyên bố rằng anh ta chẳng làm gì cả và chiếc xe đã trở nên điên loạn.

Cuối cùng, một mô hình bắt đầu xuất hiện: xe Cadillac đôi khi trở nên điên loạn, nhưng chỉ trên những xa lộ chính ở Ohio và sau đó chỉ khi Đội Tuần tra Xa lộ đang ở đó để theo dõi. Trong một thời gian dài, General Motors không thể hiểu tại sao xe Cadillac hoạt động tốt ở tất cả các bang khác và cả trên những con đường nhỏ ở Ohio. Chỉ sau khi tìm kiếm rất nhiều, họ mới phát hiện ra rằng hệ thống dây của chiếc Cadillac đã tạo ra một ăng-ten tốt cho tần số được sử dụng bởi hệ thống radio mới của Đội Tuần tra Xa lộ Ohio.

Các đặc tính của sóng vô tuyến phụ thuộc vào tần số. Ở tần số thấp, sóng vô tuyến có thể vượt qua các chướng ngại vật, nhưng năng lượng bị giảm mạnh theo khoảng cách từ nguồn phát-ít nhất là nhanh bằng

/$1/r^{2}$
/
Trong không khí-khi năng lượng tín hiệu được truyền đi mỏng hơn trên một bề mặt lớn hơn. Sự suy giảm này được gọi là mất đường đi. Ở tần số cao, sóng vô tuyến có xu hướng truyền theo đường thẳng và dội lại từ các chướng ngại vật. Mất đường đi vẫn làm giảm công suất, mặc dù tín hiệu nhận được cũng phụ thuộc mạnh vào sự phản xạ. Sóng vô tuyến tần số cao cũng bị hấp thụ bởi mưa và các chướng ngại vật ở mức độ lớn hơn so với sóng tần số thấp. Ở mọi tần số, sóng vô tuyến đều chịu sự can thiệp của động cơ và các thiết bị điện khác.

Thật thú vị khi so sánh sự suy giảm của sóng vô tuyến với sự suy giảm của tín hiệu trong môi trường có điều khiển. Với sợi, dây dẫn và cặp xoắn, tín hiệu giảm theo cùng một tỷ lệ trên một đơn vị khoảng cách, chẳng hạn 20 dB trên 100 m đối với cặp xoắn. Với radio, tín hiệu giảm theo cùng tỷ lệ với khoảng cách tăng gấp đôi, chẳng hạn 6 dB trên mỗi lần tăng gấp đôi trong không gian tự do. Hành vi này có nghĩa là sóng vô tuyến có thể truyền đi những khoảng cách dài, và nhiễu giữa những người sử dụng là một vấn đề. Vì lý do này, tất cả các chính phủ đều điều tiết chặt chẽ việc sử dụng các máy phát vô tuyến, với một vài ngoại lệ đáng chú ý sẽ được thảo luận sau trong chương này.

Trong các dải VLF, LF và MF, sóng vô tuyến đi theo mặt đất, như hình 2-10 (a ). Những sóng này có thể được phát hiện trong khoảng 1000 km ở tần số thấp hơn, ít hơn ở tần số cao hơn. Phát thanh vô tuyến AM sử dụng dải MF, đó là lý do tại sao sóng mặt đất từ các đài phát thanh AM Boston không thể nghe thấy dễ dàng ở New York. Sóng vô tuyến trong các dải này dễ dàng đi qua các tòa nhà, đó là lý do tại sao sóng vô tuyến hoạt động

Trong các dải HF và VHF, sóng mặt đất có xu hướng bị Trái đất hấp thụ.Tuy nhiên, các sóng chạm tới tầng điện ly, một lớp các hạt tích điện bao quanh trái đất ở độ cao từ 100 đến 500 km, bị khúc xạ bởi nó và gửi trở lại trái đất, như

![](images/a18f0397ea71e6fecd807259e7ed87bd7b1afa97f98a35ee0fc92a3c3711370a.jpg)

<chi tiết>
<summary>text_image</summary>

Sóng đất
Bề mặt Trái Đất
</details>

(a)

![](images/abecd44e7fa285a004af23c58c32472e5c32669f889192430a0b7944544ec31a.jpg)

<chi tiết>
<summary>text_image</summary>

Tầng điện ly
( (((+) ) )
Bề mặt Trái Đất
(b)
</details>

Hình 2-10. (a) Trong các dải VLF, LF và MF, sóng vô tuyến đi theo độ cong của trái đất. (b) Trong dải HF, chúng nảy ra khỏi tầng điện ly.

Trong một số điều kiện khí quyển nhất định, tín hiệu có thể nảy nhiều lần. Các nhà khai thác đài nghiệp dư (hams) sử dụng các băng tần này để nói chuyện đường dài. Quân đội cũng sử dụng băng tần HF và VHF để liên lạc.

# 2.3.2 Truyền vi sóng

Trên 100 MHz, sóng truyền đi theo đường thẳng và do đó có thể tập trung ở khoảng cách hẹp. Tập trung toàn bộ năng lượng vào một chùm nhỏ bằng ăng ten parabol (giống như đĩa TV vệ tinh) sẽ cho tỷ lệ tín hiệu trên nhiễu cao hơn nhiều, nhưng ăng ten truyền và nhận phải được căn chỉnh chính xác với nhau. Ngoài ra, hướng này cho phép nhiều máy phát liên tiếp liên lạc với nhiều máy thu trong một hàng mà không bị nhiễu, miễn là tuân thủ một số quy tắc về khoảng cách tối thiểu. Trước khi có cáp quang, trong nhiều thập kỷ, những chiếc vi sóng này đã trở thành trung tâm của hệ thống truyền dẫn điện thoại đường dài. Trên thực tế, MCI, một trong những đối thủ cạnh tranh đầu tiên của A T&T sau khi bị bãi bỏ quy định, đã xây dựng toàn bộ hệ thống với các sóng truyền dẫn vi sóng truyền giữa các tháp cách nhau hàng chục km. Ngay cả tên của công ty cũng phản ánh điều này (MCI viết tắt của Microwave Communications, Inc. ). Kể từ đó, MCI đã chuyển sang dùng cáp quang và qua một loạt các vụ sáp nhập và phá sản trong quá trình xáo trộn viễn thông đã trở thành một phần của Verizon.

Lò vi sóng có định hướng: chúng di chuyển theo một đường thẳng, vì vậy nếu các tòa tháp cách nhau quá xa, trái đất sẽ chắn đường (hãy nghĩ về mối liên kết Seattle-Amsterdam).

Không giống như sóng vô tuyến ở tần số thấp hơn, sóng vi ba không đi qua các tòa nhà tốt. Ngoài ra, mặc dù chùm tia có thể tập trung tốt vào máy phát, vẫn có một số phân kỳ trong không gian. Một số sóng có thể bị khúc xạ ra khỏi các lớp khí quyển thấp và có thể mất nhiều thời gian hơn một chút để đến được các lớp khí quyển thấp hơn.

sóng trực tiếp. Sóng bị trễ có thể đến lệch pha với sóng trực tiếp và do đó hủy bỏ tín hiệu. Hiệu ứng này được gọi là mờ đi multipath và thường là một vấn đề nghiêm trọng. Nó phụ thuộc vào thời tiết và tần số. Một số nhà khai thác giữ 10% kênh của họ nhàn rỗi để dành cho việc bật lên khi mờ đi multipath tạm thời xóa sạch một dải tần số cụ thể.

Nhu cầu tốc độ dữ liệu cao hơn đang thúc đẩy các nhà khai thác mạng không dây đến tần số cao hơn. Băng tần lên đến 10 GHz hiện đang được sử dụng thường xuyên, nhưng ở khoảng 4 GHz, một vấn đề mới nảy sinh: hấp thụ bởi nước. Những sóng này chỉ dài vài cm và bị hấp thụ bởi mưa. Hiệu ứng này sẽ ổn nếu một người có kế hoạch xây dựng một lò vi sóng ngoài trời khổng lồ để nướng chim bay qua, nhưng để liên lạc, nó là một vấn đề nghiêm trọng. Cũng như việc mờ dần multipath, giải pháp

Tóm lại, truyền thông vi sóng được sử dụng rộng rãi trong liên lạc điện thoại đường dài, điện thoại di động, truyền hình và các mục đích khác đến nỗi ngày càng thiếu đi sóng phổ. Nó có một số lợi thế so với cáp quang. Lợi thế chính là không cần thiết phải đặt cáp. Bằng cách mua một mảnh đất nhỏ cách nhau 50 km và lắp một tháp vi sóng, người ta có thể bỏ qua hoàn toàn hệ thống điện thoại. Đây là cách MCI bắt đầu thành công nhanh chóng như một công ty điện thoại đường dài. (Sprint, một đối thủ cạnh tranh ban đầu khác với A T&T, đã đi theo một con đường hoàn toàn khác: nó được thành lập bởi Đường sắt Nam Thái Bình Dương, công ty đã sở hữu một lượng lớn quyền truy cập và chỉ chôn sợi cáp bên cạnh đường ray).

Vi sóng cũng tương đối rẻ.Đặt hai tháp đơn giản (có thể chỉ là cột lớn với bốn dây cáp) và đặt ăng-ten trên mỗi một có thể rẻ hơn so với chôn 50 km sợi qua một khu vực đô thị bị tắc nghẽn hoặc trên một ngọn núi, và nó cũng có thể rẻ hơn so với thuê sợi của công ty điện thoại, đặc biệt nếu công ty điện thoại thậm chí chưa trả hết tiền cho đồng nó bị xé ra khi nó đặt vào sợi.

# 2.3.3 Truyền hồng ngoại

Sóng hồng ngoại không điều khiển được sử dụng rộng rãi cho giao tiếp tầm ngắn. Các điều khiển từ xa được sử dụng cho TV, máy nghe nhạc Blu-ray và dàn âm thanh nổi đều sử dụng giao tiếp hồng ngoại. Chúng tương đối có định hướng, rẻ và dễ chế tạo nhưng có một nhược điểm lớn: chúng không đi qua các vật thể rắn. (Thử đứng giữa điều khiển từ xa và TV xem nó còn hoạt động không.) Nói chung, khi chúng ta đi từ sóng vô tuyến dài sang ánh sáng nhìn thấy được, sóng ngày càng giống ánh sáng và ngày càng

Mặt khác, việc sóng hồng ngoại không truyền qua tường cứng cũng là một điểm cộng. Nó có nghĩa là một hệ thống hồng ngoại trong một phòng của một tòa nhà sẽ không can thiệp vào một hệ thống tương tự trong các phòng hoặc tòa nhà lân cận: bạn không thể điều khiển TV của hàng xóm bằng điều khiển từ xa của bạn. Hơn nữa, an ninh của hệ thống hồng ngoại chống nghe trộm tốt hơn so với hệ thống vô tuyến trên các tòa nhà khác.

Do đó, không cần giấy phép của chính phủ để vận hành hệ thống hồng ngoại, trái ngược với các hệ thống vô tuyến, vốn phải được cấp phép bên ngoài các dải ISM. Truyền thông hồng ngoại được sử dụng hạn chế trên máy tính để bàn, ví dụ, để kết nối máy tính xách tay và máy in với tiêu chuẩn IrDA (Infrared Data Association ), nhưng nó không phải là một nhân tố chính trong trò chơi truyền thông.

# 2.3.4 Truyền ánh sáng

Tín hiệu quang học không được hướng dẫn hay quang học không gian tự do đã được sử dụng trong nhiều thế kỷ. Paul Revere đã sử dụng tín hiệu quang học nhị phân từ Nhà thờ Bắc Cổ ngay trước chuyến đi nổi tiếng của ông. Một ứng dụng hiện đại hơn là kết nối mạng LAN trong hai tòa nhà bằng laser gắn trên mái nhà của họ. Tín hiệu quang học sử dụng laser vốn dĩ là một chiều, vì vậy mỗi đầu cần có laser và máy dò quang riêng. Phương pháp này cung cấp băng thông rất cao với chi phí rất thấp và tương đối an toàn vì khó chạm vào một chùm laser hẹp. Nó cũng tương đối dễ lắp đặt và không giống như truyền dẫn vi sóng, không yêu cầu giấy phép từ FCC (Uỷ ban Truyền thông Liên bang) ở Hoa Kỳ và các cơ quan chính phủ tương tự ở các quốc gia khác.

Sức mạnh của tia laser, một chùm tia rất hẹp, cũng là điểm yếu của nó ở đây. Nhắm vào một chùm tia laser

/$1\mathrm{mm}$
/
Nhưng nếu như chúng ta có thể làm được điều đó, thì chúng ta sẽ phải có một khẩu pháo đủ lớn để bắn vào mục tiêu có kích thước bằng đầu kim cách đó 500 mét đòi hỏi phải có kỹ năng bắn súng của Annie Oakley ngày nay. Thông thường, các thấu kính được lắp vào hệ thống để làm lệch hướng tia sáng một chút. Thêm vào đó, sự thay đổi của gió và nhiệt độ có thể làm méo mó tia sáng và các tia laser cũng không thể xuyên qua mưa hay sương mù dày đặc, mặc dù chúng thường hoạt động tốt vào những ngày nắng. Tuy nhiên, nhiều yếu tố trong số này không phải là vấn đề khi sử dụng để kết nối hai tàu vũ trụ.

Một trong những tác giả của cuốn sách này (AST) đã từng tham dự một hội thảo tại một khách sạn hiện đại ở châu Âu vào những năm 1990. Tại đây, những người tổ chức hội thảo đã chu đáo cung cấp một căn phòng đầy thiết bị đầu cuối để những người tham dự có thể đọc email trong những bài thuyết trình nhàm chán. Vì công ty điện thoại địa phương không muốn lắp đặt một số lượng lớn đường dây điện thoại chỉ trong 3 ngày, những người tổ chức đã đặt một tia laser trên mái nhà và hướng nó vào tòa nhà khoa học máy tính của trường đại học cách đó vài km. Họ đã thử nghiệm nó vào đêm trước hội thảo và nó hoạt động hoàn hảo. Vào lúc 9 giờ sáng ngày hôm sau, trời nắng đẹp, đường truyền bị hỏng hoàn toàn và bị treo suốt cả ngày. Mô hình này lặp lại trong 2 ngày tiếp theo. Mãi cho đến sau hội thảo, những người tổ chức mới phát hiện ra vấn đề: sức nóng từ mặt trời vào ban ngày đã khiến dòng đối lưu dâng lên từ mái nhà của tòa nhà, như trong Hình 2-11. Không khí hỗn loạn này làm lệch hướng tia sáng và khiến nó nhảy múa xung quanh máy dò, giống như một con đường lung linh trong một ngày nóng bức. Bài học ở đây là để hoạt động tốt trong điều kiện khó khăn cũng như điều kiện tốt, các đường truyền quang không được điều khiển cần phải được thiết kế với một sai số đủ lớn.

Truyền thông quang học không được hướng dẫn có vẻ như một công nghệ mạng kỳ lạ ngày nay, nhưng nó có thể sớm trở nên phổ biến hơn nhiều. Ở nhiều nơi, chúng ta được bao quanh bởi các máy ảnh (cảm nhận ánh sáng) và màn hình (phát ra ánh sáng bằng đèn LED).

![](images/7c4e9be7baa70fccbf482c7958eb32e11be20024798618707cfdd2049e47a7e1.jpg)

![](images/a10444540597e546b3ed7eb5761c144a220c4f70c69da495c09158998832e18d.jpg)

<chi tiết>
<summary>text_image</summary>

Bộ tách sóng quang
Vùng
nhìn hỗn loạn
Nhiệt tăng
ngoài tòa nhà
Chùm tia laze
nhớ máy dò
Laser
</details>

Hình 2-11. Dòng đối lưu có thể can thiệp vào các hệ thống truyền thông laser. Một hệ thống hai chiều với hai laser được hình dung ở đây.

Các công nghệ khác như truyền thông dữ liệu có thể được xếp chồng lên nhau trên các màn hình này bằng cách mã hóa thông tin theo kiểu đèn LED bật và tắt, dưới ngưỡng nhận thức của con người. Truyền thông bằng ánh sáng khả kiến theo cách này vốn đã an toàn và tạo ra một mạng lưới tốc độ thấp ngay gần màn hình. Điều này có thể cho phép tất cả các loại kịch bản điện toán kỳ lạ ở khắp mọi nơi. Đèn nhấp nháy trên các xe cấp cứu có thể báo hiệu các đèn giao thông và các phương tiện gần đó để giúp dọn đường. Các biển báo thông tin có thể phát đi các bản đồ. Ngay cả đèn lễ hội cũng có thể phát đi các bài hát được đồng bộ hóa với màn hình.

# 2.4 TỪ DẠNG SÓNG ĐẾN BITS

Trong phần này chúng tôi mô tả cách thức các tín hiệu được truyền qua các phương tiện vật lí mà chúng tôi đã thảo luận. Chúng tôi bắt đầu bằng thảo luận về cơ sở lí thuyết cho truyền dữ liệu, và tiếp theo là thảo luận về điều chế (quá trình chuyển đổi các dạng sóng tương tự thành bit) và ghép kênh (cho phép một phương tiện vật lí duy nhất mang nhiều truyền đồng thời).

# 2.4.1 Cơ sở lý thuyết về truyền dữ liệu

Thông tin có thể được truyền trên dây bằng cách thay đổi một số tính chất vật lý như điện áp hoặc dòng điện.Bằng cách biểu diễn giá trị của điện áp hoặc dòng điện này như một hàm có giá trị duy nhất của thời gian,

/$f(t)$
/
Chúng ta có thể mô hình hóa hành vi của tín hiệu và phân tích nó bằng toán học. Phân tích này là chủ đề của các phần sau.

# Phân tích Fourier

Vào đầu thế kỷ 19, nhà toán học người Pháp Jean-Baptiste Fourier đã chứng minh rằng bất kỳ hàm tuần hoàn nào hoạt động hợp lý,

/$g(t)$
/
với chu kỳ T, có thể được xây dựng như là tổng của một số (có thể vô hạn) các sin và cos:

$$g (t) = \frac {1}{2} c + \sum_ {n = 1} ^ {\infty} a _ {n} \sin (2 \pi n f t) + \sum_ {n = 1} ^ {\infty} b _ {n} \cos (2 \pi n f t) \tag {2-2}$$

ở đâu

/$f = 1 / T$
/
là tần số cơ bản,

/$a_{n}$
/
và

/$b_{n}$
/
là biên độ sin và cosin của

/$n$
/
th hài âm (thuật ngữ) và

/$c$
/
là một hằng số xác định giá trị trung bình của hàm.Một sự phân tách như vậy được gọi là một chuỗi Fourier.Từ chuỗi Fourier, hàm có thể được xây dựng lại.Đó là, nếu chu kỳ, giá trị trung bình của hàm, được xác định bởi chuỗi Fourier, thì hàm có thể được xây dựng lại.

/$T$
/
, đã biết và biên độ được cho, chức năng ban đầu của thời gian có thể được tìm thấy bằng cách thực hiện các tổng của phương trình (2-2).

Một tín hiệu dữ liệu có thời gian hữu hạn, mà tất cả chúng đều làm, có thể được xử lý bằng cách tưởng tượng rằng nó lặp lại toàn bộ mô hình hết lần này đến lần khác mãi mãi (nghĩa là khoảng từ T đến 2T giống như từ 0 đến T, v.v.).

Cái

/$a_{n}$
/
biên độ có thể được tính toán cho bất kỳ giá trị nào

/$g(t)$
/
bằng cách nhân cả hai vế của phương trình. (2-2) bởi

/$\sin(2\pi kft)$
/
và sau đó lấy tích phân từ 0 đến T. Vì

$$\int_ {0} ^ {T} \sin (2 \pi k f t) \sin (2 \pi n f t) d t = \left\{ \begin{array}{l} 0 \text {   for   } k \neq n \\ T / 2 \text {   for   } k = n \end{array} \right.$$

chỉ có một số hạng của phép tính tổng tồn tại:

/$a_{n}$
/
. các

/$b_{n}$
/
summation biến mất hoàn toàn. Tương tự, bằng cách nhân phương trình. (2-2) bởi

/$\cos(2\pi kft)$
/
và tích phân giữa 0 và T, chúng ta có thể suy ra

/$b_{n}$
/
. Chỉ cần tích phân cả hai vế của phương trình, ta có thể tìm được c. Kết quả của việc thực hiện các phép toán này như sau:

$$a _ {n} = \frac {2}{T} \int_ {0} ^ {T} g (t) \sin (2 \pi n f t) d t \quad b _ {n} = \frac {2}{T} \int_ {0} ^ {T} g (t) \cos (2 \pi n f t) d t \quad c = \frac {2}{T} \int_ {0} ^ {T} g (t) d t$$

# Tín hiệu giới hạn băng thông

Sự liên quan của tất cả điều này đối với truyền dữ liệu là các kênh thực ảnh hưởng đến các tín hiệu tần số khác nhau một cách khác nhau. Hãy xem xét một ví dụ cụ thể: việc truyền ký tự ASCII "b" được mã hoá trong một byte 8-bit. Mẫu bit

Phần bên trái của Hình 2-12 (a) cho thấy đầu ra điện áp của máy tính truyền. Phân tích Fourier của tín hiệu này mang lại các hệ số:

$$\begin{array}{l} a _ {n} = \frac {1}{\pi n} [ \cos (\pi n / 4) - \cos (3 \pi n / 4) + \cos (6 \pi n / 4) - \cos (7 \pi n / 4) ] \\ b _ {n} = \frac {1}{\pi n} [ \sin (3 \pi n / 4) - \sin (\pi n / 4) + \sin (7 \pi n / 4) - \sin (6 \pi n / 4) ] \\ c = 3 / 4. \\ \end{array}$$

Biên độ căn bậc hai,

/$\sqrt{a_n^2 + b_n^2}$
/
, đối với một vài số hạng đầu tiên được hiển thị ở phía bên phải của Hình 2-12 (a).

Không có thiết bị truyền dẫn nào có thể truyền tín hiệu mà không mất một số điện năng trong quá trình. Nếu tất cả các thành phần Fourier đều bị giảm đi như nhau, tín hiệu thu được sẽ bị giảm biên độ nhưng không bị biến dạng [tức là nó sẽ có cùng hình dạng bình phương đẹp như Hình 2-12 (a)]. Không may là tất cả các thiết bị truyền dẫn đều làm giảm các thành phần Fourier khác nhau bằng các lượng khác nhau, do đó gây ra biến dạng. Thông thường, đối với một dây, biên độ được truyền hầu hết không bị

/$f_{c}$
/
(đo bằng Hz) với tất cả các tần số trên tần số cắt này bị suy giảm. Chiều rộng của dải tần số truyền đi mà không bị suy giảm mạnh được gọi là băng thông. Trong thực tế, khoảng cắt không thực sự sắc nét, vì vậy thường băng thông được trích dẫn là từ 0 đến tần số mà tại đó công suất nhận đã giảm một nửa.

Băng thông là một tính chất vật lý của phương tiện truyền dẫn phụ thuộc vào, ví dụ, cấu trúc, độ dày, chiều dài và vật liệu của dây hoặc sợi.Các bộ lọc thường được sử dụng để hạn chế hơn nữa băng thông của tín hiệu.Các kênh không dây 802.11 thường sử dụng khoảng 20 MHz, vì vậy 802.11 radio lọc băng thông tín hiệu đến kích thước này (mặc dù trong một số trường hợp, băng tần 80 MHz được sử dụng).

Một ví dụ khác, các kênh truyền hình truyền thống (tương tự) chiếm 6 MHz mỗi kênh, trên một dây hoặc trên không. Việc lọc này cho phép nhiều tín hiệu chia sẻ một vùng phổ nhất định, điều này cải thiện hiệu quả tổng thể của hệ thống. Điều đó có nghĩa là dải tần số của một số tín hiệu sẽ không bắt đầu ở 0, mà ở một số số cao hơn. Tuy nhiên, điều này không quan trọng. Băng thông vẫn là chiều rộng của dải tần số được truyền đi, và thông tin có thể được truyền đi chỉ phụ thuộc vào chiều rộng này chứ không phụ thuộc vào tần số bắt đầu và kết thúc. Tín hiệu chạy từ 0 đến một tần số tối đa được gọi là tín hiệu băng tần cơ sở. Tín hiệu được chuyển sang chiếm một dải tần số cao hơn, như trường hợp của tất cả các truyền dẫn không dây, được gọi là tín hiệu băng tần vượt qua.

Bây giờ chúng ta hãy xem tín hiệu của Hình 2-12 (a) sẽ trông như thế nào nếu băng thông thấp đến mức chỉ có những tần số thấp nhất được truyền đi [tức là, nếu hàm được xấp xỉ bằng vài số hạng đầu tiên của phương trình (2-2)]. Hình 2-12 (b) cho thấy tín hiệu xuất phát từ một kênh chỉ cho phép sự hài hòa đầu tiên (tức là sự hài hòa đầu tiên).

![](images/aa8f61c78568a63dec334172788ca32c3d3e64bcecfbd25692628a17ed19b8a9.jpg)  
Hình 2-12. (a) Một tín hiệu nhị phân và biên độ Fourier bình phương gốc của nó. (b) - (e) Xấp xỉ liên tiếp với tín hiệu ban đầu.

f) để truyền qua. Tương tự, Hình 2-12 (c) - (e) cho thấy quang phổ và các hàm được tái tạo cho các kênh băng thông cao hơn. Đối với truyền dẫn kỹ thuật số, mục tiêu là nhận tín hiệu với độ trung thực vừa đủ để tái tạo chuỗi bit đã được gửi. Chúng ta có thể dễ dàng làm điều này trong Hình 2-12 (e) nên sẽ lãng phí nếu sử dụng nhiều sóng hài hơn để nhận bản sao chính xác hơn.

Cho tốc độ bit là b bit/giây, thời gian cần thiết để gửi 8 bit trong ví dụ của chúng ta 1 bit tại một thời điểm là 8/b giây, vì vậy tần số sóng hài đầu tiên của tín hiệu này là b/8 Hz. Một đường dây điện thoại thông thường, thường được gọi là đường dây cấp giọng nói, có một tần số cắt nhân tạo được giới thiệu ngay trên 3000 Hz. Sự hiện diện của hạn chế này có nghĩa là số sóng hài cao nhất đi qua là khoảng 3000 Hz.

/$3000/(b/8)$
/
, hoặc 24.000/b (ngưỡng không sắc nét).

Đối với một số tốc độ dữ liệu, các con số này sẽ được minh họa trong Hình 2-13. Từ các con số này, rõ ràng là việc cố gắng gửi ở tốc độ 9600 bps qua đường dây điện thoại cấp thoại sẽ biến Hình 2-12 (a) thành một thứ gì đó giống như Hình 2-12 (c ), khiến việc nhận chính xác luồng bit nhị phân ban đầu trở nên khó khăn. Rõ ràng là ở tốc độ dữ liệu cao hơn 38,4 kb/g, tín hiệu nhị phân không còn hy vọng, ngay cả khi

<table><tr><td>Bps</td><td>T (msec)</td><td>First harmonic (Hz)</td><td># Harmonics sent</td></tr><tr><td>300</td><td>26.67</td><td>37.5</td><td>80</td></tr><tr><td>600</td><td>13.33</td><td>75</td><td>40</td></tr><tr><td>1200</td><td>6.67</td><td>150</td><td>20</td></tr><tr><td>2400</td><td>3.33</td><td>300</td><td>10</td></tr><tr><td>4800</td><td>1.67</td><td>600</td><td>5</td></tr><tr><td>9600</td><td>0.83</td><td>1200</td><td>2</td></tr><tr><td>19200</td><td>0.42</td><td>2400</td><td>1</td></tr><tr><td>38400</td><td>0.21</td><td>4800</td><td>0</td></tr></table>

Hình 2-13. Mối quan hệ giữa tốc độ dữ liệu và sóng hài trong ví dụ rất đơn giản của chúng ta.

Có nhiều nhầm lẫn về băng thông, vì đối với các kỹ sư điện và các nhà khoa học máy tính, nó có hai nghĩa khác nhau. Đối với các kỹ sư điện, băng thông (tương tự) là (như chúng ta đã mô tả ở trên) một đại lượng được đo bằng Hz. Đối với các nhà khoa học máy tính, băng thông (kỹ thuật số) là tốc độ dữ liệu tối đa của một kênh, một đại lượng được đo bằng bit/giây. Tốc độ dữ liệu đó là kết quả cuối cùng của việc sử dụng băng thông tương tự của một kênh vật lý để truyền tải số, và hai khái niệm này có liên quan với nhau, như chúng ta sẽ thảo luận sau đây. Trong cuốn sách này, chúng ta sẽ thấy rõ ràng từ ngữ mà chúng ta nói đến là băng thông tương tự (Hz) hay băng thông kỹ thuật số (bits/giây).

# 2.4.2 Tốc độ dữ liệu tối đa của kênh

Ngay từ năm 1924, một kỹ sư của A T&T, Harry Nyquist, đã nhận ra rằng ngay cả một kênh hoàn hảo cũng có dung lượng truyền tải hữu hạn. Ông đã rút ra một phương trình biểu thị tốc độ dữ liệu tối đa cho một kênh không tiếng có băng thông hữu hạn. Năm 1948, Claude Shannon đã đưa công trình của Nyquist đi xa hơn và mở rộng nó đến trường hợp một kênh chịu nhiễu ngẫu nhiên (tức là nhiễu nhiệt động lực học) ( Shannon, 1948).

Nyquist đã chứng minh rằng nếu một tín hiệu tùy ý đã được chạy qua một bộ lọc băng thông thấp

/$B$
/
, tín hiệu được lọc có thể được tái tạo hoàn toàn chỉ bằng cách tạo

/$2B$
/
(chính xác) mẫu mỗi giây. Lấy mẫu dòng nhanh hơn

/$2B$
/
thời gian mỗi giây là vô nghĩa bởi vì các thành phần tần số cao hơn mà lấy mẫu như vậy có thể phục hồi đã được lọc ra. Nếu tín hiệu bao gồm

/$V$
/
các mức rời rạc, định lý Nyquist phát biểu:

$$\text { Maximum   data   rate } = 2 B \log_ {2} V \text {   bits / sec } \tag {2-3}$$

Ví dụ, một kênh 3 kHz không phát sóng không thể truyền tín hiệu nhị phân (tức là hai cấp độ) ở tốc độ vượt quá 6000 bps.

Cho đến nay chúng ta chỉ xem xét các kênh không tiếng động. Nếu có nhiễu ngẫu nhiên, tình hình sẽ xấu đi nhanh chóng. Và luôn luôn có nhiễu ngẫu nhiên (nhiệt) do chuyển động của các phân tử trong hệ thống. Lượng nhiễu nhiệt hiện diện được đo bằng tỷ lệ giữa công suất tín hiệu và công suất nhiễu, được gọi là SNR (Tỷ lệ tín hiệu-nhiễu ). Nếu chúng ta biểu thị công suất tín hiệu bằng S và công suất nhiễu bằng N, tỷ lệ tín hiệu-nhiễu là S/N. Thông thường, tỷ lệ này được biểu

/$10 \log_{10} S/N$
/
Vì nó có thể thay đổi trong một phạm vi rộng lớn. Các đơn vị của thang đo này được gọi là decibel (dB), với "deci" có nghĩa là 10 và "bel" được chọn để vinh danh Alexander Graham Bell, người đầu tiên được cấp bằng sáng chế điện thoại. Tỷ lệ S/N là 10 dB, tỷ lệ 100 là 20 dB, tỷ lệ 1000 là 30 dB, v. v. Các nhà sản xuất bộ khuếch đại âm thanh nổi thường mô tả băng thông (phạm vi tần số) mà sản phẩm của họ là tuyến tính bằng cách đưa ra tần số 3-dB ở mỗi đầu. Đây là những điểm mà hệ số khuếch đại đã giảm khoảng một nửa (vì các nhà sản xuất điện thoại không có hệ số khuếch đại).

/$10 \log_{10} 0.5 \approx -3$
/
).

Kết quả chính của Shannon là tốc độ dữ liệu tối đa hoặc dung lượng của một kênh nhiễu có băng thông là

/$B$
/
Hz và có tỷ lệ tín hiệu trên tạp âm là

/$S / N$
/
, được cho bởi:

$$\text { Maximum   data   rate } = B \log_ {2} (1 + S / N) \text { bits / sec } \tag {2-4}$$

Phương trình này cho chúng ta biết khả năng tốt nhất mà các kênh thực tế có thể có. Ví dụ, ADSL (Asymmetric Digital Subscriber Line), cung cấp truy cập Internet qua các đường dây điện thoại thông thường, sử dụng băng thông khoảng 1 MHz. SNR phụ thuộc mạnh vào khoảng cách từ nhà đến tổng đài điện thoại, và SNR khoảng 40 dB cho các đường ngắn từ 1 đến 2 km là rất tốt. Với những đặc điểm này, các kênh thực tế có thể có khả năng tốt nhất.

kênh không bao giờ có thể truyền nhiều hơn 13 Mbps, bất kể có bao nhiêu hoặc có bao nhiêu mức tín hiệu được sử dụng và bất kể các mẫu được lấy thường xuyên hay không thường xuyên.ADSL ban đầu được chỉ định lên đến 12 Mbps, mặc dù người dùng đôi khi thấy tỷ lệ thấp hơn.Tỷ lệ dữ liệu này thực sự rất tốt vào thời điểm đó, với hơn 60 năm của các kỹ thuật truyền thông đã làm giảm đáng kể khoảng cách giữa dung lượng Shannon và dung lượng của các hệ thống thực tế.

Kết quả của Shannon được rút ra từ các lập luận lý thuyết thông tin và áp dụng cho bất kỳ kênh nào chịu nhiễu nhiệt. Ví dụ đối chứng nên được xử lý trong cùng một loại như máy chuyển động liên tục. Để ADSL vượt quá 12 Mbps, nó phải cải thiện SNR (ví dụ bằng cách chèn bộ lặp kỹ thuật số vào các dòng gần khách hàng hơn) hoặc sử dụng nhiều băng thông hơn, như đã được thực hiện với sự phát triển thành ASDL2+.

# 2.4.3 Điều chế kỹ thuật số

Bây giờ, khi đã nghiên cứu đặc tính của các kênh có dây và không dây, chúng ta sẽ chuyển sự chú ý sang vấn đề gửi thông tin số. Wires và kênh không dây mang các tín hiệu tương tự như điện áp, cường độ ánh sáng, cường độ âm thanh thay đổi liên tục. Để gửi thông tin số, chúng ta phải nghĩ ra các tín hiệu tương tự đại diện cho các bit. Quá trình chuyển đổi giữa các bit và tín hiệu đại diện cho chúng được gọi là điều chế số.

Chúng ta sẽ bắt đầu với các lược đồ trực tiếp chuyển đổi bit thành tín hiệu. Các lược đồ này dẫn đến việc truyền băng tần cơ sở, trong đó tín hiệu chiếm các tần số từ 0 đến tối đa, phụ thuộc vào tốc độ phát tín hiệu. Điều này rất phổ biến đối với dây dẫn. Sau đó chúng ta sẽ xem xét các lược đồ điều chỉnh biên độ, pha hoặc tần số của tín hiệu sóng mang để truyền các bit. Các lược đồ này dẫn đến truyền băng thông, trong đó tín hiệu chiếm một dải tần số quanh tần số của tín hiệu sóng mang. Nó phổ biến đối

Các kênh thường được chia sẻ bởi nhiều tín hiệu. Sau cùng, sử dụng một dây đơn để mang nhiều tín hiệu thuận tiện hơn nhiều so với lắp đặt một dây cho mỗi tín hiệu. Loại chia sẻ này được gọi là ghép kênh. Nó có thể được thực hiện theo nhiều cách khác nhau. Chúng tôi sẽ trình bày các phương pháp cho ghép kênh thời gian, tần số và phân chia mã.

Các kỹ thuật điều chế và ghép kênh mà chúng tôi mô tả trong phần này đều được sử dụng rộng rãi cho dây dẫn, sợi, không dây mặt đất và kênh vệ tinh.

# Truyền băng cơ sở

Hình thức đơn giản nhất của điều chế kỹ thuật số là sử dụng điện áp dương để đại diện cho 1 bit và điện áp âm để đại diện cho 0 bit, như có thể thấy trong

Hình 2-14 (a ). Đối với một sợi quang, sự hiện diện của ánh sáng có thể đại diện cho số 1 và sự vắng mặt của ánh sáng có thể đại diện cho số 0. Sơ đồ này được gọi là NRZ (Non-Return-to-Zero ). Tên lẻ này vì những lý do lịch sử, và đơn giản có nghĩa là tín hiệu đi theo dữ liệu. Một ví dụ được trình bày trong Hình 2-14 (b).

![](images/3146afc3cdbeaf6cf512c98da64748474bddb9f15c2bb0992ee3228c4fd24aee.jpg)  
(a) Dòng bit   
(b) Không quay về 0 (NRZ)   
(c) Đảo ngược NRZ (NRZI)   
(d) Manchester   
(Đồng hồ được XOR với bit)   
(e) Mã hóa lưỡng cực (cũng là Đảo ngược dấu thay thế, AMI)

Hình 2-14. Mã dòng: (a) Bit, (b) NRZ, (c) NRZI, (d) Manchester, (e) Lưỡng cực hoặc AMI.

Một khi đã gửi, tín hiệu NRZ truyền xuống dây. Ở đầu kia, bộ nhận chuyển đổi nó thành bit bằng cách lấy mẫu tín hiệu trong khoảng thời gian đều đặn. Tín hiệu này sẽ không giống hệt tín hiệu đã gửi. Nó sẽ bị suy giảm và bị bóp méo bởi kênh và nhiễu ở bộ nhận. Để giải mã bit, bộ nhận ánh xạ các mẫu tín hiệu tới các ký hiệu gần nhất. Đối với NRZ, một điện áp dương sẽ được lấy để chỉ ra rằng một số 1 đã được gửi và một điện áp âm sẽ được lấy để chỉ ra rằng một số 0 đã được gửi.

NRZ là một khởi đầu tốt cho nghiên cứu của chúng tôi bởi vì nó đơn giản, nhưng hiếm khi được sử dụng trong thực tế. Các sơ đồ phức tạp hơn có thể chuyển đổi bit thành tín hiệu đáp ứng tốt hơn các cân nhắc kỹ thuật. Các sơ đồ này được gọi là mã dòng. Dưới đây, chúng tôi mô tả các mã dòng giúp hiệu quả băng thông, phục hồi đồng hồ và cân bằng DC.

# Hiệu suất băng thông

Với NRZ, tín hiệu có thể quay vòng giữa các mức dương và âm đến mỗi 2 bit (trong trường hợp luân phiên 1s và 0s). Điều này có nghĩa là chúng ta cần băng thông ít nhất B/2 Hz khi tốc độ bit là B bit/giây. Mối quan hệ này đến từ tốc độ Nyquist [Eq. (2-3)]. Nó là một giới hạn cơ bản, vì vậy chúng ta không thể chạy NRZ nhanh hơn mà không sử dụng băng thông bổ sung. Băng thông thường là một nguồn hạn chế, thậm chí có thể

Các tín hiệu tần số cao ngày càng bị suy giảm, làm cho chúng ít hữu ích hơn, và tín hiệu tần số cao cũng đòi hỏi các thiết bị điện tử nhanh hơn.

Một chiến lược để sử dụng băng thông giới hạn hiệu quả hơn là sử dụng nhiều hơn hai cấp độ tín hiệu. Ví dụ, bằng cách sử dụng bốn điện áp, chúng ta có thể gửi 2 bit cùng một lúc như một ký hiệu duy nhất. Thiết kế này sẽ hoạt động miễn là tín hiệu ở đầu thu đủ mạnh để phân biệt bốn cấp độ. Tốc độ thay đổi tín hiệu sau đó bằng một nửa tốc độ bit, do đó băng thông cần thiết đã được giảm.

Chúng tôi gọi tốc độ mà tín hiệu thay đổi tốc độ ký hiệu để phân biệt nó với tốc độ bit. Tốc độ bit là tốc độ ký hiệu nhân với số bit trên mỗi ký hiệu. Một tên cũ hơn cho tốc độ ký hiệu, đặc biệt trong bối cảnh các thiết bị được gọi là modem điện thoại truyền dữ liệu số qua đường dây điện thoại, là tốc độ baud. Trong các tài liệu, thuật ngữ " tốc độ bit " và " tốc độ baud " thường được sử dụng không chính xác.

Lưu ý rằng số lượng các mức tín hiệu không cần phải là một luỹ thừa của hai.Thường thì không, với một số mức được sử dụng để bảo vệ chống lỗi và đơn giản hoá thiết kế của bộ thu.

# Khôi phục đồng hồ

Đối với tất cả các lược đồ mã hoá bit thành các ký hiệu, người nhận phải biết khi nào một ký hiệu kết thúc và ký hiệu tiếp theo bắt đầu giải mã chính xác các bit.Với NRZ, trong đó các ký hiệu chỉ đơn giản là các mức điện áp, một chuỗi dài các số 0 hoặc 1 để tín hiệu không thay đổi.Sau một thời gian, rất khó để phân biệt các bit, vì 15 số 0 trông giống như 16 số 0 trừ khi bạn có một đồng hồ rất chính xác.

Đồng hồ chính xác sẽ giúp giải quyết vấn đề này, nhưng chúng là một giải pháp đắt đỏ cho các thiết bị hàng hóa. Hãy nhớ rằng chúng ta đang định giờ các bit trên các đường liên kết chạy ở nhiều megabit/giây, nên đồng hồ sẽ phải trôi chậm hơn một phần nhỏ của một micro giây so với thời gian chạy dài nhất được phép. Điều này có thể hợp lý cho các đường liên kết chậm hay các tin nhắn ngắn, nhưng nó không phải là một giải pháp chung.

Một chiến lược là gửi tín hiệu đồng hồ riêng cho người nhận. Một đường đồng hồ khác không phải là vấn đề lớn đối với bus máy tính hay các dây cáp ngắn, trong đó có nhiều đường song song, nhưng nó sẽ lãng phí đối với hầu hết các liên kết mạng vì nếu chúng ta có một đường khác để gửi tín hiệu, chúng ta có thể dùng nó để gửi dữ liệu. Một mẹo thông minh ở đây là trộn tín hiệu đồng hồ với tín hiệu dữ liệu bằng cách XOR chúng với nhau để không cần thêm đường nào nữa. Kết quả được minh họa trong Hình 2-14 (d ). Đồng hồ tạo ra sự chuyển tiếp đồng hồ trong mỗi bit, vì thế nó chạy với tốc độ bit gấp đôi. Khi nó XOR với mức 0, nó tạo ra sự chuyển tiếp từ thấp đến cao, đơn giản là đồng hồ. Sự chuyển tiếp này là logic 0. Khi nó XOR với mức 1, nó bị đảo ngược và tạo ra sự chuyển tiếp từ cao đến thấp. Sự chuyển tiếp này là logic 1. Sơ đồ này được gọi là mã hóa Manchester và được dùng cho Ethernet cổ điển.

Nhược điểm của mã hoá Manchester là nó đòi hỏi băng thông gấp đôi so với NRZ do đồng hồ, và chúng ta đã học được rằng băng thông thường quan trọng. Một chiến lược khác dựa trên ý tưởng rằng chúng ta nên mã hoá dữ liệu để đảm bảo rằng

có đủ chuyển tiếp trong tín hiệu. Hãy xem xét rằng NRZ sẽ có vấn đề phục hồi đồng hồ chỉ cho các chạy dài của 0 và 1. Nếu có các chuyển tiếp thường xuyên, nó sẽ dễ dàng cho bộ nhận để giữ đồng bộ với luồng đến của các ký hiệu.

Như một bước đi đúng hướng, chúng ta có thể đơn giản hóa tình huống bằng cách mã hóa 1 thành chuyển tiếp và 0 thành không chuyển tiếp, hoặc ngược lại. Mã hóa này được gọi là NRZI (Non-Return-to-Zero Inverted), một sự đảo ngược của NRZ. Một ví dụ được hiển thị trong Hình 2-14 (c ). Tiêu chuẩn USB phổ biến (Universal Serial Bus) để kết nối thiết bị ngoại vi máy tính sử dụng NRZI. Với nó, chạy dài các số 1

Tất nhiên, các chuỗi số 0 dài vẫn gây ra một vấn đề mà chúng ta phải khắc phục. Nếu là công ty điện thoại, chúng ta có thể chỉ cần yêu cầu người gửi không truyền quá nhiều số 0. Trên thực tế, các đường dây điện thoại kỹ thuật số cũ hơn ở Mỹ, được gọi là đường T1 (được thảo luận sau) đã yêu cầu gửi không quá 15 số 0 liên tiếp để chúng hoạt động chính xác. Để thực sự khắc phục vấn đề, chúng ta có thể chia nhỏ các chuỗi số 0 bằng cách vẽ các nhóm bit nhỏ được truyền đi để các nhóm có số 0 liên tiếp được vẽ thành các mẫu dài hơn một chút mà không có quá nhiều số 0 liên tiếp.

Một mã nổi tiếng để làm điều này được gọi là 4B/5B. Mỗi 4 bit được ánh xạ thành một mẫu 5 bit với một bảng dịch cố định. Các mẫu 5 bit được chọn để sẽ không bao giờ có nhiều hơn ba số 0 liên tiếp. Việc ánh xạ được hiển thị trong Hình 2-15. Sơ đồ này thêm 25% chi phí, tốt hơn 100% chi phí mã hoá Manchester. Vì có 16 tổ hợp đầu vào và 32 tổ hợp đầu ra, một số tổ hợp đầu ra không được sử dụng. Bỏ qua các tổ hợp có quá nhiều

<table><tr><td>Data (4B)</td><td>Codeword (5B)</td><td>Data (4B)</td><td>Codeword (5B)</td></tr><tr><td>0000</td><td>11110</td><td>1000</td><td>10010</td></tr><tr><td>0001</td><td>01001</td><td>1001</td><td>10011</td></tr><tr><td>0010</td><td>10100</td><td>1010</td><td>10110</td></tr><tr><td>0011</td><td>10101</td><td>1011</td><td>10111</td></tr><tr><td>0100</td><td>01010</td><td>1100</td><td>11010</td></tr><tr><td>0101</td><td>01011</td><td>1101</td><td>11011</td></tr><tr><td>0110</td><td>01110</td><td>1110</td><td>11100</td></tr><tr><td>0111</td><td>01111</td><td>1111</td><td>11101</td></tr></table>

Hình 2-15. Ánh xạ 4B/5B.

Một cách tiếp cận khác là làm cho dữ liệu trông ngẫu nhiên, được gọi là xáo trộn. Trong trường hợp này, rất có thể sẽ có những chuyển tiếp thường xuyên. Một bộ xáo trộn hoạt động bằng cách XOR dữ liệu với một chuỗi giả ngẫu nhiên trước khi nó được truyền đi. Kiểu trộn này sẽ làm cho dữ liệu tự nó ngẫu nhiên như các chuỗi ngẫu nhiên.

Trình tự giả ngẫu nhiên (giả sử nó độc lập với trình tự giả ngẫu nhiên ). Bộ nhận sau đó XOR các bit đến với cùng một trình tự giả ngẫu nhiên để phục hồi dữ liệu thực. Để điều này có thể thực tế, trình tự giả ngẫu nhiên phải dễ tạo ra. Nó thường được đưa ra như hạt giống cho một bộ tạo số ngẫu nhiên đơn giản.

Sự xáo trộn rất hấp dẫn bởi vì nó không thêm băng thông hay thời gian. Trong thực tế, nó thường giúp điều kiện tín hiệu để nó không có năng lượng của nó trong các thành phần tần số thống trị (gây ra bởi các mẫu dữ liệu lặp đi lặp lại) có thể phát ra nhiễu điện từ. Sự xáo trộn giúp bởi vì các tín hiệu ngẫu nhiên có xu hướng là "màu trắng", hoặc có năng lượng lan truyền trên các thành phần tần số.

Tuy nhiên, xáo trộn dữ liệu không đảm bảo rằng sẽ không có đường truyền dài. Đôi khi có thể xảy ra điều không may. Nếu dữ liệu giống với chuỗi giả ngẫu nhiên, chúng sẽ XOR cho tất cả các số 0. Kết quả này thường không xảy ra với một chuỗi giả ngẫu nhiên dài khó dự đoán. Tuy nhiên, với một chuỗi ngắn hoặc có thể dự đoán được, người dùng độc hại có thể gửi các mẫu bit gây ra đường truyền dài các số 0 sau khi xáo trộn và khiến các liên kết bị hỏng. Các phiên bản đầu tiên của các tiêu chuẩn gửi gói tin IP qua các liên kết SONET trong hệ thống điện thoại có lỗi này (Malis và Simpson, 1999).

# Tín hiệu cân bằng

Tín hiệu có điện áp dương nhiều như điện áp âm ngay cả trong thời gian ngắn được gọi là tín hiệu cân bằng. Chúng trung bình đến 0, có nghĩa là chúng không có thành phần điện xoay chiều. Việc thiếu một thành phần điện xoay chiều là một lợi thế bởi vì một số kênh, chẳng hạn như cáp đồng trục hoặc đường dây với máy biến áp, làm suy giảm mạnh một thành phần điện xoay chiều do tính chất vật lý của chúng. Ngoài ra, một phương pháp kết nối người nhận với kênh gọi là khớp nối điện dung chỉ đi qua phần AC của tín hiệu. Trong cả hai trường hợp, nếu chúng ta gửi một tín hiệu có điện áp trung bình không bằng 0, chúng ta lãng phí năng lượng vì thành phần điện xoay chiều sẽ được lọc ra.

Cân bằng giúp cung cấp các chuyển tiếp cho việc phục hồi đồng hồ vì có sự pha trộn giữa điện áp dương và âm. Nó cũng cung cấp một cách đơn giản để hiệu chỉnh máy thu vì trung bình của tín hiệu có thể được đo lường và sử dụng như một ngưỡng quyết định để giải mã các ký hiệu. Với các tín hiệu không cân bằng, trung bình có thể trôi ra khỏi mức quyết định thực sự do mật độ 1s, ví dụ, điều này sẽ khiến nhiều ký hiệu được giải mã với lỗi.

Một cách đơn giản để xây dựng một mã cân bằng là sử dụng hai mức điện áp để biểu diễn một logic 1 và một logic 0. Ví dụ, +1 V cho 1 bit và -1 V cho 0 bit. Để gửi 1, máy phát xen kẽ giữa các mức +1 V và -1 V để chúng luôn luôn trung bình. Sơ đồ này được gọi là mã hoá lưỡng cực. Trong mạng điện thoại, nó được gọi là AMI (Alternate Mark Inversion), xây dựng trên thuật ngữ cũ trong đó 1 được gọi là "mark" và 0 được gọi là "space

Mã hoá lưỡng cực thêm một mức điện áp để đạt được sự cân bằng. Một cách khác, chúng ta có thể sử dụng một sự sắp xếp như 4B/5B để đạt được sự cân bằng (cũng như các chuyển tiếp để phục hồi đồng hồ).

# Truyền băng thông

Giao tiếp qua tần số băng tần cơ sở thích hợp nhất cho truyền dẫn có dây, như là dây xoắn, dây trục, hay dây cáp. Trong những trường hợp khác, đặc biệt là những trường hợp liên quan đến mạng không dây và truyền dẫn vô tuyến, chúng ta cần sử dụng một dải tần số không bắt đầu bằng 0 để truyền thông tin qua một kênh. Đặc biệt, đối với các kênh không dây, việc truyền tín hiệu tần số rất thấp là không thực tế, vì kích thước của ăng-ten cần phải bằng một phần nhỏ bước sóng tín hiệu, mà bước sóng này sẽ trở nên lớn ở tần số truyền cao. Trong bất kỳ trường hợp nào, những ràng buộc điều tiết và nhu cầu tránh nhiễu thường quyết định việc lựa chọn tần số. Ngay cả đối với dây dẫn, việc đặt một tín hiệu vào một dải tần số nhất định cũng hữu ích để cho các loại tín hiệu khác nhau cùng tồn tại trên kênh. Kiểu truyền này được gọi là truyền qua băng tần, vì một dải tần số tùy ý được dùng để truyền tín hiệu.

May thay, các kết quả cơ bản của chúng ta ở phần đầu chương đều dựa trên băng thông, hay chiều rộng của băng tần. Các giá trị tần số tuyệt đối không quan trọng đối với dung lượng. Điều này có nghĩa là chúng ta có thể lấy một tín hiệu băng tần cơ sở chiếm từ 0 đến B Hz và chuyển nó lên chiếm một băng thông S đến 10 Hz.

/$S + B$
/
Hz mà không thay đổi lượng thông tin nó có thể mang, mặc dù tín hiệu sẽ trông khác. Để xử lý tín hiệu tại đầu thu, chúng ta có thể chuyển nó trở lại dải cơ sở, nơi thuận tiện hơn để phát hiện các biểu tượng.

Điều chế số được thực hiện với truyền qua băng thông bằng cách điều chế một tín hiệu sóng mang nằm trong băng thông. Chúng ta có thể điều chế biên độ, tần số hoặc pha của tín hiệu sóng mang. Mỗi phương pháp này đều có một tên tương ứng.

Trong ASK (Amplitude Shift Keying), hai biên độ khác nhau được sử dụng để biểu diễn 0 và 1. Một ví dụ với một mức khác không và một mức 0 được hiển thị trong Hình 2-16 (b ). Hơn hai mức có thể được sử dụng để mã hóa nhiều bit cho mỗi ký hiệu.

![](images/445dd863fc0a74a3673c660a548e60f563ea9b0b7f9e0e069f3c60a3469b070a.jpg)  
Hình 2-16. (a) Tín hiệu nhị phân. (b) Dấu hiệu dịch biên độ. (c) Dấu hiệu dịch tần số. (d) Dấu hiệu dịch pha.

Tương tự, với FSK (Sắt chuyển tần số), hai hoặc nhiều âm khác nhau được sử dụng. Ví dụ trong Hình 2-16 (c) chỉ sử dụng hai tần số. Ở dạng đơn giản nhất của PSK (Sắt chuyển pha), sóng mang được dịch chuyển một cách có hệ thống 0 hoặc 180 độ tại mỗi giai đoạn ký hiệu. Bởi vì có hai giai đoạn, nó được gọi là BPSK (Sắt chuyển pha nhị phân). "Hị phân" ở đây đề cập đến hai ký hiệu, không phải là các ký

Chúng ta có thể kết hợp các lược đồ này và sử dụng nhiều cấp độ hơn để truyền nhiều bit hơn trên mỗi ký hiệu. Chỉ có một tần số và pha có thể được điều chế tại một thời điểm bởi vì chúng

( 1) Một số điểm có thể được biểu diễn bằng cách sử dụng một đường thẳng nối các điểm với nhau. (- 1) Một số điểm có thể được biểu diễn bằng cách sử dụng một đường thẳng nối các điểm với nhau. (- 1) Một số điểm có thể được biểu diễn bằng cách sử dụng một đường thẳng nối các điểm với nhau. (- 1) Một số điểm có thể được biểu diễn bằng cách sử dụng một đường thẳng nối các điểm với nhau. (- 1) Một số điểm có thể được biểu diễn bằng cách sử dụng một đường thẳng nối các điểm với nhau.

![](images/522ed4384b5725c78ee027944469e64f4defaa541fd0c9c75df8e3436b79aa3a.jpg)

<chi tiết>
<tóm tắt>phân tán</tóm tắt>

| X | Y |
|---|---|
| 0 | 90 |
| 180 | 0 |
| 270 | 0 |
| 0 | 180 |
| 90 | 0 |
| 180 | 270 |
| 270 | 0 |
</details>

(a)

![](images/1b9afe36fef9165c50f739f572548ab9860c97b926ad25e510aef03e0bad34ae.jpg)

<chi tiết>
<tóm tắt>phân tán</tóm tắt>

| X | Y |
|----|----|
| 0 | 270 |
| 0 | 90 |
| 0 | 0 |
| 0 | -90 |
| 1 | 270 |
| 1 | 90 |
| 1 | 0 |
| 1 | -90 |
| 2 | 270 |
| 2 | 90 |
| 2 | 0 |
| 2 | -90 |
| 3 | 270 |
| 3 | 90 |
| 3 | 0 |
| 3 | -90 |
| 4 | 270 |
| 4 | 90 |
| 4 | 0 |
| 4 | -90 |
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
| ...| ...|
</details>

(b)

![](images/1c6c8fe6e20f9db670f1a6a183c4cfa429fc57aec79de44d7c3468f421e87b2f.jpg)

<chi tiết>
<tóm tắt>phân tán</tóm tắt>

| X | Y |
|----|----|
| 180| 90 |
| 270| 90 |
| 270| 270 |
| 180| 0 |
</details>

(c)   
Hình 2-17. (a) QPSK. (b) QAM-16. (c) QAM-64.

Loại sơ đồ này được gọi là sơ đồ chòm sao. Trong Hình 2-17 (b) chúng ta thấy một sơ đồ điều chế với một chòm sao đậm đặc hơn. Ở đây có 16 tổ hợp biên độ và pha được sử dụng, do đó sơ đồ điều chế có thể được sử dụng để truyền 4 bit cho mỗi ký hiệu. Nó được gọi là QAM-16, trong đó QAM là viết tắt của Điều chế biên độ tứ giác. Hình 2-17 (c) vẫn là một sơ đồ điều chế đậm đặc hơn với 64 tổ hợp khác nhau,

Các chòm sao mà chúng ta đã thấy cho đến nay không cho thấy cách các bit được gán cho các biểu tượng. Khi gán, một điều quan trọng cần xem xét là một nhiễu nhỏ tại đầu thu không dẫn đến nhiều lỗi bit. Điều này có thể xảy ra nếu chúng ta gán các giá trị bit liên tiếp cho các biểu tượng kề nhau. Chẳng hạn, với QAM-16, nếu một ký hiệu là 0111 và ký hiệu kế cận là 1000, nếu đầu thu chọn nhầm ký hiệu kế cận, nó sẽ khiến tất cả các bit sai. Một giải pháp tốt hơn là gán các bit cho các biểu tượng sao cho các biểu tượng kế cận chỉ khác nhau ở vị trí 1 bit. Việc gán này được gọi là mã Gray. Hình 2-18 cho thấy chòm sao QAM-16 đã được gán mã Gray. Bây giờ nếu đầu thu giải mã sai ký hiệu, nó sẽ chỉ gây ra một lỗi bit trong trường hợp mong đợi là ký hiệu đã giải mã gần với ký hiệu được truyền đi.

![](images/61b8756cf8628e8c094ca047480e0e9fd6e93fadf7121ecea97faeb22c08415a.jpg)

Khi 1101 được gửi: 

<table><tr><td>Point</td><td>Decodes as</td><td>Bit errors</td></tr><tr><td>A</td><td>1101</td><td>0</td></tr><tr><td>B</td><td>1100</td><td>1</td></tr><tr><td>C</td><td>1001</td><td>1</td></tr><tr><td>D</td><td>1111</td><td>1</td></tr><tr><td>E</td><td>0101</td><td>1</td></tr></table>

Hình 2-18. QAM-16 có mã màu xám.

# 2.4.4 Ghép kênh

Các sơ đồ điều chế mà chúng ta đã thấy cho phép chúng ta gửi một tín hiệu để truyền các bit dọc theo một liên kết có dây hoặc không dây, nhưng chúng chỉ mô tả cách truyền từng luồng bit một. Trong thực tế, tính kinh tế theo quy mô đóng một vai trò quan trọng trong cách chúng ta sử dụng mạng: về cơ bản, chi phí để lắp đặt và duy trì một đường truyền băng thông rộng bằng với một đường băng thông thấp giữa hai văn phòng khác nhau (tức là chi phí đi từ việc đào rãnh chứ không phải từ loại cáp hay sợi nào đi vào nó).

# Ghép kênh phân chia tần số

FDM (Frequency Division Multiplexing-Phân chia tần số) tận dụng việc truyền qua băng thông để chia sẻ một kênh. Nó chia phổ thành các băng tần, mỗi người dùng có quyền sở hữu riêng một băng tần để gửi tín hiệu. Phát thanh AM minh hoạ cho FDM. Phổ được phân bổ là khoảng 1 MHz, khoảng 500 đến 1500 kHz. Các tần số khác nhau được phân bổ cho các kênh logic khác nhau (các trạm), mỗi tần số hoạt động trong một phần của phổ, với sự phân tách giữa

Để có ví dụ chi tiết hơn, trong Hình 2-19, chúng ta thấy ba kênh điện thoại cấp giọng nói được ghép kênh bằng FDM. Bộ lọc giới hạn băng thông có thể sử dụng đến khoảng 3100 Hz trên mỗi kênh cấp giọng nói. Khi nhiều kênh được ghép kênh với nhau, 4000 Hz được phân bổ cho mỗi kênh. Băng thông dư thừa được gọi là băng bảo vệ.

Nó giữ cho các kênh được tách biệt. Đầu tiên, các kênh thoại được tăng tần số, mỗi kênh có tần số khác nhau. Sau đó chúng có thể được kết hợp bởi vì không có hai kênh nào chiếm cùng một phần của quang phổ. Lưu ý rằng mặc dù có những khoảng trống giữa các kênh nhờ các dải bảo vệ, vẫn có một số chồng chéo giữa các kênh liền kề. Sự chồng chéo là do các bộ lọc thực sự không có cạnh sắc lý tưởng. Điều này có nghĩa là một sự tăng đột biến mạnh ở rìa của một kênh sẽ được cảm nhận ở kênh liền kề dưới dạng nhiễu không nhiệt.

![](images/e1f3a8a7136fdb188e0d9c1f056cb854757a9eebc6c5ba7e9e381cd206e46422.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tần số (kHz) | Hệ số suy giảm kênh 1 | Hệ số suy giảm kênh 2 | Hệ số suy giảm kênh 3 |
| --------------- | ---------------------------- | ---------------------------- | ---------------------------- |
| 300 | 1 | 1 | 1 |
| 3100 | 1 | 1 | 1 |
| 60 | 0 | 0 | 0 |
| 64 | 0 | 0 | 0 |
| 68 | 0 | 0 | 1 |
| 72 | 0 | 0 | 1 |
</details>

Hình 2-19. Ghép kênh phân chia tần số. (a) Băng thông ban đầu. (b) Băng thông tăng theo tần số. (c) Kênh ghép kênh.

Phương án này đã được sử dụng để ghép kênh các cuộc gọi trong hệ thống điện thoại trong nhiều năm, nhưng việc ghép kênh theo thời gian hiện được ưa thích thay thế.Tuy nhiên, FDM tiếp tục được sử dụng trong các mạng điện thoại, cũng như các mạng di động, mạng không dây mặt đất và vệ tinh ở mức độ chi tiết cao hơn.

Khi gửi dữ liệu số, có thể phân chia phổ một cách hiệu quả mà không cần sử dụng băng tần bảo vệ. Trong OFDM (Orthogonal Frequency Division Multiplexing - Phân chia tần số trực giao), băng thông kênh được chia thành nhiều sóng con gửi dữ liệu độc lập (ví dụ QAM ). Các sóng con được đóng gói chặt chẽ với nhau trong miền tần số. Như vậy, tín hiệu từ mỗi sóng con mở rộng sang các sóng con liền kề. Tuy nhiên, như hình 2-20, đáp ứng tần số của mỗi sóng con được thiết

![](images/e9b9e70b1f03a3d9e5c2e108120423f6ceb2312cfcb9555591a733cefa300b9e.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tần số | Quyền lực |
| --------- | ----- |
| f₁ | 0 |
| f₂ | 0 |
| f₃ | 0 |
| f₄ | 0 |
| f₅ | 0 |
</details>

Hình 2-20. Ghép kênh phân chia tần số trực giao (OFDM).

OFDM đã có từ lâu, nhưng chỉ bắt đầu được áp dụng vào đầu những năm 2000, sau khi nhận ra có thể áp dụng OFDM hiệu quả theo biến đổi Fourier của dữ liệu số trên tất cả các sóng mang (thay vì điều chỉnh riêng từng sóng mang ). OFDM được sử dụng trong các hệ thống 802.11, mạng cáp, mạng đường dây điện và hệ thống di động thế hệ thứ tư (4G ). Thông thường, một luồng thông tin số có tốc độ cao được chia thành nhiều luồng tốc độ thấp được

# Ghép kênh phân chia thời gian

Một cách thay thế FDM là TDM (Time Division Multiplexing ). Ở đây, người dùng thay phiên nhau (theo kiểu vòng lặp) mỗi người định kỳ nhận toàn bộ băng thông trong một khoảng thời gian nhất định. Một ví dụ về ba luồng được ghép kênh với TDM được hiển thị trong Hình 2-21. Bits từ mỗi luồng nhập vào được lấy trong một khoảng thời gian cố định và xuất vào luồng tổng hợp. Luồng này chạy với tốc độ tổng của từng luồng riêng lẻ. Để làm được điều này, các luồng phải được đồng bộ hoá theo thời gian. Có thể thêm các khoảng thời gian bảo vệ nhỏ (tương tự băng tần bảo vệ) để điều chỉnh các biến thiên thời gian nhỏ.

TDM được sử dụng rộng rãi như kỹ thuật chủ chốt trong mạng điện thoại và di động. Để tránh nhầm lẫn, chúng ta hãy làm rõ rằng nó khá khác với STDM (Statistical Time Division Multiplexing-Phân chia thời gian thống kê).

![](images/af315e8bb7016cdc54b42ff779286eb70382d1ae75d225c6c584be8b87525323.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["1"] --> B["Bộ ghép kênh TDM quay vòng"]
C["2"] --> B
D["3"] --> B
B --> E["2"]
E --> F["1"]
F --> G["3"]
G --> H["2"]
H --> I["1"]
Tôi --> J["3"]
J --> K["2"]
K --> L["Đầu Ra"]
tô màu kiểu B:#f9f,đột quỵ:#333
lưu ý đúng thời gian B Guard
```
</details>

Hình 2-21. Ghép kênh phân chia thời gian (TDM).

# Ghép kênh phân chia mã

Có một loại ghép kênh thứ ba hoạt động theo một cách hoàn toàn khác so với FDM và TDM. CDM (Code Division Multiplexing) là một hình thức truyền thông phổ lan rộng trong đó tín hiệu băng hẹp được lan truyền trên một băng tần rộng hơn. Điều này có thể làm cho nó chịu được nhiễu hơn, cũng như cho phép nhiều tín hiệu từ những người dùng khác nhau chia sẻ cùng một băng tần.Bởi vì ghép kênh phân chia mã chủ yếu được sử dụng cho mục đích sau, nó thường được gọi là CDMA (Code Division Multiple Access).

CDMA cho phép mỗi trạm truyền trên toàn bộ phổ tần số mọi lúc. Nhiều lần truyền đồng thời được phân tách bằng lý thuyết mã hóa. Trước khi đi vào thuật toán, chúng ta hãy xem xét một sự tương đồng: một phòng chờ sân bay với nhiều cặp người trò chuyện. TDM tương đương với các cặp người trong phòng thay phiên nhau nói. FDM tương đương với các cặp người nói ở các cao độ khác nhau, một số cao độ và một số thấp độ sao cho mỗi cặp có thể giữ cuộc trò chuyện riêng của mình cùng một lúc nhưng độc lập với những cặp khác. CDMA phần nào tương đương với mỗi cặp người nói cùng một lúc, nhưng bằng một ngôn ngữ khác. Cặp đôi nói tiếng Pháp chỉ nói tiếng Pháp, từ chối mọi thứ không phải tiếng Pháp như tiếng ồn. Do đó, chìa khóa của CDMA là có thể trích xuất tín hiệu mong muốn trong khi từ chối mọi thứ khác như tiếng ồn ngẫu nhiên. Mô tả CDMA hơi đơn giản hơn một chút.

Trong CDMA, mỗi bit thời gian được chia nhỏ thành các khoảng ngắn m gọi là các chip, được nhân với dãy dữ liệu gốc (các chip là một dãy bit, nhưng được gọi là chip để không bị nhầm lẫn với các bit của thông điệp thực tế).

Để truyền 1 bit, một trạm gửi chuỗi chip của nó. Để truyền 0 bit, nó gửi phủ định chuỗi chip của nó. Không có mẫu nào khác được phép. Vì vậy, với m = 8, nếu trạm A được gán chuỗi chip

/$(-1 - 1 - 1 + 1 + 1 - 1 + 1 + 1)$
/
Nó có thể gửi 1 bit bằng cách truyền chuỗi chip và 0 bằng cách truyền phần bổ sung của nó:

/$(+1 + 1 + 1 - 1 - 1 + 1 - 1 - 1)$
/
Nó thực sự là những mức điện thế được gửi đi, nhưng nó đủ để chúng ta suy nghĩ theo những chuỗi.
