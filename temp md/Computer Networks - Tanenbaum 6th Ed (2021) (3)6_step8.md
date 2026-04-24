ted, bên nào sau đây có thể thấy tất cả các tìm kiếm DNS của bạn từ thiết bị cục bộ của bạn? Nếu DNS được mã hóa bằng DoH hoặc DoT, ai có thể thấy các tìm kiếm DNS?

10. Nathan muốn có một tên miền gốc và sử dụng một chương trình ngẫu nhiên để tạo ra một tên miền thứ cấp cho mình. Anh ta muốn đăng ký tên miền này vào tên miền chung của com. Tên miền được tạo ra có độ dài 253 ký tự. Liệu nhà đăng ký com có cho phép đăng ký tên miền này không?
11. Một máy có một tên DNS duy nhất có thể có nhiều địa chỉ IP không? Làm thế nào điều này có thể xảy ra?
12. Số lượng công ty có trang web tăng vọt trong những năm gần đây. Kết quả là hàng nghìn công ty đã đăng ký tên miền trên trang web, gây ra gánh nặng cho máy chủ cấp cao nhất của tên miền này. Hãy đề xuất một cách để giải quyết vấn đề này mà không thay đổi cách đặt tên (nghĩa là không giới thiệu tên miền cấp cao mới ). Giải pháp của bạn có thể yêu cầu thay đổi mã máy khách.
13. Một số hệ thống email hỗ trợ trường Content Return (Trả lại nội dung) : trường tiêu đề. Trường này xác định liệu nội dung thư có được trả lại trong trường hợp không được chuyển đi hay không. Trường này thuộc về phong bì hay tiêu đề?
14. Bạn nhận được một email đáng ngờ và nghi ngờ rằng nó được gửi bởi một kẻ xấu. Trường FROM (TỪ) trong email cho biết email được gửi bởi một người mà bạn tin tưởng. Bạn có thể tin tưởng nội dung của email không? Bạn có thể làm gì hơn để kiểm tra tính xác thực của nó?
15. Hệ thống thư điện tử cần có danh bạ để tra cứu được địa chỉ thư điện tử của người dùng. Để xây dựng danh bạ, tên nên được chia thành các thành phần chuẩn (ví dụ: tên, họ) để có thể tìm kiếm được. Thảo luận một số vấn đề cần giải quyết để có một tiêu chuẩn toàn cầu có thể chấp nhận được.
16. Một công ty luật lớn, có nhiều nhân viên, sẽ cung cấp một địa chỉ email duy nhất cho mỗi nhân viên. Địa chỉ email của mỗi nhân viên là <login>@lawfirm.com. Tuy nhiên, công ty không xác định rõ ràng định dạng đăng nhập. Do đó, một số nhân viên sử dụng tên họ làm tên đăng nhập, một số nhân viên sử dụng họ, một số nhân viên sử dụng tên viết tắt, v. v... Công ty muốn tạo ra một định dạng cố định, ví dụ:

firstname.lastname@lawfirm.com,

Có thể sử dụng email của tất cả nhân viên. Làm thế nào để thực hiện điều này mà không làm rung chuyển công ty?

17. Một tập tin nhị phân có độ dài 4560 byte. Nó sẽ dài bao nhiêu nếu được mã hóa bằng bảng mã base64, với một cặp CR+LF được chèn sau mỗi 110 byte được gửi và ở cuối?
18. Một chuỗi ASCII 100 byte được mã hóa dùng base64. Chuỗi kết quả có độ dài bao nhiêu?
19. Bạn học của bạn mã hoá chuỗi ASCII "ascii" bằng base64, kết quả là "YXNjaWJ". Hiển thị sai sót trong quá trình mã hoá, và đưa ra mã hoá chính xác của chuỗi.
20. Bạn đang xây dựng một ứng dụng nhắn tin tức thời cho bài tập về mạng máy tính trong phòng thí nghiệm. Ứng dụng này phải có khả năng truyền văn bản và tập tin nhị phân ASCII. Thật không may, một sinh viên khác trong nhóm của bạn đã nộp mã máy chủ mà không có sự hỗ trợ của ứng dụng này.

đang thực hiện một tính năng để truyền tập tin nhị phân. Bạn vẫn còn có thể thực hiện tính năng này bằng cách thay đổi mã máy khách không?

21. Trong bất kỳ tiêu chuẩn nào, chẳng hạn như RFC 5322, cần có ngữ pháp chính xác về những gì được phép để các cách thực thi khác nhau có thể kết hợp với nhau. Ngay cả những mục đơn giản cũng phải được xác định cẩn thận. Các tiêu đề SMTP cho phép khoảng trắng giữa các đồng tiền ảo. Đưa ra hai định nghĩa hợp lý về khoảng trắng giữa các đồng tiền ảo.
22. Hãy nêu tên năm loại MIME không được liệt kê trong cuốn sách này. Bạn có thể kiểm tra trình duyệt web hoặc Internet để biết thông tin.
Giả sử bạn muốn gửi một tập tin MP3 cho một người bạn, nhưng nhà mạng của người bạn đó giới hạn dung lượng của mỗi tin nhắn đến là 1 MB và tập tin MP3 là 4 MB. Có cách nào để xử lý tình huống này bằng cách sử dụng RFC 5322 và MIME không?
24. IMAP cho phép người dùng lấy và tải email từ hộp thư từ xa. Có phải điều này có nghĩa là định dạng nội bộ của hộp thư phải được chuẩn hóa để bất kỳ chương trình IMAP nào ở phía máy khách đều có thể đọc hộp thư trên bất kỳ máy chủ thư nào? Hãy thảo luận câu trả lời của bạn.
25. Mặc dù không được đề cập trong văn bản, một dạng thay thế cho URL là dùng địa chỉ IP thay cho tên DNS của nó. Hãy dùng thông tin này để giải thích tại sao tên DNS không thể kết thúc bằng chữ số.
Hãy tưởng tượng rằng ai đó trong khoa toán ở Stanford vừa viết một tài liệu mới bao gồm cả một chứng minh rằng anh ta muốn FTP phân phối cho các đồng nghiệp xem xét. Anh ta đặt chương trình vào thư mục FTP ftp/pub/forReview/newProof.pdf. URL của chương trình này có thể là gì?
Hãy tưởng tượng một trang web cần 3 giây để tải bằng HTTP với một kết nối liên tục và các yêu cầu tuần tự. Trong 3 giây này, 150 msec được dùng để thiết lập kết nối và nhận được phản hồi đầu tiên. Nạp cùng một trang web bằng các yêu cầu được truyền qua ống dẫn mất 200 msec. Giả sử rằng việc gửi một yêu cầu là tức thời, và thời gian giữa yêu cầu và phản hồi là bằng nhau cho tất cả các yêu cầu. Có bao nhiêu yêu cầu được thực hiện khi lấy trang web này?
28. Bạn đang xây dựng một ứng dụng được kết nối mạng cho bài tập về mạng máy tính trong phòng thí nghiệm. Một sinh viên khác trong nhóm của bạn nói rằng, vì hệ thống của bạn giao tiếp thông qua HTTP, chạy qua TCP, nên hệ thống của bạn không cần tính đến khả năng giao tiếp giữa các máy chủ bị hỏng. Bạn sẽ nói gì với đồng đội của mình?
29. Đối với mỗi ứng dụng sau, hãy nói liệu (1) có thể và (2) sử dụng một kịch bản PHP hoặc JavaScript tốt hơn, và tại sao:

(a) Hiển thị lịch cho bất kỳ tháng nào được yêu cầu kể từ tháng 9 năm 1752.
(b) Niêm yết lịch bay từ Amsterdam đến New York.
(c) Vẽ đồ thị đa thức từ các hệ số do người dùng cung cấp.

30. Tiêu đề If-Modified-Since (Nếu-Điều-Thay-Since) có thể được dùng để kiểm tra xem một trang lưu trữ còn hợp lệ hay không. Có thể yêu cầu những trang chứa hình ảnh, âm thanh, video, v. v. cũng như HTML. Bạn có nghĩ rằng kỹ thuật này hiệu quả hơn hay tệ hơn đối với hình ảnh JPEG so với HTML? Hãy suy nghĩ cẩn thận về ý nghĩa của từ " hiệu quả " và giải thích câu trả lời của bạn.

31. Bạn yêu cầu một trang web từ máy chủ. Phản hồi của máy chủ bao gồm phần đầu Hạn dùng (USE ),

có giá trị được đặt cho một ngày trong tương lai. Sau năm phút, bạn yêu cầu cùng một trang từ cùng một máy chủ. Máy chủ có thể gửi cho bạn một phiên bản mới hơn của trang đó không? Hãy giải thích tại sao (không).

32. Liệu một nhà mạng ISP có thể hoạt động như một CDN? Nếu có thì nó sẽ hoạt động như thế nào? Nếu không thì ý tưởng đó có gì sai?
33. Đĩa CD âm thanh mã hóa âm nhạc ở 44.000 Hz với mẫu 16-bit. Liệu có hợp lý không khi tạo ra âm thanh chất lượng cao hơn bằng cách lấy mẫu ở 176.000 Hz với mẫu 16-bit? Còn 44.000 Hz với mẫu 24-bit thì sao?
34. Giả sử không dùng phương pháp nén cho đĩa CD âm thanh. Cần phải có bao nhiêu MB dữ liệu trong đĩa CD để có thể phát được 2 giờ nhạc?
35. Liệu một mô hình psychoacoustic có thể được sử dụng để giảm băng thông cần thiết cho điện thoại Internet? Nếu vậy, những điều kiện nào, nếu có, sẽ phải được đáp ứng để làm cho nó hoạt động? Nếu không, tại sao không?
36. Một máy chủ lưu trữ một phòng chat phổ biến sẽ gửi dữ liệu tới khách hàng của mình với tốc độ 32 kb/g. Nếu dữ liệu này đến được khách hàng sau mỗi 100 msec, kích thước gói tin mà máy chủ sử dụng là bao nhiêu? Kích thước gói tin là bao nhiêu nếu khách hàng nhận được dữ liệu mỗi giây?
Một máy chủ truyền phát âm thanh có " khoảng cách " một chiều 100 msec tới một trình phát đa phương tiện. Nó xuất ra 1 Mbps. Nếu trình phát đa phương tiện có bộ đệm 2MB, bạn có thể nói gì về vị trí của điểm nước thấp và điểm nước cao?
38. Bạn đang truyền tải một đoạn video dài 5 phút và nhận được 80 Mbps dữ liệu được mã hóa mỗi giây, với tỉ lệ nén là 200: 1. Đoạn video có độ phân giải là

/$2000 \times 1000$
/
Sau 40 giây, kết nối Internet của bạn bị hỏng. Bạn có thể xem video để hoàn thành?
Giả sử một phương tiện truyền dẫn không dây mất rất nhiều gói tin. Làm thế nào để truyền tải âm thanh chất lượng CD không nén đến nỗi một gói tin bị mất dẫn đến âm thanh chất lượng thấp hơn nhưng không có khoảng trống trong âm nhạc?
40. Trong văn bản chúng ta đã thảo luận một lược đồ chuyển đổi cho video được hiển thị trong Hình 7-34. Liệu lược đồ này cũng hoạt động cho âm thanh thuần túy? Tại sao hay tại sao không?
41. Phát âm thanh và video thời gian thực phải suôn sẻ. Độ trễ đầu cuối và jitter gói là hai yếu tố ảnh hưởng đến trải nghiệm người dùng. Về cơ bản, chúng có giống nhau không? Trong những hoàn cảnh nào thì mỗi yếu tố đó đều có thể được sử dụng? Có thể chống lại cả hai yếu tố đó không, và nếu có thì bằng cách nào?
42. Tốc độ bit để truyền không nén là bao nhiêu

/$1200 \times 800$
/
pixel khung màu với 16 bit/pixel ở tốc độ 50 khung hình/giây?   
43. Tỷ lệ nén cần thiết để gửi một video 4K trên kênh 80 Mbps? Giả sử rằng video phát ở tốc độ 60 khung hình/giây, và mỗi giá trị điểm ảnh được lưu trữ trong 3 byte.
Giả sử một hệ thống DASH với 50 khung hình/giây chia một video thành các đoạn 10 giây, mỗi đoạn có chính xác 500 khung hình. Bạn có thấy vấn đề nào ở đây không?

Nếu bạn thấy vấn đề, làm thế nào để khắc phục?

45. Một lỗi 1-bit trong một khung MPEG có ảnh hưởng nhiều hơn khung mà lỗi xảy ra không? Hãy giải thích câu trả lời của bạn.
46. Hãy tưởng tượng một dịch vụ phát video quyết định sử dụng UDP thay vì TCP. Các gói UDP có thể đến theo một thứ tự khác với thứ tự mà chúng được gửi đi. Điều này gây ra vấn đề gì và làm thế nào để giải quyết? Giải pháp của bạn đưa ra những rắc rối gì, nếu có?
47. Khi làm việc tại một công ty truyền bá trò chơi, một đồng nghiệp đề xuất tạo ra một giao thức lớp vận chuyển mới khắc phục những thiếu sót của TCP và UDP, và đảm bảo độ trễ và jitter thấp cho các ứng dụng đa phương tiện. Giải thích tại sao điều này sẽ không hoạt động.
48. Hãy xem xét một máy chủ video 50.000 khách hàng, nơi mỗi khách hàng xem ba bộ phim mỗi tháng. Hai phần ba số phim được phát vào lúc 9 giờ tối. Máy chủ phải truyền tải cùng lúc bao nhiêu bộ phim trong khoảng thời gian này? Nếu mỗi bộ phim cần 6 Mbps, máy chủ cần bao nhiêu kết nối OC-12 với mạng lưới?
49. Giả sử định luật Zipf đúng với việc truy cập vào một máy chủ video gồm 10.000 bộ phim. Nếu máy chủ chứa 1.000 bộ phim phổ biến nhất trong bộ nhớ và 9.000 bộ phim còn lại trên đĩa, hãy đưa ra một biểu thức cho phần của tất cả các tham chiếu sẽ có trong bộ nhớ. Viết một chương trình nhỏ để đánh giá biểu thức này bằng số.
50. Một trang web nổi tiếng lưu trữ 2 tỷ video. Nếu sự nổi tiếng của video theo sau một phân phối Zipf, tỷ lệ lượt xem của video nào sẽ lọt vào top 10 video?
51. Một trong những ưu điểm của hệ thống ngang hàng là thường không có điểm trung tâm kiểm soát, khiến các hệ thống này trở nên linh hoạt khi gặp sự cố. Hãy giải thích tại sao BitTorrent không được phi tập trung hoàn toàn.
52. Một số trang thông tin điện tử đã đăng ký tên miền là tên viết tắt của các trang thông tin điện tử phổ biến của doanh nghiệp, ví dụ: www.microsfot.com. Liệt kê ít nhất năm tên miền như vậy.
53. Nhiều người đã đăng ký tên DNS bao gồm www.word.com, trong đó word là một từ phổ biến. Đối với mỗi danh mục sau, liệt kê năm trang web như vậy và tóm tắt ngắn gọn nó là gì (ví dụ: www.stomach.com thuộc về một bác sĩ chuyên khoa dạ dày-ruột ở Long Island).
54. Giải thích một số lý do tại sao một khách hàng của BitTorrent có thể lừa dối hoặc nói dối và cách thức thực hiện điều đó.

# 8

# AN NINH MẠNG

Trong vài thập kỷ đầu tiên tồn tại, mạng máy tính chủ yếu được các nhà nghiên cứu đại học sử dụng để gửi email và nhân viên công ty dùng để chia sẻ máy in. Trong những điều kiện này, an ninh mạng không được chú ý nhiều. Nhưng giờ đây, khi hàng triệu người dân bình thường đang sử dụng mạng để ngân hàng, mua sắm và khai thuế, và điểm yếu sau điểm yếu đã được tìm thấy, an ninh mạng đã trở thành một vấn đề với quy mô lớn. Trong chương này, chúng ta sẽ nghiên cứu an ninh mạng từ nhiều góc độ, chỉ ra nhiều cạm bẫy, và thảo luận về nhiều thuật toán và giao thức để làm cho mạng an toàn hơn.

Trong lịch sử, hack mạng đã tồn tại từ rất lâu trước khi có Internet. Thay vào đó, mạng điện thoại là mục tiêu và làm rối loạn giao thức tín hiệu được gọi là đảo ngược điện thoại. Đảo ngược điện thoại bắt đầu vào cuối những năm 1950, và thực sự cất cánh vào những năm 1960 và 1970. Trong những ngày đó, tín hiệu điều khiển được sử dụng để ủy quyền và định tuyến cuộc gọi, vẫn còn "trong băng tần": công ty điện thoại sử dụng âm thanh ở tần số cụ thể trong cùng kênh với giao tiếp bằng

Một trong những người gọi điện thoại nổi tiếng nhất là John Draper, một nhân vật gây tranh cãi đã phát hiện ra rằng tiếng còi đồ chơi có trong hộp ngũ cốc Cap 'n Crunch vào cuối những năm 1960 phát ra âm thanh chính xác 2600 Hz tình cờ là tần số mà A T&T đã sử dụng để cho phép các cuộc gọi đường dài. Sử dụng còi, Draper có thể thực hiện các cuộc gọi đường dài miễn phí. Draper được biết đến như Captain Crunch và sử dụng còi để xây dựng cái gọi là hộp màu xanh để xâm nhập vào điện thoại

Trong một cuộc họp báo vào tháng 10 năm 1974, Draper bị bắt vì gian lận phí và phải vào tù, nhưng không phải trước khi ông truyền cảm hứng cho hai nhà tiên phong khác ở khu vực Vịnh, Steve Wozniak và Steve Jobs, cũng tham gia vào việc phá hủy điện thoại và xây dựng những chiếc hộp màu xanh của riêng họ, cũng như ở giai đoạn sau, một chiếc máy tính mà họ quyết định gọi là Apple. Theo Wozniak, sẽ không có Apple nếu không có Captain Crunch.

An ninh là một chủ đề rộng lớn và bao gồm vô số tội lỗi. Ở dạng đơn giản nhất, nó liên quan đến việc đảm bảo rằng những người tò mò không thể đọc, hoặc tệ hơn, sửa đổi bí mật tin nhắn dành cho người nhận khác. Nó cũng liên quan đến những kẻ tấn công cố gắng phá hoại các dịch vụ mạng thiết yếu như BGP hoặc DNS, làm cho các liên kết hoặc dịch vụ mạng không có sẵn hoặc truy cập các dịch vụ từ xa mà họ không được phép sử dụng. Một chủ đề khác được quan tâm là làm thế nào để biết liệu tin nhắn đó được cho là từ IRS "Thanh toán trước thứ Sáu, hoặc khác" thực sự là từ IRS chứ không phải Mafia. An ninh cũng đề cập đến các vấn đề về các tin nhắn hợp pháp bị bắt và phát lại, và với những người sau đó cố gắng phủ nhận rằng họ đã gửi một số tin nhắn nhất định.

Hầu hết các vấn đề an ninh đều do những kẻ xấu cố tình gây ra, nhằm thu lợi, gây chú ý hoặc làm hại ai đó. Một vài thủ phạm phổ biến nhất được liệt kê trong Hình 8-1. Từ danh sách này, chúng ta có thể thấy rõ rằng để làm cho mạng an toàn, không chỉ là giữ cho nó không bị lỗi lập trình, mà còn phải khôn khéo hơn những kẻ thù thông minh, tận tâm và đôi khi được tài trợ tốt. Các biện pháp ngăn chặn những kẻ tấn công ngẫu nhiên sẽ ít ảnh hưởng đến những kẻ nghiêm trọng.

Trong một bài báo đăng trên USENIX; Login: James Mickens của Microsoft (và giờ là giáo sư tại Đại học Harvard) đã lập luận rằng bạn nên phân biệt giữa những kẻ tấn công hàng ngày và các dịch vụ tình báo tinh vi. Nếu bạn lo lắng về những kẻ thù tầm thường, bạn sẽ ổn với những hiểu biết thông thường và các biện pháp an ninh cơ bản. Mickens đã giải thích một cách hùng hồn sự khác biệt này: '

"Nếu đối thủ của bạn là Mossad, bạn sẽ chết và bạn không thể làm gì về điều đó. Mossad không sợ hãi bởi thực tế là bạn sử dụng https://. Nếu Mossad muốn dữ liệu của bạn, họ sẽ sử dụng một máy bay không người lái để thay thế điện thoại di động của bạn bằng một mảnh uranium có hình dạng giống như điện thoại di động, và khi bạn chết vì khối u chứa đầy khối u, họ sẽ tổ chức một cuộc họp báo và nói "Không phải chúng tôi" khi họ mặc áo phông có dòng chữ "Điều đó rõ ràng là của chúng tôi" và sau đó họ sẽ mua tất cả các thứ của bạn tại cuộc bán bất động sản của bạn để họ có thể trực tiếp xem ảnh kỳ nghỉ của bạn thay vì đọc email chán ngắt của bạn về họ."

Quan điểm của Mickens là những kẻ tấn công tinh vi có những phương tiện tiên tiến để làm tổn hại hệ thống của bạn và ngăn chặn chúng là rất khó khăn. Ngoài ra, hồ sơ cảnh sát cho thấy các cuộc tấn công gây thiệt hại nhất thường do những người trong cuộc gây ra. Hệ thống an ninh nên được thiết kế phù hợp.

<table><tr><td>Adversary</td><td>Goal</td></tr><tr><td>Student</td><td>To have fun snooping on people’s email</td></tr><tr><td>Cracker</td><td>To test someone’s security system; steal data</td></tr><tr><td>Sales rep</td><td>To claim to represent all of Europe, not just Andorra</td></tr><tr><td>Corporation</td><td>To discover a competitor’s strategic marketing plan</td></tr><tr><td>Ex-employee</td><td>To get revenge for being fired</td></tr><tr><td>Accountant</td><td>To embezzle money from a company</td></tr><tr><td>Stockbroker</td><td>To deny a promise made to a customer by email</td></tr><tr><td>Identity thief</td><td>To steal credit card numbers for sale</td></tr><tr><td>Government</td><td>To learn an enemy’s military or industrial secrets</td></tr><tr><td>Terrorist</td><td>To steal biological warfare secrets</td></tr></table>

Hình 8-1. Một số người có thể gây ra vấn đề an ninh và lý do tại sao.

# 8.1 CƠ BẢN VỀ AN NINH MẠNG

Cách cổ điển để giải quyết các vấn đề an ninh mạng là phân biệt ba đặc tính bảo mật thiết yếu: tính bảo mật, tính toàn vẹn và tính sẵn có. Chữ viết tắt phổ biến CIA có lẽ hơi đáng tiếc, vì trong quá khứ, cách viết tắt phổ biến của từ này không hề ngượng ngùng khi vi phạm các đặc tính đó. Tính bảo mật liên quan đến việc giữ thông tin tránh xa những người dùng không được phép. Đây là điều thường xuất hiện khi mọi người nghĩ về an ninh mạng. Tính chính trực là đảm bảo rằng thông tin bạn nhận được thực sự là thông tin được gửi đi chứ không phải là thứ mà đối thủ của bạn sửa đổi. Tính sẵn có liên quan đến việc ngăn chặn các hệ thống và dịch vụ không thể sử dụng được do sự cố, tình trạng quá tải hoặc cấu trúc sai có chủ ý. Một ví dụ điển hình về nỗ lực nhằm thỏa hiệp tính sẵn có là các cuộc tấn công từ chối dịch vụ thường tàn phá các mục tiêu có giá trị cao như ngân hàng, hàng không và trường trung học địa phương trong thời gian thi cử. Ngoài bộ ba chiến lược cổ điển về tính bảo mật, tính toàn vẹn và tính sẵn có chi phối lĩnh vực bảo mật, còn có những vấn đề khác đóng vai trò quan trọng. Cụ thể, xác thực liên quan đến việc xác định bạn đang nói chuyện với ai trước khi tiết lộ thông tin nhạy cảm hoặc tham gia vào một thỏa thuận kinh doanh. Cuối cùng, không chối bỏ liên quan đến chữ ký: làm thế nào để bạn chứng minh rằng khách hàng của bạn đã đặt hàng điện tử với 10 triệu dùi cui tay trái với giá 89 xu mỗi dùi cui, sau đó anh ta tuyên bố giá là 69 xu? Hoặc có thể anh ta tuyên bố rằng anh ta chưa bao giờ đặt hàng sau khi thấy một công ty Trung Quốc đang tràn ngập thị trường với dùi cui tay trái với giá 49 xu.

Tất cả những vấn đề này cũng xảy ra trong các hệ thống truyền thống, nhưng có một số khác biệt đáng kể. Tính chính trực và bí mật đạt được bằng cách sử dụng thư bảo đảm và khóa các tài liệu lại. Cướp thư từ ngày nay khó khăn hơn so với thời của Jesse James. Ngoài ra, mọi người thường có thể phân biệt được sự khác nhau giữa một tờ giấy gốc và một tờ giấy trắng.

Hãy thử đổi một tờ séc hợp lệ lấy một tờ giấy bạc và một bản sao chụp, và điều này thường rất quan trọng với họ. Để thử nghiệm, hãy sao chụp một tấm séc hợp lệ. Hãy thử đổi tiền mặt cho tờ séc gốc tại ngân hàng của bạn vào thứ Hai. Bây giờ hãy thử đổi tiền mặt cho tấm séc sao chụp vào thứ Ba. Hãy quan sát sự khác biệt trong cách thức hoạt động của ngân hàng.

Đối với việc xác thực, mọi người xác thực người khác bằng nhiều cách khác nhau, bao gồm nhận dạng khuôn mặt, giọng nói và chữ viết tay của họ. Bằng chứng ký được xử lý bằng chữ ký trên giấy tiêu đề, dấu nâng lên, v. v. Việc giả mạo thường có thể được phát hiện bằng chữ viết tay, mực và chuyên gia giấy. Không có lựa chọn nào trong số này có sẵn trên điện tử. Rõ ràng, cần có các giải pháp khác.

Trước khi đi sâu vào các giải pháp, cần dành một vài phút để xem xét vị trí của an ninh mạng trong ngăn xếp giao thức. Có lẽ không có một vị trí duy nhất. Mỗi lớp đều có một thứ để đóng góp. Trong lớp vật lý, nghe lén có thể bị xóa bằng cách bao bọc đường truyền (hoặc tốt hơn, các sợi quang) trong các ống kim loại kín chứa khí trơ ở áp suất cao. Bất kỳ nỗ lực nào để khoan vào ống sẽ giải phóng một lượng khí, giảm áp suất và kích hoạt báo động. Một số hệ thống quân sự sử dụng kỹ thuật này.

Trong lớp liên kết dữ liệu, gói tin trên một liên kết điểm-điểm có thể được mã hoá khi chúng rời khỏi một máy và được giải mã khi chúng vào một máy khác. Tất cả các chi tiết có thể được xử lý trong lớp liên kết dữ liệu, với các lớp cao hơn không biết những gì đang xảy ra. Giải pháp này bị hỏng khi các gói tin phải đi qua nhiều bộ định tuyến, tuy nhiên, vì các gói tin phải được giải mã tại mỗi bộ định tuyến, để lại chúng dễ bị tấn công từ bên trong bộ định tuyến.Ngoài ra, nó không cho phép một số phiên được bảo vệ (ví dụ, những liên quan đến mua hàng trực tuyến bằng thẻ tín dụng) và những phiên khác thì không.Tuy nhiên, mã hoá liên kết, như phương pháp này được gọi, có thể được thêm vào bất kỳ mạng nào một cách dễ dàng và thường hữu ích.

Trong lớp mạng, có thể triển khai tường lửa để ngăn chặn lưu lượng tấn công vào hoặc rời mạng. IPsec, một giao thức bảo mật IP mã hoá các trọng tải gói tin, cũng có chức năng ở lớp này. Ở lớp vận chuyển, toàn bộ kết nối có thể được mã hoá từ đầu đến cuối, nghĩa là quá trình xử lý. Các vấn đề như xác thực người dùng và không từ chối thường được xử lý ở lớp ứng dụng, mặc dù đôi khi (ví dụ, trong trường hợp mạng không dây), xác thực người dùng có thể xảy ra ở các lớp thấp

# 8.1.1 Nguyên tắc bảo mật cơ bản

Mặc dù việc giải quyết các vấn đề an ninh trong tất cả các lớp của ngăn xếp mạng là cần thiết, nhưng rất khó để xác định khi nào bạn giải quyết chúng một cách đầy đủ và khi nào bạn giải quyết tất cả. Nói cách khác, đảm bảo an ninh là rất khó. Thay vào đó, chúng ta cố gắng cải thiện an ninh càng nhiều càng tốt bằng cách áp dụng liên tục một bộ các nguyên tắc an ninh. Các nguyên tắc an ninh cổ điển được xây dựng từ năm 1975 bởi Jerome Saltzer và Michael Schroeder:

Nguyên tắc kinh tế cơ chế. Nguyên tắc này đôi khi được diễn giải như nguyên tắc đơn giản. Các hệ thống phức tạp thường có nhiều lỗi hơn các hệ thống đơn giản. Hơn nữa, người dùng có thể không hiểu rõ chúng và sử dụng chúng sai hoặc không an toàn. Các hệ thống đơn giản là những hệ thống tốt. Ví dụ, PGP (Pretty Good Privacy, xem Mục 8.11) mang lại sự bảo vệ mạnh mẽ cho email. Tuy nhiên, nhiều người dùng thấy nó rườm rà trên thực tế và cho đến nay nó vẫn chưa được áp dụng rộng rãi. Đơn giản cũng giúp giảm thiểu bề mặt tấn công (tất cả những điểm mà kẻ tấn công có thể tương tác với hệ thống để cố gắng thỏa hiệp với nó).
2. Nguyên tắc mặc định an toàn. Giả sử bạn cần tổ chức truy cập một tài nguyên. Tốt hơn hết là bạn nên đưa ra các quy tắc rõ ràng về thời điểm có thể truy cập tài nguyên thay vì cố gắng xác định điều kiện mà theo đó quyền truy cập tài nguyên sẽ bị từ chối. Diễn đạt khác đi: mặc định thiếu quyền sẽ an toàn hơn.
3. Nguyên tắc hòa giải hoàn chỉnh. Mọi sự tiếp cận tới mọi nguồn lực cần phải được kiểm tra quyền hạn. Điều này có nghĩa là chúng ta phải có cách xác định nguồn gốc của một yêu cầu (người yêu cầu).
4. Nguyên tắc tối thiểu về quyền lực. Nguyên tắc này, thường được gọi là POLA, quy định rằng bất kỳ hệ thống (phụ) nào cũng chỉ nên có đủ quyền lực (đặc quyền) để thực hiện nhiệm vụ của nó và không hơn. Do đó, nếu kẻ tấn công thỏa hiệp một hệ thống như vậy, họ chỉ nâng cao đặc quyền của họ lên mức tối thiểu.
5. Nguyên tắc phân chia quyền ưu tiên. Có liên quan chặt chẽ đến điểm trên: tốt hơn nên chia hệ thống thành nhiều thành phần tuân thủ POLA hơn là một thành phần duy nhất với tất cả các quyền ưu tiên kết hợp lại. Một lần nữa, nếu một thành phần bị xâm phạm, kẻ tấn công sẽ bị hạn chế trong những gì họ có thể làm.
Nguyên tắc về cơ chế ít phổ biến nhất. Nguyên tắc này hơi khó hiểu hơn và nói rằng chúng ta nên giảm thiểu số lượng cơ chế chung cho nhiều hơn một người dùng và phụ thuộc vào tất cả người dùng. Hãy nghĩ về nó theo cách này: nếu chúng ta có một lựa chọn giữa việc thực hiện một thói quen mạng trong hệ điều hành, nơi các biến toàn cục của nó được chia sẻ bởi tất cả người dùng, hoặc trong một thư viện không gian người dùng, mà với mọi ý định và mục đích, là riêng tư với tiến trình người dùng, chúng ta nên chọn cách thứ hai. Dữ liệu được chia sẻ trong hệ điều hành cũng có thể phục vụ như một đường dẫn thông tin giữa các người dùng khác nhau. Chúng ta sẽ thấy một ví dụ về điều này trong phần về cướp kết nối TCP.

Nguyên tắc thiết kế mở. Điều này khẳng định rõ ràng và đơn giản rằng thiết kế không được bí mật và khái quát hóa nguyên tắc Kerckhoffs trong mật mã học. Năm 1883, Auguste Kerckhoffs sinh ra ở Hà Lan đã xuất bản hai bài báo về mật mã học quân sự, trong đó nói rằng hệ thống mật mã nên được bảo mật ngay cả khi mọi thứ về hệ thống, trừ chìa khóa, đều là tri thức của công chúng. Nói cách khác, đừng dựa vào "sự an toàn bằng sự tối tăm ", mà hãy giả định rằng đối thủ ngay lập tức quen thuộc với hệ thống của bạn và biết các thuật toán mã hoá và giải mã.

8. Nguyên tắc chấp nhận tâm lý. Nguyên tắc cuối cùng không phải là nguyên tắc kỹ thuật. Các quy tắc và cơ chế bảo mật phải dễ sử dụng và hiểu. Một lần nữa, nhiều triển khai bảo vệ PGP cho email đã thất bại trong nguyên tắc này. Tuy nhiên, khả năng chấp nhận đòi hỏi nhiều hơn. Bên cạnh tính khả dụng của cơ chế, cần phải làm rõ tại sao các quy tắc và cơ chế này lại cần thiết ngay từ đầu.

Một yếu tố quan trọng trong việc đảm bảo an ninh cũng là khái niệm cách ly. Cách ly đảm bảo tách các thành phần (chương trình, hệ thống máy tính hoặc thậm chí toàn bộ mạng) thuộc các miền bảo mật khác nhau hoặc có các đặc quyền khác nhau. Tất cả các tương tác diễn ra giữa các thành phần khác nhau đều được trung gian bằng kiểm tra đặc quyền thích hợp. Cách ly, POLA và kiểm soát chặt chẽ dòng thông tin giữa các thành phần cho phép thiết kế các hệ thống ngăn cách mạnh mẽ.

An ninh mạng bao gồm những mối quan tâm trong lĩnh vực hệ thống và kỹ thuật cũng như những mối quan tâm bắt nguồn từ lý thuyết, toán học và mật mã học. Một ví dụ điển hình về vấn đề an ninh mạng là ping of death (tạm dịch: ping chết chóc ), cho phép kẻ tấn công làm sập các máy chủ trên khắp Internet bằng cách sử dụng các tùy chọn phân mảnh trong IP để tạo ra các gói yêu cầu echo ICMP lớn hơn kích thước gói tin IP tối đa cho phép. Vì bên nhận không bao giờ mong đợi các gói tin lớn như vậy, nên họ dành không đủ bộ nhớ đệm cho tất cả dữ liệu và các byte dư thừa sẽ ghi đè lên dữ liệu khác theo sau bộ đệm trong bộ nhớ. Rõ ràng, đây là một lỗi, thường được gọi là tràn bộ đệm. Một ví dụ về vấn đề mật mã là khóa 40-bit được sử dụng trong mã hóa WEP ban đầu cho các mạng WiFi, có thể dễ dàng bị kẻ tấn công với sức mạnh tính toán đủ mạnh ép buộc.

# 8.1.2 Nguyên tắc tấn công cơ bản

Cách dễ nhất để xây dựng một cuộc thảo luận về các khía cạnh an ninh hệ thống là đặt mình vào vị trí của đối thủ. Vì vậy, sau khi giới thiệu các khía cạnh an ninh cơ bản ở trên, giờ chúng ta hãy xem xét các nguyên tắc cơ bản của các cuộc tấn công.

Từ góc độ kẻ tấn công, an ninh của một hệ thống tự thể hiện như một tập hợp các thách thức mà kẻ tấn công phải giải quyết để đạt được mục tiêu của họ.Có nhiều cách để vi phạm tính bảo mật, tính toàn vẹn, tính sẵn có hoặc bất kỳ bảo mật nào khác

Ví dụ, để phá vỡ tính bảo mật của lưu lượng mạng, kẻ tấn công có thể đột nhập vào hệ thống để đọc dữ liệu trực tiếp, lừa các bên liên lạc gửi dữ liệu không mã hóa và bắt giữ nó, hoặc, trong một kịch bản tham vọng hơn, phá vỡ mã hóa. Tất cả những điều này đều được sử dụng trong thực tế và bao gồm nhiều bước. Chúng ta sẽ đào sâu vào các nguyên tắc cơ bản của các cuộc tấn công ở Mục 8.2. Để xem trước, hãy xem xét các bước và cách tiếp cận khác nhau mà kẻ tấn công có thể sử dụng.

1. Trinh sát. Alexander Graham Bell từng nói: "Chuẩn bị là chìa khóa thành công", và điều này cũng đúng với những kẻ tấn công. Điều đầu tiên bạn làm với tư cách kẻ tấn công là tìm hiểu càng nhiều càng tốt về đối tượng của mình. Trong trường hợp bạn định tấn công bằng thư rác hoặc kỹ thuật xã hội, bạn có thể sẽ muốn dành thời gian để sàng lọc hồ sơ trực tuyến của những người mà bạn muốn lừa gạt để họ từ bỏ thông tin, hoặc thậm chí là tham gia vào một số hoạt động tìm kiếm rác thải kiểu cũ. Tuy nhiên, trong chương này, chúng ta sẽ giới hạn bản thân trong các khía cạnh kỹ thuật của các cuộc tấn công và phòng thủ. Trinh sát trong an ninh mạng là khám phá thông tin có ích cho kẻ tấn công. Chúng ta có thể tiếp cận những cỗ máy nào từ bên ngoài? Sử dụng giao thức nào? Cấu trúc liên kết của mạng là gì? Dịch vụ nào hoạt động trên những cỗ máy đó? Vân vân và vân vân. Chúng ta sẽ thảo luận về trinh sát ở Mục 8.2.1.
2. Ngửi và Ngửi. Một bước quan trọng trong nhiều cuộc tấn công mạng liên quan đến việc chặn các gói tin trên mạng. Chắc chắn nếu thông tin nhạy cảm được gửi " rõ ràng " (không mã hóa) thì khả năng chặn lưu lượng mạng rất hữu ích cho kẻ tấn công, nhưng ngay cả lưu lượng được mã hóa cũng có thể hữu ích-để tìm ra địa chỉ MAC của các bên liên lạc, ai nói chuyện với ai và khi nào, v. v. Hơn nữa, kẻ tấn công cần phải chặn lưu lượng được mã hóa để phá vỡ mã hóa. Vì kẻ tấn công có quyền truy cập vào lưu lượng mạng của người khác nên khả năng ngửi chỉ ra rằng ít nhất các nguyên tắc ít quyền hạn nhất và sự hòa giải hoàn toàn không được thực thi đầy đủ. Ngửi rất dễ dàng trên phương tiện truyền thông như WiFi, nhưng làm thế nào để chặn lưu lượng nếu nó thậm chí không đi qua đường dẫn mà máy tính của bạn được kết nối? Ngửi là chủ đề của Mục 8.2.2.
3. Giả mạo. Một vũ khí cơ bản khác trong tay kẻ tấn công là giả mạo như một người khác. Lưu lượng mạng giả mạo giả mạo có nguồn gốc từ một số máy khác. Chẳng hạn, chúng ta có thể dễ dàng truyền một frame Ethernet hay packet IP với một địa chỉ nguồn khác, như một phương tiện để tránh được một cuộc phòng thủ hay khởi động các cuộc tấn công từ chối dịch vụ, vì các giao thức này rất đơn giản. Tuy nhiên, liệu chúng ta có thể làm như vậy với các giao thức phức tạp như TCP không? Xét cho cùng, nếu bạn gửi một đoạn SYN TCP để thiết lập kết nối tới một máy chủ có địa chỉ IP giả mạo, thì máy chủ sẽ trả lời với đoạn SYN/ACk của nó (giai đoạn thứ hai của thiết lập kết nối) tới địa chỉ IP đó, vì thế trừ khi các giao thức này được thiết lập để truy cập vào một máy chủ khác, nếu không thì chúng ta sẽ không thể làm được điều đó.

Những kẻ tấn công đang ở cùng một đoạn mạng, chúng sẽ không thấy câu trả lời. Nếu không có câu trả lời, chúng sẽ không biết số thứ tự được máy chủ sử dụng và do đó, chúng sẽ không thể liên lạc. Lừa đảo phá vỡ nguyên tắc hòa giải hoàn chỉnh: nếu chúng ta không thể xác định ai đã gửi yêu cầu, chúng ta không thể hòa giải nó một cách thích hợp. Mục 8.2.3 sẽ thảo luận chi tiết về lừa đảo.

4. Gián đoạn. Thành phần thứ ba trong bộ ba CIA của chúng ta, sự sẵn có, cũng ngày càng trở nên quan trọng đối với những kẻ tấn công, với các cuộc tấn công tàn phá DoS (Denial of Service-Dịch vụ liên ngành) vào tất cả các loại tổ chức. Hơn nữa, để đáp ứng với các hệ thống phòng thủ mới, các cuộc tấn công này ngày càng phức tạp hơn. Người ta có thể lập luận rằng các cuộc tấn công DoS lạm dụng thực tế là nguyên tắc cơ chế ít phổ biến nhất không được thực thi nghiêm ngặt-không đủ cách ly. Trong Mục 8.2.4, chúng ta sẽ xem xét sự phát triển của các cuộc tấn công như vậy.

Sử dụng những nền tảng cơ bản này, những kẻ tấn công có thể tạo ra một loạt các cuộc tấn công. Ví dụ, bằng cách sử dụng trinh sát và đánh hơi, những kẻ tấn công có thể tìm ra địa chỉ của một máy tính có thể là nạn nhân và phát hiện ra rằng nó tin tưởng một máy chủ, do đó bất kỳ yêu cầu nào từ máy chủ đó đều được tự động chấp nhận. Bằng một cuộc tấn công từ chối dịch vụ (phản gián ), chúng có thể hạ gục máy chủ thật để đảm bảo nó không phản hồi lại nạn nhân nữa và sau đó gửi các yêu cầu giả mạo có vẻ như bắt nguồn từ máy chủ. Trên thực tế, đây chính xác là cách một trong những cuộc tấn công nổi tiếng nhất trong lịch sử Internet (trên Trung tâm Siêu máy tính San Diego) đã xảy ra. Chúng ta sẽ thảo luận về cuộc tấn công này sau.

# 8.1.3 Từ mối đe dọa đến giải pháp

Sau khi thảo luận về hành động của kẻ tấn công, chúng ta sẽ xem xét khả năng xử lý chúng. Vì hầu hết các cuộc tấn công đều xảy ra trên mạng, cộng đồng bảo mật nhanh chóng nhận ra mạng cũng là nơi tốt để theo dõi các cuộc tấn công. Mục 8.3, chúng ta sẽ xem xét tường lửa, hệ thống phát hiện xâm nhập và các hệ thống phòng thủ tương tự.

Khi Secs. 8.2 và 8.3 giải quyết các vấn đề liên quan đến hệ thống của những kẻ tấn công đang nhúng tay vào các thông tin hoặc hệ thống nhạy cảm, chúng ta sẽ dành Secs. 8.4-8.9 cho các khía cạnh chính thức hơn của an ninh mạng, khi thảo luận về mật mã học và xác thực. Bắt nguồn từ toán học và được triển khai trong các hệ thống máy tính, nhiều nguyên thủy mật mã học giúp đảm bảo rằng ngay cả khi lưu lượng mạng rơi vào tay kẻ xấu, cũng không có gì quá xấu có thể xảy ra.

Chúng tôi tìm hiểu chữ ký số tại Mục 8.7 và quản lý khóa tại Mục 8.8.

Mục 8.9 trình bày vấn đề cơ bản của xác thực an toàn. Xác thực là kỹ thuật ngăn chặn việc lừa đảo: một quá trình xác minh đối tác giao tiếp của mình là ai chứ không phải kẻ mạo danh. Khi an ninh ngày càng trở nên quan trọng, cộng đồng đã phát triển nhiều giao thức xác thực khác nhau. Như chúng ta sẽ thấy, chúng có xu hướng dựa trên mật mã.

Trong các phần tiếp theo của phần xác thực, chúng tôi sẽ khảo sát các ví dụ cụ thể về các giải pháp an ninh mạng (thường dựa trên mã hóa ). Mục 8.10 sẽ thảo luận về các công nghệ mạng cung cấp tính bảo mật truyền thông như IPsec, VPN và bảo mật không dây. Mục 8.11 sẽ xem xét vấn đề bảo mật email, bao gồm giải thích về PGP (Pretty Good Privacy) và S/MIME (Secure Multipurpose Internet Mail Extension ). Mục 8.12 sẽ thảo luận

Cuối cùng, chúng ta sẽ thảo luận về các vấn đề xã hội trong Mục 8.13. Những quyền quan trọng như quyền riêng tư và tự do ngôn luận có ý nghĩa gì? Còn quyền tác giả và bảo vệ quyền sở hữu trí tuệ thì sao? An ninh là một chủ đề quan trọng nên việc xem xét kỹ lưỡng là rất đáng giá.

Trước khi đi sâu vào vấn đề, chúng ta nên nhắc lại rằng bảo mật là cả một lĩnh vực nghiên cứu. Trong chương này, chúng ta chỉ tập trung vào mạng lưới và giao tiếp, chứ không phải các vấn đề liên quan đến phần cứng, hệ điều hành, ứng dụng hoặc người dùng. Điều này có nghĩa là chúng ta sẽ không dành nhiều thời gian để tìm kiếm lỗi và ở đây không có gì liên quan đến xác thực người dùng bằng sinh trắc học, bảo mật mật khẩu, tấn công tràn bộ đệm, Trojan horse, giả mạo đăng nhập, cách ly quy trình hoặc virus. Tất cả các chủ đề này đều được đề cập trong Chương 9 của Hệ điều hành hiện đại (Tanenbaum và Bos, 2015 ). Bạn đọc sẽ được giới thiệu đến cuốn sách này về các khía cạnh bảo mật hệ thống. Giờ chúng ta hãy bắt đầu hành trình của mình.

# 8.2 CÁC THÀNH PHẦN CỐT LÕI CỦA MỘT CUỘC TẤN CÔNG

Bước đầu tiên, chúng ta hãy xem xét các nguyên liệu cơ bản tạo nên một cuộc tấn công. Hầu như tất cả các cuộc tấn công mạng đều tuân theo một công thức pha trộn một số biến thể của các nguyên liệu này một cách thông minh.

# 8.2.1 Trinh sát

Giả sử bạn là một kẻ tấn công và một buổi sáng đẹp trời bạn quyết định sẽ hack tổ chức X, bạn bắt đầu từ đâu? Bạn không có nhiều thông tin về tổ chức và, về mặt vật lý, bạn đang ở cách văn phòng gần nhất một đoạn Internet, vì vậy

Tìm kiếm rác thải hoặc lướt sóng trên vai không phải là những lựa chọn phù hợp. Bạn luôn có thể sử dụng kỹ thuật xã hội để cố gắng trích xuất thông tin nhạy cảm từ nhân viên bằng cách gửi email (thư rác), gọi điện thoại cho họ hoặc kết bạn với họ trên mạng xã hội. Tuy nhiên, trong cuốn sách này, chúng tôi quan tâm đến các vấn đề kỹ thuật liên quan đến mạng máy tính. Ví dụ, liệu bạn có thể tìm hiểu xem máy tính nào tồn tại trong tổ chức, chúng được kết nối như thế nào và chúng vận hành dịch vụ gì?

Ở điểm khởi đầu, chúng ta giả định rằng kẻ tấn công có một vài địa chỉ IP của các máy trong tổ chức: máy chủ Web, máy chủ tên, máy chủ đăng nhập, hay bất kỳ máy nào khác giao tiếp với thế giới bên ngoài. Điều đầu tiên kẻ tấn công muốn làm là khám phá máy chủ đó. Cổng TCP và UDP nào đang mở? Một cách dễ dàng để tìm ra là thử thiết lập kết nối TCP đến mỗi và mọi số cổng. Nếu kết nối thành công, có một dịch vụ đang lắng nghe. Chẳng hạn, nếu máy chủ trả lời trên cổng 25, nó gợi ý có một máy chủ SMTP, nếu kết nối thành công trên cổng 80, có thể sẽ có một máy chủ Web, v. v. Chúng ta có thể dùng một kỹ thuật tương tự cho UDP (ví dụ, nếu mục tiêu trả lời trên cổng UDP 53, chúng ta biết nó chạy dịch vụ tên miền vì đó là cổng dành riêng cho DNS).

# Quét cổng

Thăm dò máy để xem cổng nào hoạt động được gọi là quét cổng, và có thể hơi phức tạp. Kỹ thuật chúng ta đã mô tả trước đây, trong đó kẻ tấn công thiết lập một kết nối TCP đầy đủ đến mục tiêu (một cái gọi là quét kết nối) không phức tạp chút nào. Tuy có hiệu quả, nhược điểm lớn của nó là nó rất dễ bị đội bảo mật của mục tiêu nhìn thấy. Nhiều máy chủ có xu hướng ghi lưu kết nối TCP thành công, và hiển thị trong nhật ký trong giai đoạn do thám không phải là điều kẻ tấn công muốn. Để tránh điều này, kẻ tấn công có thể cố tình tạo kết nối không thành công bằng cách quét nửa mở. Một quét nửa mở chỉ giả vờ thiết lập kết nối: nó gửi các gói tin TCP với cờ SYN được đặt cho mọi số cổng quan tâm, và đợi máy chủ gửi các SYN/ACK tương ứng cho các cổng mở, nhưng nó không bao giờ hoàn tất bắt tay ba chiều. Phần lớn máy chủ sẽ không ghi lưu những cố gắng kết nối không thành công này.

Nếu quét nửa mở tốt hơn quét kết nối, tại sao chúng ta còn thảo luận cái sau? Lý do là quét nửa mở cần nhiều người tấn công cao cấp hơn. Hầu hết máy đều có thể kết nối đầy đủ đến cổng TCP, dùng công cụ đơn giản như telnet, thường sẵn sàng cho người dùng không có đặc quyền. Tuy nhiên, để quét nửa mở, người tấn công cần xác định chính xác gói tin nào nên và không nên truyền đi. Hầu hết hệ thống không có công cụ chuẩn cho người dùng không có đặc quyền để làm việc này, và chỉ người dùng có quyền quản trị có thể quét nửa mở.

Quét kết nối (đôi khi được gọi là quét mở) và quét nửa mở đều giả định rằng có thể khởi tạo kết nối TCP từ một máy tùy ý bên ngoài mạng của nạn nhân. Tuy nhiên, có lẽ tường lửa không cho phép thiết lập kết nối từ máy của kẻ tấn công. Chẳng hạn, nó có thể chặn mọi kết nối TCP từ máy của kẻ tấn công.

Phân đoạn SYN. Trong trường hợp đó, kẻ tấn công có thể phải dùng đến nhiều kỹ thuật quét bí truyền hơn. Lấy thí dụ, thay vì phân đoạn SYN, quét FIN sẽ gửi phân đoạn FIN TCP, thường được dùng để đóng kết nối. Thoạt nhìn, điều này không có nghĩa vì không có kết nối nào để kết thúc. Tuy nhiên, đáp ứng với gói tin FIN thường khác nhau cho cổng mở (có dịch vụ nghe đằng sau) và cổng đóng. Đặc biệt, nhiều triển khai TCP gửi gói tin RST TCP nếu cổng đóng, và không gì cả nếu nó mở. Hình 8-2 minh hoạ ba kỹ thuật quét cơ bản này.

![](images/63e8afba75fdfdfe2f74d9dff2c1f7b5f0bde268dcf59fec2e3bb100032ebc54.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["SYN"] --> B["Cổng 80"]
C["SYN/ACK"] --> B
D["ACK"] --> E["Server"]
```
</details>

(a) Quét kết nối: kết nối được thiết lập có nghĩa là cổng đang mở

![](images/7cee45e200694057291217c6209a1208b265a51f14ee2eb6612bb49d403d8473.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["SYN"] --> C["Server"]
B["SYN/ACK"] --> C["Server"]
A -->|Cổng 80| C
```
</details>

(b) Quét nửa mở: Phản hồi SYN/ACK ngụ ý cổng mở

![](images/63945ca89c55b84efe0ec48c8d1983c148fff4aafebcdc53645a9d0fa1f55c52.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["FIN"] --> B["Cổng 80"]
C["RST"] --> B
B --> D["Server"]
```
</details>

(c) Quét FIN: Trả lời RST cho biết cổng đã đóng   
Hình 8-2. Kỹ thuật quét cổng cơ bản. (a) Quét kết nối. (b) Quét nửa mở. (c) Quét FIN.

Lúc này, có lẽ bạn đang nghĩ: "Nếu chúng ta có thể làm điều này với các cờ SYN và các cờ FIN, liệu chúng ta có thể thử một số cờ khác không?" Bạn đã đúng. Bất kỳ cấu hình nào dẫn đến các phản hồi khác nhau cho các cổng mở và đóng đều hoạt động. Một tùy chọn khác rất phổ biến là đặt nhiều cờ cùng một lúc (FIN, PSH, URG), hay còn gọi là quét Xmas (vì gói của bạn được thắp sáng như một cây Giáng sinh).

Xem hình 8-2 (a ). Nếu có thể thiết lập kết nối, có nghĩa là cổng đang mở. Bây giờ xem hình 8-2 (b ). Trả lời SYN/ACK ngụ ý cổng đang mở. Cuối cùng, chúng ta có hình 8-2 (c ). Trả lời RST ngụ ý cổng đang mở.

Tìm kiếm các cổng mở là bước đầu tiên. Điều tiếp theo kẻ tấn công muốn biết chính xác máy chủ nào chạy trên cổng này, phần mềm nào, phiên bản phần mềm nào và hệ điều hành nào. Chẳng hạn, giả sử chúng ta thấy cổng 8080 đang mở. Có lẽ đây là một máy chủ Web, mặc dù điều này không chắc chắn. Ngay cả nếu nó là một máy chủ Web, thì nó là cái nào: Nginx, Lighttpd, Apache? Giả sử kẻ tấn công chỉ có một khai thác cho phiên bản Apache 2.4.37 và chỉ trên Windows, thì việc tìm ra tất cả các chi tiết này, được gọi là lấy dấu vân tay, là rất quan trọng. Cũng giống như trong việc quét cổng, chúng ta làm vậy bằng cách tận dụng (đôi khi là tinh tế) sự khác biệt trong cách các máy chủ và hệ điều hành này phản hồi. Nếu tất cả những điều này nghe có vẻ phức tạp, đừng lo lắng. Cũng như nhiều thứ phức tạp trong mạng máy tính, một số người có ích đã ngồi xuống và tìm kiếm các cổng mở.

đã triển khai tất cả các kỹ thuật quét và lấy dấu vân tay cho bạn trong các chương trình thân thiện và linh hoạt như netmap và zmap.

# Theo dõi lộ trình

Biết dịch vụ nào hoạt động trên một máy thì tốt, nhưng còn các máy còn lại trong mạng thì sao? Với kiến thức về địa chỉ IP đầu tiên, kẻ tấn công có thể cố " chen lấn " để xem còn có cái gì khác. Chẳng hạn, nếu máy đầu tiên có địa chỉ IP 130.37.193.191, chúng cũng có thể thử 130.37.193.192, 130.37.193.193, và mọi địa chỉ khả dĩ khác trên mạng cục bộ. Hơn nữa, chúng có thể dùng chương trình như traceroute để tìm đường dẫn đến địa chỉ IP ban đầu. Traceroute gửi một lô nhỏ gói UDP đến mục tiêu với giá trị thời gian sống (TTL) đặt thành một, rồi một lô khác với TTL đặt thành hai, rồi một lô với TTL là ba, và cứ thế. Bộ định tuyến đầu tiên hạ TTL và lập tức thả các gói đầu tiên (bởi vì TTL giờ đã đạt 0), và gửi lại một thông điệp lỗi ICMP cho biết các gói đã sống lâu hơn tuổi thọ đã được phân bổ. Bộ định tuyến thứ hai làm điều tương tự cho lô thứ hai, lô thứ ba cho lô thứ ba, cho đến khi cuối cùng một số gói UDP đến được mục tiêu. Bằng cách thu thập các gói tin lỗi ICMP và địa chỉ IP nguồn của chúng, traceroute có thể khâu lại toàn bộ lộ trình. Kẻ tấn công có thể dùng kết quả này để quét thêm nhiều mục tiêu hơn nữa bằng cách thăm dò phạm vi địa chỉ của các bộ định tuyến gần mục tiêu, như vậy có được kiến thức sơ đẳng về tô pô mạng.

# 8.2.2 Ngửi và ngửi (với một chút đánh lừa)

Nhiều cuộc tấn công mạng bắt đầu bằng việc chặn giao thông mạng. Với thành phần tấn công này, chúng ta giả định rằng kẻ tấn công có mặt trong mạng của nạn nhân. Ví dụ, kẻ tấn công mang một chiếc máy tính xách tay vào phạm vi mạng WiFi của nạn nhân, hoặc có quyền truy cập vào một máy tính trong mạng có dây. Khịt mũi vào một phương tiện truyền thông, chẳng hạn như WiFi hoặc Ethernet ban đầu là điều dễ dàng: bạn chỉ cần điều chỉnh vào kênh ở một vị trí thuận tiện và lắng nghe các bit đi qua. Để làm như vậy, kẻ tấn công đặt các giao diện mạng của họ ở chế độ bừa bãi, để chấp nhận tất cả các gói tin trên kênh, ngay cả những gói tin dành cho máy chủ khác, và sử dụng các công cụ như tcpdump hoặc Wireshark để nắm bắt giao thông.

# Đánh hơi trong mạng chuyển mạch

Tuy nhiên, trong nhiều mạng, mọi thứ không dễ dàng như vậy. Lấy Ethernet hiện đại làm ví dụ. Không giống như các hiện thân ban đầu của nó, Ethernet ngày nay không còn là một công nghệ mạng trung bình chia sẻ đích thực nữa. Mọi liên lạc đều bị chuyển đổi và những kẻ tấn công, ngay cả khi chúng được kết nối với cùng một segment mạng, cũng sẽ không bao giờ nhận được bất cứ khung Ethernet nào dành cho các máy khác trong segment đó. Cụ thể, việc thu hồi các tập tin Ethernet sẽ không bao giờ được thực hiện.

Các công tắc Ethernet tự học và nhanh chóng xây dựng một bảng chuyển tiếp. Việc tự học rất đơn giản và hiệu quả: ngay khi một khung Ethernet từ máy chủ A đến cổng 1, công tắc ghi lưu lượng cho máy chủ A nên được gửi đến cổng 1. Giờ nó biết rằng mọi lưu lượng với địa chỉ MAC của máy chủ A trong trường đích của tiêu đề Ethernet nên được chuyển tiếp đến cổng 1. Tương tự, nó sẽ gửi lưu lượng cho máy chủ B ở cổng 2, và cứ thế. Khi bảng chuyển tiếp hoàn tất, công tắc sẽ không còn gửi lưu lượng nào được chỉ rõ đến máy chủ B ở bất cứ cổng nào khác ngoài cổng 2. Để đánh hơi lưu lượng, kẻ tấn công phải tìm cách làm cho điều đó xảy ra chính xác.

Có nhiều cách để kẻ tấn công khắc phục vấn đề chuyển mạch. Tất cả đều sử dụng trò lừa đảo. Tuy nhiên, chúng ta sẽ thảo luận về chúng trong phần này, vì mục đích duy nhất ở đây là đánh hơi lưu lượng giao thông.

Đầu tiên là nhân bản MAC, sao chép địa chỉ MAC của máy mà bạn muốn đánh hơi lưu lượng. Nếu bạn tuyên bố có địa chỉ MAC này (bằng cách gửi ra các khung Ethernet có địa chỉ đó) thì công tắc sẽ ghi lại địa chỉ này trong bảng của nó, và từ đó gửi mọi lưu lượng bị ràng buộc cho nạn nhân đến máy của bạn. Tất nhiên, giả định rằng bạn biết địa chỉ này, nhưng bạn có thể lấy nó từ các yêu cầu ARP được gửi bởi đích, mà sau cùng được phát cho mọi máy trong đoạn mạng. Một yếu tố phức tạp khác là bản đồ của bạn sẽ bị gỡ bỏ khỏi công tắc ngay khi chủ sở hữu địa chỉ MAC ban đầu bắt đầu liên lạc lại, vì thế bạn sẽ phải lặp lại việc đầu độc bảng chuyển mạch này liên tục.

Một cách khác, nhưng cũng theo cách đó, những kẻ tấn công có thể dùng sự thật là bảng chuyển mạch có kích cỡ giới hạn, và làm ngập bảng chuyển mạch bằng các khung Ethernet với địa chỉ nguồn giả. Bảng chuyển mạch không biết địa chỉ MAC là giả, nên nó chỉ ghi lại chúng cho đến khi bảng đầy, đuổi các mục cũ đi để thêm vào các mục mới nếu cần. Vì bảng chuyển mạch giờ không còn mục nào cho máy chủ đích nữa, nó quay lại chế độ phát sóng cho mọi lưu lượng về phía nó. Tràn MAC làm cho Ethernet của bạn lại hoạt động như một phương tiện phát sóng và như một party (bữa tiệc) như nó đã hoạt động năm 1979.

Thay vì gây nhầm lẫn cho bộ chuyển đổi, kẻ tấn công cũng có thể nhắm trực tiếp vào các máy chủ trong cái gọi là ARP spoofing (giả mạo ARP) hay tấn công ARP ngộ độc. Hãy nhớ lại từ chap. 5 rằng giao thức ARP giúp máy tính tìm địa chỉ MAC tương ứng với địa chỉ IP. Với mục đích này, việc thực hiện ARP trên máy duy trì một bảng ánh xạ từ địa chỉ IP đến địa chỉ MAC cho mọi máy chủ đã liên lạc với máy này (bảng ARP ). Mỗi mục có một thời gian sống (TTL) thường là vài chục phút. Sau đó, địa chỉ MAC của bên ở xa bị lãng quên một cách thầm lặng, giả sử không có liên lạc nào nữa giữa các bên này (trong trường hợp đó TTL được đặt lại), và mọi liên lạc tiếp theo đều cần tra cứu ARP trước. Tra cứu ARP đơn giản là một thông điệp phát đi nói đại loại: "Những người này, tôi đang tìm địa chỉ MAC của máy chủ với địa chỉ IP 192.168.2.24. Nếu đây là bạn, xin vui lòng cho tôi biết." Yêu cầu tra cứu chứa địa chỉ MAC của người yêu cầu, nên máy chủ 192.168.2.24 biết nơi gửi trả lời, và cũng biết địa chỉ IP của người yêu cầu, nên 192.168.2.24 có thể thêm địa chỉ IP vào địa chỉ MAC của người yêu cầu vào bảng ARP riêng của nó.

Bất cứ khi nào kẻ tấn công thấy yêu cầu ARP như vậy cho máy chủ 192.168.2.24, cô ta có thể chạy đua để cung cấp cho người yêu cầu địa chỉ MAC của riêng mình. Trong trường hợp đó, tất cả các liên lạc cho 192.168.2.24 sẽ được gửi đến máy của kẻ tấn công. Trên thực tế, vì việc triển khai ARP có xu hướng đơn giản và không có trạng thái, kẻ tấn công thường có thể chỉ gửi các câu trả lời ARP ngay cả khi không có yêu cầu nào: việc triển khai ARP sẽ chấp nhận các câu trả lời theo mệnh giá và lưu trữ các ánh xạ trong bảng ARP của nó.

Bằng cách sử dụng mẹo tương tự trên cả hai bên giao tiếp, kẻ tấn công nhận được tất cả lưu lượng giữa họ. Bằng cách sau đó chuyển tiếp các khung đến địa chỉ MAC bên phải một lần nữa, kẻ tấn công đã cài đặt một cổng MITM lén lút (Man-in-the-Middle ), có khả năng chặn tất cả lưu lượng giữa hai máy chủ.

# 8.2.3 Giả mạo (ngoài ARP)

Nói chung, giả mạo có nghĩa là gửi byte qua mạng với một địa chỉ nguồn bị giả mạo. Bên cạnh các gói ARP, những kẻ tấn công có thể giả mạo bất kỳ loại lưu lượng mạng nào khác. Ví dụ, SMTP (Giao thức truyền thư đơn giản) là một giao thức dựa trên văn bản thân thiện được sử dụng ở khắp mọi nơi để gửi email. Nó sử dụng tiêu đề Thư từ: như một dấu hiệu của nguồn email, nhưng mặc định nó không kiểm tra tính chính xác của địa chỉ email. Nói cách khác, bạn có thể đặt bất cứ điều gì bạn muốn trong tiêu đề này. Tất cả các câu trả lời sẽ được gửi đến địa chỉ này. Tình cờ thay, nội dung của tiêu đề Thư từ: thậm chí không được hiển thị cho người nhận thư. Thay vào đó, máy khách thư của bạn hiển thị nội dung của tiêu đề Thư từ: riêng biệt. Tuy nhiên, cũng không có kiểm tra ở trường này, và SMTP cho phép bạn giả mạo nó, do đó email bạn gửi cho các sinh viên khác thông báo rằng họ đã trượt khóa học dường như được gửi bởi giáo viên khóa học. Nếu bạn đặt thêm tiêu đề Thư từ: vào địa chỉ email của chính bạn, tất cả các câu trả lời do sinh viên hoảng loạn gửi sẽ kết thúc trong hộp thư của bạn. Thật vui khi bạn có được! Ít vô tội hơn, tội phạm thường xuyên giả mạo email để gửi các email lừa đảo từ các nguồn dường như đáng tin cậy. Email từ " bác sĩ của bạn " yêu cầu bạn nhấp vào liên kết bên dưới để có được thông tin khẩn cấp về xét nghiệm y tế của bạn có thể dẫn đến một trang web nói rằng mọi thứ đều bình thường, nhưng không đề cập rằng nó vừa tải xuống một virus vào máy tính của bạn. Email từ " ngân hàng của bạn " có thể không tốt cho sức khỏe tài chính của bạn.

Sự giả mạo ARP xảy ra ở lớp liên kết, và sự giả mạo SMTP xảy ra ở lớp ứng dụng, nhưng sự giả mạo có thể xảy ra ở bất kỳ lớp nào trong ngăn xếp giao thức. Đôi khi, việc giả mạo rất dễ dàng. Chẳng hạn, bất cứ ai có khả năng chế tạo các gói tin tùy chỉnh đều có thể tạo ra các khung Ethernet, biểu đồ IP, hoặc các gói tin UDP giả. Bạn chỉ cần thay đổi địa chỉ nguồn và chỉ thế thôi: các giao thức này không có cách nào để phát hiện sự giả mạo. Các giao thức khác thì khó khăn hơn nhiều. Chẳng hạn, trong các kết nối TCP, các điểm cuối duy trì trạng thái, chẳng hạn như chuỗi và số nhận, khiến cho việc giả mạo khó khăn hơn nhiều. Trừ khi kẻ tấn công có thể đánh hơi hay đoán được các chuỗi số thích hợp, còn không thì đoạn TCP bị giả mạo sẽ bị người nhận từ chối như là "ngoài cửa sổ. " Như chúng ta sẽ thấy sau, cũng có những khó khăn đáng kể khác.

Ngay cả các giao thức đơn giản cho phép kẻ tấn công gây ra rất nhiều thiệt hại. Một cách ngắn gọn, chúng ta sẽ thấy các gói UDP bị giả mạo có thể dẫn đến các cuộc tấn công từ chối dịch vụ DoS tàn khốc. Tuy nhiên, trước tiên, chúng ta xem xét cách thức lừa đảo cho phép kẻ tấn công chặn những gì khách hàng gửi đến máy chủ bằng cách giả mạo biểu đồ dữ liệu UDP trong DNS.

# Giả mạo DNS

Vì DNS sử dụng UDP cho các yêu cầu và trả lời, nên việc giả mạo sẽ dễ dàng. Ví dụ, cũng giống như trong cuộc tấn công giả mạo ARP, chúng ta có thể đợi khách hàng gửi yêu cầu tra cứu tên miền trusted-services.com, sau đó chạy đua với hệ thống tên miền hợp pháp để trả lời sai, thông báo cho khách hàng rằng trusted-services.com nằm ở địa chỉ IP thuộc sở hữu của chúng ta. Làm như vậy sẽ dễ dàng nếu chúng ta có thể đánh hơi lưu lượng truy cập từ khách hàng (và do đó, xem yêu cầu tra cứu DNS để trả lời), nhưng nếu chúng ta không thể thấy yêu cầu thì sao? Suy cho cùng, nếu chúng ta đã đánh hơi được thông tin liên lạc, thì chặn nó bằng cách giả mạo DNS sẽ không hữu ích. Ngoài ra, nếu chúng ta muốn chặn lưu lượng của nhiều người thay vì chỉ một người thì sao?

Giải pháp đơn giản nhất, nếu kẻ tấn công chia sẻ máy chủ tên cục bộ của nạn nhân, là gửi yêu cầu của chính họ về, ví dụ, trusted-services.com, từ đó sẽ kích hoạt máy chủ tên cục bộ thay mặt họ tra cứu địa chỉ IP này bằng cách liên hệ với máy chủ tên kế tiếp trong quá trình tra cứu. Kẻ tấn công ngay lập tức " đáp lại " yêu cầu này của máy chủ tên cục bộ bằng một câu trả lời giả mạo xuất hiện từ máy chủ tên kế tiếp. Kết quả là máy chủ tên cục bộ lưu ánh xạ sai lệch trong bộ nhớ đệm và gửi cho nạn nhân khi cuối cùng nó cũng tra cứu trusted-services.com (và bất kỳ ai khác có thể đang tra cứu cùng tên ). Lưu ý rằng ngay cả khi kẻ tấn công không chia sẻ tên cục bộ, cuộc tấn công vẫn có thể thành công nếu kẻ tấn công có thể lừa nạn nhân thực hiện yêu cầu tra cứu với tên miền do kẻ tấn công cung cấp. Ví dụ: kẻ tấn công có thể gửi email kêu gọi nạn nhân nhấp vào liên kết để trình duyệt thực hiện tra cứu tên cho kẻ tấn công. Sau khi đầu độc ánh xạ cho trusted-services.com, tất cả các lần tra cứu sau đó cho tên miền này sẽ trả về ánh xạ sai.

Người đọc sắc sảo sẽ phản đối rằng việc này không dễ chút nào. Xét cho cùng, mỗi yêu cầu DNS đều mang một ID truy vấn 16-bit, và một đáp án chỉ được chấp nhận nếu ID trong đáp án khớp. Nhưng nếu kẻ tấn công không thấy yêu cầu, chúng phải đoán định danh. Với một đáp án, khả năng đúng là một phần 65.536. Trung bình, kẻ tấn công sẽ phải gửi hàng chục ngàn đáp án DNS trong một thời gian rất ngắn, để làm sai lệch một ánh xạ duy nhất tại máy chủ tên cục bộ, và làm như vậy mà không bị chú ý. Không dễ.

# Cuộc tấn công sinh nhật

Có một cách dễ dàng hơn đôi khi được gọi là tấn công sinh nhật (hoặc nghịch lý sinh nhật, mặc dù nói nghiêm túc nó không phải là nghịch lý chút nào). ý tưởng cho cuộc tấn công này đến từ một kỹ thuật mà các giáo sư toán học thường sử dụng trong

Câu hỏi là: bạn cần bao nhiêu sinh viên trong một lớp trước khi xác suất có hai người có cùng ngày sinh vượt quá 50%? Hầu hết chúng ta đều mong câu trả lời là hơn 100. Trên thực tế, lý thuyết xác suất nói rằng đó chỉ là 23. Với 23 người, xác suất không ai trong số họ có cùng ngày sinh là: " Tôi không biết.

$$\frac {3 6 5}{3 6 5} \times \frac {3 6 4}{3 6 5} \times \frac {3 6 3}{3 6 5} \times \dots \times \frac {3 4 3}{3 6 5} = 0. 4 9 7 2 0 3$$

Nói cách khác, xác suất hai học sinh tổ chức sinh nhật trong cùng một ngày là hơn 50%.

Tổng quát hơn, nếu có một số ánh xạ giữa đầu vào và đầu ra với

/$n$
/
đầu vào (người, số nhận dạng, v.v.) và

/$k$
/
các đầu ra có thể có (ngày sinh, số nhận dạng, v.v.), có

/$n(n - 1)/2$
/
cặp đầu vào. Nếu

/$n(n - 1)/2 > k$
/
Như vậy, xấp xỉ một trận đấu có khả năng xảy ra.

/$n > \sqrt{2k}$
/
. Điểm mấu chốt là thay vì tìm kiếm một cặp trùng khớp cho một sinh nhật cụ thể, chúng ta so sánh mọi người với mọi người khác và bất kỳ cặp trùng khớp nào cũng được tính.

Với cách nhìn nhận này, những kẻ tấn công sẽ gửi vài trăm yêu cầu DNS cho bản đồ miền mà chúng muốn làm sai lệch. Máy chủ tên cục bộ sẽ cố giải quyết từng yêu cầu riêng lẻ bằng cách hỏi máy chủ tên cấp tiếp theo. Có lẽ điều này không thông minh lắm, vì tại sao bạn lại gửi nhiều truy vấn cho cùng một miền, nhưng ít người cho rằng máy chủ tên là thông minh, và đây là cách mà máy chủ tên BIND phổ biến hoạt động trong một thời gian dài. Dù sao đi nữa, ngay sau khi gửi yêu cầu, những kẻ tấn công cũng gửi hàng trăm " bản sao " giả mạo để tra cứu, mỗi bản sao giả mạo đến từ máy chủ tên cấp tiếp theo và mang theo một dự đoán khác nhau cho ID truy vấn. Máy chủ tên cục bộ ngầm thực hiện so sánh nhiều-nhiều cho chúng ta, bởi vì nếu bất kỳ ID trả lời nào trùng với yêu cầu do máy chủ tên cục bộ gửi đi, câu trả lời sẽ được chấp nhận. Lưu ý rằng kịch bản này giống với sinh nhật của các sinh viên: máy chủ tên so sánh tất cả các yêu cầu do máy chủ tên cục bộ gửi đi với tất cả các câu trả lời giả mạo.

Giả sử bằng cách đầu độc máy chủ tên cục bộ cho một trang web cụ thể, những kẻ tấn công có quyền truy cập vào lưu lượng được gửi đến trang web này cho tất cả khách hàng của máy chủ tên. Bằng cách thiết lập các kết nối của riêng chúng với trang web và sau đó chuyển tiếp tất cả các thông tin liên lạc từ khách hàng và tất cả các thông tin liên lạc từ máy chủ, giờ đây chúng đóng vai trò như một kẻ lén lút ở giữa.

# Cuộc tấn công Kaminsky

Mọi thứ có thể trở nên tồi tệ hơn khi những kẻ tấn công đầu độc bản đồ không chỉ cho một trang web, mà cho cả một vùng. Cuộc tấn công được gọi là cuộc tấn công DNS của Dan Kaminsky và nó gây ra một sự hoảng loạn lớn trong các nhân viên an ninh thông tin và các nhà quản trị mạng trên toàn thế giới. Để hiểu tại sao mọi người lại bị giật dây, chúng ta nên đi sâu vào việc tra cứu DNS chi tiết hơn một chút.

Hãy xem xét yêu cầu tra cứu DNS cho địa chỉ IP của www.cs.vu.nl. Khi nhận được yêu cầu này, máy chủ tên cục bộ sẽ gửi yêu cầu hoặc đến máy chủ tên gốc, hoặc thông thường hơn là đến máy chủ tên TLD (tên miền cấp cao nhất) cho miền.nl. Việc sau phổ biến hơn vì địa chỉ IP của máy chủ tên TLD thường đã có sẵn trong bộ nhớ đệm của máy chủ tên cục bộ. Hình 8-3 hiển thị yêu cầu này bởi máy chủ tên cục bộ (yêu cầu "

![](images/355281a02b2902a014abf5ac90f10c64d743f0a8f4fd3cfb1e4c4cd7fa19bfc4.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Cổng nguồn UDP = x
UDP cổng đích = 53
ID giao dịch = 1337
Cờ
Số câu hỏi = 1
Bản ghi A của www.cs.vu.nl là gì?
Các cờ biểu thị những thứ như:
đây là truy vấn tiêu chuẩn và
đệ quy được mong muốn (RD = 1)
</details>

Hình 8-3. Yêu cầu DNS cho www.cs.vu.nl.

Máy chủ TLD không biết ánh xạ chính xác, nhưng biết tên của các máy chủ DNS của Đại học Vrije mà nó gửi trả lời, vì nó không tra cứu đệ quy, cảm ơn rất nhiều. Câu trả lời, hiển thị trong Hình 8-4, có một vài lĩnh vực thú vị để thảo luận. Thứ nhất, chúng ta quan sát, không đi vào chi tiết, rằng các cờ chỉ rõ rằng máy chủ không muốn tra cứu đệ quy, nên phần còn lại của cuộc tra cứu sẽ lặp lại. Thứ hai, ID truy vấn của câu trả lời cũng là 1337, khớp với ID truy vấn. Thứ ba, câu trả lời cung cấp tên tượng trưng của máy chủ tên của trường đại học ns1.vu.nl và ns2.vu.nl như các bản ghi NS. Những câu trả lời này có thẩm quyền, và về nguyên tắc, đủ để máy chủ tên cục bộ hoàn thành truy vấn: trước tiên, nó sẽ tra cứu bản ghi A của một trong các máy chủ tên và sau đó liên hệ với nó, nó có thể yêu cầu địa chỉ IP của www.cs.vu.nl. Tuy nhiên, làm vậy có nghĩa là nó sẽ liên hệ lại với cùng máy chủ tên TLD, lần này là yêu cầu địa chỉ IP của máy chủ tên trường đại học, và vì phải mất thêm một chuyến khứ hồi, nên nó không hiệu quả lắm. Để tránh tra cứu thêm này, máy chủ tên TLD đã cung cấp một cách hữu ích địa chỉ IP của hai máy chủ tên trường đại học như các bản ghi bổ sung trong câu trả lời, mỗi máy có một TTL ngắn. Các bản ghi bổ sung này được gọi là bản ghi keo DNS và là chìa khóa cho cuộc tấn công Kaminsky.

Những kẻ tấn công sẽ làm gì đây? Trước tiên, chúng gửi yêu cầu tra tìm một miền con không tồn tại của miền đại học như: ohdeardankaminsky.vu.nl. Vì miền con không tồn tại, không máy phục vụ tên nào có thể cung cấp ánh xạ từ miền con đó.

![](images/331429100297a2d4f69116a55389efd06b2cf4daf9e157f2aa452f049efc977a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Cổng nguồn UDP = 53"] --> B ["(giống như trong yêu cầu!)"]
B --> C["ID giao dịch = 1337"]
C --> D["Cờ"]
D --> E["Số câu hỏi = 1"]
E --> F["Số câu trả lời = 0"]
F - - > G ["Số lượng bản ghi tài nguyên của máy chủ có thẩm quyền = 2"]
G --> H["Bản ghi A của www.cs.vu.nl là gì?"]
H --> I["Máy chủ có thẩm quyền: ns1.vu.nl"]
I --> J["Máy chủ có thẩm quyền: ns2.vu.nl"]
J --> K["Bản ghi bổ sung/keo: ns1.vu.nl --> 130.37.129.4"]
K --> L["Bản ghi bổ sung/keo: ns2.vu.nl --> 130.37.129.5"]
L - - > M ["Các cờ trả lời có thể chỉ ra rằng đây là một câu trả lời và đệ quy là không thể (RA = 0)"]
```
</details>

Hình 8-4. Một câu trả lời DNS được gửi bởi máy phục vụ tên TLD.

bộ nhớ đệm. Thay vào đó, máy phục vụ tên cục bộ sẽ liên lạc với máy phục vụ tên TLD. Ngay sau khi gửi yêu cầu, kẻ tấn công cũng gửi nhiều đáp ứng giả, giả vờ là từ máy phục vụ tên TLD, giống như trong yêu cầu giả mạo DNS thông thường, ngoại trừ lần này, đáp ứng ngụ ý rằng máy phục vụ tên TLD không biết đáp ứng (tức là nó không cung cấp bản ghi A), không thực hiện tra cứu đệ quy, và khuyên máy phục vụ tên cục bộ hoàn tất tra cứu bằng cách liên lạc với một trong các máy phục vụ tên trường đại học. Nó thậm chí có thể cung cấp tên thật của các máy phục vụ tên này. Thứ duy nhất chúng làm sai là hồ sơ keo, mà chúng cung cấp địa chỉ IP mà chúng kiểm soát. Kết quả là, mọi tìm kiếm cho bất kỳ miền con nào của.vu.nl sẽ liên lạc với máy phục vụ tên của kẻ tấn công, mà có thể cung cấp ánh xạ tới bất kỳ địa chỉ IP nào nó muốn. Nói cách khác, kẻ tấn công có thể hoạt động như người-ở-giữa cho bất kỳ địa chỉ nào trong miền trường đại học!

Mặc dù không phải tất cả các hệ thống máy chủ tên đều dễ bị tấn công, nhưng hầu hết đều có thể. Rõ ràng, Internet có vấn đề. Một cuộc họp khẩn cấp đã được tổ chức vội vã tại trụ sở của Microsoft ở Redmond. Kaminsky sau đó nói rằng tất cả những điều này đều được che đậy một cách bí mật đến mức " có những người trên máy bay đến Microsoft thậm chí không biết lỗi đó là gì. "

Vậy những người thông minh này đã giải quyết vấn đề như thế nào? Câu trả lời là không, không hẳn. Điều họ làm chỉ khiến vấn đề trở nên khó khăn hơn. Hãy nhớ lại vấn đề cốt lõi của các cuộc tấn công giả mạo DNS là ID truy vấn chỉ có 16 bit, do đó có thể đoán được, trực tiếp hoặc bằng cách tấn công vào ngày sinh nhật. Một ID truy vấn lớn hơn sẽ khiến cuộc tấn công ít có khả năng thành công hơn. Tuy nhiên, chỉ đơn giản thay đổi định dạng của thông điệp giao thức DNS không dễ dàng và cũng sẽ phá hỏng nhiều hệ thống hiện có.

Giải pháp là mở rộng độ dài của ID ngẫu nhiên mà không thực sự mở rộng ID truy vấn, bằng cách đưa tính ngẫu nhiên vào cổng nguồn UDP. Khi gửi một yêu cầu DNS, ví dụ, đến máy chủ tên TLD, một máy chủ tên được vá sẽ chọn một cổng ngẫu nhiên trong hàng ngàn số cổng có thể và dùng nó làm cổng nguồn UDP. Bây giờ kẻ tấn công phải đoán không chỉ ID truy vấn, mà còn số cổng và làm như vậy trước khi trả lời hợp pháp đến. Mã hóa 0x20 mà chúng ta đã mô tả trong Chap. 7 khai thác tính chất không phân biệt chữ hoa chữ thường của các truy vấn DNS để thêm nhiều bit hơn nữa vào ID giao dịch.

May mắn thay, DNSSEC cung cấp một hệ thống bảo vệ vững chắc hơn chống lại sự giả mạo DNS. DNSSEC bao gồm một tập hợp các phần mở rộng cho DNS cung cấp cả tính toàn vẹn và xác thực nguồn gốc của dữ liệu DNS cho khách hàng DNS. Tuy nhiên, việc triển khai DNSSEC rất chậm. Công việc đầu tiên về DNSSEC được thực hiện vào đầu những năm 1990 và RFC đầu tiên được IETF xuất bản năm 19

# Giả mạo TCP

So với các giao thức đã thảo luận cho đến nay, việc giả mạo trong TCP phức tạp hơn rất nhiều. Khi kẻ tấn công muốn giả vờ rằng một đoạn TCP đến từ một máy tính khác trên Internet, chúng không chỉ phải đoán số cổng, mà còn phải đoán số thứ tự chính xác. Hơn nữa, việc giữ cho kết nối TCP trong tình trạng tốt, trong khi tiêm các đoạn TCP giả mạo là rất phức tạp. Chúng tôi phân biệt hai trường hợp:

1. Giả mạo kết nối. Kẻ tấn công thiết lập một kết nối mới, giả vờ là ai đó ở một máy tính khác.
2. Chiếm đoạt kết nối: Kẻ tấn công đưa dữ liệu vào một kết nối đã tồn tại giữa hai bên, giả vờ là một trong hai bên này.

Ví dụ nổi tiếng nhất về việc giả mạo kết nối TCP là cuộc tấn công của Kevin Mitnick chống lại Trung tâm Siêu máy tính San Diego (SDSC) vào ngày Giáng sinh năm 1994. Đây là một trong những vụ hack nổi tiếng nhất trong lịch sử, và là chủ đề của một số cuốn sách và bộ phim. Tình cờ, một trong số đó là bộ phim có kinh phí khá lớn có tên "Takedown", dựa trên một cuốn sách được viết bởi quản trị viên hệ thống của Trung tâm Siêu máy tính. (Có lẽ không có gì ngạc nhiên, quản trị viên trong phim được miêu tả là một anh chàng rất ngầu).

Kevin Mitnick có một lịch sử lâu dài là một chàng trai xấu trên Internet trước khi anh ta đặt mục tiêu của mình vào SDSC. Tình cờ, tấn công vào ngày Giáng sinh nói chung là một ý tưởng tốt vì vào các ngày lễ có ít người dùng và quản trị viên xung quanh. Sau một số trinh sát ban đầu, Mitnick phát hiện ra rằng một máy tính (X-terminal) trong SDSC có mối quan hệ tin cậy với một máy chủ khác trong cùng trung tâm.

Hình 8-5 (a) cho thấy cấu hình. Cụ thể, máy chủ được tin tưởng ngầm và bất kỳ ai trên máy chủ đều có thể đăng nhập vào đầu cuối X với tư cách quản trị viên bằng cách sử dụng shell từ xa (rsh) mà không cần nhập mật khẩu. Kế hoạch của anh là thiết lập kết nối TCP đến đầu cuối X, giả vờ là máy chủ và sử dụng nó để tắt hoàn toàn bảo vệ mật khẩu-vào thời đó, điều này có thể được thực hiện bằng cách viết " + + " trong tập tin. rhosts.

Tuy nhiên, làm như thế không dễ. Nếu Mitnick gửi một yêu cầu thiết lập kết nối TCP giả (một đoạn SYN) đến đầu cuối X bằng địa chỉ IP của máy phục vụ (bước 1 trong Hình 8-5 (b) ), đầu cuối X sẽ gửi đáp ứng SYN/ACK của nó đến máy phục vụ thật, và đáp ứng này sẽ vô hình với Mitnick (bước 2 trong Hình 8-5 (b) ). Kết quả là anh ta sẽ không biết số thứ tự khởi tạo của đầu cuối X (ISN), một số ngẫu nhiên ít nhiều anh ta cần cho pha thứ ba của bắt tay TCP (mà như ta đã thấy trước đây, là phân đoạn đầu tiên có thể chứa dữ liệu ). Tệ hơn nữa, khi nhận SYN/ACK, máy phục vụ sẽ trả lời ngay lập tức bằng một đoạn RST để chấm dứt thiết lập kết nối (bước 3 trong Hình 8-5 (c) ). Nói cho cùng, hẳn phải có vấn đề, vì nó chưa bao giờ gửi một đoạn SYN.

![](images/23c92fee89d637ffdc2bdc1b4613a4ac900c512afa9db77cf79988e3854bc419.jpg)  
Hình 8-5. Những thách thức Kevin Mitnick phải đối mặt trong cuộc tấn công SDSC.

Ghi chú rằng vấn đề của SYN/ACK vô hình, và do đó thiếu số thứ tự khởi tạo (ISN) sẽ không là vấn đề gì cả nếu ISN có thể dự đoán được. Lấy thí dụ, nếu nó sẽ bắt đầu tại 0 cho mỗi kết nối mới. Tuy nhiên, vì ISN được chọn ít nhiều ngẫu nhiên cho mỗi kết nối, Mitnick cần tìm ra cách nó được tạo ra để dự đoán số mà đầu cuối X sẽ dùng trong SYN/ACK vô hình của nó cho máy phục vụ.

Để vượt qua những thách thức này, Mitnick đã thực hiện một cuộc tấn công theo nhiều bước. Đầu tiên, anh tương tác rộng rãi với đầu cuối X bằng cách sử dụng các tin nhắn SYN không nhiễu (bước 1 trong Hình 8-6 (a) ). Mặc dù các nỗ lực kết nối TCP này không giúp anh truy cập vào máy tính, nhưng chúng đã cho anh một chuỗi ISN. May mắn cho Kevin, các ISN không ngẫu nhiên đến thế. Anh nhìn chằm chằm vào các con số một lúc cho đến khi tìm ra một mô hình và tự tin rằng với một ISN, anh có thể dự đoán được ISN tiếp theo. Tiếp theo, anh đảm bảo rằng máy chủ đáng tin cậy sẽ không thể thiết lập lại các nỗ lực kết nối của anh bằng cách thực hiện một cuộc tấn công DoS khiến máy chủ không phản hồi (bước 2 trong Hình 8-6 (b) ). Giờ thì con đường để thực hiện cuộc tấn công của anh đã rõ ràng.

Sau khi gửi gói tin SYN giả (bước 3 trong Fig. 8-6 (b) ), anh ta dự đoán số thứ tự mà đầu cuối X sẽ sử dụng trong câu trả lời SYN/ACK của nó cho máy chủ (bước 4 trong Fig. 8-6 (b) ) và sử dụng điều này trong bước thứ ba và cuối cùng, nơi anh ta gửi lệnh echo " + + " > >.rhosts làm dữ liệu đến cổng được sử dụng bởi trình nền shell từ xa (bước 5 trong Fig. 8-6 (c) )

![](images/2d7fbc6e276567af965b915cde0ab2024e929b82de687efe44a6186186382ba1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["X-terminal"] --> B["Máy chủ đáng tin cậy"]
B --> C["Mitnick"]
C -->|1. Đoán LÀ| A
```
</details>

(a)

![](images/9e63b0f6c7c2d9e6c6a6066face4c4924dd2e1ac44b0ff5c763509ebf9ff3afb.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["X-terminal"] --|4. ĐỒNG/ACK| B["Máy chủ đáng tin cậy"]
B -->|2. GIẾT! GIẾT! GIẾT!| C["Mitnick"]
C -->|3. SYN giả mạo| A
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
```
</details>

(b)

![](images/d4545a3661bcd9b762b3a7e9b13c6214e5a69f5cdaf0c0d68bbdef27e6c17a6f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["X-terminal"] - - > B ["5. Giai đoạn thứ ba của bắt tay TCP với số ACK và dữ liệu đã đoán: echo + + >. máy chủ"]
C["Mitnick"] --> B
D["Máy chủ đáng tin cậy"] --> B
B --> E["..."]
```
</details>

(c)   
Hình 8-6. cuộc tấn công của Mitnick

Vì một trong những điểm yếu chính mà Mitnick khai thác là khả năng dự đoán các số thứ tự ban đầu của TCP, các nhà phát triển các chồng mạng từ đó đã dành nhiều nỗ lực để cải thiện tính ngẫu nhiên trong lựa chọn của TCP đối với các số nhạy cảm với bảo mật này. Kết quả là, cuộc tấn công Mitnick không còn thực tế nữa. Những kẻ tấn công hiện đại cần tìm một cách khác để đoán các số thứ tự ban đầu, ví dụ, cách được dùng trong cuộc tấn công không tặc kết nối mà chúng ta mô tả không có cách nào để đoán các số thứ tự ban

# Cướp kết nối TCP

So với lừa đảo kết nối, không tặc kết nối còn tạo thêm nhiều rào cản để vượt qua. Hiện tại, chúng ta giả định rằng những kẻ tấn công có thể nghe trộm kết nối hiện có giữa hai bên liên lạc (vì họ đang ở cùng một đoạn mạng) và do đó biết chính xác số thứ tự và tất cả các thông tin liên quan khác liên quan đến liên lạc này. Trong một cuộc tấn công không tặc, mục đích là chiếm lấy một kết nối hiện có bằng cách đưa dữ liệu vào dòng.

Để làm rõ điều này, chúng ta giả định rằng kẻ tấn công muốn chèn một số dữ liệu vào kết nối TCP tồn tại giữa một máy khách đăng nhập vào một ứng dụng Web tại một máy chủ, với mục đích làm cho máy khách hoặc máy chủ nhận được byte do kẻ tấn công chèn vào. Trong ví dụ của chúng ta, dãy số byte cuối cùng được gửi bởi máy khách và máy chủ lần lượt là 1000 và 12.500. Giả định rằng tất cả dữ liệu nhận được cho đến nay đều được thừa nhận, và máy khách và máy chủ hiện tại không gửi dữ liệu nào. Giờ kẻ tấn công chèn, giả sử, 100 byte vào luồng TCP đến máy chủ, bằng cách gửi một gói tin giả với địa chỉ IP và cổng nguồn của máy khách, cũng như địa chỉ IP và cổng nguồn của máy chủ. Bộ 4 này đủ để làm cho ngăn xếp mạng phân tách dữ liệu ra ổ cắm thích hợp. Thêm vào đó, kẻ tấn công cung cấp dãy số thích hợp (1001) và số thừa nhận (12501), như vậy TCP sẽ chuyển tải trọng 100 byte đến máy chủ Web.

Tuy nhiên, có một vấn đề. Sau khi chuyển byte được tiêm vào ứng dụng, máy phục vụ sẽ ghi nhận chúng cho khách hàng: "Cảm ơn bạn đã gửi byte, bây giờ tôi sẵn sàng nhận byte số 1101." Thông điệp này gây ngạc nhiên cho khách hàng, vì họ nghĩ máy phục vụ bị rối. Sau cùng, nó không bao giờ gửi dữ liệu, và vẫn còn định gửi byte 1001. Nó ngay lập tức báo cho máy phục vụ, bằng cách gửi một đoạn rỗng với dãy số 1001 và số ghi nhận 12501. Máy phục vụ nói "Cảm ơn, nhưng cái này trông giống như một ACK cũ. Đến bây giờ, tôi đã nhận được 100 byte tiếp theo. Tốt nhất là nói với bên từ xa về điều này." Nó đóng lại ACK (seq = 1101, ack = 12501), dẫn đến một ACK khác bởi khách hàng, v. v. Hiện tượng này được gọi là cơn bão ACK. Nó sẽ không bao giờ dừng lại cho đến khi một trong các ACK bị mất (vì TCP không truyền lại các ACK không có hậu).

Kẻ tấn công dập tắt cơn bão ACK bằng cách nào? Có nhiều mẹo và chúng ta sẽ thảo luận tất cả. Cách đơn giản nhất là xé đứt kết nối một cách rõ ràng bằng cách gửi đoạn RST đến các bên liên lạc. Một cách khác là kẻ tấn công có thể dùng sự ngộ độc ARP để làm cho một trong các ACK bị gửi đến một địa chỉ không tồn tại, buộc nó bị mất. Một chiến lược khác là làm mất đồng bộ hai bên của kết nối đến mức mọi dữ liệu do máy khách gửi đi sẽ bị máy chủ bỏ qua và ngược lại. Làm như vậy bằng cách gửi nhiều dữ liệu là khá cần thiết, nhưng kẻ tấn công có thể dễ dàng thực hiện điều này ở giai đoạn thiết lập kết nối. Ý tưởng như sau. Kẻ tấn công đợi cho đến khi máy khách thiết lập kết nối với máy chủ. Ngay khi máy chủ trả lời một SYN/ACK, kẻ tấn công gửi cho nó gói tin RST để chấm dứt kết nối, ngay sau đó là gói tin SYN, với cùng địa chỉ IP và cổng nguồn TCP như những địa chỉ ban đầu được máy khách sử dụng, nhưng với một dãy số bên máy khách khác. Sau SYN/ACK tiếp theo bởi máy chủ, máy chủ và máy khách đều ở trạng thái đã thiết lập, nhưng chúng không thể liên lạc với nhau, vì dãy số của chúng cách xa nhau đến nỗi luôn luôn ở ngoài cửa sổ. Thay vào đó, kẻ tấn công đóng vai trò người ở giữa và chuyển tiếp dữ liệu giữa hai bên, có khả năng tự động nạp dữ liệu.

# Khai thác TCP ngoài đường dẫn

Một số cuộc tấn công rất phức tạp và khó hiểu, chứ đừng nói đến việc phòng thủ. Trong phần này chúng ta sẽ xem xét một trong những cuộc tấn công phức tạp hơn. Trong hầu hết các trường hợp, những kẻ tấn công không ở cùng một đoạn mạng và không thể đánh hơi được lưu lượng giữa các bên. Các cuộc tấn công trong một kịch bản như thế được gọi là khai thác TCP ngoài đường và rất khó để thực hiện. Thậm chí nếu chúng ta bỏ qua cơn bão ACK, kẻ tấn công cần rất nhiều thông tin để đưa dữ liệu vào một kết nối hiện hữu:

1. Ngay cả trước khi bị tấn công thực sự, kẻ tấn công phải phát hiện ra rằng có một kết nối giữa hai bên trên Internet.
2. Sau đó, họ sẽ xác định số cổng để sử dụng.
3. Cuối cùng, họ cần số thứ tự.

Đây quả là một yêu cầu khá cao, nếu bạn đang ở phía bên kia của Internet, nhưng không nhất thiết là không thể. Nhiều thập kỷ sau cuộc tấn công của Mitnick vào SDSC, các nhà nghiên cứu bảo mật đã phát hiện ra một lỗ hổng mới cho phép họ thực hiện một khai thác TCP ngoài đường trên các hệ thống Linux được triển khai rộng rãi. Họ mô tả cuộc tấn công của mình trong một bài báo có tiêu đề "TCP khai thác đường tắt: Giới hạn tỷ lệ toàn cầu được coi là nguy hiểm", một tiêu đề rất thích hợp, như chúng ta sẽ thấy. Chúng ta thảo luận về nó ở đây bởi vì nó minh hoạ rằng thông tin bí mật đôi khi có thể rò rỉ một cách gián tiếp.

Trớ trêu thay, cuộc tấn công đã diễn ra nhờ một tính năng mới được cho là sẽ khiến hệ thống an toàn hơn chứ không phải kém an toàn hơn. Hãy nhớ lại rằng chúng ta đã nói việc tiêm dữ liệu ngoài đường rất khó khăn vì kẻ tấn công phải đoán số cổng và số thứ tự, và việc đoán đúng trong một cuộc tấn công bằng vũ lực là không thể. Tuy nhiên, bạn vẫn có thể đoán đúng. Đặc biệt là vì bạn thậm chí không cần đoán đúng số thứ tự, miễn là dữ liệu bạn gửi là "trong cửa sổ." Điều này có nghĩa là với một xác suất (nhỏ) nào đó, kẻ tấn công có thể đặt lại hoặc tiêm dữ liệu vào các kết nối hiện có. Vào tháng 8 năm 2010, một phần mở rộng TCP mới xuất hiện dưới dạng RFC 5961 để khắc phục vấn đề này.

RFC 5961 thay đổi cách TCP xử lý việc nhận phân đoạn SYN, phân đoạn RST, và phân đoạn dữ liệu thông thường. Lý do lỗ hổng chỉ tồn tại trong Linux là chỉ Linux thực hiện RFC một cách chính xác. Để giải thích nó đã làm gì, trước tiên chúng ta nên xem xét cách TCP hoạt động trước phần mở rộng. Trước tiên hãy xem xét việc nhận phân đoạn SYN. Trước RFC 5961, bất cứ khi nào TCP nhận phân đoạn SYN cho một kết nối đã có, nó sẽ bỏ gói tin nếu nó ở ngoài cửa sổ, nhưng nó sẽ đặt lại kết nối nếu nó ở trong cửa sổ. Lý do là khi nhận phân đoạn SYN, TCP sẽ giả định rằng bên kia đã khởi động lại và kết nối hiện tại không còn hợp lệ. Điều này không tốt, vì kẻ tấn công chỉ cần lấy một phân đoạn SYN với số thứ tự ở đâu đó trong cửa sổ nhận để đặt lại kết nối. Thay vào đó, RFC 5961 đề nghị không đặt lại kết nối ngay, mà gửi một thách thức ACK cho người gửi SYN rõ ràng. Nếu gói tin đến từ một người ngang hàng từ xa hợp pháp, có nghĩa là nó đã thực sự mất kết nối trước đó và bây giờ đang thiết lập một kết nối mới. Khi nhận được thách thức ACK, nó sẽ gửi một gói tin RST với số thứ tự chính xác. Những kẻ tấn công không thể làm điều này vì chúng chưa bao giờ nhận được thách thức ACK.

Tương tự với phân đoạn RST. Trong TCP truyền thống, các máy sẽ bỏ gói tin RST nếu chúng ở ngoài cửa sổ, và đặt lại kết nối nếu chúng ở trong cửa sổ. Để khó đặt lại kết nối của người khác, RFC 5961 đề nghị đặt lại kết nối ngay lập tức chỉ nếu số thứ tự trong phân đoạn RST chính xác là số ở đầu cửa sổ nhận (tức là số thứ tự mong đợi tiếp theo ). Nếu số thứ tự không khớp chính xác, nhưng vẫn còn trong cửa sổ, máy chủ không bỏ kết nối, nhưng gửi một thách thức ACK. Nếu người gửi hợp lệ, nó sẽ gửi một gói tin RST với số thứ tự đúng.

Cuối cùng, đối với các phân đoạn dữ liệu, TCP kiểu cũ thực hiện hai kiểm tra. Đầu tiên, nó kiểm tra số thứ tự chuỗi. Nếu đó là trong cửa sổ, nó cũng kiểm tra sự xác nhận

Nó xem xét các số xác nhận có giá trị miễn là chúng rơi trong một khoảng (lớn ). Hãy biểu thị dãy số của byte đầu tiên chưa được biết đến bởi FUB và dãy số của byte tiếp theo sẽ được gửi bởi NEXT. Tất cả các gói có số xác nhận trong

/$[FUB - 2GB, NEXT]$
/
là hợp lệ, hoặc một nửa không gian số ACK. Đối với kẻ tấn công thì rất dễ làm đúng! Hơn nữa, nếu số xác nhận cũng tình cờ nằm trong cửa sổ, nó sẽ xử lý dữ liệu và đẩy cửa sổ lên theo cách thông thường. Thay vào đó, RFC 5961 nói rằng mặc dù chúng ta nên chấp nhận gói tin có số xác nhận nằm trong cửa sổ (tương đối) nhưng chúng ta nên gửi các ACK thử thách cho những gói tin nằm trong cửa sổ.

/$[FUB - 2GB, FUB - MAXWIN]$
/
, trong đó MAXWIN là cửa sổ lớn nhất từng được quảng cáo bởi người ngang hàng.

Các nhà thiết kế của phần mở rộng giao thức nhanh chóng nhận ra rằng nó có thể dẫn đến một số lượng lớn các ACK thách thức, và đề xuất ACK throttling như một giải pháp.Trong việc triển khai Linux, điều này có nghĩa là nó sẽ gửi tối đa 100 ACK thách thức mỗi giây, trên tất cả các kết nối. Nói cách khác, một biến toàn cục được chia sẻ bởi tất cả các kết nối theo dõi số lượng ACK thách thức đã được gửi và nếu bộ đếm đạt 100, nó sẽ không gửi thêm ACK thách thức trong khoảng thời gian một giây đó, bất cứ điều gì xảy ra.

Tất cả những điều này nghe có vẻ hay ho, nhưng có một vấn đề. Một biến toàn cục duy nhất đại diện cho trạng thái chung có thể đóng vai trò như một kênh bên cho các cuộc tấn công thông minh. Chúng ta hãy xem xét trở ngại đầu tiên mà những kẻ tấn công phải vượt qua: hai bên có giao tiếp với nhau không? Hãy nhớ rằng một thách thức ACK được gửi đến trong ba kịch bản sau:

1. Một đoạn SYN có địa chỉ IP nguồn, địa chỉ đích và số cổng phù hợp, không phụ thuộc vào số thứ tự của dãy.
2. Phân đoạn RST trong đó số thứ tự được ghi trong cửa sổ.
3. Một đoạn dữ liệu mà trong đó có thêm số xác nhận nằm trong cửa sổ thử thách.

Giả sử kẻ tấn công muốn biết liệu một người dùng ở 130.37.20.7 có đang nói chuyện với một máy phục vụ Web (cổng đích 80) ở 37.60.194.64 hay không. Vì kẻ tấn công không cần phải có số thứ tự đúng, chúng chỉ cần đoán số cổng nguồn. Để làm vậy, chúng thiết lập kết nối riêng với máy phục vụ Web và gửi liên tiếp 100 gói tin RST, để đáp lại, máy phục vụ gửi 100 ACK thử thách, trừ khi nó đã gửi một số ACK thử thách, trong trường hợp đó nó sẽ gửi ít hơn. Tuy nhiên, điều này không chắc chắn. Ngoài 100 RST, do đó kẻ tấn công gửi một đoạn SYN giả vờ là khách hàng ở 130.37.20.7, với một số cổng đã đoán. Nếu đoán sai, không có gì xảy ra và kẻ tấn công vẫn sẽ nhận được 100 ACK thử thách. Tuy nhiên, nếu họ đoán đúng số cổng, chúng ta sẽ kết thúc trong kịch bản (1), trong đó máy phục vụ gửi một ACK thử thách cho khách hàng hợp lệ. Nhưng vì máy phục vụ chỉ có thể gửi 100 ACK thử thách mỗi giây, điều này có nghĩa là kẻ tấn công chỉ nhận được 99. Nói cách khác, bằng cách đếm số ACK thử thách, kẻ tấn công có thể xác định không chỉ hai máy chủ đó đang nói chuyện với nhau, mà còn với một máy chủ khác.

đang giao tiếp, nhưng ngay cả số cổng nguồn (ẩn) của khách hàng. Tất nhiên, bạn cần thử vài lần để làm đúng, nhưng điều này chắc chắn có thể làm được. Ngoài ra, có nhiều kỹ thuật khác nhau để làm cho điều này hiệu quả hơn.

Khi kẻ tấn công có số cổng, họ có thể chuyển sang giai đoạn tiếp theo của cuộc tấn công: đoán dãy và số xác nhận. Ý tưởng tương tự. Đối với số dãy, kẻ tấn công lại gửi 100 gói tin RST hợp lệ (thúc đẩy máy phục vụ gửi các ACK thách thức) và một gói tin RST giả mạo thêm với địa chỉ IP đúng và số cổng đã biết, cũng như số dãy đã đoán. Nếu đoán trong cửa sổ, chúng ta ở kịch bản 2. Như vậy, bằng cách đếm các ACK thách thức mà kẻ tấn công nhận được, họ có thể xác định xem đoán có đúng hay không.

Cuối cùng, đối với số xác nhận họ gửi, ngoài 100 gói RST, một gói dữ liệu với tất cả các trường được điền chính xác, nhưng với một đoán cho số xác nhận, và áp dụng cùng một thủ thuật. Bây giờ những kẻ tấn công có tất cả các thông tin họ cần để thiết lập lại kết nối, hoặc tiêm dữ liệu.

Tấn công TCP ngoài đường là một minh họa tốt cho ba điều. Thứ nhất, nó cho thấy các cuộc tấn công mạng phức tạp có thể điên rồ đến mức nào. Thứ hai, nó là một ví dụ tuyệt vời về tấn công kênh phụ dựa trên mạng. Những cuộc tấn công như vậy làm rò rỉ thông tin quan trọng một cách gián tiếp. Trong trường hợp này, những kẻ tấn công đã học được tất cả các chi tiết liên kết bằng cách đếm những thứ có vẻ rất không liên quan. Thứ ba, cuộc tấn công cho thấy tình trạng chia sẻ toàn cầu là vấn đề cốt lõi của những cuộc tấn công kênh phụ như vậy. Các lỗ hổng bảo mật kênh phụ xuất hiện ở khắp mọi nơi, cả trên phần mềm lẫn phần cứng, và trong mọi trường hợp, nguyên nhân gốc rễ là do sự chia sẻ một số tài nguyên quan trọng nào đó. Tất nhiên, chúng ta đã biết điều này, vì nó vi phạm nguyên tắc chung của Saltzer và Schroeder về cơ chế ít phổ biến nhất mà chúng ta đã thảo luận ở đầu chương này. Từ góc độ an ninh, nên nhớ rằng thường xuyên chia sẻ không phải là quan tâm!

Trước khi chuyển sang chủ đề tiếp theo (tham nhũng và từ chối dịch vụ), chúng ta nên biết rằng việc tiêm dữ liệu không chỉ tốt về mặt lý thuyết mà còn được sử dụng tích cực trong thực tế. Sau những tiết lộ của Edward Snowden vào năm 2013, rõ ràng NSA (Cơ quan An ninh Quốc gia) đã tiến hành một chiến dịch giám sát hàng loạt. Một trong những hoạt động của nó là Quantum, một cuộc tấn công mạng tinh vi sử dụng phương pháp tiêm gói tin để chuyển hướng người dùng đang kết nối với các dịch vụ phổ biến (như Twitter, Gmail hoặc Facebook) đến các máy chủ đặc biệt, sau đó sẽ tấn công máy tính của nạn nhân để trao quyền kiểm soát hoàn toàn cho NSA. Dĩ nhiên, NSA phủ nhận mọi thứ. Thậm chí, họ còn phủ nhận sự tồn tại của chính mình. Một câu chuyện đùa trong ngành công nghiệp này là: " Nếu bạn không tin vào sự tồn tại của mình, bạn sẽ không thể nào tin được ".

Q: NSA có nghĩa là gì?

A: Không có cơ quan như vậy

# 8.2.4 Gián đoạn

Các cuộc tấn công vào tính sẵn có được gọi là các cuộc tấn công từ chối dịch vụ. Chúng xảy ra khi một nạn nhân nhận được dữ liệu mà nó không thể xử lý, và kết quả là trở nên không phản hồi. Có nhiều lý do tại sao một cỗ máy có thể ngừng phản hồi:

1. Sụp đổ. Kẻ tấn công gửi nội dung khiến nạn nhân bị sụp đổ hoặc treo cổ. Một ví dụ về một cuộc tấn công như vậy là tiếng ping của cái chết mà chúng ta đã thảo luận trước đó.
2. Tính phức tạp thuật toán. Kẻ tấn công gửi dữ liệu được tạo ra một cách đặc biệt để tạo ra rất nhiều chi phí (thuật toán ). Giả sử một máy chủ cho phép khách hàng gửi nhiều truy vấn tìm kiếm. Trong trường hợp đó, một cuộc tấn công phức tạp thuật toán có thể bao gồm một số biểu thức chính quy phức tạp, gây ra thời gian tìm kiếm trong trường hợp xấu nhất cho máy chủ.
3. Ngập lụt/bão lụt. Kẻ tấn công dội bom nạn nhân với một lượng lớn các yêu cầu hoặc câu trả lời mà hệ thống kém không thể theo kịp. Thường xuyên, nhưng không phải luôn luôn, nạn nhân cuối cùng sẽ bị sập.

Các cuộc tấn công tràn đã trở thành vấn đề nhức đầu của các tổ chức bởi ngày nay, thực hiện các cuộc tấn công DoS quy mô lớn rất dễ dàng và rẻ tiền. Chỉ với vài đô-la hoặc euro, bạn có thể thuê một mạng bot bao gồm hàng nghìn máy để tấn công bất kỳ địa chỉ nào bạn muốn. Nếu dữ liệu tấn công được gửi từ một số lượng lớn máy phân tán, chúng tôi gọi cuộc tấn công là DDoS (Cuộc tấn công từ chối dịch vụ phân tán ). Các dịch vụ chuyên biệt trên Internet, được gọi là booters hoặc stress

# SYN Lũ lụt

Ngày xưa, các cuộc tấn công DDoS khá đơn giản. Lấy thí dụ, bạn sẽ dùng một số lớn máy bị hack để khởi chạy một cuộc tấn công tràn SYN. Tất cả các máy này sẽ gửi đoạn SYN TCP đến máy phục vụ, thường bị giả mạo để làm cho nó có vẻ như đến từ máy khác. Trong khi máy phục vụ trả lời với SYN/ACK, không ai hoàn thành bắt tay TCP, để lại máy phục vụ treo lơ lửng. Việc này khá tốn kém. Một máy chỉ có thể giữ một số kết nối giới hạn trong trạng thái nửa mở. Sau đó, nó không còn chấp nhận kết nối mới nữa.

Có nhiều giải pháp cho các cuộc tấn công tràn SYN. Chẳng hạn, chúng ta có thể đơn giản bỏ kết nối mở nửa chừng khi chúng ta đạt đến giới hạn để ưu tiên kết nối mới hoặc giảm thời hạn nhận SYN. Một giải pháp rất hay và đơn giản, được nhiều hệ thống ngày nay hỗ trợ, có tên là cookie SYN, cũng được thảo luận ngắn trong Chương 6. Các hệ thống được bảo vệ bằng cookie SYN dùng thuật toán đặc biệt để xác định số thứ tự ban đầu theo cách mà máy phục vụ không cần nhớ gì về kết nối cho đến khi nó nhận gói tin thứ ba trong quan hệ ba chiều. Hãy nhớ rằng số thứ tự có độ rộng là 32 bit. Với cookie SYN, máy phục vụ chọn số thứ tự ban đầu như sau:

1. 5 bit trên cùng là giá trị của

/$t$
/
modulo 32, trong đó

/$t$
/
là một bộ đếm thời gian tăng dần từ từ (ví dụ: bộ đếm thời gian tăng cứ sau 64 giây).
2. 3 bit tiếp theo là một mã hoá của MSS (kích thước đoạn tối đa), cho tám giá trị có thể cho MSS.

3.24 bit còn lại là giá trị của một mã băm mật mã trên dấu thời gian t và địa chỉ IP nguồn, địa chỉ IP đích, số cổng.

Ưu điểm của số thứ tự này là máy phục vụ có thể chỉ cần gắn nó vào một SYN/ACK, và quên nó đi. Nếu cái bắt tay không bao giờ hoàn tất, nó không bị bong ra (hoặc bong ra bất cứ cái gì mà máy phục vụ có trên lưng nó ). Nếu cái bắt tay hoàn tất, chứa số thứ tự riêng của nó cộng với một trong phần ghi nhận, máy phục vụ có khả năng tái tạo mọi trạng thái cần thiết để thiết lập kết nối. Trước tiên, nó kiểm tra xem chuỗi băm mật mã có khớp với giá trị t gần đây không, rồi nhanh chóng xây dựng lại mục nhập hàng đợi SYN bằng MSS được mã hóa trong 3 bit. Trong khi SYN Cookies chỉ cho phép tám kích cỡ đoạn khác nhau, và làm cho số thứ tự tăng nhanh hơn bình thường, thì tác động là tối thiểu trong thực tế. Điều đặc biệt hay là sơ đồ này tương thích với TCP thông thường, và không yêu cầu ứng dụng khách hỗ trợ cùng phần mở rộng.

Tất nhiên, vẫn có thể khởi chạy một cuộc tấn công DDoS ngay cả khi có cookie SYN bằng cách hoàn thành bắt tay, nhưng điều này tốn kém hơn cho những kẻ tấn công (vì các máy của họ cũng có giới hạn đối với các kết nối TCP mở) và quan trọng hơn, ngăn chặn các cuộc tấn công TCP với địa chỉ IP giả mạo.

# Phản ánh và Khuếch đại trong các cuộc tấn công DDoS

Tuy nhiên, tấn công DDoS dựa trên TCP không phải là trò chơi duy nhất trong thành phố. Trong những năm gần đây, ngày càng nhiều cuộc tấn công DDoS quy mô lớn đã dùng UDP làm giao thức vận chuyển. Làm giả các gói tin UDP thường dễ dàng. Hơn nữa, với UDP, có thể lừa các máy chủ hợp pháp trên Internet để khởi động cái gọi là các cuộc tấn công phản hồi vào một nạn nhân. Trong một cuộc tấn công phản hồi, kẻ tấn công gửi một yêu cầu với một địa chỉ nguồn bị làm giả đến một dịch vụ UDP hợp pháp, chẳng hạn, một máy chủ tên. Máy chủ sẽ trả lời địa chỉ bị làm giả. Nếu chúng ta làm điều này từ một số lượng lớn máy chủ, thì một lượng lớn các gói tin trả lời UDP có nhiều khả năng sẽ hạ gục nạn nhân. Các cuộc tấn công phản hồi có hai ưu điểm chính.

1. Bằng cách thêm mức độ đánh lạc hướng, kẻ tấn công gây khó khăn cho nạn nhân trong việc chặn người gửi ở đâu đó trong mạng (sau cùng, người gửi đều là máy chủ hợp pháp).
2. Nhiều dịch vụ có thể làm gia tăng sự tấn công bằng cách gửi những câu trả lời lớn cho những yêu cầu nhỏ.

Những cuộc tấn công DDoS dựa vào khuếch đại này đã chịu trách nhiệm cho một số lượng lưu lượng tấn công DDoS lớn nhất trong lịch sử, dễ dàng đạt tới phạm vi Terabit trên giây. Điều kẻ tấn công phải làm để một cuộc tấn công khuếch đại thành công là tìm kiếm các dịch vụ có thể truy cập công khai với hệ số khuếch đại lớn. Lấy thí dụ, khi một gói yêu cầu nhỏ trở thành một gói trả lời lớn, hoặc

Hơn nữa, nhiều gói tin trả lời lớn. Hệ số khuếch đại byte thể hiện độ lợi tương đối tính bằng byte, trong khi hệ số khuếch đại gói tin thể hiện độ lợi tương đối. Hình 8-7 cho thấy các hệ số khuếch đại cho một số giao thức phổ biến. Mặc dù những con số này có vẻ ấn tượng, nhưng tốt hơn hết là nên nhớ rằng đây là mức trung bình và các máy chủ riêng lẻ có thể có mức trung bình cao hơn. Thú vị thay, DNSSEC, giao thức được thiết kế để sửa các vấn đề bảo mật của DNS, có hệ số khuếch đại cao hơn nhiều so với DNS cũ, vượt quá 100 đối với một số máy chủ. Không thua kém, các máy chủ có cấu hình memcached sai (cơ sở dữ liệu bộ nhớ trong nhanh) đã có hệ số khuếch đại vượt quá 50.000 trong cuộc tấn công khuếch đại quy mô lớn 1,7 Tbps vào năm 2018.

<table><tr><td>Protocol</td><td>Byte amplification</td><td>Packet amplification</td></tr><tr><td>NTP</td><td>556.9</td><td>3.8</td></tr><tr><td>DNS</td><td>54.6</td><td>2.1</td></tr><tr><td>Bittorrent</td><td>3.8</td><td>1.6</td></tr></table>

Hình 8-7. Hệ số khuếch đại cho các giao thức phổ biến

# Bảo vệ chống lại các cuộc tấn công DDoS

Phòng thủ trước những dòng giao thông khổng lồ như vậy không dễ dàng, nhưng vẫn tồn tại một số biện pháp phòng thủ. Một kỹ thuật khá đơn giản là chặn giao thông gần nguồn. Cách phổ biến nhất để làm điều đó là sử dụng một kỹ thuật gọi là lọc đi, theo đó một thiết bị mạng như tường lửa sẽ chặn tất cả các gói tin gửi đi có địa chỉ IP nguồn không tương ứng với các gói tin bên trong mạng mà nó được đính kèm. Tất nhiên, điều này đòi hỏi tường lửa phải biết những gói tin nào có thể đến với một địa chỉ IP nguồn cụ thể, thường chỉ có thể ở rìa mạng; ví dụ, một mạng trường đại học có thể biết tất cả các phạm vi địa chỉ IP trên mạng trong khuôn viên trường và do đó có thể chặn giao thông gửi đi từ bất kỳ địa chỉ IP nào không thuộc sở hữu của nó. Tính năng kép để lọc đi là lọc xâm nhập, theo đó một thiết bị mạng lọc tất cả giao thông đến với các địa chỉ IP nội bộ.

Một biện pháp khác chúng ta có thể thực hiện là thử và hấp thụ cuộc tấn công DDoS với công suất dự phòng. Làm như vậy là đắt tiền và có thể không chi trả được trên cơ sở cá nhân, cho tất cả trừ những người chơi lớn nhất. May mắn thay, không có lý do để làm điều này cá nhân. Bằng cách tập hợp các nguồn lực có thể được sử dụng bởi nhiều bên, ngay cả những người chơi nhỏ hơn cũng có thể đủ khả năng bảo vệ DDoS. Giống như bảo hiểm, giả định là không phải tất cả mọi người sẽ bị tấn công cùng một lúc.

Vậy bạn sẽ nhận được bảo hiểm gì? Một số tổ chức đề nghị bảo vệ trang web của bạn bằng cách bảo vệ DDoS dựa trên đám mây, sử dụng sức mạnh của đám mây, để mở rộng dung lượng khi cần thiết, để chống lại các cuộc tấn công DoS. Cốt lõi của việc bảo vệ bao gồm che chắn đám mây và thậm chí che giấu địa chỉ IP của máy chủ thực. Tất cả các yêu cầu được gửi đến các proxy trong đám mây để lọc ra các dữ liệu và dữ liệu.

Lưu lượng truy cập độc hại là tốt nhất có thể (mặc dù làm như vậy có thể không dễ dàng cho các cuộc tấn công nâng cao) và chuyển tiếp các yêu cầu lành tính đến máy chủ thực.Nếu số lượng yêu cầu hoặc lưu lượng truy cập cho một máy chủ cụ thể tăng lên, đám mây sẽ phân bổ nhiều tài nguyên hơn để xử lý các gói tin này. Nói cách khác, đám mây " hấp thụ " dòng dữ liệu.Thông thường, nó cũng có thể hoạt động như một bộ lọc để làm sạch dữ liệu.Ví dụ, nó có thể loại bỏ các phân đoạn TCP chồng chéo hoặc các kết hợp kỳ lạ của các cờ TCP, và nói chung phục vụ như một WAF (Web Application Firewall).

Để chuyển tiếp lưu lượng qua các proxy dựa trên đám mây, các chủ sở hữu trang web có thể chọn giữa nhiều lựa chọn với các thẻ giá khác nhau. Nếu họ có khả năng chi trả, họ có thể chọn BGP blackholing. Trong trường hợp này, giả định là chủ sở hữu trang web kiểm soát toàn bộ một khối (16.777.216) địa chỉ. Ý tưởng là chủ sở hữu chỉ cần rút các thông báo BGP cho khối đó khỏi các bộ định tuyến của mình. Thay vào đó, nhà cung cấp bảo mật dựa trên đám mây bắt đầu công bố IP này từ mạng của mình, để tất cả lưu lượng truy cập cho máy chủ sẽ được chuyển lên đám mây trước. Tuy nhiên, không phải ai cũng có toàn bộ khối mạng để chơi, hoặc có thể chi trả chi phí định tuyến lại BGP. Đối với họ, có một lựa chọn tiết kiệm hơn là sử dụng định tuyến lại DNS. Trong trường hợp này, quản trị viên trang web sẽ thay đổi ánh xạ DNS trong máy chủ tên của họ để chỉ đến các máy chủ trên đám mây, thay vì máy chủ thực. Trong cả hai trường hợp, khách truy cập sẽ gửi gói tin của họ đến proxy thuộc sở hữu của nhà cung cấp bảo mật dựa trên đám mây trước và các proxy dựa trên đám mây này sau đó chuyển tiếp gói tin đến máy chủ thực.

Định tuyến lại DNS dễ thực hiện hơn, nhưng các bảo đảm bảo mật của nhà cung cấp bảo mật dựa trên đám mây chỉ mạnh nếu địa chỉ IP thực của máy chủ vẫn bị ẩn. Nếu kẻ tấn công có được địa chỉ này, chúng có thể bỏ qua đám mây và tấn công trực tiếp máy chủ. Không may là có nhiều cách để địa chỉ IP có thể bị rò rỉ. Giống như FTP, một số ứng dụng Web gửi địa chỉ IP cho bên từ xa trong băng tần, vì vậy không có nhiều cách để thực hiện trong những trường hợp đó. Ngoài ra, kẻ tấn công có thể xem dữ liệu DNS lịch sử để xem địa chỉ IP nào đã được đăng ký cho máy chủ trong quá khứ. Một số công ty thu thập và bán dữ liệu DNS lịch sử đó.

# 8.3 HỆ THỐNG PHÁT HIỆN TƯỜNG CHÁY VÀ XÂM NHẬP

Khả năng kết nối bất kỳ máy tính nào, ở bất kỳ đâu, với bất kỳ máy tính nào khác, ở bất kỳ đâu, là một điều may mắn không đồng nhất. Đối với những người ở nhà, việc lướt web rất thú vị. Đối với các nhà quản lý an ninh doanh nghiệp, đó là một cơn ác mộng. Hầu hết các công ty đều có một lượng lớn thông tin mật trên mạng-bí mật thương mại, kế hoạch phát triển sản phẩm, chiến lược tiếp thị, phân tích tài chính, hồ sơ thuế, v. v... Tiết lộ thông tin này cho đối thủ cạnh tranh có thể gây ra hậu quả nghiêm trọng.

Ngoài nguy cơ rò rỉ thông tin ra ngoài, cũng có nguy cơ rò rỉ thông tin vào trong. Cụ thể, vi-rút, giun và các loài gây hại kỹ thuật số khác có thể xâm phạm an ninh, phá hủy dữ liệu có giá trị và lãng phí một lượng lớn các quản trị viên.

Thường thì chúng được nhập khẩu bởi những nhân viên bất cẩn, những người muốn chơi một trò chơi mới tinh tế nào đó.

Do đó, cần có cơ chế để giữ các bit " tốt " ở trong và các bit " xấu " ở ngoài. Một phương pháp là sử dụng mã hóa, bảo vệ dữ liệu trong quá trình chuyển giữa các trang web an toàn. Tuy nhiên, nó không thể ngăn chặn những kẻ xâm nhập và gây hại kỹ thuật số xâm nhập vào mạng LAN của công ty. Để thấy cách thực hiện mục tiêu này, chúng ta cần xem xét tường lửa.

# 8.3.1 Tường lửa

Tường lửa chỉ là một sự chuyển thể hiện đại của dự phòng an ninh thời Trung cổ: đào một con hào rộng và sâu xung quanh lâu đài của bạn. Thiết kế này buộc mọi người vào hoặc ra khỏi lâu đài phải đi qua một cầu rút, nơi họ có thể bị cảnh sát V/R kiểm tra. Với mạng, mẹo tương tự cũng có thể xảy ra: một công ty có thể có nhiều mạng LAN được kết nối tùy ý, nhưng tất cả lưu lượng đến hoặc đi từ công ty đều bị buộc qua cầu rút điện tử (tường lửa ), như trong Hình 8-8. Không có tuyến đường nào khác tồn tại.

![](images/c08866877c8a8987071ca6f978a8d11a59b6545d8b133ff5497e2c4bf47e6138.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Mạng nội bộ"] --> B["Tường lửa"]
B --> C["Khu phi quân sự"]
C --> D["Bên ngoài"]
sơ đồ con Vành đai bảo mật
E["Máy tính"] --> F["Máy chủ"]
G["Máy tính"] --> H["Máy chủ"]
kết thúc
đồ thị con Bên ngoài
Tôi["Internet"]
kết thúc
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#ffc,đột quỵ:#333
kiểu F điền:#cfc,đột quỵ:#333
kiểu G điền:#ffc,đột quỵ:#333
kiểu H điền:#cfc,đột quỵ:#333
kiểu tôi điền:#fcc,đột quỵ:#333
```
</details>

Hình 8-8. Tường lửa bảo vệ mạng nội bộ.

Tường lửa hoạt động như một bộ lọc gói tin. Nó kiểm tra mỗi gói tin gửi và nhận. Gói tin đáp ứng một số tiêu chí được mô tả trong quy tắc do quản trị mạng xây dựng được chuyển tiếp bình thường. Gói tin không đạt yêu cầu sẽ bị bỏ đi một cách không lịch sự.

Tiêu chuẩn lọc thường được đưa ra như là quy tắc hay bảng liệt kê các nguồn và đích chấp nhận được, các nguồn và đích bị chặn, và quy tắc mặc định về việc phải làm gì với gói tin đến từ hay đi đến máy khác. Trong trường hợp thông thường của thiết lập TCP/IP, một nguồn hay đích có thể gồm một địa chỉ IP và một cổng. Các cổng chỉ ra dịch vụ nào cần thiết. Lấy thí dụ, cổng TCP 25 cho thư, và cổng TCP 80 cho HTTP. Một số cổng có thể bị chặn hoàn toàn. Lấy thí dụ, một công ty có thể chặn các gói tin đến cho mọi địa chỉ IP kết hợp với cổng TCP 79. Nó đã từng phổ biến cho dịch vụ Finger.

để tìm địa chỉ email của mọi người nhưng ngày nay hầu như không được sử dụng do vai trò của nó trong một cuộc tấn công nổi tiếng (tình cờ) trên Internet vào năm 1988.

Các cổng khác không dễ bị chặn. Khó khăn là quản trị mạng muốn bảo mật nhưng không thể cắt đứt liên lạc với thế giới bên ngoài. Sắp xếp đó sẽ đơn giản hơn và tốt hơn nhiều cho bảo mật, nhưng sẽ không có kết thúc cho người dùng phàn nàn về nó. Đây là nơi sắp xếp như DMZ (DeMilitarized Zone) được hiển thị trong Hình 8-8 có ích. DMZ là một phần của mạng công ty nằm ngoài phạm vi bảo mật. Bất cứ điều gì ở đây. Bằng cách đặt một máy như máy chủ Web vào DMZ, các máy tính trên Internet có thể liên lạc với nó để duyệt trang web của công ty. Bây giờ tường lửa có thể được cấu hình để ngăn chặn lưu lượng TCP đến cổng 80 để các máy tính trên Internet không thể sử dụng cổng này để tấn công các máy tính trên mạng nội bộ. Để cho phép quản lý máy chủ Web, tường lửa có thể có quy tắc cho phép kết nối giữa máy nội bộ và máy chủ Web.

Tường lửa ngày càng trở nên phức tạp hơn trong cuộc chạy đua vũ trang với kẻ tấn công. Ban đầu, tường lửa áp dụng một quy tắc riêng cho mỗi gói tin, nhưng khó viết quy tắc cho phép chức năng hữu ích nhưng chặn mọi lưu lượng không mong muốn. Tường lửa trạng thái ánh xạ gói tin đến kết nối và dùng trường tiêu đề TCP/IP để theo dõi kết nối. Điều này cho phép các quy tắc, ví dụ, cho phép máy chủ Web bên ngoài gửi gói tin đến máy chủ nội bộ, nhưng chỉ khi máy chủ nội bộ thiết lập kết nối với máy chủ Web bên ngoài trước tiên. Quy tắc như vậy không khả thi với thiết kế không trạng thái, buộc phải chuyển qua hoặc bỏ tất cả gói tin từ máy chủ Web bên ngoài.

Một mức độ phức tạp khác của quá trình xử lý trạng thái là tường lửa để thực hiện các cổng cấp ứng dụng. Quá trình xử lý này liên quan đến tường lửa nhìn vào bên trong các gói tin, thậm chí vượt ra ngoài tiêu đề TCP, để xem ứng dụng đang làm gì. Với khả năng này, có thể phân biệt lưu lượng HTTP dùng để duyệt Web với lưu lượng HTTP dùng để chia sẻ tệp ngang hàng. Nhà quản trị có thể viết các quy tắc để tránh cho công ty chia sẻ tệp ngang hàng nhưng cho phép duyệt Web rất quan trọng đối với doanh nghiệp. Đối với tất cả các phương pháp này, lưu lượng đi có thể được kiểm tra cũng như lưu lượng đến, ví dụ, để ngăn các tài liệu nhạy cảm được gửi email bên ngoài công ty.

Như thảo luận trên đã làm rõ, tường lửa vi phạm phân lớp giao thức chuẩn. Chúng là thiết bị lớp mạng, nhưng chúng nhìn trộm các lớp vận chuyển và ứng dụng để lọc. Điều này khiến chúng dễ bị tổn thương. Chẳng hạn, tường lửa có xu hướng dựa vào quy ước đánh số cổng chuẩn để xác định loại lưu lượng được mang trong gói tin. Các cổng chuẩn thường được dùng, nhưng không phải với mọi máy tính, cũng không phải với mọi ứng dụng. Một số ứng dụng ngang hàng chọn cổng một cách động để tránh dễ bị phát hiện (và chặn ). Hơn nữa, mã hóa che giấu thông tin lớp cao hơn khỏi tường lửa. Cuối cùng, tường lửa không thể dễ dàng nói chuyện với các máy tính giao tiếp qua nó để cho họ biết các chính sách đang áp dụng và tại sao kết nối bị bỏ. Nó phải giả vờ như nó là một dây bị đứt. Vì những lý do này, những người theo chủ nghĩa mạng thuần túy không muốn dùng tường lửa để ngăn chặn các giao thức.

Hãy xem tường lửa là một khiếm khuyết trong kiến trúc Internet. Tuy nhiên, Internet có thể là một nơi nguy hiểm nếu bạn là một máy tính. Tường lửa sẽ giúp giải quyết vấn đề này, nên chúng sẽ tồn tại.

Ngay cả khi tường lửa được cấu hình hoàn hảo, vẫn tồn tại nhiều vấn đề bảo mật. Ví dụ, nếu tường lửa được cấu hình để cho phép chứa các gói tin từ một số mạng cụ thể (ví dụ, các nhà máy khác của công ty), một kẻ xâm nhập bên ngoài tường lửa có thể giả mạo địa chỉ nguồn để vượt qua kiểm tra này. Nếu một kẻ nội gián muốn gửi các tài liệu bí mật, hắn có thể mã hoá chúng hoặc thậm chí chụp ảnh và gửi ảnh dưới dạng tệp JPEG, bỏ qua bất kỳ bộ lọc email nào. Và chúng ta thậm chí chưa thảo luận về thực tế rằng, mặc dù ba phần tư các cuộc tấn công đến từ bên ngoài tường lửa, nhưng các cuộc tấn công từ bên trong tường lửa, ví dụ, từ các nhân viên bất mãn, có thể gây thiệt hại nhất (Verizon, 2009).

Một vấn đề khác với tường lửa là chúng chỉ cho phép một vòng bảo vệ duy nhất. Nếu vòng bảo vệ đó bị xâm phạm, mọi sự mạo hiểm sẽ bị loại bỏ. Vì lý do này, tường lửa thường được sử dụng để bảo vệ nhiều lớp. Ví dụ, tường lửa có thể bảo vệ lối vào mạng nội bộ và mỗi máy tính cũng có thể sử dụng tường lửa riêng. Những độc giả nào cho rằng chỉ cần một điểm kiểm tra an ninh là đủ rõ ràng chưa từng thực hiện chuyến bay quốc tế trên một hãng hàng không theo lịch trình gần đây. Do đó, nhiều mạng hiện nay có nhiều mức tường lửa, xuống đến tường lửa cho mỗi máy chủ-một ví dụ đơn giản về bảo vệ chuyên sâu. Chỉ cần nói rằng ở cả sân bay và mạng máy tính, nếu kẻ tấn công phải phá hoại nhiều hệ thống phòng thủ độc lập, chúng sẽ khó xâm nhập toàn bộ hệ thống hơn nhiều.

# 8.3.2 Phát hiện và ngăn chặn xâm nhập

Bên cạnh tường lửa và thiết bị lọc, các nhà quản trị mạng có thể triển khai nhiều biện pháp phòng thủ khác, chẳng hạn như hệ thống phát hiện xâm nhập và hệ thống ngăn chặn xâm nhập, sẽ được mô tả ngắn gọn. Như tên gọi của nó, vai trò của IDS (Intrusion Detection System-Hệ thống phát hiện xâm nhập) là phát hiện các cuộc tấn công-lý tưởng nhất là trước khi chúng có thể gây ra bất kỳ thiệt hại nào. Ví dụ, chúng có thể tạo ra cảnh báo ngay từ đầu, khi bắt đầu một cuộc tấn công, khi nó quan sát việc quét cổng hoặc tấn công mật khẩu ssh bằng vũ lực (trong đó kẻ tấn công chỉ đơn giản là thử nhiều mật khẩu phổ biến để đăng nhập), hoặc khi IDS tìm thấy chữ ký của khai thác mới nhất và lớn nhất trong kết nối TCP. Tuy nhiên, nó cũng có thể phát hiện các cuộc tấn công chỉ ở giai đoạn sau, khi một hệ thống đã bị xâm nhập và hiện đang thể hiện hành vi bất thường.

Chúng ta có thể phân loại các hệ thống phát hiện xâm nhập bằng cách xem xét nơi chúng hoạt động và cách thức hoạt động. HIDS (IDS dựa trên Host) hoạt động trên chính điểm cuối, chẳng hạn như máy tính xách tay hoặc máy chủ, và quét, ví dụ, hành vi của phần mềm hoặc lưu lượng mạng đến và đi từ máy chủ Web trên máy đó. Ngược lại, NIDS (IDS mạng) kiểm tra lưu lượng cho một tập hợp các máy trên mạng. Cả hai đều có ưu điểm và nhược điểm.

NIDS rất hấp dẫn vì nó bảo vệ nhiều máy móc, với khả năng tương quan các sự kiện liên quan đến các máy chủ khác nhau và không sử dụng hết tài nguyên trên

Một ví dụ khác là giả sử kết nối TCP chứa các đoạn TCP chồng chéo lên nhau: gói A chứa byte 1-200 trong khi gói B chứa byte 100-300. Rõ ràng là có sự chồng chéo giữa các byte trong các trọng tải. Chúng ta cũng giả sử rằng các byte trong vùng chồng chéo là khác nhau. IDS sẽ làm gì?

Câu hỏi thật sự là: máy nhận sẽ dùng byte nào? Nếu máy dùng byte của gói tin A, IDS sẽ kiểm tra nội dung độc hại của các byte này và bỏ qua các byte trong gói tin B. Tuy nhiên, nếu máy dùng byte trong gói tin B thì sao? Và nếu vài máy trong mạng lấy byte trong gói tin A, và vài máy khác lấy byte trong gói tin B? Ngay cả nếu các máy đều giống nhau và IDS biết cách lắp ráp các luồng TCP, vẫn có thể khó khăn. Giả sử mọi máy thường lấy byte trong gói tin A. Nếu IDS nhìn vào gói tin đó, vẫn sai nếu đích đến của gói tin là cách xa hai hay ba mạng, và giá trị TTL trong gói tin A là 1, nên nó không bao giờ đến đích. Các mẹo mà kẻ tấn công dùng TTL, hoặc phạm vi byte chồng chéo trong đoạn IP hay TCP, được gọi là kỹ thuật trốn tránh IDS.

Một vấn đề khác với NIDS là mã hoá. Nếu các byte mạng không còn có thể giải mã được nữa, IDS sẽ khó xác định chúng có độc hại hay không. Đây là một ví dụ khác về một biện pháp bảo mật (mã hoá) làm giảm sự bảo vệ của một IDS khác. Để giải quyết vấn đề này, các quản trị viên có thể đưa cho IDS các khóa mã hoá cho NIDS. Cách này có hiệu quả, nhưng không lý tưởng, vì nó gây thêm đau đầu về quản lý khóa. Ngoài ra, hãy quan sát IDS thấy tất cả lưu lượng mạng và có xu hướng chứa rất nhiều dòng mã. Nói cách khác, nó có thể tạo thành mục tiêu rất thú vị cho kẻ tấn công. Bẻ khoá IDS và bạn có thể truy cập vào tất cả lưu lượng mạng!

IDS dựa trên máy chủ có nhược điểm là nó sử dụng tài nguyên ở mỗi máy mà nó chạy và nó chỉ thấy một phần nhỏ các sự kiện trong mạng.Mặt khác, nó không gặp nhiều vấn đề trốn tránh như nó có thể kiểm tra lưu lượng truy cập sau khi nó đã được lắp ráp lại bởi chính ngăn xếp mạng của máy mà nó đang cố gắng bảo vệ.Ngoài ra, trong các trường hợp như IPsec, nơi các gói tin được mã hoá và giải mã trong lớp mạng, IDS có thể kiểm tra dữ liệu sau khi giải mã.

Bên cạnh các vị trí khác nhau của IDS, chúng ta cũng có một số lựa chọn trong cách IDS xác định liệu một thứ gì đó có gây ra mối đe dọa hay không. Có hai loại chính. Các hệ thống phát hiện xâm nhập dựa trên chữ ký sử dụng các mẫu theo byte hoặc chuỗi gói tin là triệu chứng của các cuộc tấn công đã biết. Nếu bạn biết gói tin UDP đến cổng 53 với 10 byte cụ thể khi bắt đầu tải trọng là một phần của khai thác E, IDS có thể dễ dàng quét lưu lượng mạng để tìm mẫu

Thông thường, chỉ trao đổi lưu lượng SMTP và DNS với một vài địa chỉ IP, đột nhiên bắt đầu gửi lưu lượng HTTP đến nhiều địa chỉ IP hoàn toàn không xác định bên ngoài mạng nội bộ. IDS có thể phân loại điều này là đáng ngờ. Vì các hệ thống phát hiện xâm nhập dựa trên bất thường như vậy, hay nói ngắn gọn là các hệ thống phát hiện bất thường, kích hoạt bất kỳ hành vi bất thường nào, chúng có khả năng phát hiện các cuộc tấn công mới cũng như cũ. Nhược điểm là các cảnh báo không mang nhiều lời giải thích. Nghe thấy "một điều bất thường đã xảy ra trong mạng " ít cụ thể hơn và ít hữu ích hơn nhiều so với việc biết rằng " máy quay an ninh ở cổng hiện đang bị tấn công bởi phần mềm độc hại Hajime. "

Một IPS (Intrusion Prevention System-Hệ thống ngăn chặn xâm nhập) không chỉ phát hiện được cuộc tấn công mà còn ngăn chặn nó. Theo nghĩa đó, nó là một bức tường lửa được tôn vinh. Ví dụ, khi IPS nhìn thấy một gói tin có chữ ký Hajime, nó có thể thả nó xuống sàn thay vì cho phép nó tiếp cận camera an ninh. Để làm được điều đó, IPS nên nằm trên đường dẫn đến mục tiêu và đưa ra quyết định chấp nhận hoặc thả lưu lượng "khi đang bay". Ngược lại, IDS có thể nằm ở nơi khác trong mạng, miễn là chúng ta phản chiếu tất cả lưu lượng để nó nhìn thấy nó. Giờ bạn có thể hỏi: tại sao phải bận tâm? Tại sao không đơn giản là triển khai IPS và chấm dứt hoàn toàn mối đe dọa? Một phần câu trả lời là hiệu suất: quá trình xử lý tại IDS quyết định tốc độ truyền dữ liệu. Nếu bạn có rất ít thời gian, bạn có thể không thể phân tích dữ liệu một cách sâu sắc. Quan trọng hơn, nếu bạn sai thì sao? Cụ thể, nếu IPS quyết định một kết nối có chứa một cuộc tấn công và thả nó xuống, mặc dù nó lành tính? Điều đó thực sự tồi tệ nếu kết nối quan trọng, ví dụ, khi doanh nghiệp của bạn phụ thuộc vào nó. Tốt hơn hết là cảnh báo và để ai đó xem xét nó, để quyết định xem nó có thực sự độc hại hay không.

Trên thực tế, điều quan trọng là bạn phải biết tần suất IDS hay IPS của bạn có thể đúng hay không. Nếu nó đưa ra quá nhiều cảnh báo sai (nên sai) thì cuối cùng bạn có thể phải bỏ ra rất nhiều thời gian và tiền bạc để đuổi theo chúng. Ngược lại, nếu IDS tỏ ra bảo thủ và thường không đưa ra cảnh báo khi các cuộc tấn công xảy ra (nên sai) thì những kẻ tấn công vẫn có thể dễ dàng làm tổn hại đến hệ thống của bạn. Số lượng các sai sót (FPs) và sai sót (FNs) đối với sai sót (TPs) và sai sót (TNs) sẽ quyết định tính hữu dụng của việc bảo vệ bạn. Chúng ta thường thể hiện các thuộc tính này dưới dạng độ chính xác và khả năng nhớ lại. Độ chính xác là một thước đo cho biết có bao nhiêu báo động mà bạn tạo ra đã được chứng minh. Theo thuật ngữ toán học:

/$P = TP/(TP + FP)$
/
Hãy nhớ lại xem bạn đã phát hiện được bao nhiêu cuộc tấn công thực sự:

/$R = TP/(TP + FN)$
/
Đôi khi, chúng ta kết hợp hai giá trị này trong phép đo F:

/$F = 2PR/(P + R)$
/
Cuối cùng, đôi khi chúng ta chỉ đơn giản quan tâm đến tần suất IDS hoặc IPS làm đúng mọi thứ.Trong trường hợp đó, chúng ta sử dụng sự chính xác như một thước đo:

/$A = (TP + TN)/total$
/
.

Mặc dù luôn đúng là giá trị ghi nhớ cao và độ chính xác cao luôn tốt hơn giá trị ghi nhớ thấp, nhưng số lượng các kết quả âm tính sai và dương tính sai thường có tương quan nghịch với nhau: nếu kết quả âm tính sai giảm xuống, kết quả dương tính sai sẽ tăng lên. Tuy nhiên, sự đánh đổi để có được phạm vi chấp nhận lại khác nhau tùy từng tình huống. Nếu bạn là Lầu Năm Góc, bạn sẽ rất quan tâm đến việc không bị tổn thương. Trong trường hợp đó, bạn có thể sẵn sàng đánh đổi để có thêm một vài kết quả dương tính sai, miễn là bạn không có các kết quả âm tính sai.

Nếu bạn là một trường học, mọi thứ có thể ít nghiêm trọng hơn và bạn có thể chọn không chi tiền cho một quản lý dành phần lớn thời gian làm việc để phân tích các báo động giả.

Chúng ta cần giải thích một điều cuối cùng về các thước đo này để bạn hiểu được tầm quan trọng của những kết quả dương tính sai. Chúng ta sẽ sử dụng phép loại suy tương tự như phép loại suy của Stefan Axelsson trong một bài báo có ảnh hưởng giải thích tại sao việc phát hiện xâm nhập lại khó khăn (Axelsson, 1999 ). Giả sử có một căn bệnh ảnh hưởng đến 1 trên 100.000 người trên thực tế. Bất kỳ ai được chẩn đoán mắc bệnh đều chết trong vòng một tháng. May mắn thay, có một bài kiểm tra tuyệt vời để xem liệu ai đó có bị nhiễm bệnh hay không. Bài kiểm tra này có thể giúp bạn hiểu rõ hơn về căn bệnh này.

/$99\%$
/
accuracy: nếu bệnh nhân bị bệnh

/$(S)$
/
Xét nghiệm sẽ dương tính (trong thế giới y học, xét nghiệm dương tính là điều xấu!) trong

/$99\%$
/
trong số các trường hợp, trong khi đối với bệnh nhân khỏe mạnh

/$(H)$
/
, xét nghiệm sẽ âm tính (

/$Neg$
/
) trong

/$99\%$
/
Một ngày nào đó bạn làm xét nghiệm và, thổi tôi xuống, xét nghiệm dương tính (nghĩa là, chỉ ra

/$Pos$
/
Câu hỏi đáng giá triệu đô: Điều này tệ đến mức nào? Diễn đạt theo cách khác: bạn có nên nói lời tạm biệt với bạn bè và gia đình, bán hết mọi thứ bạn có trong nhà, và sống một cuộc sống (ngắn ngủi) truỵ lạc trong 30 ngày lẻ tẻ còn lại? Hay không?

Để trả lời câu hỏi này, chúng ta nên xem xét bài toán.Điều chúng ta quan tâm là xác suất bạn mắc bệnh cho rằng bạn đã xét nghiệm dương tính:

/$P(S|Pos)$
/
. Những gì chúng tôi biết là:

$$P (P o s | S) = 0. 9 9$$

$$P (N e g | H) = 0. 9 9$$

$$P (S) = 0. 0 0 0 0 1$$

Để tính toán

/$P(S|Pos)$
/
, chúng tôi sử dụng định lý Bayes nổi tiếng:

$$P (S \mid P o s) = \frac {P (S) P (P o s \mid S)}{P (P o s)}$$

Trong trường hợp của chúng tôi, chỉ có hai kết quả khả thi cho xét nghiệm và hai kết quả khả thi cho bạn mắc bệnh. Nói cách khác

$$P (P o s) = P (S) P (P o s | S) + P (H) P (P o s | H)$$

$$w h e r e P (H) = 1 - P (S),$$

$$\text { and } \quad P (P o s | H) = 1 - P (N e g | H), \text { so   that: }$$

$$P (P o s) = P (S) P (P o s | S) + (1 - P (S)) (1 - P (N e g | H))$$

$$= 0. 0 0 0 0 1 * 0. 9 9 + 0. 9 9 9 9 9 * 0. 0 1$$

vậy là

$$P (S \mid P o s) = \frac {0 . 0 0 0 0 1 * 0 . 9 9}{0 . 0 0 0 0 1 * 0 . 9 9 + 0 . 9 9 9 9 9 * 0 . 0 1}$$

$$= 0. 0 0 0 9 8$$

Nói cách khác, xác suất bạn mắc bệnh là ít hơn

/$0.1\%$
/
Không cần phải hoảng loạn. (Tất nhiên là bạn đã bán vội vàng tất cả đồ đạc của mình trong một cuộc bán đấu giá tài sản).

Điều chúng ta thấy ở đây là xác suất cuối cùng bị chi phối mạnh mẽ bởi tỷ lệ dương tính giả

/$P(Pos|H) = 1 - P(Neg|H) = 0.01$
/
. Lý do là số lần xảy ra sự cố quá nhỏ (0,00001) đến nỗi tất cả các số hạng khác trong phương trình hầu như không được tính đến. Vấn đề này được gọi là ngụy biện tỷ lệ cơ sở. Nếu chúng ta thay " bị tấn công " bằng " bị bệnh " và " cảnh báo " bằng " xét nghiệm dương tính ", chúng ta sẽ thấy rằng ngụy biện tỷ lệ cơ sở cực kỳ quan trọng đối với bất kỳ giải pháp IDS hoặc IPS nào. Nó thúc đẩy nhu cầu giữ cho số lượng dương tính giả thấp.

Bên cạnh các nguyên tắc bảo mật cơ bản của Saltzer và Schroeder, nhiều người đã đưa ra các nguyên tắc bổ sung, thường rất thực tế. Một nguyên tắc đặc biệt hữu ích để đề cập ở đây là nguyên tắc bảo vệ chuyên sâu. Thường thì việc sử dụng nhiều kỹ thuật bổ sung để bảo vệ một hệ thống là một ý tưởng hay. Ví dụ, để ngăn chặn các cuộc tấn công, chúng ta có thể sử dụng tường lửa, hệ thống phát hiện xâm nhập và máy quét virus. Mặc dù không có biện pháp đơn lẻ nào có thể tự mình chứng minh được, nhưng ý tưởng ở đây là sẽ khó hơn nhiều nếu chúng ta có thể vượt qua tất cả các biện pháp đó cùng một lúc.

# 8.4 MÃ HÓA

Mật mã học xuất phát từ tiếng Hy Lạp có nghĩa là "văn bản bí mật." Nó có một lịch sử lâu dài và đầy màu sắc từ hàng ngàn năm trước. Trong phần này, chúng ta sẽ chỉ phác thảo một số điểm nổi bật, làm thông tin nền cho những gì tiếp theo. Để có một lịch sử hoàn chỉnh về mật mã học, cuốn sách của Kahn (1995) được khuyến nghị đọc. Để xử lý toàn diện các thuật toán, giao thức và ứng dụng mật mã hiện đại và các tài liệu liên quan, xem Kaufman et al. (2

Các chuyên gia phân biệt giữa mật mã và mã. Mật mã là sự biến đổi ký tự theo ký tự hoặc bit theo bit, không liên quan đến cấu trúc ngôn ngữ của thông điệp. Ngược lại, một mật mã thay thế một từ bằng một từ hoặc ký hiệu khác. Mã không còn được sử dụng nữa, mặc dù chúng có một lịch sử huy hoàng.

Bộ luật thành công nhất từng được nghĩ ra đã được Thủy quân lục chiến Hoa Kỳ sử dụng trong Thế chiến II ở Thái Bình Dương. Họ chỉ đơn giản là cho Thủy quân lục chiến Navajo nói chuyện với nhau bằng ngôn ngữ mẹ đẻ của họ, sử dụng các từ Navajo cụ thể cho thuật ngữ quân sự, ví dụ, chay-da-gahi-nail-tsaidi (nghĩa đen: kẻ giết rùa) cho vũ khí chống tăng. Ngôn ngữ Navajo có giọng điệu rất cao, cực kỳ phức tạp và không có dạng viết. Và không một ai ở Nhật Bản biết gì về nó. Vào tháng 9 năm 1945, Liên minh San Diego đã xuất bản một bài báo mô tả cách sử dụng bí mật trước đây của người Navajo để chống lại người Nhật, cho biết hiệu quả của nó. Người Nhật không bao giờ phá vỡ được bộ luật và nhiều người nói chuyện với người Navajo đã được trao giải thưởng " Người giỏi nhất trong số những người giỏi nhất ".

Sự kiện Mỹ đã phá luật của Nhật nhưng Nhật chưa bao giờ phá luật của Navajo đóng một vai trò quan trọng trong chiến thắng của Mỹ ở Thái Bình Dương.

# 8.4.1 Giới thiệu về Mật mã học

Trong lịch sử, có bốn nhóm người đã sử dụng và đóng góp cho nghệ thuật mật mã: quân đội, ngoại giao đoàn, người ghi nhật ký và những người yêu nhau. Trong số này, quân đội có vai trò quan trọng nhất và định hình lĩnh vực này qua nhiều thế kỷ. Trong các tổ chức quân sự, các thông điệp cần được mã hóa theo truyền thống được trao cho các nhân viên mật mã cấp thấp, được trả lương thấp để mã hóa và truyền tải. Khối lượng thông điệp khổng lồ đã ngăn cản công việc này được thực hiện bởi một vài chuyên gia ưu tú.

Trước khi máy tính ra đời, một trong những hạn chế chính của mật mã học là khả năng thực hiện các phép biến đổi cần thiết của nhân viên mật mã, thường là trên chiến trường với ít thiết bị. Một hạn chế nữa là khó khăn trong việc chuyển đổi nhanh chóng từ phương pháp mật mã này sang phương pháp mật mã khác, vì điều này đòi hỏi phải đào tạo lại một số lượng lớn người. Tuy nhiên, nguy cơ nhân viên mật mã bị kẻ thù bắt giữ đã khiến việc thay đổi phương pháp mật mã ngay lập tức là rất cần thiết. Những yêu cầu mâu thuẫn này đã làm nảy

![](images/6283251c51b327c1acd1d236acb30f3c07df0eee6fc75cbb8f4ea9302173327d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bản rõ, P"] --> B["Phương thức mã hóa, E"]
B --> C["Bản mã, C = E_K(P)"]
C --> D["Phương pháp giải mã, D"]
D --> E["Bản rõ, P"]
F["Kẻ xâm nhập thụ động chỉ lắng nghe"] --> G["Kẻ xâm nhập"]
H["Kẻ xâm nhập đang hoạt động có thể thay đổi tin nhắn"] --> I["Kẻ xâm nhập"]
J["Khóa mã hóa, K"] --> B
K["Khóa giải mã, K"] --> D
```
</details>

Hình 8-9. Mô hình mã hóa (đối với mật mã khóa đối xứng).

Những thông điệp cần được mã hóa, được gọi là văn bản thuần túy, được biến đổi bởi một hàm được đánh giá ngang bằng một phím. Đầu ra của quá trình mã hóa, được gọi là văn bản mật mã, sau đó được truyền đi, thường bằng sứ giả hoặc sóng vô tuyến. Chúng ta giả định rằng kẻ thù, hay kẻ xâm nhập, nghe và sao chép chính xác xuống văn bản mật mã hoàn chỉnh. Tuy nhiên, không giống như người nhận dự định, anh ta không biết cái gì sẽ được mã hóa.

Khoá giải mã và do đó không thể giải mã văn bản mật mã một cách dễ dàng.Đôi khi kẻ xâm nhập không chỉ có thể lắng nghe kênh liên lạc (kẻ xâm nhập thụ động) mà còn có thể ghi lại các thông điệp và phát lại chúng sau đó, tiêm thông điệp của chính mình hoặc sửa đổi các thông điệp hợp pháp trước khi chúng đến được người nhận (kẻ xâm nhập chủ động). nghệ thuật phá mã, được gọi là phân tích mật mã, và nghệ thuật tạo ra chúng (mã hoá) được gọi chung là mật mã học.

Thường sẽ hữu ích khi có một ký hiệu liên quan đến văn bản thuần túy, văn bản mật mã và các phím. Chúng tôi sẽ sử dụng

/$C = E_{K}(P)$
/
có nghĩa là việc mã hoá văn bản gốc P bằng khoá K sẽ cho ra văn bản mật mã C. Tương tự,

/$P = D_{K}(C)$
/
đại diện cho việc giải mã C để lấy lại văn bản gốc. Sau đó nó sẽ

$$D _ {K} (E _ {K} (P)) = P$$

Ký hiệu này cho thấy rằng E và D chỉ là các hàm toán học, mà chúng là. Phần khó khăn duy nhất là cả hai đều là hàm của hai tham số, và chúng ta đã viết một trong các tham số (phím) dưới dạng một chỉ số, chứ không phải là một đối số, để phân biệt nó với thông điệp.

Một quy tắc cơ bản của mật mã học là phải giả định rằng nhà phân tích mật mã biết các phương pháp được sử dụng để mã hóa và giải mã. Nói cách khác, nhà phân tích mật mã biết cách thức hoạt động chi tiết của các phương pháp mã hóa, E và giải mã, D trong Hình 8-9. Lượng công sức cần thiết để phát minh, kiểm tra và cài đặt một thuật toán mới mỗi khi phương pháp cũ bị tổn hại (hoặc được cho là bị tổn hại) luôn khiến việc giữ bí mật thuật toán mã hóa trở nên không thực tế. Nghĩ rằng nó bí mật

Đây là nơi khóa đi vào. Khóa bao gồm một chuỗi ngắn (tương đối) chọn ra một trong nhiều mã hóa tiềm năng. Trái với phương pháp tổng quát, vốn chỉ có thể thay đổi vài năm một lần, khóa có thể được thay đổi thường xuyên theo yêu cầu. Như vậy, mô hình cơ bản của chúng ta là một phương pháp tổng quát ổn định và được biết đến rộng rãi, được đánh giá cao bởi một khóa bí mật và dễ dàng thay đổi. Ý tưởng cho rằng nhà phân tích mật mã biết các thuật toán và rằng tính bí mật chỉ nằm trong các khóa được gọi là nguyên lý Kerckhoffs, đặt theo tên nhà mật mã quân sự gốc Hà Lan Auguste Kerckhoffs, người đầu tiên công bố nguyên lý này trên một tạp chí quân sự năm 1883 (Kerckhoffs, 1883 ). Như vậy, chúng ta có một mô hình cơ bản về các thuật toán mã hóa, một mô hình có thể được sử dụng để giải quyết các vấn đề liên quan đến mật mã.

Nguyên tắc của Kerckhoffs: tất cả các thuật toán phải được công khai; chỉ các khóa là bí mật.

Sự bí mật của thuật toán không thể được nhấn mạnh đủ. Cố gắng giữ bí mật thuật toán, vốn được biết đến trong thương mại là bảo mật bởi sự tối tăm, sẽ không bao giờ có hiệu quả. Ngoài ra, bằng cách công bố thuật toán, nhà mật mã học được tư vấn miễn phí từ một số lượng lớn các nhà mật mã học thuật háo hức phá vỡ hệ thống để họ có thể xuất bản các bài báo chứng minh họ thông minh như thế nào. Nếu nhiều chuyên gia đã cố gắng phá vỡ thuật toán trong một thời gian dài sau khi nó được công bố và không ai thành công, thì có lẽ nó khá vững chắc. (Mặt khác, các nhà nghiên cứu đã tìm thấy lỗi trong các giải pháp bảo mật mã nguồn mở như OpenSSL đã được hơn một thập kỷ. )

(Trong thực tế, lập luận " nếu có đủ nhãn quan, mọi lỗi đều nông cạn " không phải lúc nào cũng có hiệu quả).

Vì bí mật thực sự nằm ở chiếc chìa khóa, nên độ dài của nó là một vấn đề thiết kế quan trọng. Hãy xem xét một ổ khóa tổ hợp đơn giản. Nguyên tắc chung là bạn nhập các chữ số theo thứ tự. Ai cũng biết điều này, nhưng chiếc chìa khóa là bí mật. Độ dài của một chiếc chìa khóa hai chữ số có nghĩa là có 100 khả năng. Độ dài của một chiếc chìa khóa ba chữ số có nghĩa là 1.000 khả năng, và độ dài của một chiếc chìa khóa sáu chữ số có nghĩa là một triệu. Chiếc chìa khóa càng dài, hệ số công việc mà nhà giải mã phải xử lý càng cao. Hệ số công việc để phá vỡ hệ thống bằng cách tìm kiếm toàn bộ không gian khóa là lũy thừa mũ của độ dài chiếc chìa khóa. Bí mật đến từ việc có một thuật toán mạnh (nhưng công khai) và một chiếc chìa khóa dài. Để ngăn không cho đứa em trai đọc email của bạn, có lẽ thậm chí một chiếc chìa khóa 64-bit cũng được. Để sử dụng thương mại thường xuyên, có lẽ nên dùng 256 bit. Để ngăn các chính phủ lớn, cần dùng các chìa khóa lớn hơn, ít nhất 256 bit, và tốt hơn là nhiều hơn. Tình cờ thay, những con số này dùng cho mật mã đối xứng, trong đó mật mã và chìa khóa giải mã là như nhau. Chúng ta sẽ thảo luận về sự khác nhau giữa mật mã đối xứng và bất đối xứng sau.

Từ quan điểm của nhà giải mã, vấn đề giải mã có ba biến thể chính. Khi anh ta có một lượng văn bản mật mã và không có văn bản thô, anh ta sẽ phải đối mặt với vấn đề chỉ có văn bản mật mã. Các biểu tượng mật mã xuất hiện trong phần giải đố trên báo chí đã đặt ra loại vấn đề này. Khi nhà giải mã có một số văn bản mật mã và văn bản thô khớp nhau, vấn đề được gọi là vấn đề văn bản thô đã biết. Cuối cùng, khi nhà giải mã có khả năng mã hoá các đoạn văn bản thô do chính mình lựa

Những chuyên gia trong ngành mật mã thường cho rằng nếu mật mã có thể chịu được một cuộc tấn công chỉ dành cho văn bản mật mã thì nó sẽ an toàn. Giả định này rất ngây thơ. Trong nhiều trường hợp, chuyên gia mật mã có thể đoán tốt các phần của văn bản gốc. Ví dụ, điều đầu tiên nhiều máy tính nói khi khởi động là "đăng nhập: ". Được trang bị một số cặp văn bản gốc phù hợp, công việc của chuyên gia mật mã trở nên dễ dàng hơn nhiều. Để đạt được sự an toàn, chuyên gia mật mã nên thận trọng và đảm bảo rằng hệ thống không thể phá vỡ ngay cả khi đối thủ có thể mã hoá một lượng văn bản gốc tùy ý.

Trong lịch sử, các phương pháp mã hóa được chia thành hai loại: mật mã thay thế và mật mã chuyển vị. Bây giờ chúng ta sẽ nói ngắn gọn về từng loại này như là thông tin nền cho mật mã học hiện đại.

# 8.4.2 Hai nguyên tắc mật mã cơ bản

Mặc dù chúng ta sẽ nghiên cứu nhiều hệ thống mật mã khác nhau trong các trang tiếp theo, có hai nguyên tắc cơ bản của tất cả chúng rất quan trọng để hiểu. Hãy chú ý. Bạn vi phạm chúng với nguy cơ của bạn.

# Dự phòng

Nguyên tắc đầu tiên là tất cả các tin nhắn được mã hóa phải chứa một số dư thừa, nghĩa là thông tin không cần thiết để hiểu được tin nhắn. Một ví dụ có thể làm rõ tại sao điều này lại cần thiết. Hãy xem xét một công ty đặt hàng qua thư, Couch Potato (TCP), với 60.000 sản phẩm. Nghĩ rằng chúng rất hiệu quả, các lập trình viên của TCP quyết định đặt hàng các tin nhắn nên bao gồm một tên khách hàng 16 byte, tiếp theo là trường dữ liệu 3 byte (1 byte cho số lượng và 2 byte cho số sản phẩm).

Ban đầu, điều này có vẻ an toàn, và theo một nghĩa nào đó, đó là do những kẻ xâm nhập thụ động không thể giải mã các tin nhắn. Không may là nó cũng có một lỗ hổng nghiêm trọng khiến nó trở nên vô dụng. Giả sử một nhân viên vừa bị sa thải muốn trừng phạt TCP vì đã sa thải cô ta. Ngay trước khi rời đi, cô ta mang theo danh sách khách hàng. Cô ta làm việc suốt đêm để viết một chương trình tạo ra các đơn hàng giả sử dụng tên khách hàng thật. Vì không có danh sách các khóa, cô ta chỉ đặt các số ngẫu nhiên trong 3 byte cuối cùng và gửi hàng trăm đơn đặt hàng tới TCP.

Khi những tin nhắn này đến, máy tính của TCP sẽ sử dụng tên khách hàng để xác định khóa và giải mã tin nhắn. Thật không may cho TCP, hầu như mỗi tin nhắn 3 byte đều hợp lệ, vì vậy máy tính bắt đầu in ra hướng dẫn giao hàng. Mặc dù có vẻ hơi kỳ quặc khi một khách hàng đặt hàng 837 bộ xích đu cho trẻ em hoặc 540 hộp cát, nhưng theo tất cả những gì máy tính biết, khách hàng có thể đang lên kế hoạch mở một chuỗi sân chơi được nhượng quyền thương mại. Bằng cách này, một kẻ xâm nhập chủ động (cựu nhân viên) có thể gây ra rất nhiều rắc rối, mặc dù cô ta không thể hiểu được những tin nhắn mà máy tính của mình đang tạo ra.

Vấn đề này có thể được giải quyết bằng cách thêm tính dư thừa vào tất cả các tin nhắn. Ví dụ, nếu các tin nhắn có thứ tự được mở rộng đến 12 byte, 9 trong số đó phải là số 0, cuộc tấn công này sẽ không còn hiệu quả vì người cựu nhân viên không còn có thể tạo ra một dòng lớn các tin nhắn hợp lệ. Bài học rút ra từ câu chuyện này là tất cả các tin nhắn phải chứa lượng dư thừa đáng kể để những kẻ xâm nhập chủ động không thể gửi rác ngẫu nhiên và phải hiểu nó là một tin nhắn hợp lệ. Do đó, chúng ta có:

# Nguyên tắc mật mã 1: Tin nhắn phải chứa một số phần dư thừa

Tuy nhiên, việc thêm vào các phần dư thừa sẽ giúp các nhà phân tích mật mã dễ dàng phá vỡ các tin nhắn hơn. Giả sử rằng doanh nghiệp đặt hàng qua thư có tính cạnh tranh cao và đối thủ chính của Couch Potato, The Sofa Tuber, rất muốn biết TCP đang bán bao nhiêu hộp cát, vì vậy nó sẽ truy cập vào đường dây điện thoại của TCP. Trong sơ đồ ban đầu với các tin nhắn 3 byte, phân tích mật mã gần như không thể bởi vì sau khi đoán một chìa khóa, nhà phân tích mật mã không có cách nào để biết liệu nó có đúng hay không vì hầu hết các tin nhắn đều hợp pháp về mặt kỹ thuật. Với sơ đồ 12 byte mới, nhà phân tích mật mã dễ dàng phân biệt được một tin nhắn hợp lệ với một tin nhắn không hợp lệ.

Nói cách khác, khi giải mã một tin nhắn, người nhận phải có thể biết nó có hợp lệ hay không bằng cách kiểm tra tin nhắn và có lẽ thực hiện một

Tính toán đơn giản.Sự dư thừa này là cần thiết để ngăn chặn những kẻ xâm nhập đang hoạt động gửi rác và lừa người nhận giải mã rác và hành động trên "văn bản đơn giản."

Tuy nhiên, sự dư thừa tương tự này khiến những kẻ xâm nhập thụ động dễ phá vỡ hệ thống hơn, vì thế có một chút căng thẳng ở đây. Hơn nữa, sự dư thừa không bao giờ nên ở dạng n số 0 ở đầu hay cuối một thông điệp, vì chạy những thông điệp như vậy thông qua một số thuật toán mật mã sẽ cho kết quả dễ dự đoán hơn, khiến công việc của các nhà phân tích mật mã trở nên dễ dàng hơn. Một đa thức CRC (xem Chương 3) tốt hơn nhiều so với một chuỗi 0 vì người nhận có thể dễ dàng xác minh nó, nhưng nó tạo ra nhiều công việc hơn cho nhà phân tích mật mã. Thậm chí tốt hơn nữa là sử dụng một hàm băm mật mã, một khái niệm chúng ta sẽ khám phá sau. Tạm thời, hãy nghĩ về nó như một CRC tốt hơn.

# Độ tươi

Nguyên tắc mật mã thứ hai là phải có biện pháp để đảm bảo rằng mỗi tin nhắn nhận được có thể được xác minh là mới, nghĩa là được gửi rất gần đây. Biện pháp này là cần thiết để ngăn chặn những kẻ xâm nhập đang hoạt động phát lại các tin nhắn cũ. Nếu không có biện pháp như vậy được thực hiện, nhân viên cũ của chúng tôi có thể nhấn vào đường dây điện thoại của TCP và chỉ cần lặp lại các tin nhắn hợp lệ đã gửi trước đó. Vì vậy, chúng tôi có thể thực hiện các biện pháp này để ngăn chặn những kẻ xâm nhập đang hoạt động phát lại các tin nhắn cũ.

Nguyên tắc mật mã 2: Một số phương pháp là cần thiết để ngăn chặn các cuộc tấn công phát lại

Một biện pháp như vậy là bao gồm trong mỗi tin nhắn một dấu thời gian chỉ hợp lệ trong, ví dụ, 60 giây. Người nhận sau đó có thể giữ các tin nhắn trong khoảng 60 giây và so sánh các tin nhắn mới đến với những tin nhắn trước đó để lọc các bản sao.Tin nhắn cũ hơn 60 giây có thể bị loại bỏ, vì bất kỳ lần phát lại nào được gửi sau hơn 60 giây sẽ bị từ chối vì quá cũ.Khoảng thời gian không nên quá ngắn (ví dụ: 5 giây) vì đồng hồ của người gửi và người nhận có thể hơi mất đồng bộ.Các biện pháp khác ngoài dấu thời gian sẽ được thảo luận sau.

# 8.4.3 Mật mã thay thế

Trong mật mã thay thế, mỗi chữ cái hoặc một nhóm chữ cái được thay thế bằng một chữ cái hoặc một nhóm chữ cái khác để nguỵ trang nó.Một trong những mật mã cổ nhất được biết đến là mật mã Caesar, được cho là của Julius Caesar.Với phương pháp này,

/$a$
/
trở thành

/$D$
/
,

/$b$
/
trở thành

/$E$
/
,

/$c$
/
trở thành

/$F$
/
,

/$\ldots$
/
, và

/$z$
/
trở thành

/$C$
/
. Ví dụ, attack trở thành DWWDFN. Trong ví dụ của chúng ta, văn bản thường sẽ được đưa ra bằng chữ thường, và văn bản mật mã bằng chữ hoa.

Một sự khái quát hóa nhỏ của mật mã Caesar cho phép bảng chữ cái của văn bản mật mã được dịch chuyển bằng các chữ cái k, thay vì luôn là ba. Trong trường hợp này, k trở thành chìa khóa cho phương pháp tổng quát của bảng chữ cái dịch chuyển tròn. Mật mã Caesar có thể lừa Pompey, nhưng nó không lừa được bất kỳ ai kể từ đó.

Cải tiến tiếp theo là có mỗi ký hiệu trong văn bản thuần tuý, ví dụ, 26 chữ cái để đơn giản hoá, ánh xạ lên một số chữ cái khác.

bản rõ
bản rõ
bản rõ
bản rõ
bản rõ
bản mã:
a b c d e f g h i gì k l m n o p q r s t u v w x y z
QW E R T Y U I O P A S D F G H J K L Z X C V B N M

Hệ thống tổng quát của việc thay thế ký hiệu cho ký hiệu được gọi là mật mã thay thế đơn chữ cái, với khóa là chuỗi 26 chữ cái tương ứng với bảng chữ cái đầy đủ. Đối với khóa vừa đưa ra, cuộc tấn công văn bản thô sẽ được chuyển thành văn bản mật mã QZZQEA.

Thoạt nhìn, đây có vẻ là một hệ thống an toàn bởi vì mặc dù nhà giải mã biết hệ thống chung (thay thế từng chữ một), anh ta không biết trong số đó có hệ thống nào an toàn hơn không.

/$26! \approx 4 \times 10^{26}$
/
Trái ngược với mật mã Caesar, thử tất cả chúng không phải là một cách tiếp cận hứa hẹn. Thậm chí ở 1 nsec mỗi giải pháp, một triệu lõi làm việc song song sẽ mất 10.000 năm để thử tất cả các phím.

Tuy nhiên, với một lượng nhỏ đáng ngạc nhiên các văn bản mật mã, mật mã có thể bị phá vỡ dễ dàng. Cách tấn công cơ bản này tận dụng các đặc tính thống kê của ngôn ngữ tự nhiên. Ví dụ, trong tiếng Anh, e là chữ cái phổ biến nhất, tiếp theo là t, o, a, n, i, v. v. Các tổ hợp hai chữ cái phổ biến nhất, hay digram, là th, in, er, re và an. Tổ hợp ba chữ cái phổ biến nhất, hay trigram, là ing, and, và ion.

Một nhà giải mật mã đang cố giải một mật mã đơn chữ cái sẽ bắt đầu bằng cách đếm tần số tương đối của tất cả các chữ cái trong bản mật mã. Sau đó, anh ta có thể tạm gán chữ cái phổ biến nhất cho e và chữ cái phổ biến tiếp theo cho t. Sau đó, anh ta sẽ nhìn vào các dấu ba chấm để tìm một chữ cái phổ biến có dạng tXe, điều này gợi ý mạnh mẽ rằng X là h. Tương tự, nếu mẫu thYt xuất hiện thường xuyên, thì Y có thể là viết tắt của a. Với thông tin này, anh ta có thể tìm kiếm một dấu ba chấm xuất hiện thường xuyên có dạng aZW, rất có thể là and. Bằng cách phỏng đoán những chữ cái phổ biến, các dấu ba chấm, các dấu digram và biết về các mẫu nguyên âm và phụ âm có thể có, nhà giải mật mã xây dựng một bản văn trơn dự kiến, từng chữ một.

Một cách tiếp cận khác là đoán một từ hoặc cụm từ có thể xảy ra. Ví dụ, hãy xem xét văn bản mật mã sau đây từ một công ty kế toán (được khoá thành các nhóm năm ký tự):

CTBMN BYCTC BTJDS QXBNS GSTJC BTSWX CTQTZ CQVUJ
QJSGS TJQZZ MNQJS VLNSX VSZJU JDSTS JQUUS JUBXJ
DSKSU JSNTK BGAQJ ZBGYQ TLCTZ BNYBN QJSW

Một từ có thể xuất hiện trong một tin nhắn từ một công ty kế toán là tài chính. Với kiến thức rằng tài chính có một chữ cái lặp lại (i) và bốn chữ cái khác giữa các lần xuất hiện, chúng ta sẽ tìm kiếm các chữ cái lặp lại trong văn bản mật mã ở khoảng cách này. Chúng ta tìm thấy 12 kết quả, ở các vị trí 6, 15, 27, 31, 42, 48, 56, 66, 70, 71, 76 và 82. Tuy nhiên, chỉ có hai trong số đó, 31 và 42, có chữ cái tiếp theo (tương ứng với n trong văn bản thuần túy) lặp lại ở vị trí thích hợp. Trong số hai chữ cái này, chỉ có 31 có chữ a được đặt đúng vị trí, do đó, chúng ta biết rằng tài chính bắt đầu ở vị trí 30. Từ đây trở đi, việc suy luận ra chìa khóa rất dễ dàng bằng cách sử dụng thống kê tần suất cho văn bản tiếng Anh và tìm kiếm những từ gần như hoàn chỉnh để kết thúc.

# 8.4.4 Mật mã chuyển vị

Mật mã thay thế giữ nguyên thứ tự của các ký hiệu văn bản thuần túy nhưng che giấu chúng. Ngược lại, mật mã chuyển vị lại sắp xếp lại các chữ cái nhưng không che giấu chúng. Hình 8-10 mô tả một mật mã chuyển vị phổ biến, chuyển vị cột. Mật mã được khóa bằng một từ hoặc cụm từ không chứa chữ cái lặp lại nào. Trong ví dụ này, MEGABUCK là khóa. Mục đích của khóa là sắp xếp thứ tự các cột, với cột 1 nằm dưới chữ cái gần đầu bảng chữ cái nhất, v. v. Văn bản thuần túy được viết theo chiều ngang, theo hàng, được độn để điền vào ma trận nếu cần. Văn bản mật mã được đọc ra bằng các cột, bắt đầu với cột có chữ cái thấp nhất.

![](images/8c21867c03d16c593978f4f357e63d3b724d59441e0bede1b272d3bb8811408f.jpg)

<chi tiết>
<summary>text_image</summary>

M E G A B U C K
7 4 5 1 2 8 3 6
p l e a s e tr
an s f er o n
e m i l i o n
d o l a r s t
o tôi y s w s
b a n k a c c o
u n t s i x t w
o t o a b c d
Bản rõ
xin vui lòng chuyển một triệu đô la tới
myswissbankaccountsixtwotwo
Bản mã
AFLLSKSOSELAWAIATOOSSCTCLNMOMANT
ESILYNTWRNNTSOWDPAEDOBUOERIRICXB
</details>

Hình 8-10. Một mật mã chuyển vị.

Để phá mật mã chuyển vị, trước hết, nhà phân tích mật mã phải nhận thức được rằng mình đang xử lý một mật mã chuyển vị. Bằng cách nhìn vào tần số của E, T, A, O, I, N, v. v., ta dễ dàng thấy chúng có phù hợp với mẫu thông thường của văn bản thuần túy hay không. Nếu có, mật mã rõ ràng là một mật mã chuyển vị, bởi trong một mật mã như thế, mỗi chữ cái đều đại diện cho chính nó, giữ nguyên phân bố tần số.

Bước tiếp theo là đoán số cột. Trong nhiều trường hợp, có thể đoán được một từ hoặc một cụm từ từ ngữ trong ngữ cảnh. Ví dụ, giả sử chuyên gia giải mã của chúng ta nghi ngờ cụm từ văn bản thuần túy triệu đô-la xuất hiện đâu đó trong tin nhắn. Quan sát các ký tự digram MO, IL, LL, LA, IR và OS xuất hiện trong văn bản mật mã là kết quả của cụm từ này. Chữ cái O của văn bản mật mã theo sau chữ cái M (nghĩa là chúng nằm cạnh nhau theo chiều dọc ở cột 4) vì chúng cách nhau trong cụm từ có thể bằng khoảng cách bằng độ dài khóa. Nếu một khóa có độ dài 7 được sử dụng, các ký tự digram MD, IO, LL, LL, IA, OR và NS sẽ xuất hiện. Trên thực tế, với mỗi độ dài khóa, một tập hợp các ký tự digram khác nhau được tạo ra trong văn bản mật mã. Bằng cách tìm kiếm các khả năng khác nhau, chuyên gia giải mã thường có thể dễ dàng xác định độ dài khóa.

Bước còn lại là sắp xếp thứ tự các cột. Khi số cột k nhỏ, mỗi cột sẽ được sắp xếp theo thứ tự.

/$k(k-1)$
/
Có thể lần lượt kiểm tra các cặp cột để xem tần số digram của nó có khớp với tần số trong văn bản thuần tuý tiếng Anh hay không. Cặp khớp nhất được giả định là ở đúng vị trí. Giờ mỗi cột còn lại được thử một cách tạm thời để kế thừa cặp này. Cột có tần số digram và trigram khớp nhất được tạm thời giả định là chính xác. Cột tiếp theo được tìm theo cách tương tự. Toàn bộ quá trình được tiếp tục cho đến khi tìm được thứ tự tiềm năng. Rất có thể văn bản thuần tuý sẽ được nhận ra tại thời điểm này (ví dụ, nếu miloin xảy ra, lỗi là gì).

Một số mật mã chuyển vị chấp nhận một khối đầu vào có độ dài cố định và tạo ra một khối đầu ra có độ dài cố định. Những mật mã này có thể được mô tả hoàn chỉnh bằng cách đưa ra một danh sách cho biết thứ tự các ký tự sẽ được xuất. Ví dụ, mật mã của Hình 8-10 có thể được xem như một mật mã khối 64 ký tự. Đầu ra của nó là 4, 12, 20, 28, 36, 44, 52, 60, 5, 13, .... , 62. Nói cách

/$a$
/
Đầu tiên là đầu ra, tiếp theo là thứ mười hai,

/$f$
/
, v.v.

# 8.4.5 Miếng đệm một lần

Xây dựng một mật mã không thể phá vỡ thực ra khá dễ dàng; kỹ thuật này đã được biết đến từ nhiều thập kỷ nay. Đầu tiên, chọn một chuỗi bit ngẫu nhiên làm khóa. Sau đó, ví dụ, chuyển văn bản gốc thành một chuỗi bit bằng cách sử dụng biểu diễn ASCII của nó. Cuối cùng, tính toán XOR (eXclusive OR) của hai chuỗi này, từng bit một. Văn bản mật mã được tạo ra không thể bị phá vỡ bởi vì trong một mẫu văn bản mật mã đủ lớn, mỗi chữ cái sẽ xuất hiện đều đặn như nhau, cũng như mọi digram, mọi trigram, v. v. Phương pháp này, được gọi là pad một lần, miễn nhiễm với mọi cuộc tấn công hiện tại và tương lai, bất kể kẻ xâm nhập có khả năng tính toán đến mức nào. Lý do xuất phát từ lý thuyết thông tin: đơn giản là không có thông tin trong thông điệp, bởi vì tất cả các văn bản gốc có thể có với độ dài nhất định đều có khả năng như nhau.

Một ví dụ về cách sử dụng các miếng đệm một lần được trình bày trong Hình 8-11. Đầu tiên, thông điệp 1, "Anh yêu em" được chuyển thành ASCII 7-bit. Sau đó, một miếng đệm một lần, miếng đệm 1, được chọn và XOR với thông điệp để có được văn bản mật mã. Một nhà phân tích mật mã có thể thử tất cả các miếng đệm một lần có thể để xem văn bản thuần túy nào xuất hiện cho mỗi miếng đệm. Ví dụ, có thể thử miếng đệm một lần được liệt kê là miếng đệm 2 trong hình, kết quả là văn bản thuần túy 2, "Elvis lives", có thể hợp lý hoặc không hợp lý (một chủ đề nằm ngoài phạm vi cuốn sách này ). Trên thực tế, với mỗi văn bản thuần túy ASCII 11 ký tự, sẽ có một miếng đệm một lần tạo ra nó. Đó là điều chúng tôi muốn nói khi nói rằng không có thông tin nào trong văn bản mật mã: bạn có thể nhận được bất kỳ thông điệp nào có độ dài chính xác từ nó.

Về lý thuyết, những miếng đệm dùng một lần rất tốt, nhưng trên thực tế lại có một số bất lợi. Ban đầu, không thể ghi nhớ khóa, vì vậy cả người gửi và người nhận đều phải mang theo một bản sao viết tay. Nếu một trong hai người bị bắt, thì rõ ràng là không thích có khóa viết tay. Ngoài ra, tổng lượng dữ liệu có thể truyền đi bị giới hạn bởi lượng khóa có sẵn. Nếu gián điệp tấn công và phát hiện ra một lượng dữ liệu khổng lồ, anh ta có thể không thể truyền chúng về trụ sở chính.

<table><tr><td>Message 1:</td><td>1001001</td><td>0100000</td><td>1101100</td><td>1101111</td><td>1110110</td><td>1100101</td><td>0100000</td><td>1111001</td><td>1101111</td><td>1110101</td><td>0101110</td></tr><tr><td>Pad 1:</td><td>1010010</td><td>1001011</td><td>1110010</td><td>1010101</td><td>1010010</td><td>1100011</td><td>0001011</td><td>0101010</td><td>1010111</td><td>1100110</td><td>0101011</td></tr><tr><td>Ciphertext:</td><td>0011011</td><td>1101011</td><td>0011110</td><td>0111010</td><td>0100100</td><td>0000110</td><td>0101011</td><td>1010011</td><td>0111000</td><td>0010011</td><td>0000101</td></tr><tr><td>Pad 2:</td><td>1011110</td><td>0000111</td><td>1101000</td><td>1010011</td><td>1010111</td><td>0100110</td><td>1000111</td><td>0111010</td><td>1001110</td><td>1110110</td><td>1110110</td></tr><tr><td>Plaintext 2:</td><td>1000101</td><td>1101100</td><td>1110110</td><td>1101001</td><td>1110011</td><td>0100000</td><td>1101100</td><td>1101001</td><td>1110110</td><td>1100101</td><td>1110011</td></tr></table>

Hình 8-11. Việc sử dụng một miếng đệm một lần để mã hóa và khả năng lấy bất kỳ văn bản thuần túy nào từ văn bản mật mã bằng cách sử dụng một miếng đệm khác.

bởi vì phím đã được dùng hết. Một vấn đề khác là độ nhạy của phương pháp đối với các ký tự bị mất hay chèn vào. Nếu người gửi và người nhận thoát khỏi sự đồng bộ, mọi dữ liệu từ đó sẽ xuất hiện bị cắt xén.

Với sự ra đời của máy tính, miếng đệm một lần có thể có tiềm năng trở nên thiết thực đối với một số ứng dụng. Nguồn gốc của khóa có thể là một đĩa DVD đặc biệt chứa vài gigabyte thông tin, và nếu được chuyển trong một hộp phim DVD và được thêm tiền tố là vài phút video, thậm chí sẽ không đáng ngờ. Tất nhiên, ở tốc độ mạng gigabit, cứ 30 giây phải chèn một đĩa DVD mới có thể trở nên nhàm chán. Và các đĩa DVD phải được cá nhân mang từ người gửi đến người nhận trước khi bất kỳ tin nhắn nào có thể được gửi đi, điều này làm giảm đáng kể tiện ích thực tế của chúng. Ngoài ra, vì chẳng bao lâu nữa sẽ không còn ai sử dụng đĩa DVD hay Blu-Ray nữa, bất kỳ ai bị bắt gặp mang theo một hộp đĩa DVD hay Blu-Ray có lẽ sẽ bị nghi ngờ.

# Mật mã lượng tử

Thật thú vị, có thể có một giải pháp cho vấn đề làm thế nào để truyền các miếng đệm một lần qua mạng, và nó đến từ một nguồn rất ít khi xảy ra: cơ học lượng tử. Lĩnh vực này vẫn còn đang được thử nghiệm, nhưng những thử nghiệm ban đầu rất hứa hẹn. Nếu nó có thể được hoàn thiện và hiệu quả, thì gần như mọi mật mã học cuối cùng sẽ được thực hiện bằng cách sử dụng các miếng đệm một lần, vì chúng được bảo mật một cách đáng khích lệ. Dưới đây chúng tôi sẽ giải thích ngắn gọn cách thức hoạt động của phương pháp này, mật mã học lượng tử. Cụ thể, chúng tôi sẽ mô tả một giao thức có tên BB84 theo tên tác giả và năm xuất bản của nó (Bennet và Brassard, 1984).

Giả sử Alice, một người dùng muốn thiết lập một bảng lưu trữ một lần với người dùng thứ hai, Bob. Alice và Bob được gọi là hiệu trưởng, hai nhân vật chính trong câu chuyện của chúng ta. Ví dụ, Bob là một chủ ngân hàng mà Alice muốn làm ăn cùng. Tên "Alice" và "Bob" đã được sử dụng cho hiệu trưởng trong hầu hết các bài báo và sách về mật mã kể từ khi Ron Rivest giới thiệu chúng nhiều năm trước (Rivest và cộng sự, 1978).

Nếu Alice và Bob có thể thiết lập một pad một lần, họ có thể sử dụng nó để giao tiếp một cách an toàn. Câu hỏi hiển nhiên là: làm thế nào họ có thể thiết lập nó mà không cần

Liệu có phải Alice và Bob đã từng trao đổi chúng một cách vật lý (sử dụng đĩa DVD, sách hay USB)? Chúng ta có thể giả định rằng Alice và Bob đang ở hai đầu đối diện của một sợi quang mà qua đó họ có thể gửi và nhận xung ánh sáng. Tuy nhiên, một kẻ xâm nhập gan dạ, Trudy, có thể cắt sợi quang để nối chúng lại bằng một cú chạm chủ động. Trudy có thể đọc tất cả các bit được gửi theo cả hai hướng. Cô cũng có thể gửi những thông điệp sai theo cả hai hướng. Tình huống này có vẻ vô vọng đối với Alice và Bob, nhưng mật mã học lượng tử có thể làm sáng tỏ chủ đề này.

Mật mã lượng tử dựa trên thực tế là ánh sáng đi vào trong những gói nhỏ li ti gọi là photon, chúng có một số tính chất đặc biệt. Hơn nữa, ánh sáng có thể bị phân cực bằng cách đi qua một bộ lọc phân cực, một thực tế mà cả người đeo kính râm lẫn nhiếp ảnh gia đều biết rõ. Nếu một chùm ánh sáng (tức là một dòng photon) được đi qua một bộ lọc phân cực, tất cả các photon xuất hiện từ nó sẽ bị phân cực theo hướng trục của bộ lọc (chẳng hạn theo chiều dọc).

Để tạo ra một miếng đệm một lần, Alice cần hai bộ lọc phân cực. Một bộ gồm một bộ lọc dọc và một bộ lọc ngang. Lựa chọn này được gọi là cơ sở trực tràng. Cơ sở (số nhiều: cơ sở) chỉ là một hệ tọa độ. Bộ lọc thứ hai cũng vậy, ngoại trừ xoay 45 độ, nên một bộ lọc chạy từ dưới bên trái lên trên bên phải và bộ lọc còn lại chạy từ trên bên trái xuống dưới bên phải. Lựa chọn này được gọi là cơ sở chéo. Như vậy, Alice có hai cơ sở mà cô có thể nhanh chóng đưa vào chùm tia của mình tùy ý. Trên thực tế, Alice không có bốn bộ lọc riêng biệt, nhưng một tinh thể có khả năng phân cực có thể được chuyển đổi bằng điện sang bất kỳ hướng nào trong bốn hướng cho phép với tốc độ lớn. Bob có cùng thiết bị với Alice. Việc Alice và Bob có sẵn hai cơ sở là điều cần thiết cho mật mã lượng tử.

Với mỗi cơ sở, Alice sẽ gán một hướng là 0 và hướng còn lại là 1. Trong ví dụ dưới đây, chúng ta giả sử cô ấy chọn hướng thẳng đứng là 0 và hướng ngang là 1. Một cách độc lập, cô ấy cũng chọn hướng từ trái xuống phải là 0 và từ trái lên xuống phải là 1. Cô ấy gửi những lựa chọn này cho Bob dưới dạng văn bản thuần túy, biết rằng Trudy sẽ có thể đọc được tin nhắn của mình.

Bây giờ, Alice chọn một pad một lần, ví dụ, dựa trên một bộ tạo số ngẫu nhiên (một chủ đề phức tạp tự nó ). Cô chuyển nó từng bit một cho Bob, chọn một trong hai base ngẫu nhiên cho mỗi bit. Để gửi một bit, khẩu súng photon của cô phát ra một photon phân cực thích hợp cho base cô đang dùng cho bit đó. Ví dụ, cô có thể chọn các base của đường chéo, đường thẳng, đường thẳng, đường chéo, đường thẳng, v. v. Để gửi pad một lần của cô 1001110010100110 với các base này, cô sẽ gửi các photon được minh họa trong Hình 8-12 (a ). Với pad một lần và chuỗi các base, sự phân cực dùng cho mỗi bit được xác định duy nhất. Các bit gửi một photon tại một thời điểm được gọi là qubit.

![](images/b581102916af6ebb1df65ac501d5ebe241371ea523924be7a7aa543f6124d6ca.jpg)  
Hình 8-12. Một ví dụ về mật mã lượng tử.

Bob không biết nên dùng các bazơ nào, vì vậy anh ta chọn ngẫu nhiên một bazơ cho mỗi photon đến và chỉ dùng nó, như trong Hình 8-12 (b ). Nếu anh ta chọn đúng bazơ, anh ta sẽ có bit chính xác. Nếu anh ta chọn sai bazơ, anh ta sẽ có bit ngẫu nhiên vì nếu một photon va vào một bộ lọc phân cực ở 45 độ tới độ phân cực của chính nó, nó ngẫu nhiên nhảy tới độ phân cực của bộ lọc hoặc tới độ phân cực vuông góc với bộ lọc, với xác suất bằng nhau. Tính

Làm thế nào Bob có thể tìm ra những cơ sở nào đúng và cơ sở nào sai? Anh ta chỉ cần nói với Alice (trong văn bản thuần túy) về cơ sở nào anh ta sử dụng cho mỗi bit trong văn bản thuần túy, và cô ấy sẽ nói với anh ta cơ sở nào đúng và cơ sở nào sai trong văn bản thuần túy, như trong Hình 8-12 (d ). Từ thông tin này, cả hai có thể xây dựng một chuỗi bit từ những phỏng đoán chính xác, như trong Hình 8-12 (e ). Trung bình, chuỗi bit này sẽ có chiều dài bằng một nửa chiều dài của chuỗi bit ban đầu, nhưng vì cả hai bên đều biết điều đó, họ có thể sử dụng nó như một tập giấy một lần. Tất cả những gì Alice phải làm là truyền một chuỗi bit dài hơn đôi chút so với chiều dài mong muốn, và cô ấy và Bob sẽ có một tập giấy một lần có chiều dài mong muốn. Xong.

Nhưng chờ một phút. Chúng tôi quên mất Trudy. Giả sử cô tò mò về điều Alice nói và cắt sợi dây, lắp máy dò của mình và đặt máy dò vào.

Trong hình 8-12 (f ), Trudy đã chọn đúng các bit 0, 1, 2, 3, 4, 6, 8, 12 và 13. Nhưng cô biết từ câu trả lời của Alice trong hình 8-12 (d) rằng chỉ có các bit 1, 3, 7, 8, 10, 11, 12 và 14 là một phần của pad một lần. Với bốn bit này (1, 3, 8 và 12) cô đoán đúng và bắt được bit đúng. Với bốn bit còn lại (7, 10, 11 và 14) cô đoán sai và không biết bit được truyền đi. Do đó, Bob biết pad một lần bắt đầu với 01011001, từ hình 8-12 (e) nhưng tất cả những gì Trudy có là 01?1??0?, từ hình 8-12 (g).

Tất nhiên, Alice và Bob biết rằng Trudy có thể đã chiếm một phần pad một lần của họ, vì vậy họ muốn giảm thông tin Trudy có. Họ có thể làm điều này bằng cách thực hiện một phép biến đổi trên nó. Ví dụ, họ có thể chia pad một lần thành các khối 1024 bit, bình phương mỗi bit để tạo thành một số 2048 bit, và sử dụng sự kết nối của các số 2048 bit này làm pad một lần. Với kiến thức một phần của cô về chuỗi bit được truyền đi, Trudy không có cách nào để tạo ra bình phương của nó và do đó không có gì. Việc biến đổi từ pad một lần ban đầu thành một cái khác để giảm kiến thức của Trudy được gọi là khuếch đại quyền riêng tư. Trong thực tế, các phép biến đổi phức tạp trong đó mỗi bit đầu ra phụ thuộc vào mỗi bit đầu vào được sử dụng thay vì bình phương.

Trudy tội nghiệp. Cô không chỉ không biết pad một lần là gì, mà sự hiện diện của cô cũng không phải là một bí mật. Suy cho cùng, cô phải truyền lại từng bit nhận được cho Bob để lừa anh ta nghĩ rằng anh ta đang nói chuyện với Alice. Vấn đề là, cách tốt nhất cô có thể làm là truyền qubit cô nhận được, sử dụng sự phân cực mà cô đã dùng để nhận nó, và khoảng một nửa thời gian cô sẽ sai, gây ra nhiều lỗi trong pad một lần của Bob.

Cuối cùng, khi Alice bắt đầu gửi dữ liệu, cô mã hoá nó bằng một mã sửa lỗi chuyển tiếp rất nặng. Từ quan điểm của Bob, một lỗi 1 bit trong bảng một lần cũng giống như một lỗi truyền tải 1 bit. Dù thế nào, anh ta cũng nhận được một bit sai. Nếu có đủ số sửa lỗi chuyển tiếp, anh ta có thể khôi phục lại thông điệp ban đầu bất chấp tất cả các lỗi, nhưng anh ta có thể dễ dàng đếm được có bao nhiêu lỗi đã được sửa. Nếu con số này lớn hơn nhiều so với tỷ lệ lỗi mong đợi của thiết bị, anh ta biết rằng Trudy đã gõ đường dây và có thể hành động tương ứng (ví dụ, bảo Alice chuyển sang kênh radio, gọi cảnh sát, v. v.) Nếu Trudy có cách sao chép một photon để cô có một photon để kiểm tra và một photon giống hệt để gửi cho Bob, cô có thể tránh bị phát hiện, nhưng hiện tại không có cách sao chép một photon một cách hoàn hảo. Và ngay cả nếu Trudy có thể sao chép các photon, giá trị của mật mã lượng tử để thiết lập các bảng một lần sẽ không bị giảm đi.

Mặc dù mật mã lượng tử đã được chứng minh là hoạt động trên khoảng cách 60 km cáp quang, thiết bị này phức tạp và đắt tiền. Tuy nhiên, ý tưởng này hứa hẹn nếu nó có thể được thực hiện để mở rộng quy mô và trở nên rẻ hơn. Để biết thêm thông tin về mật mã lượng tử, xem Clancy et al. (2019).

# 8.5 THUỐC TÍNH KHÓA ĐỐI XỨNG

Mật mã học hiện đại sử dụng những ý tưởng cơ bản giống như mật mã học truyền thống (chuyển vị và thay thế) nhưng trọng tâm của nó lại khác. Theo truyền thống, các nhà mật mã học sử dụng các thuật toán đơn giản. Ngày nay, điều ngược lại đúng: mục tiêu là làm cho thuật toán mã hóa phức tạp và không phức tạp đến mức ngay cả khi nhà phân tích mật mã có được hàng đống văn bản được mã hóa do chính mình lựa chọn, anh ta cũng sẽ không thể hiểu được nó nếu không có chìa khóa.

Lớp thuật toán mã hóa đầu tiên mà chúng ta sẽ nghiên cứu trong chương này được gọi là thuật toán khóa đối xứng vì chúng sử dụng cùng một khóa để mã hóa và giải mã. Hình 8-9 minh họa cách sử dụng thuật toán khóa đối xứng. Đặc biệt, chúng ta sẽ tập trung vào các khối mật mã, lấy một khối văn bản thuần túy n bit làm đầu vào và biến đổi nó bằng khóa thành một khối văn bản mật mã n bit.

Các thuật toán mật mã có thể được thực hiện bằng phần cứng (để đo tốc độ) hoặc phần mềm (để đo độ linh hoạt ). Mặc dù phần lớn cách xử lý của chúng ta liên quan đến các thuật toán và giao thức, vốn độc lập với việc thực hiện thực tế, một vài từ về xây dựng phần cứng mật mã có thể được quan tâm. Sự chuyển vị và thay thế có thể được thực hiện với các mạch điện đơn giản. Hình 8-13 (a) cho thấy một thiết bị, được gọi là hộp P (P là hoán vị), được dùng để thực

![](images/ab5fad350ee101af7654869d4fe321c3a6a188f031f2b744a6189b07ccc87e34.jpg)

<chi tiết>
<summary>text_image</summary>

P-hộp
</details>

(a)

![](images/1c6750fedf3be737c6e40352b3249bd3e9b90fd4199533ef2288cc1269ef92d6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Bộ giải mã: 3 đến 8"] --> B["P-box"]
C["Bộ mã hóa: 8 đến 3"] --> B
B --> D["Đầu ra"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
```
</details>

(b)

![](images/07215a718298609a67c7693c71cdeba2f6eeaf7c73f15cdef51362e13e3eb9ae.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
P1[" P₁ "] --> S1[" S₁ "]
P1 --> S2[" S₂ "]
P1 --> S3[" S₃ "]
P1 --> S4[" S₄ "]
P2[" P₂ "] --> S5[" S₅ "]
P2 --> S6[" S₆ "]
P2 --> S7[" S₇ "]
P2 --> S8[" S₈ "]
P3[" P₃ "] --> S9[" S₉ "]
P3 --> S10[" S₁₀ "]
P3 --> S11[" S₁₁ "]
P3 --> S12[" S₁₂ "]
P4[" P₄ "] --> S9
P4 --> S10
P4 --> S11
P4 --> S12
```
</details>

(c)   
Hình 8-13. Các yếu tố cơ bản của mật mã sản phẩm. (a) hộp P. (b) hộp S. (c) Sản phẩm.

Thay thế được thực hiện bởi hộp S, như trong Hình 8-13 (b ). Trong ví dụ này, một văn bản thuần túy 3-bit được nhập vào, và một văn bản mật mã 3-bit là kết xuất. Đầu vào 3-bit chọn một trong tám dòng thoát ra từ giai đoạn đầu tiên và đặt nó thành 1; tất cả các dòng còn lại là 0. Giai đoạn thứ hai là hộp P. Giai đoạn thứ ba lại mã hóa dòng đầu vào đã chọn bằng nhị phân. Với đường dây được hiển thị, nếu tám số bát phân 0123456

Nói cách khác, 0 đã được thay thế bằng 2, 1 đã được thay thế bằng 4, v.v. Một lần nữa, bằng cách kết nối thích hợp của hộp P bên trong hộp S, bất kỳ sự thay thế nào cũng có thể được thực hiện.Hơn nữa, một thiết bị như vậy có thể được xây dựng trong phần cứng để đạt được tốc độ lớn, vì bộ mã hóa và giải mã chỉ có một hoặc hai (subnanosecond) cổng trễ và thời gian lan truyền qua hộp P có thể ít hơn 1 picosec.

Sức mạnh thực sự của các phần tử cơ bản này chỉ trở nên rõ ràng khi chúng ta xếp tầng toàn bộ các hộp để tạo thành một mật mã sản phẩm, như được trình bày trong Hình 8-13 (c).

/$(P_{1})$
/
. Trong giai đoạn hai, đầu vào được chia thành bốn nhóm 3 bit, mỗi bit được thay thế độc lập với các bit còn lại (

/$S_{1}$
/
đến

/$S_{4}$
/
Sắp xếp này cho thấy một phương pháp xấp xỉ một hộp S lớn hơn từ nhiều hộp S nhỏ hơn. Nó hữu ích vì hộp S nhỏ rất thiết thực cho việc triển khai phần cứng (v. d., một hộp S 8-bit có thể được coi như một bảng tra cứu 256 mục nhập), nhưng các hộp S lớn trở nên khá khó xây dựng (v. d., một hộp S 12-bit sẽ cần ít nhất là một bảng tra cứu 256 mục nhập).

/$2^{12} = 4096$
/
Tuy phương pháp này ít tổng quát hơn, nhưng nó vẫn rất hiệu quả. Bằng cách thêm một số lượng đủ lớn các giai đoạn vào mật mã sản phẩm, đầu ra có thể được tạo ra thành một chức năng cực kỳ phức tạp của đầu vào.

Mã hóa sản phẩm hoạt động trên đầu vào k-bit để tạo ra đầu ra k-bit là phổ biến. Một giá trị phổ biến cho k là 256. Một triển khai phần cứng thường có ít nhất 20 giai đoạn vật lý, thay vì chỉ 7 như trong Hình 8-13 (c ). Một triển khai phần mềm có một vòng lặp với ít nhất tám lần lặp lại, mỗi lần lặp lại thực hiện thay thế kiểu hộp S trên các khối con của khối dữ liệu 64-256-bit, tiếp theo là một hoán vị trộn kết quả của các hộp S

# 8.5.1 Tiêu chuẩn mã hóa dữ liệu

Tháng 1/1977, Chính phủ Mỹ đã thông qua một mật mã sản phẩm do IBM phát triển làm tiêu chuẩn chính thức cho thông tin chưa được phân loại. Mật mã này, DES (Data Encryption Standard-Tiêu chuẩn mã hoá dữ liệu), được ngành công nghiệp công nhận rộng rãi để sử dụng trong các sản phẩm bảo mật. Nó không còn an toàn ở dạng ban đầu, nhưng ở dạng đã được sửa đổi, nó vẫn được sử dụng ở đây và ở đó. Phiên bản gốc đã gây tranh cãi vì IBM chỉ định một khóa 128

DES hoạt động cơ bản như hình 8-13 (c) nhưng trên các đơn vị lớn hơn. Văn bản thuần túy (ở dạng nhị phân) được chia thành các đơn vị 64-bit, và mỗi đơn vị được mã hóa riêng bằng cách thực hiện hoán vị và thay thế được đánh giá bằng khóa 56-bit trên mỗi vòng liên tiếp. Trên thực tế, nó là một mật mã thay thế đơn chữ cái khổng lồ trên một bảng chữ cái với các ký tự 64-bit (trong thời gian ngắn hơn).

Ngay từ năm 1979, IBM nhận ra rằng 56 bit là quá ngắn và nghĩ ra một sơ đồ tương thích ngược để tăng độ dài phím bằng cách có hai phím 56 bit

(Tuchman, 1979). một lược đồ mới, gọi là Triple DES vẫn còn được sử dụng và hoạt động như thế này.

![](images/75d820a30174451f2876fde92379b24b6c9895d2ae23fb3b4df93e18645ea581.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
P --> E1["E"]
E1 --> D["D"]
D --> E2["E"]
E2 --> C
K1 --> E1
K2 --> D
K1 --> E2
```
</details>

(a)

![](images/4483240dfe60739e937ca4605117fb66d08b474d3d9ed78a041fda2e28e9062c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
C --> D1["D"]
K1 --> D1
D1 --> E["E"]
K2 --> E
E --> D2["D"]
K1 --> D2
D2 --> P
```
</details>

(b)   
Hình 8-14. (a) Mã hóa ba lần bằng DES. (b) Giải mã.

Những câu hỏi hiển nhiên là: ( 1) Tại sao lại có hai khóa thay vì ba? và (2) Tại sao mã hóa-giải mã-mã hóa? Câu trả lời cho cả hai là nếu một máy tính sử dụng bộ ba DES phải nói chuyện với một máy tính chỉ sử dụng một DES, nó có thể đặt cả hai khóa cho cùng một giá trị và sau đó áp dụng bộ ba DES để cho kết quả giống như một DES. Thiết kế này giúp cho việc phân pha trong bộ ba DES dễ dàng hơn. Về cơ bản, nó đã lỗi thời, nhưng vẫn được sử dụng trong một số ứng dụng chống thay đổi.

# 8.5.2 Tiêu chuẩn mã hóa nâng cao

Khi DES bắt đầu đi vào giai đoạn cuối của quá trình hoạt động, ngay cả với bộ ba DES, NIST (Viện Tiêu chuẩn và Công nghệ Quốc gia), cơ quan của Bộ Thương mại Hoa Kỳ chịu trách nhiệm phê chuẩn các tiêu chuẩn của Chính phủ Liên bang Hoa Kỳ, đã quyết định rằng chính phủ cần một tiêu chuẩn mật mã mới để sử dụng không phân loại. NIST đã nhận thức sâu sắc về tất cả những tranh cãi xung quanh DES và biết rõ rằng nếu họ công bố một tiêu chuẩn mới, tất cả mọi người biết bất cứ điều gì về mật mã sẽ tự động cho rằng NSA đã xây dựng một cánh cửa sau để NSA có thể đọc tất cả mọi thứ được mã hoá bằng nó. Trong những điều kiện như thế này, có lẽ sẽ không ai sử dụng tiêu chuẩn này và nó sẽ chết lặng.

Vì vậy, NIST đã có một cách tiếp cận khác lạ đối với một bộ máy quan liêu của chính phủ: họ tài trợ cho một cuộc " thử nghiệm " (test) về mật mã. Tháng 1/1997, các nhà nghiên cứu trên khắp thế giới được mời đệ trình các đề xuất về một tiêu chuẩn mới, được gọi là AES (Advanced Encryption Standard-Tiêu chuẩn mã hóa tiên tiến).

1. Thuật toán phải là mật mã khối đối xứng.   
2. Thiết kế đầy đủ phải được công khai.   
3. Hỗ trợ độ dài khóa 128,192,256 bit.
4. Phải thực hiện được cả phần mềm và phần cứng.   
5. Thuật toán phải được công khai hoặc được cấp phép với điều kiện không phân biệt đối xử.

Mười lăm đề xuất nghiêm túc đã được thực hiện, và các hội nghị công cộng được tổ chức trong đó họ đã được trình bày và những người tham dự được khuyến khích tích cực để tìm ra những sai sót trong

Vào tháng 8 năm 1998, NIST đã chọn ra năm thí sinh vào chung kết, chủ yếu dựa trên các yêu cầu về an ninh, hiệu quả, đơn giản, linh hoạt và bộ nhớ (quan trọng đối với các hệ thống nhúng).

Vào tháng 10 năm 2000, NIST thông báo rằng họ đã chọn Rijndael, do Joan Daemen và Vincent Rijmen sáng tạo ra. Tên Rijndael, phát âm là Rhine-doll (ít nhiều), bắt nguồn từ họ của các tác giả: Rijmen + Daemen. Vào tháng 11 năm 2001, Rijndael trở thành tiêu chuẩn của Chính phủ Hoa Kỳ AES, được xuất bản dưới tên FIPS (Tiêu chuẩn xử lý thông tin liên bang) 197. Nhờ sự cởi mở phi thường của cuộc thi, các đặc tính kỹ thuật của Rijndael và thực tế là đội chiến thắng bao gồm hai nhà mật mã trẻ người Bỉ (những người không chắc đã xây dựng một cánh cửa sau chỉ để làm hài lòng NSA), Rijndael đã trở thành mật mã thống trị thế giới. Mã hoá và giải mã AES hiện là một phần của tập lệnh cho một số CPU.

Rijndael hỗ trợ độ dài phím và kích thước khối từ 128 bit đến 256 bit theo các bước 32 bit. Độ dài phím và độ dài khối có thể được chọn độc lập. Tuy nhiên, AES chỉ định rằng kích thước khối phải là 128 bit và độ dài phím phải là 128, 192 hoặc 256 bit. Người ta nghi ngờ rằng bất cứ ai sẽ sử dụng phím 192 bit, vì vậy trên thực tế, AES có hai biến thể: khối 128 bit với phím 128 bit và khối

Trong giải thuật của chúng ta, chúng ta sẽ chỉ kiểm tra trường hợp 128/128 vì đây là chuẩn thương mại. Một phím 128-bit cho không gian phím là

/$2^{128} \approx 3 \times 10^{38}$
/
Ngay cả khi NSA có thể xây dựng một cỗ máy với 1 tỉ bộ xử lý song song, mỗi bộ xử lý có thể đánh giá một phím trên mỗi pico giây, thì một cỗ máy như vậy sẽ mất khoảng 100 triệu năm để hoàn thành.

/$10^{10}$
/
" Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết.

# Rijndael

Từ góc độ toán học, Rijndael dựa trên lý thuyết trường Galois, cho phép nó có một số thuộc tính bảo mật có thể chứng minh.Tuy nhiên, nó cũng có thể được xem là mã C, mà không cần phải tham gia vào toán học.

Giống như DES, Rijndael sử dụng cả thay thế và hoán vị, và nó cũng sử dụng nhiều vòng. Số vòng phụ thuộc vào kích thước khóa và kích thước khối, là 10 cho các khóa 128 bit với khối 128 bit và di chuyển lên đến 14 cho khóa lớn nhất hoặc khối lớn nhất. Tuy nhiên, không giống như DES, tất cả các hoạt động liên quan đến một số lượng byte tích phân, để cho phép triển khai hiệu quả trong cả phần cứng và phần mềm. DES định hướng bit và triển khai phần mềm chậm

Thuật toán này đã được thiết kế không chỉ cho bảo mật tuyệt vời, mà còn cho tốc độ tuyệt vời. Một phần mềm triển khai tốt trên máy 2 GHz có thể đạt được tỷ lệ mã hóa 700 Mbps, đủ nhanh để mã hóa hơn một tá video 4K trong thời gian thực. Phần cứng triển khai vẫn nhanh hơn.

# 8.5.3 Chế độ mật mã

Mặc dù có sự phức tạp như vậy, AES (hay DES, hay bất kỳ mật mã khối nào khác) về cơ bản là một mật mã thay thế đơn chữ cái sử dụng các ký tự lớn (ký tự 128 bit cho AES và ký tự 64 bit cho DES ). Bất cứ khi nào khối văn bản thô tương tự được đưa vào đầu trước, khối văn bản mật mã tương tự sẽ được đưa ra đầu sau. Nếu bạn mã hóa văn bản thô abcdefgh 100 lần với cùng một phím DES hoặc AES, bạn sẽ có cùng một văn bản mật mã 100 lần. Một kẻ xâm nhập có thể khai thác thuộc tính này để giúp phá hủy mật mã.

# Chế độ sổ mã điện tử

Để xem làm thế nào đặc tính mật mã thay thế đơn chữ cái này có thể được sử dụng để đánh bại một phần mật mã, chúng ta sẽ sử dụng (ba) DES vì nó dễ mô tả khối 64 bit hơn là khối 128 bit, nhưng AES có cùng một vấn đề. Cách đơn giản để sử dụng DES để mã hóa một đoạn văn bản thô dài là chia nó thành các khối 8 byte (64 bit) liên tiếp và mã hóa chúng lần lượt với cùng một khóa. Đoạn văn bản thô cuối cùng được đệm thành 64 bit, nếu cần. Kỹ thuật này được gọi là chế độ ECB (chế độ Sách Mã điện tử) tương tự như sách mã kiểu cũ, trong đó mỗi từ văn bản thô được liệt kê, theo sau là văn bản mật mã của nó (thường là một số thập phân năm chữ số).

Trong Hình 8-15, chúng ta có phần đầu của một file máy tính liệt kê các khoản thưởng hàng năm mà một công ty đã quyết định trao cho nhân viên của mình. File này bao gồm các hồ sơ 32 byte liên tiếp, mỗi hồ sơ cho một nhân viên, theo định dạng được hiển thị: 16 byte cho tên, 8 byte cho vị trí và 8 byte cho tiền thưởng. Mỗi khối 8 byte trong số 16 khối (được đánh số từ 0 đến 15) được mã hóa bởi DES (ba lần).

![](images/84b7bf37f28b56ea150c4c7d49b6b5236d7ddc1d1bd92c10bd46f878b07de38a.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Tên
Vị trí
Tiền thưởng
A | d | a | m | s | , | L | e | s | l | i | e | | | C | l | e | r | k | | | $ | | | | | | 1 | 0
B | l | a | c | k | , | R | o | b | i | n | | | B | o | s | s | | | $ | 5 | 0 | 0 | , | 0 | 0 | 0
C | o | l | l | i | n | s | , | K | i | m | | | M | a | n | a | g | e | r | $ | 1 | 0 | 0 | , | 0 | 0 | 0
D | a | v | i | s | , | B | o | b | b | i | e | | | J | a | n | i | t | o | r | $ | |
Byte  16   8   8
8
</details>

Hình 8-15. Văn bản thuần túy của một tập tin được mã hóa thành 16 khối DES.

Leslie vừa có một cuộc chiến với ông chủ và không mong đợi nhiều tiền thưởng. Kim, ngược lại, là người ông chủ yêu thích, và mọi người đều biết điều này. Leslie có thể truy cập vào file sau khi nó được mã hóa nhưng trước khi nó được gửi đến ngân hàng. Leslie có thể khắc phục tình trạng không công bằng này, chỉ với file đã mã hóa?

Không vấn đề gì cả. Tất cả những gì Leslie phải làm là sao chép khối mật mã thứ 12 (có chứa phần thưởng của Kim) và dùng nó để thay thế cho mật mã thứ tư.

( Sao chép khối mật mã thứ tám cũng là một khả năng, nhưng có nhiều khả năng bị phát hiện hơn; bên cạnh đó, Leslie không phải là một người tham lam. )

# Chế độ chuỗi khối mật mã

Để ngăn chặn kiểu tấn công này, tất cả các mật mã khối có thể được xâu chuỗi theo nhiều cách khác nhau để thay thế một khối như cách Leslie đã làm sẽ khiến văn bản gốc được giải mã bắt đầu từ khối được thay thế trở thành rác. Một phương pháp để làm điều đó là xâu chuỗi khối mật mã. Trong phương pháp này, được trình bày trong Hình 8-16, mỗi khối văn bản gốc được XORed với khối văn bản mật mã trước đó trước khi được mã hóa. Do đó, cùng một khối văn bản gốc không còn ánh xạ lên cùng một khối văn bản

![](images/100b637227ad5dcf8e11d146515dc1791d98bee5299d2ec4f0b5b2339a324024.jpg)  
Hình 8-16. Chuỗi khối mật mã. (a) Mã hóa. (b) Giải mã.

Chúng ta có thể thấy chế độ xâu chuỗi khối mật mã hoạt động như thế nào bằng cách xem ví dụ của Fig. 8-16. Chúng ta bắt đầu bằng cách tính toán

/$C_0 = E(P_0 \text{ XOR } IV)$
/
. Sau đó chúng tôi tính toán

/$C_1 = E(P_1 \text{ XOR } C_0)$
/
Giải mã cũng sử dụng XOR để đảo ngược tiến trình, với

/$P_0 = IV \text{ XOR } D(C_0)$
/
Lưu ý rằng việc mã hóa khối

/$i$
/
là một hàm của tất cả các văn bản thuần túy trong các khối từ 0 đến

/$i - 1$
/
Vì vậy, cùng một văn bản thô sẽ tạo ra văn bản mật mã khác nhau tùy thuộc vào nơi nó xảy ra. Một sự biến đổi của loại Leslie tạo ra sẽ dẫn đến vô nghĩa cho hai khối bắt đầu từ trường thưởng của Leslie. Đối với một nhân viên an ninh sắc sảo, sự khác thường này có thể gợi ý nơi bắt đầu cuộc điều tra tiếp theo.

Chuỗi khối mật mã cũng có lợi thế là cùng một khối văn bản thuần tuý sẽ không dẫn đến cùng một khối văn bản mật mã, làm cho việc phân tích mật mã trở nên khó khăn hơn.Trên thực tế, đây là lý do chính nó được sử dụng.

# Chế độ phản hồi mật mã

Tuy nhiên, xâu chuỗi khối mật mã có nhược điểm là đòi hỏi toàn bộ khối 64-bit phải đến trước khi giải mã có thể bắt đầu. Đối với mã hóa byte-byte, chế độ phản hồi mật mã sử dụng (ba) DES được dùng, như hình 8-17. Đối với AES, ý tưởng chính xác là như nhau, chỉ sử dụng thanh ghi dịch chuyển 128-bit. Trong hình này, trạng thái của máy mã hóa được hiển thị sau khi các byte từ 0 đến 9 đã được mã hóa và gửi đi. Khi by

/$P_{10}$
/
. Byte đó được truyền trên đường truyền. Thêm vào đó, thanh ghi dịch chuyển bị dịch trái 8 bit, gây ra

/$C_2$
/
rơi ra khỏi đầu bên trái, và

/$C_{10}$
/
được chèn vào vị trí vừa bỏ trống ở đầu bên phải bởi

/$C_9$
/
.

![](images/2ed675edaff115c7dc42bcc30a5f4feb0687581e739e9d9a593074aa3f582a82.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["C 2 C 3 C 4 C 5 C 6 C 7 C 8 C 9"] - -> B ["E"]
B --> C["Hộp mã hóa"]
C --> D["Chọn byte ngoài cùng bên trái"]
D --> E["+"]
E --> F["P10"]
F --> G["Độc quyền HOẶC"]
G --> H["C10"]
I["Key"] --> B
J["C10"] --> H
```
</details>

(a)

![](images/0691847302bc0609464c65f49e86a9b7f768cbfb65ef3ca3297ed13ef6578f3d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["C 2 C 3 C 4 C 5 C 6 C 7 C 8 C 9"] - -> B ["E"]
B --> C["Hộp mã hóa"]
C --> D["Chọn byte ngoài cùng bên trái"]
D --> E["+"]
E --> F["P10"]
G["Key"] --> B
H["C10"] --> E
I["thanh ghi dịch chuyển 64-bit"] --> A
```
</details>

(b)   
Hình 8-17. Chế độ phản hồi mật mã. (a) Mã hóa. (b) Giải mã.

Ghi chú rằng nội dung của thanh ghi dịch phụ thuộc vào toàn bộ lịch sử trước đó của văn bản gốc, vì vậy một mẫu lặp lại nhiều lần trong văn bản gốc sẽ được mã hóa khác nhau mỗi lần trong văn bản mật mã. Cũng như với xâu chuỗi khối mật mã, cần một vectơ khởi tạo để bắt đầu chạy.

Giải mã với chế độ phản hồi mật mã hoạt động tương tự như mã hoá.Đặc biệt, nội dung của thanh ghi dịch chuyển được mã hoá, không được giải mã, vì vậy byte được chọn là XORed với

/$C_{10}$
/
để có được

/$P_{10}$
/
là cái đã được XOR với

/$P_{10}$
/
để tạo ra

/$C_{10}$
/
Trước hết, miễn là hai thanh ghi dịch chuyển vẫn giống hệt nhau, giải mã hoạt động chính xác. Điều này được minh hoạ trong Hình 8-17 (b).

Một vấn đề với chế độ phản hồi mật mã là nếu một bit của văn bản mật mã bị đảo ngược trong quá trình truyền, 8 byte được giải mã trong khi byte xấu nằm trong thanh ghi dịch chuyển sẽ bị hỏng. Một khi byte xấu bị đẩy ra khỏi thanh ghi dịch chuyển, văn bản thuần tuý chính xác sẽ được tạo lại sau đó. Vì vậy,

các hiệu ứng của một bit đảo ngược đơn lẻ được định vị tương đối và không làm hỏng phần còn lại của thông điệp, nhưng chúng làm hỏng nhiều bit như thanh ghi dịch chuyển rộng.

# Chế độ mã hóa luồng

Tuy nhiên, các ứng dụng tồn tại trong đó có lỗi truyền 1 bit làm rối 64 bit văn bản gốc là một hiệu ứng quá lớn. Đối với các ứng dụng này, có một tùy chọn thứ tư, chế độ mật mã luồng. Nó hoạt động bằng cách mã hoá một vector khởi tạo (IV) bằng cách dùng một phím để có một khối đầu ra. Khối đầu ra sau đó được mã hoá, dùng phím để có một khối đầu ra thứ hai. Khối này sau đó được mã hoá để có một khối thứ ba, v. v. Chuỗi (lớn một cách bất thường) các khối đầu ra, được gọi là keystream, được xử lý như một miếng đệm một lần và XORed với văn bản gốc để có được văn bản mật mã, như được hiển thị trong Hình 8-18 (a ). Chú ý rằng IV chỉ được dùng trong bước đầu tiên. Sau đó, đầu ra được mã hoá. Cũng lưu ý rằng keystream độc lập với dữ liệu, nên nó có thể được tính toán trước, nếu cần, và hoàn toàn không nhạy với các lỗi truyền. Giải mã được hiển thị trong Hình 8-18 (b).

![](images/5450153da9f2a6d5cdcd233f5a6364d4bd0baac7d6867a6ec014bbe4d99fa863.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bản rõ"] --> B["+"]
B --> C["Bản mã"]
D["Key"] --> E["E"]
E --> F["Hộp mã hóa"]
F --> E
E --> G["Keystream"]
G --> H["IV"]
```
</details>

(a)

![](images/c3d542b2a2d2a5a1368f8fba4884d2abc761c6bb05446b7c35c1e2379523e168.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bản mã"] --> B["+"]
C["Key"] --> D["E"]
D --> E["Hộp mã hóa"]
E --> D
D --> F["Keystream"]
F --> G["Bản rõ"]
G --> H["IV"]
```
</details>

(b)   
Hình 8-18. Một mật mã dòng. (a) Mã hóa. (b) Giải mã.

Việc giải mã xảy ra bằng cách tạo ra cùng một keystream ở phía nhận. Vì keystream chỉ phụ thuộc vào IV và khóa, nó không bị ảnh hưởng bởi lỗi truyền trong văn bản mật mã. Do đó, một lỗi 1-bit trong văn bản mật mã được truyền chỉ tạo ra một lỗi 1-bit trong văn bản thuần tuý đã giải mã.

Điều cần thiết không bao giờ được sử dụng cùng một cặp (key, IV) hai lần với một mật mã luồng bởi vì làm như vậy sẽ tạo ra cùng một keystream mỗi lần. Sử dụng cùng một keystream hai lần sẽ phơi bày văn bản mật mã cho một cuộc tấn công tái sử dụng keystream. Hãy tưởng tượng rằng khối văn bản thuần tuý,

/$P_{0}$
/
, được mã hóa bằng dòng khóa để có được

/$P_{0}$
/
XOR

/$K_{0}$
/
. Sau đó, khối bản rõ thứ hai,

/$Q_{0}$
/
, được mã hóa bằng cùng một dòng khóa để có được

/$Q_{0}$
/
XOR

/$K_{0}$
/
Một kẻ xâm nhập nắm bắt cả hai khối văn bản mật mã này có thể đơn giản XOR chúng với nhau để có

/$P_{0}$
/
XOR

/$Q_{0}$
/
( 1) XOR của hai khối văn bản thuần túy. Nếu một trong hai khối đã được biết hoặc có thể đoán được một cách hợp lý, thì khối còn lại cũng có thể được tìm thấy. Trong bất kỳ trường hợp nào, XOR của hai luồng văn bản thuần túy có thể bị tấn công bằng cách sử dụng thuộc tính thống kê của thông điệp. '

Ví dụ, đối với văn bản tiếng Anh, ký tự phổ biến nhất trong luồng có lẽ sẽ là XOR của hai khoảng trắng, tiếp theo là XOR của khoảng trắng và chữ "e", v.v. Tóm lại, khi được trang bị XOR của hai văn bản thuần túy, nhà giải mã có cơ hội tuyệt vời để suy luận ra cả hai.

# 8.6 Thuật toán KHÓA CÔNG CỘNG

Trong lịch sử, phân phối khóa luôn là mắt xích yếu nhất trong hầu hết các hệ thống mật mã. Dù hệ thống mật mã có mạnh đến đâu, nếu một kẻ xâm nhập có thể đánh cắp khóa, hệ thống đó sẽ trở nên vô giá trị. Các nhà mật mã học luôn cho rằng khóa mã hóa và khóa giải mã là một (hoặc dễ dàng lấy được từ nhau).

Năm 1976, hai nhà nghiên cứu tại Đại học Stanford, Diffie và Hellman (1976), đã đề xuất một loại hệ thống mật mã hoàn toàn mới, trong đó các khoá giải mã và mã hoá khác nhau đến mức khoá giải mã không thể có khả năng được lấy từ khoá mã hoá.Trong đề xuất của họ, thuật toán mã hoá (được mã hoá),

/$E$
/
, và thuật toán giải mã (có khóa),

/$D$
/
(Những yêu cầu này có thể được nêu đơn giản như sau:

1.

/$D(E(P)) = P.$
/

2. Rất khó để suy luận

/$D$
/
từ

/$E$
/
.   
3.

/$E$
/
không thể bị phá vỡ bởi một cuộc tấn công bằng văn bản gốc đã chọn.

Yêu cầu đầu tiên nói rằng nếu chúng ta áp dụng

/$D$
/
đến một tin nhắn được mã hóa,

/$E(P)$
/
, chúng ta nhận được tin nhắn văn bản gốc,

/$P$
/
Nếu không có thuộc tính này, người nhận hợp pháp sẽ không thể giải mã được văn bản mật mã. Yêu cầu thứ hai tự nó đã nói lên tất cả. Yêu cầu thứ ba là cần thiết bởi vì, như chúng ta sẽ thấy ngay sau đây, những kẻ xâm nhập có thể thử nghiệm thuật toán theo ý thích của riêng mình. Trong những điều kiện như thế này, không có lý do gì mà khóa mã hóa không thể được công khai.

Phương pháp này hoạt động như thế này. Giả sử một người, Alice, muốn nhận các thông điệp bí mật, trước tiên nghĩ ra hai thuật toán đáp ứng các yêu cầu trên. Thuật toán mã hóa và khóa của Alice sau đó được công khai, do đó có tên mật mã khóa công khai. Ví dụ, Alice có thể đặt khóa công khai của mình trên trang chủ của cô ấy trên Web. Chúng tôi sẽ sử dụng ký hiệu

/$E_A$
/
có nghĩa là thuật toán mã hoá được đánh giá bởi khoá công khai của Alice.Tương tự, thuật toán giải mã (bí mật) được tham số hoá bởi khoá riêng của Alice là

/$D_A$
/
. Bob cũng làm điều tương tự, quảng cáo

/$E_B$
/
nhưng giữ

/$D_B$
/
bí mật.

Giờ hãy xem liệu chúng ta có thể giải quyết vấn đề thiết lập một kênh an toàn giữa Alice và Bob, những người chưa bao giờ có bất kỳ liên hệ nào trước đó.

/$E_A$
/
, và khóa mã hóa của Bob,

/$E_B$
/
, được coi là công khai

tập tin có thể đọc. Bây giờ Alice lấy thông điệp đầu tiên của cô ấy, P, tính toán

/$E_{B}(P)$
/
Và gửi nó cho Bob. Bob giải mã nó bằng cách sử dụng khóa bí mật của mình.

/$D_{B}$
/
[tức là anh ta tính toán

/$D_{B}(E_{B}(P)) = P$
/
]. Không ai khác có thể đọc được tin nhắn được mã hóa,

/$E_{B}(P)$
/
", bởi vì hệ thống mã hoá được cho là mạnh mẽ và bởi vì nó quá khó để tìm ra.

/$D_{B}$
/
từ sự được biết đến rộng rãi

/$E_{B}$
/
. Để gửi trả lời, R, Bob truyền

/$E_{A}(R)$
/
. Alice và Bob bây giờ có thể giao tiếp an toàn.

Một lưu ý về thuật ngữ có lẽ sẽ hữu ích ở đây. Mật mã khóa công khai yêu cầu mỗi người dùng phải có hai khóa: một khóa công khai, được toàn thế giới sử dụng để mã hóa các tin nhắn được gửi đến người dùng đó, và một khóa riêng tư, mà người dùng cần để giải mã các tin nhắn. Chúng tôi sẽ liên tục gọi các khóa này là khóa công khai và khóa riêng tư, và phân biệt chúng với các khóa bí mật được sử dụng cho mật mã khóa đối xứng thông thường.

# 8.6.1 RSA

Nhược điểm duy nhất là chúng ta cần tìm ra các thuật toán thực sự thỏa mãn cả ba yêu cầu. Do những lợi thế tiềm tàng của mật mã khóa công khai, nhiều nhà nghiên cứu đang làm việc cật lực, và một số thuật toán đã được công bố. Một phương pháp tốt đã được một nhóm tại M.I.T.phát hiện (Rivest et al., 1978).

Phương pháp RSA dựa trên một số nguyên tắc của lý thuyết số. Bây giờ chúng ta sẽ tóm tắt cách sử dụng phương pháp này; để biết thêm chi tiết, hãy tham khảo bài báo của họ.

1. Chọn hai số nguyên tố lớn, p và q (giả sử, 1024 bit).
2.

/$n = p \times q$
/
và

/$z = (p - 1) \times (q - 1)$
/
.   
3. Chọn một số nguyên tố cùng nhau với z và gọi nó là d.
4. Tìm

/$e$
/
như thế

/$e \times d = 1 \mod z$
/
.

Với các tham số này được tính trước, chúng ta sẵn sàng để bắt đầu mã hóa. Chia văn bản gốc (được coi là một chuỗi bit) thành các khối, sao cho mỗi thông điệp văn bản gốc, P, nằm trong khoảng

/$0 \leq P < n$
/
. Thực hiện bằng cách nhóm văn bản thô thành các khối k bit, trong đó k là số nguyên lớn nhất mà

/$2^{k} < n$
/
là sự thật.

Để mã hóa tin nhắn, P, hãy tính

/$C = P^{e} \pmod{n}$
/
. Để giải mã C, hãy tính

/$P = C^{d} \pmod{n}$
/
. Có thể chứng minh rằng với mọi P trong phạm vi đã chỉ định, các hàm mã hoá và giải mã là ngược nhau. Để thực hiện mã hoá, bạn cần e và n. Để thực hiện giải mã, bạn cần d và n. Do đó, khoá công bao gồm cặp

/$(e, n)$
/
và khóa riêng bao gồm

/$(d, n)$
/
.

Tính an toàn của phương pháp này dựa trên sự khó khăn trong việc phân tích các số lớn.Nếu nhà phân tích mật mã có thể phân tích các số lớn (đã biết), thì khả năng phân tích các số lớn sẽ là rất lớn.

/$n$
/
, sau đó anh ấy có thể tìm thấy

/$p$
/
và

/$q$
/
, và từ đó

/$z$
/
. Được trang bị kiến thức về

/$z$
/
và

/$e, d$
/
May mắn thay, các nhà toán học đã cố gắng phân tích các số lớn trong ít nhất 300 năm, và bằng chứng tích lũy cho thấy rằng đó là một vấn đề cực kỳ khó khăn.

Vào thời điểm đó, Rivest và các đồng nghiệp kết luận rằng bao thanh toán một số 500 chữ số sẽ yêu cầu

/$10^{25}$
/
Trong cả hai trường hợp, họ giả định thuật toán nổi tiếng nhất và một máy tính với một 1-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-10-

/$\mu$
/
thời gian chỉ lệnh sec. Với một triệu chip chạy song song, mỗi chip có thời gian chỉ lệnh là 1 nsec, nó vẫn cần

/$10^{16}$
/
Ngay cả khi máy tính tiếp tục chạy nhanh hơn theo cấp độ trên một thập kỷ, sẽ phải mất nhiều năm trước khi việc phân tích thành nhân tử một số có 500 chữ số trở nên khả thi, lúc đó con cháu chúng ta có thể chọn p và q vẫn lớn hơn. Tuy nhiên, có lẽ sẽ không có gì ngạc nhiên khi các cuộc tấn công đã có tiến triển và hiện đang diễn ra nhanh hơn đáng kể.

Một ví dụ sư phạm tầm thường về cách thức hoạt động của thuật toán RSA được đưa ra trong Hình 8-19. Trong ví dụ này, chúng ta đã chọn p = 3 và q = 11, cho n = 33 và z = 20 (vì chúng ta không thể sử dụng thuật toán này để giải quyết các vấn đề phức tạp).

/$(3 - 1) \times (11 - 1) = 20$
/
Với các lựa chọn này, ta có thể tìm được e bằng cách giải phương trình 7e = 1 (mod 20) và được e = 3. Văn bản mật mã, C, tương ứng với một thông điệp văn bản thuần túy, P, được cho bởi

/$C = P^{3}$
/
(mod 33). văn bản mật mã được người nhận giải mã bằng cách sử dụng quy tắc

/$P = C^{7}$
/
(mod 33). con số cho thấy mã hoá của văn bản thuần tuý "SUZANNE" làm ví dụ.

![](images/eb55d4382cbe07257fd288cd92967296498f1136f4bf1789fa9c206d34fe57b8.jpg)  
Hình 8-19. Một ví dụ về thuật toán RSA.

Vì các số nguyên tố được chọn trong ví dụ này quá nhỏ, P phải nhỏ hơn 33, nên mỗi khối văn bản thuần túy chỉ có thể chứa một ký tự duy nhất. Kết quả là một mật mã thay thế đơn chữ cái, không ấn tượng lắm. Nếu chúng ta chọn p và

/$q \approx 2^{512}$
/
, chúng ta sẽ có

/$n \approx 2^{1024}$
/
, vì vậy mỗi khối có thể lên đến 1024 bit hoặc 128 ký tự 8 bit, so với 8 ký tự cho DES và 16 ký tự cho AES.

Cần chỉ ra rằng việc sử dụng RSA như chúng ta đã mô tả tương tự như sử dụng thuật toán đối xứng ở chế độ ECB-khối đầu vào giống nhau cho khối đầu ra giống nhau. Do đó, cần có một số dạng xâu chuỗi để mã hoá dữ liệu. Tuy nhiên, trên thực tế, hầu hết các hệ thống dựa trên RSA sử dụng mật mã khoá công khai chủ yếu để phân phối các khoá phiên 128 hoặc 256 bit một lần để sử dụng với một số thuật toán khoá đối xứng như AES. RSA quá chậm để thực sự mã hoá khối lượng dữ liệu lớn nhưng được sử dụng rộng rãi để phân phối khoá.

# 8.6.2 Các thuật toán khóa công khai khác

Mặc dù RSA vẫn được sử dụng rộng rãi, nhưng nó không phải là thuật toán khóa công khai duy nhất được biết đến. Thuật toán khóa công khai đầu tiên là thuật toán ba lô (Merkle và Hellman, 1978 ). Ý tưởng ở đây là ai đó sở hữu một số lượng rất lớn các đối tượng, mỗi đối tượng có trọng lượng khác nhau. Người sở hữu mã hóa thông điệp bằng cách bí mật chọn một tập hợp con của các đối tượng và đặt chúng vào ba lô. Tổng trọng lượng của các đối tượng trong ba lô được công khai, cũng như danh sách tất cả các đối tượng có thể và trọng lượng tương ứng của chúng. Danh sách các đối tượng trong ba lô được giữ bí mật. Với một số hạn chế bổ sung, vấn đề tìm ra danh sách các đối tượng có thể có trọng lượng đã cho được cho là không khả thi về mặt tính toán và tạo cơ sở cho thuật toán khóa công khai.

Nhà phát minh của thuật toán, Ralph Merkle, khá chắc chắn rằng thuật toán này không thể bị phá vỡ, vì vậy ông đã đề nghị một

/$100 reward to anyone who could break it. Adi Shamir (the “S” in RSA) promptly broke it and collected the reward. Undeterred, Merkle strengthened the algorithm and offered a \$
/
1000 reward to anyone who could break the new one. Ronald Rivest (the “R” in RSA) promptly broke the new one and collected the reward. Merkle did not dare offer \$10,000 for the next version, so “A” (Leonard Adleman) was out of luck. Nevertheless, the knapsack algorithm is not considered secure and is not used in practice any more.

Các lược đồ khóa công khai khác dựa trên độ khó của tính toán logarit rời rạc hoặc trên đường cong elliptic (Menezes và Vanstone, 1993 ). Các thuật toán sử dụng thuật toán rời rạc đã được El Gamal (1985) và Schnorr (1991) phát minh. Trong khi đó, đường cong elliptic dựa trên một nhánh toán học chưa được biết đến nhiều, ngoại trừ illuminati đường cong elliptic.

Có một vài phương pháp khác tồn tại, nhưng những phương pháp dựa trên sự khó khăn trong việc phân tích những con số lớn, tính toán logarit rời rạc theo modulo một số nguyên tố lớn, và đường cong elliptic, là những phương pháp quan trọng nhất. Những vấn đề này được cho là thực sự khó giải quyết-các nhà toán học đã nghiên cứu chúng trong nhiều năm mà không có bất kỳ đột phá lớn nào. Đặc biệt, đường cong elliptic được nhiều người quan tâm vì các vấn đề về thuật toán giải quyết đường cong elliptic còn khó hơn cả việc phân tích nhân tử. Nhà toán học người Hà Lan Arjen Lenstra đã đề xuất một cách để so sánh các thuật toán mật mã bằng cách tính toán lượng năng lượng cần thiết để phá vỡ chúng. Theo tính toán này, việc phá vỡ một phím RSA 228 bit sẽ tiêu tốn một lượng năng lượng tương đương với lượng năng lượng cần để đun sôi ít hơn một thìa cà phê nước. Phá vỡ một đường cong elliptic sẽ giúp bạn có thể giải quyết được nhiều vấn đề hơn.

Với chiều dài đó, bạn sẽ cần nhiều năng lượng như đun sôi tất cả nước trên hành tinh. Diễn giải theo Lenstra: với tất cả nước bốc hơi, bao gồm cả nước trong cơ thể của những người có thể trở thành công tắc viên, vấn đề sẽ hết hơi.

# 8.7 CHỮ KÝ SỐ

Tính xác thực của nhiều văn bản pháp lý, tài chính và các văn bản khác được xác định bởi sự có mặt hay vắng mặt của chữ ký viết tay được ủy quyền. Và các bản sao chụp không được tính. Đối với các hệ thống tin nhắn được máy tính hóa để thay thế việc vận chuyển tài liệu giấy và mực, phải tìm ra một phương pháp cho phép các văn bản được ký một cách không thể chối cãi.

Vấn đề đặt ra là phải tìm ra một chữ ký viết tay thay thế cho chữ ký tay.Về cơ bản, điều cần thiết là một hệ thống mà một bên có thể gửi một thông điệp đã ký cho bên kia theo cách mà các điều kiện sau đây được áp dụng:

1. Người nhận có quyền xác minh về nhân thân của người gửi theo yêu cầu.
2. Người gửi không thể từ chối nội dung tin nhắn sau này.
3. Người nhận không thể tự mình tạo ra thông điệp.

Ví dụ, yêu cầu đầu tiên là cần thiết trong các hệ thống tài chính. Khi máy tính của khách hàng yêu cầu máy tính của ngân hàng mua một tấn vàng, máy tính của ngân hàng cần phải đảm bảo rằng máy tính đưa ra yêu cầu thực sự thuộc về khách hàng có tài khoản bị ghi nợ. Nói cách khác, ngân hàng phải xác thực khách hàng (và khách hàng phải xác thực ngân hàng).

Điều kiện thứ hai là cần thiết để bảo vệ ngân hàng khỏi sự gian lận. Giả sử ngân hàng mua một tấn vàng, và ngay sau đó giá vàng giảm mạnh. Một khách hàng không trung thực có thể kiện ngân hàng, tuyên bố rằng anh ta chưa bao giờ ra lệnh mua vàng. Khi ngân hàng đưa ra thông điệp tại tòa, khách hàng có thể từ chối việc gửi nó. Điều kiện mà không bên nào trong hợp đồng có thể từ chối ký kết hợp đồng được gọi là không từ chối. Các lược đồ chữ ký số mà chúng ta sẽ nghiên cứu sau đây sẽ giúp cung cấp nó.

Yêu cầu thứ ba là cần thiết để bảo vệ khách hàng trong trường hợp giá vàng tăng vọt và ngân hàng cố gắng tạo ra một thông điệp có chữ ký trong đó khách hàng yêu cầu một thỏi vàng thay vì một tấn. Trong kịch bản gian lận này, ngân hàng chỉ giữ phần vàng còn lại cho chính mình.

# 8.7.1 Chữ ký khóa đối xứng

Một cách tiếp cận chữ ký số là có một cơ quan trung ương biết mọi thứ và được mọi người tin tưởng, ví dụ như Big Brother (BB ). Mỗi người dùng sau đó chọn một khóa bí mật và mang nó bằng tay đến văn phòng của BB. Do đó, chỉ có Alice và BB là có thể sử dụng được.

biết chìa khóa bí mật của Alice,

/$K_{A}$
/
Trong trường hợp bạn bị lạc với tất cả các ký hiệu, ký hiệu và chỉ số dưới, hãy xem Hình 8-20, trong đó tóm tắt các ký hiệu quan trọng nhất cho phần này và các phần tiếp theo.

<table><tr><td>Term</td><td>Description</td></tr><tr><td>A</td><td>Alice (sender)</td></tr><tr><td>B</td><td>Bob the Banker (recipient)</td></tr><tr><td>P</td><td>Plaintext message Alice wants to send</td></tr><tr><td>BB</td><td>Big Brother (a trusted central authority)</td></tr><tr><td>t</td><td>Timestamp (to ensure freshness)</td></tr><tr><td>

/$R_A$
/
</td><td>Số ngẫu nhiên được chọn bởi Alice</td></tr><tr><td colspan="2">Khóa đối xứng</td></tr><tr><td>

/$K_A$
/
</td><td>Khóa bí mật của Alice (tương tự với

/$K_B$
/
,

/$K_{BB}$
/
, v.v.)</td></tr><tr><td>

/$K_A(M)$
/
</td><td>Thông điệp M được mã hóa/giải mã bằng khóa bí mật của Alice</td></tr><tr><td colspan="2">Khóa bất đối xứng</td></tr><tr><td>

/$D_A$
/
</td><td>Khóa riêng của Alice (tương tự với

/$D_B$
/
, v.v.)</td></tr><tr><td>

/$E_A$
/
</td><td>Khóa công khai của Alice (tương tự với

/$E_B$
/
, v.v.)</td></tr><tr><td>

/$D_A(M)$
/
</td><td>Tin nhắn M được mã hóa/giải mã bằng khóa riêng của Alice</td></tr><tr><td>

/$E_A(M)$
/
</td><td>Thông điệp M được mã hóa/giải mã bằng khóa công khai của Alice</td></tr><tr><td colspan="2">Thông báo</td></tr><tr><td>

/$MD(P)$
/
</td><td>Bản tóm tắt thông điệp của bản rõ P)</td></tr></table>

Hình 8-20. Alice muốn gửi một thông điệp tới chủ ngân hàng của mình: một lời chú giải cho các phím và biểu tượng.

Khi Alice muốn gửi một tin nhắn văn bản thuần túy có chữ ký, P, tới chủ ngân hàng của cô ấy, Bob, cô ấy tạo

/$K_{A}(B, R_{A}, t, P)$
/
, trong đó B là danh tính của Bob,

/$R_{A}$
/
là một số ngẫu nhiên được Alice chọn, t là dấu thời gian để đảm bảo sự tươi mới, và

/$K_{A}(B, R_{A}, t, P)$
/
là tin nhắn được mã hóa bằng chìa khóa của cô ấy,

/$K_{A}$
/
Sau đó, cô ấy gửi nó như mô tả trong Hình 8-21. BB thấy rằng tin nhắn là từ Alice, giải mã nó và gửi một tin nhắn cho Bob như được hiển thị. Tin nhắn cho Bob chứa văn bản thuần túy của tin nhắn của Alice và cũng là tin nhắn đã ký

/$K_{BB}(A, t, P)$
/
. Bây giờ Bob thực hiện yêu cầu của Alice.

![](images/99dee599fdd6d3f41ebe2689430961383f68dbb78fb39d5bd15a289b5d6ae224.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] -->|1| B["A, K_A(B, R_A, t, P)"]
B --> C["BB"]
C -->|2| D["K_B(A, R_A, t, P, K_BB(A, t, P))"]
D --> E["Bob"]
```
</details>

Hình 8-21. Chữ ký số với Big Brother.

Điều gì sẽ xảy ra nếu sau đó Alice phủ nhận việc gửi thông điệp? Bước 1: Mọi người kiện tất cả mọi người (ít nhất là ở Mỹ ). Cuối cùng, khi vụ việc được đưa ra tòa và Alice phủ nhận mạnh mẽ việc gửi thông điệp tranh chấp cho Bob, thẩm phán sẽ đưa ra phán quyết là Bob sẽ bị kiện.

Bob đầu tiên chỉ ra rằng BB sẽ không chấp nhận một tin nhắn từ Alice trừ khi nó được mã hóa với

/$K_{A}$
/
Vì vậy, không có khả năng Trudy gửi cho BB một thông điệp sai từ Alice mà BB không phát hiện ra ngay lập tức.

Bob sau đó đột ngột đưa ra Triển lãm A:

/$K_{BB}(A, t, P)$
/
Bob nói rằng đây là một thông điệp được ký bởi BB chứng minh rằng Alice đã gửi P cho Bob. Thẩm phán sau đó yêu cầu BB (người mà mọi người tin tưởng) giải mã Vật chứng A. Khi BB làm chứng rằng Bob đang nói sự thật, thẩm phán quyết định có lợi cho Bob. Vụ kiện bị bác bỏ.

Một vấn đề tiềm tàng với giao thức chữ ký của Fig. 8-21 là Trudy phát lại một trong hai tin nhắn. Để giảm thiểu vấn đề này, dấu thời gian được sử dụng xuyên suốt. Hơn nữa, Bob có thể kiểm tra tất cả các tin nhắn gần đây để xem liệu

/$R_{A}$
/
đã được dùng trong bất kỳ chương trình nào. Nếu vậy, thông điệp sẽ bị hủy dưới dạng phát lại. Lưu ý rằng dựa vào dấu thời gian, Bob sẽ từ chối các thông điệp rất cũ. Để phòng chống các cuộc tấn công phát lại tức thì, Bob chỉ cần kiểm tra

/$R_{A}$
/
( 1) Nếu bạn muốn gửi một thông điệp từ một thư đến, hãy chọn một trong những thư này. Nếu không, Bob có thể giả định đây là một yêu cầu mới.

# 8.7.2 Chữ ký khóa công khai

Một vấn đề về mặt cấu trúc khi sử dụng mật mã khóa đối xứng để ký số là mọi người phải đồng ý tin tưởng Big Brother. Hơn nữa, Big Brother có thể đọc tất cả các tin nhắn đã ký. Ứng cử viên logic nhất để chạy máy chủ Big Brother là chính phủ, ngân hàng, kế toán viên và luật sư. Thật không may, không ai trong số này tạo được sự tin tưởng hoàn toàn vào mọi công dân. Do đó, sẽ rất tuyệt nếu việc ký các văn bản không đòi hỏi một cơ quan đáng tin cậy.

May mắn thay, mật mã khóa công khai có thể đóng góp quan trọng trong lĩnh vực này. Giả sử rằng các thuật toán giải mã và mã hóa khóa công khai có thuộc tính

/$E(D(P)) = P$
/
", tất nhiên, thêm vào đó, với tài sản thông thường mà

/$D(E(P)) = P$
/
(RSA có thuộc tính này, vì vậy giả định này không phải là vô lý.) Giả sử rằng đây là trường hợp, Alice có thể gửi một tin nhắn văn bản thuần tuý có chữ ký,

/$P$
/
, tới Bob bằng cách truyền

/$E_B(D_A(P))$
/
Lưu ý rằng Alice biết chìa khoá riêng của mình (riêng tư).

/$D_A$
/
, cũng như khóa công khai của Bob,

/$E_B$
/
Vì vậy, xây dựng thông điệp này là điều Alice có thể làm.

Khi Bob nhận được tin nhắn, anh ta biến đổi nó bằng cách sử dụng khóa riêng của mình, như thường lệ, mang lại

/$D_{A}(P)$
/
Ông lưu trữ văn bản này ở một nơi an toàn và sau đó áp dụng

/$E_{A}$
/
để lấy bản rõ gốc.

Để xem tài sản chữ ký hoạt động như thế nào, giả sử rằng Alice sau đó phủ nhận đã gửi thông điệp

/$P$
/
Khi vụ án được đưa ra tòa, Bob có thể đưa ra cả hai

/$P$
/
và

/$D_A(P)$
/
Thẩm phán có thể dễ dàng xác minh rằng Bob thực sự có một thông điệp hợp lệ được mã hoá bởi

/$D_A$
/
bằng cách áp dụng đơn giản

/$E_A$
/
Vì Bob không biết khóa riêng của Alice là gì, cách duy nhất để Bob có được một thông điệp được mã hóa bởi nó là nếu Alice thực sự gửi nó đi. Trong khi ở tù vì khai man và gian lận, Alice sẽ có nhiều thời gian để nghĩ ra các thuật toán khóa công khai mới thú vị.

![](images/7f2725a2673fb1cd8fef81ef957851508dca3548bd7d4405b630041e884fcf1f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Máy tính của Alice"] --> B["Khóa riêng của Alice, D_A"]
B --> C["Khóa công khai của Bob, E_B"]
C --> D["Đường truyền"]
D --> E["E_B (D_A(P))"]
E --> F["Máy tính của Bob"]
F --> G["Khóa riêng của Bob, D_B"]
G --> H["Khóa công khai của Alice, E_A"]
H --> I["P"]
J["D_A(P)"] --> B
K["D_A(P)"] --> F
```
</details>

Hình 8-22. Chữ ký số sử dụng mật mã khóa công khai.

Mặc dù sử dụng mật mã khóa công khai cho chữ ký số là một kế hoạch thanh lịch, nhưng có những vấn đề liên quan đến môi trường mà chúng hoạt động hơn là thuật toán cơ bản. Vì một điều, Bob có thể chứng minh rằng một tin nhắn được Alice gửi miễn là

/$D_{A}$
/
Nếu Alice tiết lộ chìa khóa bí mật của mình, lập luận sẽ không còn đúng nữa vì bất cứ ai cũng có thể gửi thông điệp, kể cả Bob.

Ví dụ, vấn đề có thể nảy sinh nếu Bob là người môi giới chứng khoán cho Alice. Giả sử Alice bảo Bob mua một loại cổ phiếu hay trái phiếu nào đó. Ngay sau đó, giá cổ phiếu hoặc trái phiếu giảm mạnh. Để bác bỏ thông điệp của mình với Bob, Alice chạy đến cảnh sát và tuyên bố rằng nhà cô bị trộm và chiếc máy tính cầm chìa khóa của cô bị đánh cắp. Tùy thuộc vào luật pháp của bang hay quốc gia, cô có thể hoặc không phải chịu trách nhiệm pháp lý, đặc biệt nếu cô tuyên bố không phát hiện ra vụ đột nhập cho đến khi đi làm về nhà, vài giờ sau khi vụ việc được cho là đã xảy ra.

Một vấn đề khác với cách ký tên là điều gì sẽ xảy ra nếu Alice quyết định thay đổi chìa khóa. Làm như vậy rõ ràng là hợp pháp, và có lẽ nên làm điều đó định kỳ. Nếu một vụ kiện sau đó phát sinh, như mô tả ở trên, thẩm phán sẽ áp dụng các quy định hiện hành.

/$E_{A}$
/
đến

/$D_{A}(P)$
/
Và phát hiện ra rằng nó không tạo ra P. Bob sẽ trông khá ngu ngốc vào thời điểm này.

Về nguyên tắc, bất kỳ thuật toán khóa công khai nào cũng có thể dùng cho chữ ký số. Tiêu chuẩn công nghiệp thực tế là thuật toán RSA. Nhiều sản phẩm bảo mật sử dụng nó. Tuy nhiên, năm 1991, NIST đề xuất sử dụng một biến thể của thuật toán khóa công khai El Gamal cho Tiêu chuẩn Chữ ký số mới (DSS ). El Gamal có được tính bảo mật do khó tính toán lô-ga-rít rời rạc, chứ không phải do khó tính toán số lớn.

Như thường lệ, khi chính phủ cố gắng áp đặt các tiêu chuẩn mật mã, đã có một cuộc náo động. DSS bị chỉ trích vì

1. Quá bí mật (NSA thiết kế giao thức sử dụng El Gamal).
2. Quá chậm (từ 10 đến 40 lần chậm hơn RSA để kiểm tra chữ ký).
3. Quá mới (El Gamal vẫn chưa được phân tích kỹ lưỡng).
4. Quá không an toàn (cố định khóa 512-bit).

Trong một phiên bản tiếp theo, điểm thứ tư đã được hiển thị thảo luận khi các phím lên đến 1024 bit được cho phép.Tuy nhiên, hai điểm đầu tiên vẫn hợp lệ.

# 8.7.3 Thông báo tóm tắt

Một chỉ trích về phương pháp chữ ký là chúng thường kết hợp hai chức năng riêng biệt: xác thực và bảo mật. Thường thì xác thực là cần thiết nhưng bảo mật không phải lúc nào cũng cần thiết. Ngoài ra, lấy giấy phép xuất khẩu thường dễ dàng hơn nếu hệ thống đang đề cập chỉ cung cấp xác thực chứ không phải bảo mật. Dưới đây chúng tôi sẽ mô tả một sơ đồ xác thực không yêu cầu mã hoá toàn bộ tin nhắn.

Lược đồ này dựa trên ý tưởng về hàm băm một chiều, lấy một đoạn văn bản thuần tuý dài tuỳ ý và từ đó tính toán một chuỗi bit có độ dài cố định.

/$MD$
/
", thường được gọi là tóm tắt tin nhắn, có bốn thuộc tính quan trọng:

1. Cho

/$P$
/
, rất dễ tính toán

/$MD(P)$
/
.   
2. Cho

/$MD(P)$
/
, thực tế là không thể tìm thấy P.   
3. Cho P thì không ai tìm được

/$P'$
/
như thế

/$MD(P') = MD(P)$
/
.   
4. Một thay đổi đầu vào của chỉ 1 bit cũng tạo ra một đầu ra rất khác.

Để đáp ứng tiêu chí 3, chuỗi băm phải dài ít nhất 128 bit, tốt hơn nữa. Để đáp ứng tiêu chí 4, chuỗi băm phải băm các bit rất kỹ, không giống thuật toán mã hóa khóa đối xứng mà chúng ta đã thấy.

Tính toán một bản tóm tắt tin nhắn từ một đoạn văn bản thô nhanh hơn nhiều so với mã hóa văn bản thô đó bằng thuật toán khóa công khai, vì vậy việc tóm tắt tin nhắn có thể được sử dụng để tăng tốc độ các thuật toán chữ ký số. Để xem cách thức hoạt động này, hãy xem lại giao thức chữ ký của Fig. 8-21. Thay vì ký, chúng ta sẽ ký một bản tóm tắt tin nhắn từ một đoạn văn bản thô.

/$P$
/
với

/$K_{BB}(A,t,P)$
/
,

/$BB$
/
hiện tính toán thông báo tóm tắt bằng cách áp dụng

/$MD$
/
đến

/$P$
/
, nhường nhịn

/$MD(P)$
/
.

/$BB$
/
sau đó bao bọc

/$K_{BB}(A,t,MD(P))$
/
là mục thứ năm trong danh sách được mã hóa bằng

/$K_B$
/
được gửi cho Bob, thay vì

/$K_{BB}(A,t,P)$
/
.

Nếu phát sinh tranh chấp, Bob có thể đưa ra cả hai

/$P$
/
và

/$K_{BB}(A, t, MD(P))$
/
Sau khi Big Brother giải mã nó cho thẩm phán, Bob đã

/$MD(P)$
/
", được đảm bảo là chân thực, và những lời bịa đặt

/$P$
/
. Tuy nhiên, vì Bob không thể tìm thấy bất kỳ thông điệp nào khác cung cấp mã băm này, thẩm phán sẽ dễ dàng bị thuyết phục rằng Bob đang nói sự thật. Sử dụng thông điệp để tiêu hóa theo cách này giúp tiết kiệm cả thời gian mã hóa và chi phí vận chuyển thông điệp.

Các chuỗi phân tích tin nhắn cũng hoạt động trong các hệ thống mật mã khóa công khai, như hình 8-23. Ở đây, Alice trước tiên tính toán chuỗi phân tích tin nhắn của văn bản thuần túy của mình. Sau đó, cô ký vào chuỗi phân tích tin nhắn và gửi cả chuỗi phân tích đã ký lẫn văn bản thuần túy cho Bob. Nếu Trudy thay thế

/$P$
/
Trên đường đi, Bob sẽ thấy điều này khi anh ta tính toán

/$MD(P)$
/
.

# SHA-1, SHA-2 và SHA-3

Nhiều hàm tóm tắt tin nhắn đã được đề xuất. Trong một thời gian dài, một trong những hàm được sử dụng rộng rãi nhất là SHA-1 (Secure Hash Algorithm 1) ( NIST, 1993).

![](images/8957479d2efbf4e2a4f661fc477943e9dfecaa4e945dbfdd9814849cc8239fde.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Alice"] --> B["P, D_A (MD (P))"]
B --> C["Bob"]
```
</details>

Hình 8-23. Chữ ký số sử dụng thông báo tóm tắt.

SHA-1 đã bị phá vỡ từ năm 2017 và hiện đang bị nhiều hệ thống loại bỏ, nhưng sẽ được đề cập sau. Giống như tất cả các bản dịch tin nhắn, SHA-1 hoạt động bằng cách làm rối các bit theo cách đủ phức tạp để mọi bit đầu ra đều bị ảnh hưởng bởi mọi bit đầu vào. SHA-1 được NSA phát triển và NIST ban phước trong FIPS 180-1. Nó xử lý dữ liệu đầu vào trong các khối 512 bit, và tạo ra một bản dịch 160 bit. Một cách điển hình để Alice gửi một tin nhắn không bí mật nhưng có chữ ký cho Bob được minh họa trong Hình 8-24. Ở đây, tin nhắn văn bản thuần túy của cô được đưa vào thuật toán SHA-1 để có được mã băm SHA-1 160 bit. Alice sau đó ký mã băm bằng khóa riêng RSA của cô và gửi cả tin nhắn văn bản thuần túy và mã băm đã ký cho Bob.

![](images/8be4702b06c5f77e0d3a0d100e0fcd531ae35de0c6cc46f7ec3a8c12946e6078.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Tin nhắn văn bản gốc của Alice M (độ dài tùy ý)"] --> B["thuật toán SHA-1"]
B --> C["H"]
C --> D["Thuật toán RSA"]
D --> E["D_A(H)"]
E --> F["Đã gửi cho Bob"]
G["Khóa riêng của Alice, D_A"] --> D
kiểu A điền:#f9f,đột quỵ:#333
kiểu F điền:#ccf,đột quỵ:#333
```
</details>

Hình 8-24. Sử dụng SHA-1 và RSA để ký các thông điệp không bí mật.

Sau khi nhận được tin nhắn, Bob tự tính toán mã băm SHA-1 và cũng áp dụng khoá công khai của Alice cho mã băm đã ký để lấy mã băm gốc,

/$H$
/
. Nếu hai bên đồng ý, thông điệp được coi là hợp lệ. Vì không có cách nào để Trudy sửa đổi thông điệp (văn bản đơn giản) trong khi nó đang chuyển tiếp và tạo ra một thông điệp mới băm với

/$H$
/
Bob có thể dễ dàng phát hiện bất kỳ thay đổi nào Trudy đã thực hiện đối với tin nhắn. Đối với các tin nhắn có tính toàn vẹn quan trọng nhưng nội dung không bí mật, sơ đồ của Fig. 8-24 được sử dụng rộng rãi. Với chi phí tính toán tương đối nhỏ, nó đảm bảo rằng bất kỳ thay đổi nào được thực hiện đối với tin nhắn văn bản thuần túy đang chuyển tiếp có thể được phát hiện với xác suất rất cao.

Các phiên bản mới của SHA-1 đã được phát triển, tạo ra các băm lần lượt là 224, 256, 384 và 512 bit. Nói chung, các phiên bản này được gọi là SHA-2. Các băm này không chỉ dài hơn băm SHA-1, mà chức năng tiêu hóa đã được thay đổi để chống lại một số điểm yếu tiềm tàng của SHA-1. Các điểm yếu này rất nghiêm trọng. Năm 2017, một nhóm các nhà nghiên cứu từ Google và công ty Tencent đã phá vỡ S

Trung tâm nghiên cứu CWI ở Amsterdam. Cụ thể, các nhà nghiên cứu đã có thể tạo ra các va chạm băm, về cơ bản giết chết sự an toàn của SHA-1. Không có gì ngạc nhiên, cuộc tấn công đã dẫn đến sự quan tâm ngày càng tăng đối với SHA-2.

Năm 2006, Viện Tiêu chuẩn và Công nghệ Quốc gia (NIST) bắt đầu tổ chức một cuộc thi tìm kiếm một tiêu chuẩn băm mới, hiện được gọi là SHA-3. Cuộc thi kết thúc vào năm 2012. Ba năm sau, tiêu chuẩn SHA-3 mới (" Keccak ") đã chính thức được công bố. Thú vị thay, NIST không đề xuất rằng tất cả chúng ta nên đổ SHA-2 vào thùng rác và chuyển sang SHA-3 vì chưa có cuộc tấn công thành công nào

# 8.7.4 Cuộc tấn công sinh nhật

Trong thế giới mật mã, không có gì là như nó trông như vậy. Người ta có thể nghĩ rằng nó sẽ có thứ tự của

/$2^{m}$
/
các hoạt động để hủy bỏ bản tóm tắt thông báo m-bit. Trên thực tế,

/$2^{m/2}$
/
Các chiến dịch thường sẽ thực hiện bằng cách sử dụng một cuộc tấn công vào ngày sinh nhật, theo một cách tiếp cận được Yuval (1979) công bố trong bài báo hiện nay là "Làm thế nào để lừa Rabin".

Hãy nhớ, từ thảo luận trước đó của chúng ta về cuộc tấn công ngày sinh DNS, nếu có một số ánh xạ giữa đầu vào và đầu ra với n đầu vào (con người, tin nhắn, v.v.) và k đầu ra có thể (ngày sinh, tin nhắn, v.v.), có

/$n(n-1)/2$
/
cặp đầu vào. Nếu

/$n(n-1)/2 > k$
/
Như vậy, xấp xỉ một trận đấu có khả năng xảy ra.

/$n > \sqrt{k}$
/
. Kết quả này có nghĩa là một bản tóm tắt tin nhắn 64-bit có thể bị phá vỡ bằng cách tạo ra khoảng

/$2^{32}$
/
tin nhắn và tìm hai tin tóm tắt cùng một tin nhắn.

Chúng ta hãy cùng xem xét một ví dụ thực tế. Khoa Khoa học Máy tính tại Đại học Bang có một vị trí cho một giảng viên cơ hữu và hai ứng viên, Tom và Dick. Tom được tuyển dụng hai năm trước Dick, vì vậy anh ta sẽ đi xem xét trước. Nếu anh ta nhận được, Dick không may mắn. Tom biết rằng chủ tịch khoa, Marilyn, đánh giá cao công việc của anh ta, vì vậy anh ta yêu cầu cô viết cho anh ta một lá thư giới thiệu đến trưởng khoa, người sẽ quyết định vụ án của Tom. Sau khi được gửi đi, tất cả các lá thư sẽ trở thành mật.

Marilyn nói với thư ký của mình, Ellen, viết cho Trưởng khoa một lá thư, nêu rõ những gì cô muốn trong đó. Khi nó đã sẵn sàng, Marilyn sẽ xem xét nó, tính toán và ký bản tóm tắt 64 bit, và gửi nó cho Trưởng khoa. Ellen có thể gửi thư này sau đó bằng email.

Thật không may cho Tom, Ellen có quan hệ tình cảm với Dick và muốn làm Tom, vì vậy cô ấy viết bức thư sau đây với 32 tuỳ chọn trong ngoặc đơn:

# Kính gửi Dean Smith,

Bức thư này nhằm đưa ra quan điểm của tôi về giáo sư Tom Wilson, người đang ứng cử vào nhiệm kỳ [hiện tại / năm nay]. Tôi đã quen biết / làm việc với giáo sư Wilson được khoảng 6 năm. Ông là một nhà nghiên cứu xuất sắc / xuất sắc về những vấn đề vĩ đại [tài năng / tài năng] được biết đến trên toàn thế giới / quốc tế vì những hiểu biết sâu sắc / sáng tạo của ông về nhiều vấn đề [khó khăn / thách thức].

Ông cũng là một [cao cấp / rất] [được tôn trọng / ngưỡng mộ] [giáo viên / nhà giáo dục]. học sinh của ông cho ông [lớp / khoá học] [chú thích / ngoạn mục]. ông [của chúng tôi / khoa] [được yêu thích nhất / được yêu thích nhất] [giáo viên / giảng viên].

[Ngoài ra] Giáo sư Wilson là một người gây quỹ [có tặng / có hiệu quả]. [Cấp phép / hợp đồng] của ông đã mang lại một khoản tiền [lớn / đáng kể] cho Bộ [của chúng tôi]. [Tiền này có / Những quỹ này có] [cho phép / cho phép] chúng tôi [theo đuổi / thực hiện] nhiều chương trình [đặc biệt / quan trọng], [chẳng hạn như / ví dụ] chương trình Bang 2025 của bạn. Không có những khoản tiền này, chúng tôi sẽ [không thể /

Thật không may cho Tom, ngay khi Ellen hoàn thành việc soạn thảo và đánh máy bức thư này, cô ấy cũng viết một bức thư thứ hai:

# Kính gửi Dean Smith,

Bức thư này nhằm đưa ra quan điểm trung thực của tôi về giáo sư Tom Wilson, người đang ứng cử vào vị trí giáo sư trong năm nay. Tôi đã làm việc với Tom được gần sáu năm. Ông là một nhà nghiên cứu nghèo nàn, yếu ớt, không nổi tiếng trong lĩnh vực của mình. Nghiên cứu của ông hiếm khi cho thấy sự hiểu biết về các vấn đề chính của ngày hôm nay.

Hơn nữa, ông không phải là một nhà giáo dục được kính trọng và ngưỡng mộ. Học sinh của ông thường đưa ra những nhận xét về lớp học của ông [tệ hại]. Ông là người ít được yêu mến nhất trong khoa [giáo viên dạy học của khoa], được biết đến chủ yếu trong khoa của chúng ta vì xu hướng [sai lầm] của ông khiến học sinh [lố bịch] đủ khinh suất để đặt câu hỏi trong lớp học.

[Ngoài ra] Tom là một người gây quỹ [thấp kém]. Hợp đồng của anh ta chỉ mang lại một khoản tiền [chấp nhận] không đáng kể cho Bộ của chúng ta. Trừ khi quỹ mới [tiền bạc] được định vị nhanh chóng, chúng ta có thể phải hủy bỏ một số chương trình thiết yếu, chẳng hạn như chương trình Nhà nước 2025 của anh. Thật không may, trong những điều kiện này, tôi không thể, với niềm tin và sự tin tưởng tốt đẹp, giới thiệu anh ta cho anh một vị trí cố định.

Bây giờ Ellen lập trình cho máy tính của mình tính toán

/$2^{32}$
/
Giả sử cô tìm thấy một kết quả trùng khớp. Gọi chữ cái " tốt " là A và chữ cái " xấu " là B.

Ellen bây giờ gửi thư qua email

/$A$
/
để Marilyn phê duyệt. Thư

/$B$
/
Cô ấy giữ bí mật, không cho ai xem. Marilyn, tất nhiên, chấp nhận nó, tính toán tin nhắn tóm tắt 64 bit của cô ấy, ký tên vào bản tóm tắt, và gửi email bản tóm tắt đã ký cho Dean Smith. Một cách độc lập, thư điện tử của Ellen

/$B$
/
gửi Trưởng khoa (không phải thư

/$A$
/
, như cô ấy lẽ ra phải làm vậy).

Sau khi nhận được lá thư và tin nhắn tóm tắt đã ký, Trưởng khoa chạy thuật toán tóm tắt tin nhắn trên lá thư

/$B$
/
( Kết thúc khuyến khích: Ellen nói với Dick những gì cô ấy đã làm. Dick kinh hoàng khi thấy cô ấy đã làm đúng như những gì Marilyn gửi cho anh ta, và sa thải Tom. Trưởng khoa không nhận ra rằng Ellen đã tạo ra hai lá thư với cùng một thông điệp tóm tắt và gửi cho cô ấy một lá thư khác với lá thư mà Marilyn đã nhìn thấy và chấp thuận. )

Với SHA-2, cuộc tấn công sinh nhật rất khó khăn bởi vì ngay cả với tốc độ lố bịch 1 nghìn tỷ lượt tiêu hóa mỗi giây, sẽ mất hơn 32.000 năm để tính toán tất cả các loại thuốc trừ sâu.

/$2^{80}$
/
Tuy nhiên, với một đám mây 1.000.000 chip làm việc song song, 32.000 năm trở thành 2 tuần.

# 8.8 QUẢN LÝ KHÓA CÔNG CỘNG

Mật mã khóa công khai giúp những người không chia sẻ trước một khóa chung có thể giao tiếp an toàn. Nó cũng giúp các tin nhắn ký có thể thực hiện mà không cần sự tồn tại của bên thứ ba đáng tin cậy. Cuối cùng, tin nhắn đã ký có thể xác minh tính toàn vẹn của các tin nhắn nhận được một cách dễ dàng và an toàn.

Tuy nhiên, có một vấn đề mà chúng ta đã bỏ qua quá nhanh: nếu Alice và Bob không biết nhau, làm thế nào họ có được khóa công khai của nhau để bắt đầu quá trình giao tiếp? Giải pháp hiển nhiên-đặt khóa công khai của bạn trên trang web của bạn-không hiệu quả, vì lý do sau. Giả sử Alice muốn tìm khóa công khai của Bob trên trang web của anh ta. Làm thế nào cô ấy làm được điều đó? Cô ấy bắt đầu bằng cách gõ vào URL của Bob. Trình duyệt của cô ấy sau đó tìm kiếm địa chỉ DNS của trang chủ của Bob và gửi cho nó một yêu cầu GET, như trong Hình 8-25. Thật không may, Trudy chặn được yêu cầu và trả lời với một trang chủ giả, có lẽ là một bản sao của trang chủ của Bob ngoại trừ việc thay thế khóa công khai của Bob bằng khóa công khai của Trudy. Khi Alice chuyển mã tin nhắn đầu tiên của mình bằng một trình đơn, cô ấy sẽ nhận được một tin nhắn từ một người bạn.

/$E_T$
/
Trudy giải mã, đọc, tái mã hóa nó bằng khóa công khai của Bob, và gửi nó cho Bob, người không hề biết rằng Trudy đang đọc các tin nhắn gửi đến của anh ta. Tệ hơn nữa, Trudy có thể sửa đổi các tin nhắn trước khi mã hóa lại chúng cho Bob. Rõ ràng, cần có một số cơ chế để đảm bảo rằng các khóa công khai có thể được trao đổi một cách an toàn.

![](images/4b29860a596d83506f4abda6f7dd6b63421bd78a06075bdf73110cf6a3c1a828.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] -->|1. NHẬN trang chủ của Bob| B["Trudy"]
B -->|2. Trang chủ giả mạo với E_T| A
A -->|3. E_T(Tin nhắn)| B
B -->|4. E_B(Tin nhắn)| C["Bob"]
```
</details>

Hình 8-25. Một cách để Trudy phá vỡ mật mã khóa công khai.

# Chứng chỉ 8.8.1

Là nỗ lực đầu tiên nhằm phân phối khóa công khai một cách an toàn, chúng ta có thể tưởng tượng một Trung tâm phân phối khóa (KDC) có sẵn trực tuyến 24 giờ mỗi ngày để cung cấp khóa công khai theo yêu cầu. Một trong nhiều vấn đề với giải pháp này là nó không phải là một giải pháp an toàn.

Và nếu nó sụp đổ, an ninh Internet sẽ đột ngột dừng lại.

Vì những lý do này, mọi người đã phát triển một giải pháp khác, một giải pháp không yêu cầu trung tâm phân phối khóa phải luôn trực tuyến. Trên thực tế, nó không cần phải trực tuyến. Thay vào đó, những gì nó làm là chứng nhận khóa công khai thuộc về mọi người, công ty và các tổ chức khác. Một tổ chức chứng nhận khóa công khai hiện được gọi là CA (Certification Authority).

Ví dụ: giả sử Bob muốn Alice và những người khác mà anh ta không biết có thể giao tiếp với mình một cách an toàn. Anh ta có thể đến CA với khóa công khai cùng với hộ chiếu hoặc bằng lái xe và yêu cầu được chứng nhận. CA sau đó cấp một chứng nhận tương tự như chứng nhận trong Hình 8-26 và ký mã băm SHA-2 bằng khóa riêng của CA. Bob sau đó trả phí cho CA và nhận được một tài liệu chứa chứng nhận và mã băm đã ký của nó (lý tưởng là không được gửi qua các kênh không đáng tin cậy).

<table><tr><td>I hereby certify that the public key 19836A8B03030CF83737E3837837FC3s87092827262643FFA82710382828282A belongs to Robert John Smith 12345 University Avenue Berkeley, CA 94702 Birthday: July 4, 1958 Email: bob@superdupernet.com</td></tr><tr><td>SHA-2 hash of the above certificate signed with the CA&#x27;s private key</td></tr></table>

Hình 8-26. Một chứng chỉ có thể có và hàm băm đã ký của nó.

Công việc cơ bản của một chứng chỉ là gắn một khóa công khai với tên của một người chủ (cá nhân, công ty, v. v.).

Giờ chúng ta sẽ xem lại tình huống trong Hình 8-25. Khi Trudy chặn được yêu cầu của Alice về trang chủ của Bob, cô ấy có thể làm gì? Cô ấy có thể đặt chứng nhận và khối chữ ký của mình lên trang giả, nhưng khi Alice đọc nội dung của chứng nhận, cô ấy sẽ ngay lập tức nhận ra mình không nói chuyện với Bob vì tên của Bob không có trong đó. Trudy có thể sửa đổi trang chủ của Bob ngay lập tức, thay thế khóa công khai của Bob bằng khóa công khai của cô ấy. Tuy nhiên, khi Alice chạy thuật toán SHA-2 trên chứng nhận, cô ấy sẽ nhận được một mã băm không phù hợp với mã băm cô ấy nhận được khi cô ấy áp dụng khóa công khai nổi tiếng của CA cho khối chữ ký. Vì Trudy không có khóa riêng của CA, cô ấy không có cách nào tạo ra khối chữ ký chứa mã băm của trang web đã sửa đổi với khóa công khai của cô ấy trên đó. Bằng cách này, Alice có thể chắc chắn rằng cô ấy có khóa công khai của Bob chứ không phải của Trudy hoặc của ai khác.

Và như chúng tôi đã hứa, kế hoạch này không yêu cầu CA phải trực tuyến để xác minh, do đó loại bỏ một nút cổ chai tiềm năng.

Trong khi chức năng tiêu chuẩn của chứng nhận là ràng buộc khóa công khai với mục chính, chứng nhận cũng có thể được dùng để ràng buộc khóa công khai với thuộc tính. Ví dụ, một chứng nhận có thể nói: "Khóa công khai này thuộc về ai đó trên 18 tuổi." Nó có thể được dùng để chứng minh rằng chủ sở hữu khóa riêng không phải là trẻ vị thành niên và do đó được phép truy cập tài liệu không thích hợp cho trẻ em, v. v., nhưng không tiết lộ danh tính của chủ sở hữu. Thông thường, người giữ chứng nhận sẽ gửi nó đến trang web, mục chính, hoặc tiến trình quan tâm đến độ tuổi. Trang web, mục chính, hoặc tiến trình đó sẽ tạo một số ngẫu nhiên và mã hoá nó với khóa công khai trong chứng nhận. Nếu chủ sở hữu có khả năng giải mã nó và gửi lại, đó sẽ là bằng chứng rằng chủ sở hữu thực sự có thuộc tính được nêu trong chứng nhận. Ngoài ra, số ngẫu nhiên có thể được dùng để tạo khóa phiên cho cuộc hội thoại tiếp theo.

Một ví dụ khác về một chứng nhận có thể chứa một thuộc tính trong một hệ thống phân tán hướng đối tượng. Mỗi đối tượng thường có nhiều phương thức. Chủ sở hữu đối tượng có thể cung cấp cho mỗi khách hàng một chứng nhận cho một sơ đồ bit, trong đó các phương thức khách hàng được phép gọi và ràng buộc sơ đồ bit với khóa công khai bằng chứng nhận đã được ký. Một lần nữa, nếu người sở hữu chứng nhận có thể chứng minh quyền sở hữu khóa riêng tương ứng, anh ta sẽ được phép thực hiện các phương thức trong sơ đồ bit. Cách tiếp cận này có thuộc tính mà không cần biết danh tính của chủ sở hữu, một thuộc tính hữu ích trong các tình huống mà sự riêng tư là quan trọng.

# 8.8.2 X.509

Nếu tất cả những ai muốn có thứ gì đó được ký kết đều đến CA với một loại chứng chỉ khác, việc quản lý tất cả các định dạng khác nhau sẽ sớm trở thành vấn đề. Để giải quyết vấn đề này, một tiêu chuẩn cho các chứng chỉ đã được Liên minh Viễn thông Quốc tế (ITU) đưa ra và phê chuẩn. Tiêu chuẩn này có tên X.509 và được sử dụng rộng rãi trên Internet. Nó đã trải qua ba phiên bản kể từ khi được tiêu chuẩn hóa lần đầu tiên vào năm 1988. Chúng ta sẽ thảo luận về phiên bản

X.509 đã bị ảnh hưởng nặng nề bởi thế giới OSI, mượn một số tính năng tồi tệ nhất của nó (ví dụ: đặt tên và mã hoá). đáng ngạc nhiên, IETF đã đi cùng với X.509, mặc dù trong gần như mọi lĩnh vực khác, từ địa chỉ máy tính đến giao thức vận chuyển đến định dạng email, IETF thường bỏ qua OSI và cố gắng làm đúng. Phiên bản IETF của X.509 được mô tả trong RFC 5280.

Cốt lõi của nó, X.509 là một cách mô tả chứng nhận. Các trường chính trong một chứng nhận được liệt kê trong Hình 8-27. Mô tả ở đó sẽ cung cấp một ý tưởng chung về chức năng của các trường. Để biết thêm thông tin, vui lòng tham khảo bản tiêu chuẩn hoặc RFC 2459.

Ví dụ, nếu Bob làm việc trong bộ phận cho vay của Ngân hàng tiền tệ, địa chỉ X. 500 của anh ta có thể là

$$/ C = U S / O = M o n e y B a n k / O U = L o a n / C N = B o b /$$

<table><tr><td>Field</td><td>Meaning</td></tr><tr><td>Version</td><td>Which version of X.509</td></tr><tr><td>Serial number</td><td>This number plus the CA’s name uniquely identifies the certificate</td></tr><tr><td>Signature algorithm</td><td>The algorithm used to sign the certificate</td></tr><tr><td>Issuer</td><td>X.500 name of the CA</td></tr><tr><td>Validity period</td><td>The starting and ending times of the validity period</td></tr><tr><td>Subject name</td><td>The entity whose key is being certified</td></tr><tr><td>Public key</td><td>The subject’s public key and the ID of the algorithm using it</td></tr><tr><td>Issuer ID</td><td>An optional ID uniquely identifying the certificate’s issuer</td></tr><tr><td>Subject ID</td><td>An optional ID uniquely identifying the certificate’s subject</td></tr><tr><td>Extensions</td><td>Many extensions have been defined</td></tr><tr><td>Signature</td><td>The certificate’s signature (signed by the CA’s private key)</td></tr></table>

Hình 8-27. Các trường cơ bản của chứng chỉ X.509.

ở đâu

/$C$
/
là dành cho đất nước,

/$O$
/
dành cho tổ chức,

/$OU$
/
dành cho đơn vị tổ chức và

/$CN$
/
là cho tên thông thường. CA và các thực thể khác được đặt tên theo cách tương tự. Một vấn đề đáng kể với tên X.500 là nếu Alice đang cố gắng liên hệ với bob@moneybank.com và được cấp chứng chỉ có tên X.500, có thể cô ấy không rõ chứng chỉ đó đề cập đến Bob mà cô ấy muốn. May mắn thay, bắt đầu với phiên bản 3, tên DNS hiện được cho phép thay vì tên X.500, vì vậy vấn đề này cuối cùng có thể biến mất.

Chứng nhận được mã hoá bằng cách sử dụng OSI ASN.1 (Nguyên tắc trừu tượng 1), giống như một cấu trúc trong C, ngoại trừ với một ký hiệu cực kỳ đặc biệt và chi tiết.Thông tin thêm về X. 509 được đưa ra bởi Ford và Baum (2000).

# 8.8.3 Cơ sở hạ tầng khóa công khai

Rõ ràng, việc chỉ có một CA duy nhất để cấp tất cả các chứng chỉ trên thế giới sẽ không hiệu quả. Nó sẽ sụp đổ dưới sức nặng và cũng là điểm trung tâm của sự thất bại. Một giải pháp khả thi có thể là có nhiều CA, tất cả đều được điều hành bởi cùng một tổ chức và đều sử dụng cùng một khóa bí mật để ký chứng chỉ. Mặc dù giải pháp này sẽ giải quyết được vấn đề tải trọng và thất bại, nhưng nó lại đưa đến một vấn đề mới: rò rỉ khóa. Nếu có hàng chục máy chủ trên khắp thế giới, tất cả đều giữ khóa bí mật của CA, khả năng khóa bí mật bị đánh cắp hoặc rò rỉ sẽ tăng lên rất nhiều. Vì sự thỏa hiệp của khóa bí mật này sẽ phá hủy cơ sở hạ tầng an ninh điện tử của thế giới, nên việc chỉ có một CA duy nhất là rất rủi ro.

Thêm vào đó, tổ chức nào sẽ điều hành CA? Thật khó để tưởng tượng bất kỳ cơ quan nào có thể được chấp nhận trên toàn thế giới là hợp pháp và đáng tin cậy. Ở một số quốc gia, mọi người sẽ khăng khăng rằng đó là một chính phủ, trong khi ở các quốc gia khác, họ sẽ khăng khăng rằng đó không phải là một chính phủ.

Vì những lý do này, một cách khác để chứng nhận khóa công khai đã phát triển. Nó có tên chung là PKI (Hệ thống cơ sở hạ tầng khóa công khai ). Trong phần này, chúng ta sẽ tóm tắt cách nó hoạt động nói chung, mặc dù đã có nhiều đề xuất, vì vậy các chi tiết có thể sẽ phát triển theo thời gian.

Một PKI có nhiều thành phần, bao gồm người dùng, CA, chứng chỉ và thư mục. PKI cung cấp cách cấu trúc các thành phần này và xác định các tiêu chuẩn cho các tài liệu và giao thức khác nhau. Một dạng PKI đặc biệt đơn giản là một hệ thống phân cấp các CA, như mô tả trong Hình 8-28. Trong ví dụ này, chúng ta đã chỉ ra ba cấp độ, nhưng trên thực tế, có thể có ít hơn hoặc nhiều hơn. CA cấp cao nhất, root, xác nhận các CA cấp hai, mà chúng ta gọi là RA (Regional Authorities-Các Cơ quan Quản lý Khu vực) vì chúng có thể bao gồm một số khu vực địa lý, chẳng hạn như một quốc gia hoặc lục địa. Tuy nhiên, thuật ngữ này không phải là tiêu chuẩn; trên thực tế, không có thuật ngữ nào là tiêu chuẩn cho các cấp độ khác nhau của cây. Những người này, đến lượt họ, xác nhận các CA thực sự, cấp chứng chỉ X.509 cho các tổ chức và cá nhân. Khi root cho phép một RA mới, nó tạo ra một chứng chỉ X.509 nói rằng nó đã chấp thuận RA, bao gồm khóa công khai của RA mới, ký vào đó và trao nó cho RA. Tương tự, khi RA chấp thuận một CA mới, nó tạo và ký một chứng chỉ nói rằng nó chấp thuận và chứa khóa công khai của CA.

![](images/37fe16962a0a49abdd444911f31f99bffaa7c7907f094a51851fabfefc6ae340.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Gốc"] --> B["RA 1"]
A --> C["RA 2"]
B --> D["CA 1"]
B --> E["CA 2"]
B --> F["CA 3"]
C --> G["CA 4"]
C --> H["CA 5"]
C --> I["Chữ ký của RA 2"]
C - -> J ["RA 2 đã được phê duyệt. Khoá công khai của nó là 47383AE349..."]
C --> K["Chữ ký của Root"]
G - -> L ["CA 5 được chấp thuận. Khoá công khai của nó là 6384AF863B..."]
H --> M["Chữ ký của RA 2"]
I --> N["Chữ ký của RA 2"]
```
</details>

Hình 8-28. (a) Một PKI phân cấp. (b) Một chuỗi các chứng chỉ.

PKI của chúng tôi hoạt động như thế này. Giả sử Alice cần khóa công khai của Bob để giao tiếp với anh ta, vì vậy cô tìm kiếm và tìm thấy một chứng chỉ chứa nó, được ký bởi CA 5. Nhưng Alice chưa bao giờ nghe nói đến CA 5. Tất cả những gì cô biết, CA 5 có thể là con gái 10 tuổi của Bob. Cô có thể đến CA 5 và nói: "Chứng minh tính hợp pháp của bạn." CA 5 sẽ trả lời bằng chứng chỉ nhận được từ RA 2, chứa khóa công khai của

Trừ khi RA 2 là con trai 12 tuổi của Bob. Vì vậy, bước tiếp theo là cho cô ấy yêu cầu RA 2 để chứng minh nó là hợp pháp. Đáp ứng cho cô ấy là một chứng nhận được ký bởi root và chứa khóa công khai của RA 2. Bây giờ Alice chắc chắn rằng cô ấy có khóa công khai của Bob.

Nhưng làm thế nào Alice tìm được khóa công khai của root? Phép thuật. Nó giả định rằng mọi người đều biết khóa công khai của root. Ví dụ, trình duyệt của cô ấy có thể đã được xuất xưởng với khóa công khai của root được tích hợp sẵn.

Bob là một người bạn và không muốn gây phiền toái cho Alice. Anh biết rằng Alice sẽ phải kiểm tra CA 5 và RA 2, vì vậy để tránh cho cô gặp rắc rối, anh thu thập hai chứng chỉ cần thiết và đưa cho cô hai chứng chỉ đó cùng với chìa khóa công khai của mình. Giờ đây, cô có thể sử dụng kiến thức của mình về khóa công khai của root để xác minh chứng chỉ cấp cao nhất và khóa công khai chứa trong đó để xác minh chứng chỉ thứ hai. Alice không cần liên hệ với bất kỳ ai để thực hiện việc xác minh. Bởi vì tất cả các chứng chỉ đều đã được ký, cô có thể dễ dàng phát hiện bất kỳ nỗ lực nào nhằm làm xáo trộn nội dung của chúng. Một chuỗi chứng chỉ quay trở lại gốc như thế này đôi khi được gọi là chuỗi niềm tin hoặc đường dẫn chứng chỉ. Kỹ thuật này được sử dụng rộng rãi trong thực tế.

Tất nhiên, chúng ta vẫn còn vấn đề về việc ai sẽ chạy root. Giải pháp không phải là chỉ có một root, mà là có nhiều root, mỗi root có RA và CA riêng. Trên thực tế, các trình duyệt hiện đại được tải trước các khóa công khai cho hơn 100 root, đôi khi được gọi là neo tin cậy. Bằng cách này, có thể tránh được việc chỉ có một cơ quan tin cậy trên toàn thế giới.

Nhưng giờ đây có một vấn đề là làm thế nào nhà cung cấp trình duyệt quyết định các neo tín thác có mục đích nào đáng tin cậy và cái nào là nhếch nhác. Tất cả đều phụ thuộc vào việc người dùng tin tưởng nhà cung cấp trình duyệt đưa ra những lựa chọn sáng suốt chứ không chỉ đơn giản là phê duyệt tất cả các neo tín thác sẵn sàng trả phí bao gồm. Hầu hết các trình duyệt cho phép người dùng kiểm tra các khóa root (thường dưới dạng chứng chỉ được ký bởi người chủ) và xóa bỏ bất kỳ thứ gì có vẻ mờ ám. Để biết thêm thông tin về PKI, xem Stapleton và Epstein (2016).

# Thư mục

Một vấn đề khác cho bất kỳ PKI nào là nơi lưu trữ chứng nhận (và chuỗi của chúng trở lại một số neo tin cậy đã biết). Một khả năng là để mỗi người dùng lưu trữ chứng nhận của riêng mình. Mặc dù làm điều này là an toàn (tức là không có cách nào để người dùng làm giả chứng nhận đã ký mà không phát hiện), nó cũng bất tiện. Một cách thay thế đã được đề nghị là sử dụng DNS như một thư mục chứng nhận. Trước khi liên lạc với Bob, Alice có lẽ phải tìm kiếm địa chỉ IP của anh ta bằng DNS, vì vậy tại sao không để DNS trả lại toàn bộ chuỗi chứng nhận của Bob cùng với địa chỉ IP của anh ta?

Một số người nghĩ rằng đây là cách để đi, nhưng những người khác sẽ thích các máy chủ thư mục chuyên dụng có công việc duy nhất là quản lý chứng chỉ X. 509. Các thư mục như vậy có thể cung cấp dịch vụ tra cứu bằng cách sử dụng các thuộc tính của các tên X. 500. Ví dụ, về lý thuyết, một dịch vụ thư mục như vậy có thể trả lời các câu hỏi như "Hãy cho tôi danh sách tất cả những người tên Alice làm việc trong các bộ phận bán hàng ở bất cứ đâu ở Mỹ"

# Thu hồi

Thế giới thực cũng đầy những chứng chỉ, chẳng hạn như hộ chiếu và bằng lái xe. Đôi khi những chứng chỉ này có thể bị thu hồi, ví dụ, bằng lái xe có thể bị thu hồi vì lái xe khi say rượu và các tội phạm lái xe khác. Tương tự

Trong thế giới số, vấn đề thường xảy ra: bên cấp chứng nhận có thể quyết định thu hồi chứng nhận vì cá nhân hoặc tổ chức nắm giữ chứng nhận đã lạm dụng nó theo cách nào đó. Chứng nhận cũng có thể bị thu hồi nếu khóa bí mật của chủ thể bị lộ hoặc tệ hơn, khóa bí mật của CA bị xâm phạm. Do đó, PKI cần phải giải quyết vấn đề thu hồi. Khả năng thu hồi làm phức tạp vấn đề.

Bước đầu tiên theo hướng này là yêu cầu mỗi CA định kỳ cấp một CRL (Danh sách thu hồi chứng nhận) ghi số thứ tự của mọi chứng nhận đã bị thu hồi. Vì chứng nhận có thời hạn sử dụng, CRL chỉ cần chứa số thứ tự của chứng nhận còn chưa hết hạn. Khi đã hết hạn, chứng nhận tự động không hợp lệ, vì thế không cần phân biệt giữa chứng nhận đã bị định thời hạn và chứng nhận đã bị thu hồi thật. Trong cả hai trường hợp, chúng không thể được dùng nữa.

Tiếc là việc giới thiệu CRL có nghĩa là người dùng sắp sử dụng chứng nhận phải có CRL để xem chứng nhận đã bị thu hồi chưa. Nếu nó đã bị, không nên dùng nó. Tuy nhiên, ngay cả nếu chứng nhận không nằm trong danh sách, nó có thể đã bị thu hồi ngay sau khi danh sách được công bố. Vì thế, cách duy nhất để chắc chắn là hỏi CA. Và trong lần sử dụng tiếp theo của cùng chứng nhận, cần hỏi lại CA, vì chứng nhận có thể đã bị thu hồi vài giây trước.

Một rắc rối khác là một chứng chỉ bị thu hồi có thể được phục hồi, ví dụ, nếu nó bị thu hồi vì không trả một số khoản phí đã được trả.Đã phải đối phó với việc thu hồi (và có thể phục hồi) loại bỏ một trong những đặc tính tốt nhất của chứng chỉ, cụ thể là chúng có thể được sử dụng mà không cần liên hệ với CA.

CRL nên được cất giữ ở đâu? Một nơi thích hợp sẽ là nơi mà chứng nhận được cất giữ. Một chiến lược là để cho CA chủ động đẩy ra CRL định kỳ, và để cho thư mục xử lý chúng, bằng cách đơn giản gỡ bỏ chứng nhận đã bị thu hồi. Nếu thư mục không được dùng để cất giữ chứng nhận, CRL có thể được lưu tạm thời tại nhiều nơi khác nhau trong mạng. Vì CRL là một tài liệu đã ký, nếu nó bị thay đổi, sự thay đổi đó có thể được phát hiện dễ dàng.

Nếu chứng nhận có thời hạn sử dụng dài, CRL cũng sẽ dài. Lấy thí dụ, nếu thẻ tín dụng có hiệu lực 5 năm, số lần thu hồi còn lại sẽ dài hơn nhiều so với nếu thẻ mới được phát hành 3 tháng một lần. Một cách tiêu chuẩn để xử lý CRL dài là phát hành một danh sách chủ không thường xuyên, nhưng phát hành cập nhật cho nó thường xuyên hơn. Làm vậy giảm băng thông cần thiết để phân phối CRL.

# 8.9 GIAO THỨC XÁC THỰC

Xác thực là kỹ thuật mà một tiến trình sử dụng để xác minh đối tác giao tiếp của nó là người mà nó đáng lẽ phải là chứ không phải kẻ mạo danh. Xác minh danh tính của một tiến trình từ xa khi đối mặt với kẻ xâm nhập độc hại, tích cực là một việc khó khăn đáng kinh ngạc và đòi hỏi những giao thức phức tạp dựa trên mật mã học. Trong phần này, chúng tôi sẽ giới thiệu một số phương pháp xác thực mà chúng tôi đã áp dụng để xác thực một tiến trình từ xa.

sẽ nghiên cứu một số giao thức xác thực được sử dụng trên các mạng máy tính không an toàn.

Một số người nhầm lẫn xác thực với xác thực. Xác thực liên quan đến câu hỏi liệu bạn có thực sự giao tiếp với một quy trình cụ thể hay không. Xác thực liên quan đến những gì quy trình đó được phép làm.Ví dụ: giả sử một quy trình khách liên hệ với máy chủ tệp và nói: "Tôi là quy trình của Mirte và tôi muốn xoá sách dạy nấu ăn tệp. cũ." Từ quan điểm của máy chủ tệp, hai câu hỏi phải được trả lời:

1. Đây có thực sự là quy trình của Mirte (xác thực) không?   
2. Mirte có được phép xóa cookbook.old (ủy quyền) không?

Chỉ sau khi cả hai câu hỏi này đã được trả lời rõ ràng trong câu khẳng định, hành động được yêu cầu mới có thể diễn ra. Câu hỏi đầu tiên thực sự là câu hỏi then chốt. Một khi máy chủ biết nó đang nói chuyện với ai, việc kiểm tra xác thực chỉ là tìm kiếm các mục trong bảng hoặc cơ sở dữ liệu cục bộ. Vì lý do này, chúng ta sẽ tập trung vào xác thực trong phần này.

Mô hình chung mà về cơ bản tất cả các giao thức xác thực sử dụng là điều này. Alice bắt đầu bằng cách gửi một tin nhắn hoặc Bob hoặc một KDC đáng tin cậy, được mong đợi là trung thực. Một số trao đổi tin nhắn khác theo các hướng khác nhau. Khi những tin nhắn này đang được gửi, Trudy có thể chặn, sửa đổi hoặc phát lại chúng để lừa Alice và Bob hoặc chỉ để làm hỏng công việc.

Tuy nhiên, khi giao thức đã hoàn thành, Alice chắc chắn rằng cô ấy đang nói chuyện với Bob và Bob chắc chắn rằng anh ta đang nói chuyện với Alice. Hơn nữa, trong hầu hết các giao thức, hai người trong số họ cũng sẽ thiết lập một khóa phiên bí mật để sử dụng trong cuộc trò chuyện sắp tới. Trong thực tế, vì lý do hiệu suất, tất cả lưu lượng dữ liệu được mã hoá bằng mật mã khoá đối xứng (thường là AES), mặc dù mật mã khoá công cộng được sử dụng rộng rãi cho chính các giao thức xác thực và để thiết lập khoá phiên.

Mục đích của việc dùng một khóa phiên chạy mới, được chọn ngẫu nhiên cho mỗi kết nối mới, là giảm thiểu lưu lượng được gửi bằng khóa bí mật hay khóa chung của người dùng, giảm số lượng văn bản mật mã mà kẻ xâm nhập có thể lấy, và giảm thiểu thiệt hại nếu tiến trình bị sập và việc đổ lõi (in ra bộ nhớ sau khi bị sập) rơi vào tay không đúng người. Hi vọng rằng, khóa duy nhất hiện thời sẽ là khóa phiên chạy. Mọi khóa vĩnh cửu nên được đánh số không cẩn thận sau khi thiết lập phiên chạy.

# 8.9.1 Xác thực dựa trên Khóa bí mật chung

Với giao thức xác thực đầu tiên, chúng ta sẽ giả sử rằng Alice và Bob đã chia sẻ một khoá bí mật,

/$K_{AB}$
/
. Khóa dùng chung này có thể được thỏa thuận qua điện thoại hoặc trực tiếp, nhưng trong mọi trường hợp không phải trên mạng (không an toàn).

Giao thức này dựa trên một nguyên tắc được tìm thấy trong nhiều giao thức xác thực: một bên gửi một số ngẫu nhiên cho bên kia, sau đó bên kia biến đổi nó theo một cách đặc biệt và trả về kết quả.Các giao thức như vậy được gọi là giao thức phản hồi-thách thức. Trong giao thức xác thực này và các giao thức xác thực tiếp theo, ký hiệu sau sẽ được sử dụng:



/$A, B$
/
là danh tính của Alice và Bob.



/$R_{i}$
/
's là những thử thách, trong đó

/$i$
/
xác định người thách đấu.



/$K_{i}$
/
's là chìa khóa, trong đó

/$i$
/
cho biết chủ sở hữu.



/$K_{S}$
/
là khóa phiên.

Trình tự tin nhắn cho giao thức xác thực khóa chia sẻ đầu tiên của chúng ta được minh họa trong Hình 8-29. Trong tin nhắn 1, Alice gửi danh tính của cô ấy, A, cho Bob theo cách mà Bob hiểu. Tất nhiên, Bob không có cách nào biết tin nhắn này đến từ Alice hay Trudy, vì vậy anh ta chọn một thách thức, một số ngẫu nhiên lớn, và Bob sẽ nhận được một tin nhắn.

/$R_{B}$
/
Alice sau đó mã hoá tin nhắn bằng chìa khoá cô ấy chia sẻ với Bob và gửi bản mã, và gửi nó cho Bob.

/$K_{AB}(R_{B})$
/
Khi Bob nhìn thấy tin nhắn này, anh ta ngay lập tức biết rằng nó đến từ Alice bởi vì Trudy không biết

/$K_{AB}$
/
và do đó không thể tạo ra nó. Hơn nữa, kể từ khi

/$R_{B}$
/
được chọn ngẫu nhiên từ một không gian lớn (giả sử, số ngẫu nhiên 128 bit), rất khó để Trudy sẽ thấy

/$R_{B}$
/
Và phản ứng của nó trong một buổi trị liệu trước đó. Cũng không chắc là cô có thể đoán ra phản ứng chính xác đối với bất kỳ thách thức nào.

![](images/517061a8d1e7fe3c73ffaec9e703f9b8f910e7a5854c8ba153205c25e73e74ee.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Alice -->|1| Bob
Alice -->|2| Bob
Alice -->|3| Bob
Alice -->|4| Bob
Alice -->|5| Bob
Bob -->|1| Alice
Bob -->|2| Alice
Bob -->|3| Alice
Bob -->|4| Alice
Bob --|5| Alice
Alice -->|1| Bob
Alice -->|2| Bob
Alice -->|3| Bob
Alice -->|4| Bob
Alice -->|5| Bob
```
</details>

Hình 8-29. Xác thực hai chiều bằng giao thức phản hồi thử thách.

Tại thời điểm này, Bob chắc chắn rằng anh ta đang nói chuyện với Alice, nhưng Alice không chắc chắn về bất cứ điều gì. Tất cả Alice biết, Trudy có thể đã chặn tin nhắn 1 và gửi lại

/$R_{B}$
/
" Có lẽ Bob đã chết tối qua. Để tìm hiểu xem cô ta đang nói chuyện với ai, Alice chọn một con số ngẫu nhiên, rồi hỏi: '

/$R_{A}$
/
Khi Bob trả lời với

/$K_{AB}(R_{A})$
/
Alice biết cô ấy đang nói chuyện với Bob. nếu họ muốn thiết lập khóa phiên ngay bây giờ, Alice có thể chọn một,

/$K_{S}$
/
, và gửi nó cho Bob được mã hóa bằng

/$K_{AB}$
/
.

Giao thức của Hình 8-29 chứa năm thông điệp. Hãy xem chúng ta có thể thông minh và loại bỏ một số thông điệp đó không. Một cách tiếp cận được minh họa trong Hình 8-30. Dưới đây là một số thông điệp được loại bỏ.

Alice bắt đầu giao thức phản hồi-thách thức thay vì chờ Bob làm điều đó. Tương tự, trong khi anh ta đang phản hồi thách thức của Alice, Bob gửi thách thức của mình. Toàn bộ giao thức có thể được giảm xuống còn ba tin nhắn thay vì năm.

![](images/6b43a841f7107fa7c23d810305d6ec53573702a952548c50ec5ba84c9da1da3b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Alice -->|1| Bob
Bob -->|2| Alice1["Alice"]
Alice1 --|3| Bob1["K_AB(R_B)"]
Bob1 --|2| Alice2["R_B, K_AB(R_A)"]
Alice2 -->|1| Bob2["A, R_A"]
Bob2 --> Bob3["Bob"]
```
</details>

Hình 8-30. Giao thức xác thực hai chiều rút gọn.

Giao thức mới này có phải là một cải tiến so với giao thức ban đầu? Theo một nghĩa nào đó, nó ngắn hơn. Không may là nó cũng sai. Trong một số trường hợp nhất định, Trudy có thể đánh bại giao thức này bằng cách sử dụng một đòn tấn công phản hồi. Cụ thể, Trudy có thể phá vỡ giao thức nếu có thể mở nhiều phiên với Bob cùng một lúc. Tình huống này sẽ đúng, ví dụ, nếu Bob là một ngân hàng và sẵn sàng chấp nhận nhiều kết nối đồng thời từ các máy rút tiền tự động cùng một lúc.

Sự phản chiếu của Trudy được thể hiện trong Hình 8-31. Nó bắt đầu bằng việc Trudy tuyên bố cô là Alice và gửi

/$R_{T}$
/
. Bob trả lời, như thường lệ, bằng thử thách của riêng mình,

/$R_{B}$
/
" Tôi không biết. " '

/$K_{AB}(R_B)$
/
.

![](images/55927fef1f1efe2da6b8e113a65b33edd3efb3c626578612c3e7d10e9a8d188d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Trudy --> 1["1: A, R_T"]
Trudy --> 2["2: R_B, K_AB(R_T)"]
Trudy --> 3["3: A, R_B"]
Trudy --> 4["4: R_B2, K_AB(R_B)"]
Trudy --> 5["5: K_AB(R_B)"]
Bob --> First_Session1["Phiên đầu tiên"]
Bob --> Second_Session2["Phiên thứ hai"]
Bob --> First_Sessionn1["Phiên đầu tiên"]
```
</details>

Hình 8-31. Cuộc tấn công phản ánh.

Cô có thể mở một phiên thứ hai với tin nhắn 3, cung cấp

/$R_{B}$
/
Bob bình tĩnh mã hóa nó và gửi lại

/$K_{AB}(R_{B})$
/
Bob tin rằng Trudy chính là Alice, vì vậy anh ta đã bỏ qua phần " thông tin " trong tin nhắn 4. Chúng tôi đã tô đậm các tin nhắn trong phiên họp thứ hai để chúng nổi bật hơn. Giờ đây Trudy đã có thông tin còn thiếu, vì vậy cô ấy có thể hoàn thành phiên họp đầu tiên và hủy bỏ phiên họp thứ hai. Bob tin rằng Trudy chính là Alice, vì vậy anh ta đã hủy bỏ phiên họp thứ nhất.

Khi cô hỏi số dư tài khoản ngân hàng của mình, anh ta đưa cho cô không chút thắc mắc. Rồi khi cô yêu cầu anh ta chuyển tất cả vào một tài khoản ngân hàng bí mật ở Thụy Sĩ, anh ta làm như vậy không một chút do dự.

Bài học của câu chuyện này là:

Thiết kế một giao thức xác thực chính xác khó hơn nhiều so với vẻ ngoài.

Bốn quy tắc chung sau đây thường giúp nhà thiết kế tránh những cạm bẫy phổ biến:

1. Yêu cầu người khởi xướng chứng minh mình là ai trước khi người đáp ứng phải chứng minh. Điều này sẽ tránh được việc Bob tiết lộ thông tin có giá trị trước khi Trudy phải đưa ra bất kỳ bằng chứng nào về việc cô ấy là ai.
2. Yêu cầu người khởi tạo và người đáp ứng sử dụng các khóa khác nhau để chứng minh, kể cả khi điều này có nghĩa là có hai khóa chung, nhưng phải đảm bảo không có sự nhầm lẫn giữa hai khóa đó.

/$K_{AB}$
/
và

/$K'_{AB}$
/
.   
3. Yêu cầu người khởi động và người đáp ứng rút ra các câu thách thức từ các bộ khác nhau. Ví dụ: người khởi động phải sử dụng số chẵn, người đáp ứng phải sử dụng số lẻ.
4. Thiết lập giao thức chống lại các cuộc tấn công liên quan đến phiên song song thứ hai, trong đó thông tin thu được trong một phiên được sử dụng trong một phiên khác.

Nếu một trong những quy tắc này bị vi phạm, giao thức có thể bị phá vỡ. Ở đây, cả bốn quy tắc đều bị vi phạm, với hậu quả tai hại.

Giờ chúng ta hãy xem xét kỹ hơn Hình 8-29. Chắc chắn rằng giao thức đó không bị tấn công phản chiếu? Có thể. Điều này khá tinh tế. Trudy đã có thể đánh bại giao thức của chúng ta bằng cách sử dụng một cuộc tấn công phản chiếu bởi vì có thể mở phiên thứ hai với Bob và lừa anh ta trả lời các câu hỏi của chính mình. Điều gì sẽ xảy ra nếu Alice là một máy tính đa năng và chấp nhận nhiều phiên, thay vì một người làm việc trong máy tính? Hãy xem Trudy có thể làm gì.

Để xem cách thức tấn công của Trudy hoạt động, hãy xem Hình 8-32. Alice bắt đầu bằng cách công bố danh tính của mình trong tin nhắn 1. Trudy chặn tin nhắn này và bắt đầu phiên làm việc của riêng mình bằng tin nhắn 2, tuyên bố là Bob. Một lần nữa chúng tôi đã tô mờ các tin nhắn phiên 2. Alice trả lời tin nhắn 2 bằng cách nói trong tin nhắn 3: "Bạn tuyên bố là Bob? Chứng minh đi." Tại thời điểm này, Trudy bị mắc kẹt vì cô không thể chứng minh mình là Bob.

Trudy làm gì bây giờ? Cô ấy quay lại buổi trị liệu đầu tiên, nơi đến lượt cô gửi một thách thức, và gửi

/$R_A$
/
Cô nhận được tin nhắn 3. Alice vui lòng trả lời tin nhắn 5, do đó cung cấp cho Trudy thông tin cô cần gửi trong tin nhắn 6 trong phiên 2. Tại thời điểm này, Trudy về cơ bản là không có gì vì cô đã đáp ứng thành công thách thức của Alice trong phiên 2. Bây giờ cô có thể hủy bỏ phiên 1, gửi qua bất kỳ số cũ nào cho phần còn lại của phiên 2, và cô sẽ có một phiên xác thực với Alice trong phiên 2.

Nhưng Trudy là một người cầu toàn, và cô ấy thực sự muốn thể hiện kỹ năng đáng kể của mình. Thay vì gửi bất kỳ số cũ nào qua để hoàn thành phiên 2, cô ấy chờ đợi

![](images/c466420ba43ce1a94fbdce87db48f7b1d7bad795609f507c9a33d070e688f5e6.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Alice"] -->|1| B["A"]
A -->|2| C["B"]
A -->|3| D["R_A"]
A -->|4| E["R_A"]
A -->|5| F["K_AB (R_A)"]
A -->|6| G["K_AB (R_A)"]
A -->|7| H["R_A2"]
A -->|8| Tôi["R_A2"]
A -->|9| J["K_AB (R_A2)"]
A -->|10| K["K_AB (R_A2)"]
B --> L["Trudy"]
C --> L
D --> L
E --> L
F --> L
G --> L
H --> L
Tôi --> L
J --> L
K --> L
L --> M["Phiên đầu tiên"]
L --> N["Phiên thứ hai"]
L --> O["Phiên đầu tiên"]
L --> P["Phiên thứ hai"]
L --> Q["Phiên đầu tiên"]
```
</details>

Hình 8-32. Một cuộc tấn công phản ánh giao thức của Hình 8-29.

Tất nhiên, Trudy không biết làm thế nào để phản ứng, vì vậy cô ấy sử dụng phản xạ tấn công một lần nữa, gửi lại

/$R_{A2}$
/
as tin nhắn 8. Alice mã hóa một cách thuận tiện

/$R_{A2}$
/
Trong tin nhắn 9, Trudy chuyển sang phiên 1 và gửi cho Alice số điện thoại cô muốn trong tin nhắn 10, sao chép một cách thuận tiện từ số mà Alice đã gửi trong tin nhắn 9. Lúc này, Trudy đã có hai phiên họp được xác thực hoàn toàn với Alice.

Cuộc tấn công này có kết quả hơi khác so với cuộc tấn công vào giao thức ba thông điệp mà chúng ta đã thấy trong Hình 8-31. Lần này, Trudy có hai kết nối xác thực với Alice. Trong ví dụ trước, cô có một kết nối xác thực với Bob. Ở đây, nếu chúng ta áp dụng tất cả các quy tắc giao thức xác thực chung đã thảo luận trước đó, cuộc tấn công này có thể đã bị dừng lại. Để tìm hiểu chi tiết về các loại tấn công này và cách ngăn chặn chúng, hãy xem Bird et al. (1993

Giao thức xác thực mới được hiển thị trong Hình 8-33 (Bird et al. , 1993 ). Nó dùng một HMAC (Hashed Message Authentication Code-Mã xác thực tin nhắn đã băm) để đảm bảo tính toàn vẹn và xác thực của tin nhắn. Một HMAC đơn giản nhưng mạnh mẽ bao gồm một băm trên tin nhắn cộng với khóa được chia sẻ. Bằng cách gửi HMAC cùng với phần còn lại của tin nhắn, không kẻ tấn công nào có thể thay đổi hay giả mạo tin nhắn: thay đổi bit nào cũng dẫn đến

Alice bắt đầu bằng cách gửi cho Bob một số ngẫu nhiên,

/$R_{A}$
/
Những con số ngẫu nhiên chỉ được sử dụng một lần trong các giao thức bảo mật như thế này được gọi là nonces, ít nhiều là sự rút gọn của "số được sử dụng một lần." Bob trả lời bằng cách chọn nonce của riêng mình, và sau đó, anh ta sẽ chọn "số được sử dụng một lần."

/$R_{B}$
/
HMAC được tạo ra bằng cách xây dựng một cấu trúc dữ liệu bao gồm nonce của Alice, nonce của Bob, danh tính của họ, và chìa khoá bí mật được chia sẻ, và một hệ thống dữ liệu.

/$K_{AB}$
/
. Cấu trúc dữ liệu này sau đó được băm vào HMAC, ví dụ, sử dụng SHA-2. Khi Alice nhận được tin nhắn 2, bây giờ cô ấy đã có

/$R_{A}$
/
(mà cô ấy tự chọn),

/$R_{B}$
/
Đến dưới dạng văn bản thuần tuý, hai danh tính, và chìa khoá bí mật,

/$K_{AB}$
/
Nếu nó phù hợp với HMAC trong tin nhắn, cô ấy biết mình đang nói chuyện với Bob vì Trudy không biết

/$K_{AB}$
/
Alice đáp lại Bob bằng một HMAC chỉ chứa hai nonces.

![](images/a3dd5392925d2dcf5c835e0479d6eda7dfa3852b2c1ea141f3c42d8216aa9efb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] --|1| B["Bob"]
A -->|2| C["R_B, HMAC(R_A, R_B, A, B, K_AB)"]
A -->|3| D["HMAC(R_A, R_B, K_AB)"]
C --> B
D --> B
```
</details>

Hình 8-33. Xác thực bằng HMAC.

Trudy có thể phá vỡ giao thức này bằng cách nào đó không? Không, bởi vì cô ấy không thể ép buộc một trong hai bên mã hóa hoặc băm một giá trị mà cô ấy lựa chọn, như đã xảy ra trong Fig. 8-31 và Fig. 8-32. Cả hai HMAC bao gồm các giá trị được chọn bởi bên gửi, một cái gì đó mà Trudy không thể kiểm soát.

Sử dụng HMAC không phải là cách duy nhất để sử dụng ý tưởng này.Một sơ đồ thay thế thường được sử dụng thay vì tính toán HMAC qua một loạt các mục là mã hoá các mục theo trình tự bằng cách sử dụng xâu chuỗi khối mật mã.

# 8.9.2 Thiết lập một khóa được chia sẻ: Trao đổi khóa Diffie-Hellman

Cho đến nay, chúng ta đã giả định rằng Alice và Bob có chung một mã khóa bí mật. Giả sử họ không có mã khóa bí mật (vì cho đến nay vẫn chưa có PKI nào được chấp nhận rộng rãi để ký và phân phát chứng chỉ).

Giao thức cho phép người lạ thiết lập một khóa bí mật chung được gọi là trao đổi khóa Diffie-Hellman (Diffie và Hellman, 1976) và hoạt động như sau. Alice và Bob phải đồng ý về hai số lớn, n và g, trong đó n là một số nguyên tố, và g là một số nguyên tố.

/$(n - 1)/2$
/
là một số nguyên tố, và một số điều kiện áp dụng cho g. Những con số này có thể được công khai, vì vậy một trong hai có thể chỉ cần chọn n và g và nói với người kia công khai. Bây giờ Alice chọn một số lớn (giả sử, 1024 bit ), x, và giữ bí mật nó. Tương tự, Bob chọn một số bí mật lớn, y.

Alice bắt đầu giao thức trao đổi khóa bằng cách gửi cho Bob một tin nhắn (văn bản đơn giản) có chứa

/$(n, g, g^{x} \mod n)$
/
Bob trả lời bằng cách gửi cho Alice một thông điệp có chứa

/$g^{y} \mod n$
/
Bây giờ Alice sẽ đưa ra con số mà Bob đã gửi cho cô ấy để có được

/$(g^{y} \mod n)^{x} \mod n$
/
. Bob thực hiện thao tác tương tự để có được

/$(g^{x} \mod n)^{y} \mod n$
/
. Theo các định luật số học mô đun, cả hai phép tính đều cho kết quả

/$g^{xy} \mod n$
/
Lạ chưa kìa, như thể có phép màu, Alice và Bob đột nhiên chia sẻ một chìa khoá bí mật,

/$g^{xy} \mod n$
/
.

![](images/ca7e7ff1bb0cd583b7da9bbb38a8d445af52a575772d3e55e8ac780e43b6a378.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A ["Bộ chọn Alice x"] -->|1 n, g, gx mod n| B ["Bộ chọn Bob y"]
A -->|2 gy mod n| B
A -->|Alice tính (gy mod n) x mod n = gxy mod n| B
B -->|Bob tính (gx mod n) y mod n = gxy mod n| A
```
</details>

Hình 8-34. Trao đổi khóa Diffie-Hellman.

Trudy, tất nhiên, đã nhìn thấy cả hai thông điệp. Cô biết g và n từ thông điệp 1. Nếu cô có thể tính x và y, cô có thể tìm ra khóa bí mật. Vấn đề là, chỉ cho

/$g^{x} \mod n$
/
, cô không thể tìm thấy x. Không có thuật toán thực tế để tính toán logarit rời rạc modulo một số nguyên tố rất lớn được biết đến.

Để ví dụ này cụ thể hơn, chúng ta sẽ sử dụng các giá trị (hoàn toàn không thực tế) của n = 47 và g = 3. Alice chọn x = 8 và Bob chọn y = 10. Cả hai đều được giữ bí mật. Thông điệp của Alice cho Bob là (47, 3, 28) bởi vì

/$3^{8} \mod 47$
/
là 28. Thông điệp của Bob cho Alice là (17).

/$17^{8} \mod 47$
/
, bằng 4. Bob tính

/$28^{10} \mod 47$
/
Alice và Bob đã xác định độc lập rằng chìa khóa bí mật bây giờ là 4. Để tìm chìa khóa, Trudy bây giờ phải giải phương trình

/$3^{x} \mod 47 = 28$
/
có thể được thực hiện bằng cách tìm kiếm toàn diện cho những con số nhỏ như thế này, nhưng không phải khi tất cả các con số đều dài hàng trăm hoặc hàng ngàn bit. Tất cả các thuật toán được biết đến hiện nay đơn giản là mất quá nhiều thời gian, ngay cả trên các siêu máy tính nhanh như chớp với hàng chục triệu lõi.

Mặc dù thuật toán Diffie-Hellman rất tinh tế, nhưng có một vấn đề: khi Bob nhận được bộ ba (47, 3, 28), làm thế nào anh ta biết đó là từ Alice chứ không phải từ Trudy? Không có cách nào anh ta biết được. Không may là Trudy có thể khai thác thực tế này để tìm ra cách giải quyết vấn đề.

Trong ví dụ trên, bạn có thể thấy rằng một số trong các số này có thể đánh lừa cả Alice và Bob, như được minh họa trong Hình 8-35. Ở đây, trong khi Alice và Bob lần lượt chọn x và y, Trudy chọn số ngẫu nhiên của riêng mình, z. Alice gửi tin nhắn 1, nhằm vào Bob. Trudy chặn nó và gửi tin nhắn 2 cho Bob, sử dụng g và n chính xác (dù sao cũng được công khai) nhưng với z của riêng mình thay vì x. Cô cũng gửi tin nhắn 3 trở lại cho Alice. Sau đó Bob gửi tin nhắn 4 cho Alice, Trudy lại chặn và giữ nó.

![](images/8cf52173a7b84de51a363f61cb377890ab7493247143a77eec3cbd7a0c0fbc04.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice chọn x"] -->|1| B["Trudy chọn z"]
A -->|3| C["g^z mod n"]
B -->|2| D["Bob chọn y"]
B -->|4| E["g^y mod n"]
C --> A
D --> B
E --> B
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
```
</details>

Hình 8-35. Cuộc tấn công trung gian.

Bây giờ tất cả mọi người làm số học mô-đun. Alice tính toán khóa bí mật là

/$g^{xz} \mod n$
/
, và Trudy (để gửi tin nhắn cho Alice) tính toán

/$g^{yz} \mod n$
/
Mỗi thông điệp mà Alice gửi trong phiên mã hóa đều được Trudy ghi lại, lưu trữ, sửa đổi nếu muốn, và sau đó (tuỳ chọn) được chuyển cho Bob. Tương tự, theo hướng ngược lại, Trudy nhìn thấy mọi thứ và có thể sửa đổi mọi thông điệp theo ý muốn, trong khi cả Alice và Bob đều ảo tưởng rằng họ có một kênh an toàn cho nhau. Vì lý do này, cuộc tấn công được gọi là cuộc tấn công giữa người-trong-vùng. Nó còn được gọi là cuộc tấn công lữ đoàn xô, bởi vì nó hơi giống một sở cứu hỏa tình nguyện thời xưa chuyển xô dọc theo đường từ xe cứu hỏa đến đám cháy.

# 8.9.3 Xác thực bằng Trung tâm phân phối khóa

Thiết lập một bí mật chung với một người lạ gần như có hiệu quả, nhưng không hẳn. Mặt khác, có lẽ ngay từ đầu nó không đáng làm (tức là tấn công bằng chùm nho chua ). Để nói chuyện với n người theo cách này, bạn sẽ cần n chìa khóa. Đối với những người nổi tiếng, việc quản lý chìa khóa sẽ trở thành một gánh nặng thực sự, đặc biệt nếu mỗi chìa khóa phải được lưu trữ trên một thẻ chip nhựa riêng biệt.

Một cách khác là đưa vào hệ thống một Trung tâm phân phối khoá đáng tin, như một ngân hàng hay văn phòng chính phủ. Trong mô hình này, mỗi người dùng có một khoá chung với KDC. Việc xác thực và quản lý khoá phiên chạy bây giờ thông qua KDC. Giao thức xác thực KDC đơn giản nhất đã biết có liên quan đến hai bên và một KDC đáng tin được mô tả trong Hình 8-36.

![](images/df3e9108aeedd55cf83e6972e6c6dc1c81a09272f1bad95c275453d7d2bf35ee.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] -->|1| B["A, K_A (B, K_S)"]
B --> C["KDC"]
C -->|2| D["K_B (A, K_S)"]
D --> E["Bob"]
```
</details>

Hình 8-36. Một thử đầu tiên trong một giao thức xác thực dùng KDC.

Ý tưởng đằng sau giao thức này rất đơn giản: Alice chọn một khoá phiên,

/$K_{S}$
/
, và nói với KDC rằng cô ấy muốn nói chuyện với Bob bằng cách sử dụng

/$K_{S}$
/
. Tin nhắn này được mã hoá bằng khoá bí mật Alice chia sẻ (chỉ) với KDC,

/$K_{A}$
/
. KDC giải mã thông điệp này, giải nén danh tính của Bob và khóa phiên chạy. Sau đó nó xây dựng một thông điệp mới chứa danh tính của Alice và khóa phiên chạy, rồi gửi thông điệp này cho Bob. Việc mã hóa này được thực hiện với

/$K_{B}$
/
Khi Bob giải mã tin nhắn, anh biết rằng Alice muốn nói chuyện với anh ta và cô ấy muốn sử dụng phím nào.

Việc xác thực ở đây xảy ra hoàn toàn miễn phí. KDC biết rằng thông điệp 1 phải đến từ Alice, vì không ai khác có thể mã hóa nó bằng khóa bí mật của Alice. Tương tự, Bob biết rằng thông điệp 2 phải đến từ KDC, mà anh ta tin tưởng, vì không ai khác biết khóa bí mật của anh ta.

Không may là giao thức này có một lỗ hổng nghiêm trọng. Trudy cần tiền, vì vậy cô tìm ra một dịch vụ hợp pháp nào đó có thể thực hiện cho Alice, đưa ra một đề nghị hấp dẫn, và, bingo, cô đã nhận được công việc. Sau khi làm xong công việc, Trudy lịch sự yêu cầu Alice thanh toán bằng chuyển khoản ngân hàng. Alice sau đó thiết lập khóa phiên làm việc với nhân viên ngân hàng của mình, Bob. Sau đó cô gửi Bob một tin nhắn yêu cầu chuyển tiền vào tài khoản của Trudy.

Trong khi đó, Trudy quay trở lại con đường cũ, rình mò trên mạng. Cô sao chép cả tin nhắn 2 trong Hình 8-36 và yêu cầu chuyển tiền theo sau đó. Sau đó, cô sao chép cả hai tin nhắn cho Bob, người nghĩ: "Alice chắc hẳn đã thuê Trudy một lần nữa. Cô ấy rõ ràng đã làm việc rất tốt." Bob sau đó chuyển một khoản tiền tương đương từ tài khoản của Alice sang tài khoản của Trudy. Một thời gian sau cặp tin nhắn thứ 50, Bob chạy ra khỏi văn phòng để tìm Tr

Có vài giải pháp cho cuộc tấn công phát lại. Giải pháp đầu tiên là thêm dấu vết thời gian vào mỗi thư. Sau đó, nếu ai nhận được một thư cũ, nó có thể bị hủy. Vấn đề với cách tiếp cận này là đồng hồ không bao giờ được đồng bộ hóa chính xác qua mạng, nên phải có một khoảng thời gian nào đó mà dấu vết thời gian có giá trị. Trudy có thể phát lại thư trong khoảng thời gian này và thoát khỏi nó.

Giải pháp thứ hai là đặt một nonce trong mỗi thông điệp. Mỗi bên sau đó phải nhớ tất cả các nonces trước đó và từ chối bất kỳ thông điệp nào có chứa một nonce đã được sử dụng trước đó.

Nhưng các nonces phải được ghi nhớ mãi, e rằng Trudy sẽ thử phát lại một tin nhắn năm tuổi. Ngoài ra, nếu một số máy bị hỏng và mất danh sách nonce, nó sẽ lại dễ bị tấn công phát lại. Dấu thời gian và nonces có thể được kết hợp để giới hạn thời gian cần ghi nhớ các nonces, nhưng rõ ràng là giao thức sẽ trở nên phức tạp hơn nhiều.

Một cách tiếp cận phức tạp hơn để xác thực lẫn nhau là sử dụng giao thức phản hồi thách thức đa chiều. Một ví dụ nổi tiếng về giao thức như vậy là giao thức xác thực Needham-Schroeder (Needham và Schroeder, 1978), một biến thể của giao thức này được hiển thị trong Hình 8-37.

![](images/c15d31e0ebd949b0ad61267d17ddf35c16faaba30e6044099a1d13eb1fd159a5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Alice -->|1 R_A, A, B| KDC
Alice -->|2 K_A (R_A, B, K_S, K_B(A, K_S))| KDC
Alice -->|3 K_B(A, K_S), K_S (R_A2)| Bob
Alice -->|4 K_S (R_A2 -1), R_B| Bob
Alice -->|5 K_S (R_B -1)| Bob
```
</details>

Hình 8-37. Giao thức xác thực Needham-Schroeder.

Giao thức bắt đầu với việc Alice nói với KDC rằng cô ấy muốn nói chuyện với Bob.

/$R_{A}$
/
KDC gửi lại tin nhắn 2 chứa số ngẫu nhiên của Alice, khóa phiên chạy và vé mà cô ấy có thể gửi cho Bob. Điểm của số ngẫu nhiên, khóa phiên chạy và vé mà cô ấy có thể gửi cho Bob.

/$R_{A}$
/
, là để đảm bảo Alice rằng tin nhắn 2 là mới, và không phải là một phát lại. Danh tính của Bob cũng được gửi kèm trong trường hợp Trudy có bất kỳ ý tưởng hài hước nào về việc thay thế B trong tin nhắn 1 bằng danh tính của chính cô ấy vì vậy KDC sẽ mã hóa vé ở cuối tin nhắn 2 bằng

/$K_{T}$
/
thay vì

/$K_{B}$
/
. Vé được mã hóa bằng

/$K_{B}$
/
được bao gồm trong tin nhắn được mã hóa để ngăn Trudy thay thế nó bằng một cái gì đó khác trên đường trở về với Alice.

Alice gửi vé cho Bob, cùng với một số ngẫu nhiên mới,

/$R_{A2}$
/
, được mã hóa bằng khóa phiên,

/$K_{S}$
/
. Trong tin nhắn 4, Bob gửi lại

/$K_{S}(R_{A2}-1)$
/
Để chứng minh cho Alice thấy rằng cô ấy đang nói chuyện với Bob thật.

/$K_{S}(R_{A2})$
/
Sẽ không có tác dụng, vì Trudy có thể đã đánh cắp nó từ tin nhắn 3.

Sau khi nhận được tin nhắn 4, Alice tin rằng cô đang nói chuyện với Bob và cho đến nay không có lần phát lại nào có thể được sử dụng. Sau cùng, cô vừa tạo ra

/$R_{A2}$
/
Một vài mili-giây trước. Mục đích của tin nhắn 5 là để thuyết phục Bob rằng anh ta đang nói chuyện với Alice, và không có replay nào được sử dụng ở đây. Bằng cách để mỗi bên vừa tạo ra một thách thức vừa phản hồi lại một thách thức, khả năng của bất kỳ kiểu tấn công replay nào cũng bị loại bỏ.

Mặc dù giao thức này có vẻ khá vững chắc, nhưng nó cũng có một điểm yếu. Nếu Trudy tìm được khóa phiên làm việc cũ bằng văn bản thuần túy, cô có thể bắt đầu một phiên làm việc mới với Bob bằng cách phát lại tin nhắn 3 tương ứng với khóa bị xâm nhập và thuyết phục anh ta rằng cô là Alice (Denning và Sacco, 1981 ). Lần này cô có thể cướp tài khoản ngân hàng của Alice mà không cần phải thực hiện dịch vụ hợp pháp dù chỉ một lần.

Needham và Schroeder (1987) sau đó đã xuất bản một giao thức để giải quyết vấn đề này. Trong cùng số báo, Otway và Rees (1987) cũng xuất bản một giao thức giải quyết vấn đề theo cách ngắn gọn hơn. Hình 8-38 cho thấy giao thức Otway-Rees đã được sửa đổi đôi chút.

![](images/c34522c8422e74e0e38b8ac85bbcacbaab56a6f9ac0cbe19c3396d231e4ad261.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] -->|1| B["Bob"]
A -->|4| C["K_A(R_A, K_S)"]
C --> D["KDC"]
D - - >|2| E ["A, K A (A, B, R, R A), B, K B (A, B, R, R B)"]
D -->|3| F["K_B(R_B, K_S)"]
B --> G["->"]
F --> H["->"]
```
</details>

Hình 8-38. Giao thức xác thực Otway-Rees (được đơn giản hóa một chút).

Trong giao thức Otway-Rees, Alice bắt đầu bằng cách tạo ra một cặp số ngẫu nhiên:

/$R$
/
, sẽ được sử dụng như một định danh chung, và

/$R_A$
/
Khi Bob nhận được tin nhắn này, anh ta tạo ra một tin nhắn mới từ phần đã mã hóa trong tin nhắn của Alice và một phần tương tự của anh ta. Cả hai phần đã được mã hóa bằng

/$K_A$
/
và

/$K_B$
/
nhận diện Alice và Bob, chứa định danh chung, và chứa một thách thức.

KDC kiểm tra xem R trong cả hai phần có giống nhau không. Có thể không nếu Trudy đã thay thế R trong thư 1 hay thay thế một phần của thư 2. Nếu hai R khớp nhau, KDC tin rằng thư yêu cầu từ Bob là hợp lệ. Nó tạo ra một khóa phiên chạy và mã hóa nó hai lần, một lần cho Alice và một lần cho Bob. Mỗi thư chứa số ngẫu nhiên của người nhận, để chứng minh rằng KDC, không phải Trudy, đã tạo ra thư. Vào lúc này, cả Alice và Bob đều sở hữu cùng một khóa phiên chạy và có thể bắt đầu trao đổi. Lần đầu tiên họ trao đổi thư dữ liệu, mỗi người có thể thấy người kia có một bản sao giống hệt của R.

/$K_{S}$
/
, vậy là quá trình xác thực đã hoàn tất.

# 8.9.4 Xác thực bằng Kerberos

Một giao thức xác thực được sử dụng trong nhiều hệ thống thực tế (bao gồm cả Windows) là Kerberos, dựa trên một biến thể của Needham-Schroeder. Nó được đặt tên theo một con chó nhiều đầu trong thần thoại Hy Lạp được sử dụng để bảo vệ lối vào Hades

Kerberos được thiết kế tại M.I.T.để cho phép người dùng máy trạm truy cập tài nguyên mạng một cách an toàn. Sự khác biệt lớn nhất của nó so với Needham-Schroeder là giả định rằng tất cả các đồng hồ đều được đồng bộ hóa khá tốt. Giao thức đã trải qua nhiều lần lặp lại. V5 là một trong những được sử dụng rộng rãi trong ngành công nghiệp và được định nghĩa trong RFC 4120. Phiên bản trước đó, V4, cuối cùng đã nghỉ hưu sau khi những sai sót nghiêm trọng được tìm thấy (Yu và cộng sự, 2004).

Kerberos liên quan đến ba máy chủ ngoài Alice (một máy trạm khách):

1. Máy chủ xác thực (AS): xác minh người dùng trong quá trình đăng nhập.   
2. Máy chủ cấp vé (TGS): đưa ra “bằng chứng về vé nhận dạng”.   
3. Bob, người phục vụ: thực sự làm công việc mà Alice muốn thực hiện.

AS tương tự như KDC ở chỗ nó chia sẻ mật khẩu bí mật với mọi người dùng.Công việc của TGS là phát hành vé có thể thuyết phục các máy chủ thực sự rằng người mang vé TGS thực sự là người mà anh ta hoặc cô ta tuyên bố là.

Để bắt đầu một phiên làm việc, Alice ngồi xuống một trạm làm việc công cộng tùy ý và gõ tên của mình. Trạm làm việc gửi tên của cô ấy và tên của TGS đến AS bằng văn bản thuần túy, như trong tin nhắn 1 của Fig. 8-39. Những gì quay lại là một khóa phiên làm việc và một vé,

/$K_{TGS}(A, K_S, t)$
/
Chỉ khi tin nhắn 2 đến máy trạm mới yêu cầu mật khẩu của Alice-không phải trước đó. Mật khẩu sau đó được sử dụng để tạo ra một bản sao lưu.

/$K_A$
/
để giải mã thư 2 và lấy khóa phiên chạy.

Tại thời điểm này, máy trạm ghi đè mật khẩu của Alice để đảm bảo rằng nó chỉ ở bên trong máy trạm trong một vài mili giây.Nếu Trudy thử đăng nhập với tư cách là Alice, mật khẩu mà cô ấy gõ sẽ sai và máy trạm sẽ phát hiện điều này vì phần tiêu chuẩn của tin nhắn 2 sẽ không chính xác.

Sau khi đăng nhập, Alice có thể nói với máy trạm rằng cô muốn liên lạc với Bob máy chủ tập tin. Máy trạm sau đó gửi tin nhắn 3 đến TGS yêu cầu một vé để sử dụng với Bob. Yếu tố chính trong yêu cầu này là vé

/$K_{TGS}(A, K_S, t)$
/
, được mã hoá bằng khoá bí mật của TGS và được sử dụng làm bằng chứng cho thấy người gửi thực sự là Alice. TGS trả lời trong tin nhắn 4 bằng cách tạo khoá phiên,

/$K_{AB}$
/
Hai phiên bản của nó được gửi trở lại. Phiên bản đầu tiên được mã hóa chỉ với

/$K_S$
/
Cái thứ hai là một vé khác, được mã hoá bằng chìa khoá của Bob,

/$K_B$
/
, để Bob có thể đọc được.

Trudy có thể sao chép tin nhắn 3 và cố gắng sử dụng lại, nhưng cô ấy sẽ bị loại bởi dấu thời gian đã mã hóa, t, được gửi cùng với nó. Trudy không thể thay thế dấu thời gian bằng một cái gần đây hơn vì cô ấy không biết

/$K_{S}$
/
, khóa phiên mà Alice sử dụng

![](images/deb3fb0506064d43aea4ac14ca00e4c72044649f71ae550b1410dc256b350030.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Alice"] -->|1| B["A,TGS"]
A -->|2| C["K_A(TGS, K_S, t), K_TGS(A, K_S, t)"]
A -->|3| D["B, K_S(A, t), K_TGS(A, K_S, t)"]
A -->|4| E["K_S(B, K_AB, t), K_B(A, B, K_AB, t)"]
A -->|5| F["K_AB(A, t), K_B(A, B, K_AB, t)"]
A -->|6| G["K_AB(t)"]
B --> H["AS"]
C --> H
D --> I["TGS"]
E --> Tôi
F --> J["Bob"]
G --> J
```
</details>

Hình 8-39. Hoạt động của Kerberos V5.

Ngay cả khi Trudy truyền nhanh tin nhắn 3, cô ấy cũng chỉ nhận được một bản sao của tin nhắn 4, mà cô ấy không thể giải mã lần đầu và cũng không thể giải mã lần thứ hai.

Bây giờ Alice có thể gửi

/$K_{AB}$
/
Gửi thông điệp đến Bob qua vé mới để thiết lập một phiên làm việc với anh ta (thông điệp 5 ). Việc trao đổi này cũng được đóng dấu thời gian. Phản hồi tùy chọn (thông điệp 6) là bằng chứng cho Alice biết rằng cô ấy đang nói chuyện với Bob, không phải với Trudy.

Sau một loạt các trao đổi này, Alice có thể liên lạc với Bob dưới vỏ bọc của

/$K_{AB}$
/
Nếu sau đó cô ấy quyết định cần nói chuyện với một máy chủ khác, Carol, cô ấy chỉ cần lặp lại tin nhắn 3 tới TGS, chỉ hiện tại chỉ định C thay vì B. TGS sẽ ngay lập tức trả lời với một vé được mã hoá bằng

/$K_{C}$
/
Alice có thể gửi cho Carol và Carol sẽ chấp nhận làm bằng chứng rằng nó đến từ Alice.

Mục đích của tất cả công việc này là bây giờ Alice có thể truy cập vào các máy chủ trên toàn mạng lưới một cách an toàn và mật khẩu của cô không bao giờ phải đi qua mạng. Trên thực tế, nó chỉ phải ở trong máy chủ của riêng cô trong vài mili giây. Tuy nhiên, lưu ý rằng mỗi máy chủ thực hiện quyền riêng của mình. Khi Alice trình vé của mình cho Bob, điều này chỉ chứng minh cho Bob biết người đã gửi nó. Chính xác những gì Alice được phép làm là tùy thuộc vào Bob.

Vì các nhà thiết kế Kerberos không mong đợi toàn bộ thế giới tin một máy phục vụ xác thực duy nhất, họ đã tạo điều kiện để có nhiều địa hạt, mỗi địa hạt có AS và TGS riêng. Để có vé cho một máy phục vụ ở địa hạt xa, Alice sẽ yêu cầu TGS của cô ấy cho một vé được chấp nhận bởi TGS ở địa hạt xa. Nếu TGS xa đã đăng ký với TGS cục bộ (tương tự như máy chủ cục bộ làm), TGS cục bộ sẽ cho Alice một vé hợp lệ tại TGS xa. Cô ấy có thể kinh doanh ở đó, như mua vé cho máy chủ trong địa hạt đó. Tuy nhiên, lưu ý rằng để các bên trong hai địa hạt kinh doanh, mỗi bên phải tin tưởng TGS của bên kia. Nếu không, họ không thể kinh doanh.

# 8.9.5 Xác thực bằng mật mã khóa công khai

Xác thực lẫn nhau cũng có thể được thực hiện bằng cách sử dụng mật mã khóa công khai. Để bắt đầu, Alice cần phải có khóa công khai của Bob. Nếu một PKI tồn tại với một máy chủ thư mục phát ra chứng chỉ cho khóa công khai, Alice có thể yêu cầu của Bob, như được hiển thị trong Hình 8-40 như tin nhắn 1. Trả lời, trong tin nhắn 2, là một chứng chỉ X.509 chứa khóa công khai của Bob. Khi Alice xác minh chữ ký là chính xác, cô gửi cho Bob một tin nhắn chứa danh tính của cô và một nonce.

![](images/4b09179735ada094b9e3988c555e24b5a13a9a1d529441cf426ae781d8d6e4e1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Alice"] -->|1. Đưa tôi E_B| B["Thư mục"]
B -->|2. Đây là E_B| A
B -->|3. E_B (A, R_A)| C["Bob"]
C -->|4. Đưa tôi E_A| B
C -->|6. E_A (R_A, R_B, K_S)| A
A -->|7. K_S (R_B)| C
```
</details>

Hình 8-40. Xác thực lẫn nhau bằng cách sử dụng mật mã khóa công khai.

Khi Bob nhận được tin nhắn này, anh ta không biết nó đến từ Alice hay từ Trudy, nhưng anh ta chơi theo và yêu cầu máy chủ thư mục cho khoá công khai của Alice (message 4), mà anh ta sớm nhận được (message 5). anh ta sau đó gửi tin nhắn Alice 6, chứa

/$R_A$
/
, nonce của chính anh ấy,

/$R_B$
/
, và khóa phiên được đề xuất,

/$K_S$
/
.

Khi Alice nhận được tin nhắn 6, cô ấy giải mã nó bằng khóa riêng của mình.

/$R_{A}$
/
" Tôi không biết, " tôi nói. " Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết

/$R_{A}$
/
Hơn nữa, nó phải tươi và không phải là phát lại, vì cô ấy vừa gửi Bob

/$R_{A}$
/
Alice đồng ý với phiên họp bằng cách gửi lại tin nhắn 7. Khi Bob thấy

/$R_{B}$
/
đã mã hóa bằng khóa phiên chạy mà anh ta vừa tạo, anh ta biết Alice nhận được thông điệp 6 và đã xác nhận

/$R_{A}$
/
. Bob bây giờ đang hạnh phúc.

Cô ấy có thể bịa ra thông điệp 3 và lừa Bob thăm dò Alice, nhưng Alice sẽ thấy một

/$R_A$
/
Tôi không thể làm giả bức thư 7 trả lại Bob vì cô ấy không biết

/$R_B$
/
hoặc

/$K_S$
/
Và không thể xác định chúng nếu không có chìa khóa riêng của Alice.

# 8.10 AN NINH TRUYỀN THÔNG

Giờ đây, chúng ta đã hoàn thành việc nghiên cứu các công cụ trong kinh doanh. Hầu hết các kỹ thuật và giao thức quan trọng đều đã được đề cập. Phần còn lại của chương sẽ bàn về cách các kỹ thuật này được áp dụng trong thực tế để cung cấp an ninh mạng, cộng thêm một số suy nghĩ về các khía cạnh xã hội của an ninh ở phần cuối chương.

Trong các phần tiếp theo, chúng ta sẽ xem xét về an ninh truyền thông, nghĩa là làm thế nào để có được các bit một cách bí mật và không cần chỉnh sửa từ nguồn đến đích và làm thế nào để giữ các bit không mong muốn ở bên ngoài cửa. Đây không phải là những vấn đề an ninh duy nhất trong mạng, nhưng chắc chắn là một trong những vấn đề quan trọng nhất.

# 8.10.1 IPsec

IETF đã biết từ nhiều năm rằng Internet thiếu tính bảo mật. Thêm vào đó không dễ dàng vì một cuộc chiến đã nổ ra về việc đặt nó ở đâu. Hầu hết các chuyên gia bảo mật tin rằng để thực sự an toàn, việc kiểm tra mã hoá và tính toàn vẹn phải được thực hiện từ đầu đến cuối (tức là trong lớp ứng dụng).

Quan điểm ngược lại là người dùng không hiểu về bảo mật và sẽ không có khả năng sử dụng nó chính xác và không ai muốn sửa đổi các chương trình hiện có bằng bất kỳ cách nào, vì vậy lớp mạng nên xác thực và/hoặc mã hóa các gói tin mà không có người dùng tham gia. Sau nhiều năm chiến đấu, quan điểm này đã giành được đủ sự ủng hộ để xác định tiêu chuẩn bảo mật lớp mạng. Một phần, lập luận là việc mã hóa lớp mạng không ngăn cản người dùng nhận thức về bảo mật thực hiện đúng và nó giúp người dùng không nhận thức về bảo mật ở một mức độ nào đó.

Kết quả của cuộc chiến này là một thiết kế gọi là IPsec (bảo mật IP), được mô tả trong nhiều RFC. Không phải tất cả người dùng đều muốn mã hoá (vì nó đắt về mặt tính toán ). Thay vì để nó là tùy chọn, người ta quyết định luôn yêu cầu mã hoá, nhưng cho phép sử dụng thuật toán rỗng. Thuật toán rỗng được mô tả và ca ngợi vì tính đơn giản, dễ thực hiện và tốc độ cao trong RFC 2410.

Thiết kế IPsec hoàn chỉnh là một khuôn khổ cho nhiều dịch vụ, thuật toán, và các chi tiết. Lý do cho nhiều dịch vụ là không phải ai cũng muốn trả giá vì luôn luôn có đủ các dịch vụ, nên các dịch vụ sẵn sàng theo một đơn đặt hàng. Lấy thí dụ, ai đó đang phát phim từ máy chủ từ xa có thể không quan tâm đến mã hóa (mặc dù người sở hữu bản quyền có thể ). Các dịch vụ chính là tính bí mật, tính toàn vẹn dữ liệu, và bảo vệ khỏi các cuộc tấn công phát lại (khi kẻ xâm nhập phát lại cuộc hội thoại ). Tất cả những điều này dựa vào mật mã khóa đối xứng, vì hiệu suất cao là điều cốt yếu.

Lý do có nhiều thuật toán là một thuật toán mà bây giờ được cho là an toàn có thể bị hỏng trong tương lai. Bằng cách làm cho thuật toán IPsec độc lập, khung có thể tồn tại ngay cả khi một thuật toán nào đó sau này bị hỏng. Chuyển sang thuật toán # 2 dễ hơn nhiều so với việc tạo ra một khung mới.

Lý do cho việc có nhiều chi tiết là để làm cho nó có thể bảo vệ một kết nối TCP duy nhất, tất cả lưu lượng giữa một cặp máy chủ, hoặc tất cả lưu lượng giữa một cặp bộ định tuyến an toàn, trong số các khả năng khác.

Một khía cạnh khá bất ngờ của IPsec là mặc dù nó nằm trong lớp IP, nó vẫn định hướng kết nối. Thực ra, điều này không quá bất ngờ vì để có bất kỳ tính bảo mật nào, một khóa phải được thiết lập và sử dụng trong một khoảng thời gian nào đó-về bản chất, một loại kết nối với một tên khác. Ngoài ra, các kết nối còn phân bổ chi phí thiết lập trên nhiều gói tin. " Kết nối " trong ngữ cảnh của IPsec được gọi là SA (Security Association-Hiệp hội bảo mật ). SA là một kết nối đơn giản giữa hai điểm cuối và có một định danh bảo mật liên kết với nó. Nếu cần lưu lượng an toàn theo cả hai hướng, cần có hai hiệp hội bảo mật. Các định danh bảo mật được mang theo trong các gói tin di chuyển trên các kết nối an toàn này và được sử dụng để tìm kiếm khóa và các thông tin liên quan khác khi một gói tin an toàn đến.

Về mặt kỹ thuật, IPsec có hai phần chính. Phần đầu mô tả hai tiêu đề mới có thể thêm vào gói tin để chứa định danh bảo mật, dữ liệu kiểm soát toàn vẹn, và thông tin khác. Phần còn lại, ISAKMP (Hiệp hội bảo mật Internet và giao thức quản lý khóa), có liên quan đến việc thiết lập khóa. ISAKMP là một khung. Giao thức chính để thực hiện công việc này là IKE (Trao đổi khóa Internet ). Nó đã trải qua nhiều phiên bản vì các lỗi đã được sửa.

IPsec có thể được dùng trong một trong hai chế độ. Trong chế độ vận chuyển, đầu trang IPsec được chèn ngay sau đầu trang IP. Trường Giao thức trong đầu trang IP được thay đổi để ngụ ý rằng đầu trang IPsec theo đầu trang IP thông thường (trước đầu trang TCP ). Đầu trang IPsec chứa thông tin bảo mật, chủ yếu là định danh SA, một số thứ tự mới, và có lẽ kiểm tra tính toàn vẹn của trọng tải.

Trong chế độ đường hầm, toàn bộ gói tin địa chỉ IP, phần đầu và mọi thứ, được đóng gói trong thân gói tin địa chỉ IP mới với phần đầu địa chỉ IP hoàn toàn mới. Chế độ đường hầm có ích khi đường hầm kết thúc ở nơi khác với đích cuối cùng. Trong vài trường hợp, kết thúc đường hầm là một máy cổng bảo mật, v. d. tường lửa của công ty. Thường là trường hợp của mạng riêng ảo (VPN ). Trong chế độ này, cổng bảo mật đóng gói và giải nén gói tin khi nó đi qua. Bằng cách kết thúc đường hầm tại máy bảo mật này, máy trên mạng LAN của công ty không cần phải nhận biết IPsec. Chỉ cổng bảo mật phải biết về nó.

Chế độ đường hầm cũng hữu ích khi một bó kết nối TCP được tổng hợp và xử lý như một luồng được mã hoá bởi vì nó ngăn không cho kẻ xâm nhập thấy ai đang gửi bao nhiêu gói tin cho ai. Đôi khi chỉ cần biết lưu lượng giao thông đang đi đến đâu là thông tin có giá trị. Ví dụ, nếu trong một cuộc khủng hoảng quân sự, lưu lượng giao thông giữa Lầu Năm Góc và Nhà Trắng giảm mạnh, nhưng lưu lượng giao thông giữa Lầu Năm Góc và một số cơ sở quân sự nằm sâu trong dãy núi Rocky Colorado cũng tăng lên cùng một lượng, kẻ xâm nhập có thể suy ra một số thông tin hữu ích từ những dữ liệu này. Nghiên cứu mô hình dòng chảy của các gói tin, ngay cả khi chúng được mã hoá, sẽ giúp chúng ta có thể dễ dàng nhận ra những thông tin này.

được gọi là phân tích giao thông. Chế độ đường hầm cung cấp một cách để chặn nó ở một mức độ nào đó. Nhược điểm của chế độ đường hầm là nó thêm một tiêu đề IP, do đó làm tăng đáng kể kích thước gói tin. Ngược lại, chế độ vận chuyển không ảnh hưởng nhiều đến kích thước gói tin.

Phần đầu mới đầu tiên là AH (Đầu xác thực ). Nó cung cấp khả năng kiểm tra toàn vẹn và bảo mật phản chiếu, nhưng không phải bí mật (tức là không mã hoá dữ liệu ). Việc dùng AH trong chế độ vận chuyển được minh hoạ trong Hình 8-41. Trong IPv4, nó được xen kẽ giữa đầu IP (gồm mọi tùy chọn) và đầu TCP. Trong IPv6, nó chỉ là một đầu mở rộng khác, và được xử lý như vậy. Thật ra, định dạng gần với đầu mở rộng IPv6 chuẩn. Tải trọng có thể phải được độn đến một độ dài riêng cho thuật toán xác thực, như đã hiển thị.

![](images/2928902e01e0011f7f5673382a4eda02f7ca79eb1bea7ec1af6535c22c38930a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tiêu đề IP"] --> B["AH"]
B --> C["tiêu đề TCP"]
C --> D["Tải trọng + phần đệm"]
E["Tiêu đề tiếp theo"] --> F["Tải trọng len (Dành riêng)"]
F --> G["Chỉ mục tham số bảo mật"]
G --> H["Số thứ tự"]
H --> I["Dữ liệu xác thực (HMAC)"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
kiểu G điền:#cfc,đột quỵ:#333
kiểu H điền:#cfc,đột quỵ:#333
kiểu tôi điền:#fcc,đột quỵ:#333
```
</details>

Hình 8-41. Phần đầu xác thực IPsec trong chế độ vận chuyển cho IPv4.

Bây giờ hãy kiểm tra phần đầu AH. Trường đầu tiếp theo được dùng để cất giữ giá trị mà trường Giao thức IP có trước khi nó được thay thế bằng 51, để chỉ ra rằng tiếp theo sẽ có một đầu đầu AH. Trong phần lớn trường hợp, mã cho TCP (6) sẽ nằm ở đây. Chiều dài Tải về là số từ 32-bit trong đầu đầu AH trừ đi 2.

Chỉ mục tham số bảo mật là định danh kết nối. Nó được người gửi chèn để chỉ ra một bản ghi riêng trong cơ sở dữ liệu của người nhận. Bản ghi này chứa khoá dùng chung trên kết nối này và thông tin khác về kết nối. Nếu giao thức này do ITU phát minh, không phải IETF, trường này sẽ được gọi là số mạch ảo.

Trường số thứ tự được dùng để đánh số tất cả gói tin được gửi trên SA. Mỗi gói tin nhận một số duy nhất, thậm chí cả sự truyền lại. Nói cách khác, sự truyền lại của gói tin nhận một số khác ở đây so với số gốc (dù số thứ tự TCP của nó là như nhau ). Mục đích của trường này là phát hiện các cuộc tấn công phát lại. Những số thứ tự này có thể không bao quanh. Nếu tất cả các gói tin được gửi đi, chúng sẽ được gửi lại.

/$2^{32}$
/
Khi đã hết khả năng, một SA mới phải được thành lập để tiếp tục liên lạc.

Cuối cùng, đến dữ liệu Xác thực, là trường có độ dài thay đổi chứa chữ ký số của trọng tải. Khi thiết lập SA, hai bên thỏa thuận sẽ dùng thuật toán chữ ký nào. Bình thường, mật mã khoá công không được dùng ở đây vì gói tin phải được xử lý cực kỳ nhanh.

và mọi thuật toán khóa công đã biết đều quá chậm. Vì IPsec dựa vào mật mã khóa đối xứng, và người gửi và người nhận thỏa thuận một khóa dùng chung trước khi thiết lập một liên kết bảo mật (SA ), khóa dùng chung được dùng trong tính toán chữ ký. Nói cách khác, IPsec dùng một HMAC, rất giống với cái chúng ta đã thảo luận trong phần về xác thực dùng khóa dùng chung. Như đã nói, tính toán nó nhanh hơn nhiều so với chạy SHA-2 trước rồi chạy RSA trên kết quả.

Phần đầu AH không cho phép mật mã hóa dữ liệu, vì thế nó rất hữu ích khi cần kiểm tra tính toàn vẹn, nhưng không cần tính bí mật. Một tính năng đáng chú ý của AH là kiểm tra tính toàn vẹn bao gồm một số trường trong phần đầu IP, tức là những trường không thay đổi khi gói tin di chuyển từ bộ định tuyến này sang bộ định tuyến khác. Chẳng hạn, trường Thời gian sống thay đổi trong mỗi bước, nên nó không thể được bao gồm trong kiểm tra tính toàn vẹn. Tuy nhiên, địa chỉ nguồn IP cũng được bao gồm trong kiểm tra, làm cho người xâm nhập không thể làm sai lệch nguồn gốc của gói tin.

Phần đầu IPsec thay thế là ESP (Encapsulating Security Payload ). Việc sử dụng nó cho cả hai chế độ vận chuyển và chế độ đường hầm được hiển thị trong Hình 8-42.

![](images/5a403d820bfd3018affa6086a51b5140f24f1f23352afe327df32626e5926723.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
đồ thị con (a)
A["Tiêu đề IP"] --> B["Tiêu đề ESP"]
B --> C["tiêu đề TCP"]
C --> D["Tải trọng + phần đệm"]
D --> E["Xác thực (HMAC)"]
kết thúc

đồ thị con (b)
F["Tiêu đề IP mới"] --> G["Tiêu đề ESP"]
G --> H["Tiêu đề IP cũ"]
H --> I["tiêu đề TCP"]
I --> J["Tải trọng + phần đệm"]
J --> K["Xác thực (HMAC)"]
kết thúc

A <-->|Đã mã hóa| F
B <-->|Đã mã hóa| F
C <-->|Đã mã hóa| F
D <-->|Đã mã hóa| F
E <-->|Đã mã hóa| F
F <-->|Đã mã hóa| G
G <-->|Đã mã hóa| H
H <-->|Đã mã hóa| tôi
Tôi <-->|Đã mã hóa| J
J <-->|Đã mã hóa| K
```
</details>

Hình 8-42. (a) ESP ở chế độ vận chuyển. (b) ESP ở chế độ đường hầm.

Phần đầu ESP gồm hai từ 32-bit. Chúng là chỉ mục tham số bảo mật và trường số thứ tự mà chúng ta đã thấy trong AH. Từ thứ ba thường theo sau chúng (nhưng về mặt kỹ thuật không phải là một phần của phần đầu) là vector khởi tạo được dùng để mã hóa dữ liệu, trừ khi mã hóa null được dùng, trong trường hợp này nó bị bỏ qua.

ESP cũng cung cấp kiểm tra tính toàn vẹn HMAC, cũng như AH, nhưng thay vì được bao gồm trong tiêu đề, chúng đi sau trọng tải, như được minh họa trong Hình 8-42. Đặt HMAC ở cuối có một lợi thế trong việc triển khai phần cứng: HMAC có thể được tính toán khi các bit đi ra ngoài giao diện mạng và được gắn vào cuối. Đây là lý do tại sao Ethernet và các mạng LAN khác có CRC của chúng trong một trailer, chứ không phải trong tiêu đề. Với AH, gói tin phải được đệm và chữ ký được tính toán trước khi gói tin có thể được gửi đi, có khả năng giảm số gói tin/giây có thể được gửi đi.

Cho rằng ESP có thể làm mọi thứ AH có thể làm và nhiều hơn và hiệu quả hơn để khởi động, câu hỏi đặt ra: tại sao phải bận tâm thậm chí có AH ở tất cả? Câu trả lời chủ yếu là

Trong một cuộc họp, tôi đã đề cập đến một vấn đề rất quan trọng. Tôi đã đề cập đến một vấn đề rất quan trọng. Tôi đã đề cập đến một vấn đề rất quan trọng. Tôi đã đề cập đến một vấn đề rất quan trọng. Tôi đã đề cập đến một vấn đề quan trọng trong quá khứ. Ban đầu, AH chỉ xử lý tính toàn vẹn còn ESP chỉ xử lý tính bảo mật. Sau đó, tính toàn vẹn được thêm vào ESP, nhưng những người thiết kế AH không muốn để nó chết sau khi đã làm việc. Lập luận thực sự duy nhất của họ là AH kiểm tra một phần tiêu đề IP, điều mà ESP không làm, nhưng ngoài ra, đó thực sự là một lập luận yếu. Một lập luận yếu khác là một sản phẩm hỗ trợ AH nhưng không hỗ trợ ESP có thể ít gặp khó khăn hơn trong việc xin giấy phép xuất khẩu vì nó không thể mã hóa. AH có thể sẽ bị loại bỏ dần dần trong tương lai.

# 8.10.2 Mạng riêng ảo

Nhiều công ty có văn phòng và nhà máy rải rác ở nhiều thành phố, đôi khi ở nhiều quốc gia. Ngày xưa, trước khi có mạng dữ liệu công cộng, các công ty này thường thuê đường dây từ công ty điện thoại giữa một số hoặc tất cả các cặp địa điểm. Một số công ty vẫn làm điều này. Một mạng được xây dựng từ máy tính của công ty và đường dây điện thoại thuê được gọi là mạng riêng.

Mạng riêng hoạt động tốt và rất an toàn. Nếu đường dây duy nhất có sẵn là đường dây thuê, không có lưu lượng truy cập nào có thể rò rỉ ra khỏi địa điểm của công ty và những kẻ xâm nhập phải nghe lén đường dây để đột nhập, điều này không dễ thực hiện. Vấn đề với mạng riêng là thuê đường dây chuyên dụng giữa hai điểm rất đắt. Khi mạng dữ liệu công cộng và sau đó là Internet xuất hiện, nhiều công ty muốn chuyển lưu lượng dữ liệu (và có thể là âm thanh) của họ sang mạng công cộng, nhưng không từ bỏ tính bảo mật của mạng riêng.

Nhu cầu này sớm dẫn đến việc phát minh ra VPN (Mạng riêng ảo), là các mạng phủ trên mạng công cộng nhưng với hầu hết các thuộc tính của mạng riêng.Chúng được gọi là "ảo" vì chúng chỉ đơn thuần là ảo, giống như mạch ảo không phải là mạch thật và bộ nhớ ảo không phải là bộ nhớ thật.

Một cách tiếp cận phổ biến là xây dựng VPN trực tiếp qua Internet. Một thiết kế phổ biến là trang bị tường lửa cho mỗi văn phòng và tạo đường hầm qua Internet giữa các cặp văn phòng, như minh họa ở Hình 8-43 (a ). Một lợi thế nữa của việc sử dụng Internet để kết nối là các đường hầm có thể được thiết lập theo yêu cầu bao gồm, ví dụ, máy tính của nhân viên đang ở nhà hoặc đi lại miễn là người đó có kết nối Internet. Tính linh hoạt này lớn hơn nhiều so với một mạng riêng thực với các đường dây thuê, nhưng từ góc nhìn của các máy tính trên VPN, cấu trúc liên kết trông giống như vậy, như trong Hình 8-43 (b ). Khi hệ thống được đưa lên, mỗi cặp tường lửa phải thỏa thuận các thông số của SA, bao gồm các dịch vụ, chế độ, thuật toán và khóa. Nếu IPsec được sử dụng cho đường hầm, có thể tổng hợp tất cả lưu lượng giữa bất kỳ hai cặp văn phòng nào vào một SA được mã hóa, xác thực, do đó cung cấp kiểm soát toàn vẹn, bảo mật và thậm chí miễn dịch đáng kể đối với phân tích lưu lượng. Nhiều tường lửa có khả năng VPN được xây dựng bên trong. Một số bộ định tuyến thông thường cũng có thể làm điều này, nhưng vì tường lửa chủ yếu trong kinh doanh bảo mật, nên việc đường hầm bắt đầu và kết thúc tại tường lửa là điều tự nhiên, tạo ra sự tách biệt rõ ràng giữa công ty và Internet.

![](images/02c86663de2d0f193189aa63ac96a81d54e7c7f3e76afc9de9a29bb469e5e93e.jpg)

<chi tiết>
<summary>text_image</summary>

Văn phòng Luân Đôn
Internet
Văn phòng Paris
Trang chủ
Du lịch
</details>

(a)

![](images/6c67bf05b4f1695d66453565590869186b2ff6bdd98594d64ca0464afe5fa7c2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["London"] --> B["Router"]
C["Paris"] --> D["Thiết bị gia đình"]
E["Du lịch"] --> F["Thiết bị cục bộ"]
```
</details>

(b)   
Hình 8-43. (a) Một mạng riêng ảo. (b) Cấu trúc liên kết nhìn từ bên trong.

Vì vậy, tường lửa, VPN, và IPsec với ESP ở chế độ đường hầm là một sự kết hợp tự nhiên và được sử dụng rộng rãi trong thực tế.

Khi thiết lập SA, lưu lượng có thể bắt đầu chảy. Đối với bộ định tuyến trong Mạng, gói tin đi theo đường hầm VPN chỉ là gói tin bình thường. Điều khác thường duy nhất về nó là phần đầu IPsec nằm sau phần đầu IP, nhưng vì phần đầu thêm này không có tác động đến tiến trình chuyển tiếp, bộ định tuyến không quan tâm đến phần đầu thêm này.

Một cách tiếp cận khác đang trở nên phổ biến là để cho các ISP thiết lập VPN.Sử dụng MPLS (như đã thảo luận trong Chương 5), các đường dẫn cho lưu lượng VPN có thể được thiết lập trên mạng ISP giữa các văn phòng công ty.Những đường dẫn này giữ lưu lượng VPN tách biệt với lưu lượng Internet khác và có thể được đảm bảo một số lượng băng thông nhất định hoặc chất lượng dịch vụ khác.

Một lợi thế quan trọng của VPN là nó hoàn toàn minh bạch đối với tất cả các phần mềm người dùng. Tường lửa được thiết lập và quản lý SA. Người duy nhất nhận thức được thiết lập này là quản trị viên hệ thống, người phải cấu hình và quản lý các cổng bảo mật, hoặc quản trị viên ISP, người phải cấu hình các đường dẫn MPLS. Đối với những người khác, nó giống như có một mạng riêng cho thuê một lần nữa. Để biết thêm về VPN, xem Ashraf (2018).

# 8.10.3 Bảo mật không dây

Thật dễ dàng để thiết kế một hệ thống sử dụng VPN và tường lửa, một cách hợp lý, hoàn toàn an toàn, nhưng trên thực tế, rò rỉ như một cái sàng. Tình trạng này có thể xảy ra nếu một số máy không dây và sử dụng liên lạc vô tuyến, đi qua tường lửa theo cả hai hướng. Phạm vi của mạng 802.11 có thể lên tới 100 mét, vì vậy bất cứ ai muốn theo dõi một công ty chỉ cần lái xe vào bãi đậu xe của nhân viên vào buổi sáng, để lại một máy tính xách tay 802.11 trong xe để ghi lại mọi thứ nó nghe được, và cất cánh cho ngày hôm đó. Đến chiều muộn, đĩa sẽ đầy những thứ hay ho. Về mặt lý thuyết, rò rỉ này không được phép xảy ra. Về mặt lý thuyết, mọi người cũng không được phép cướp ngân hàng.

Phần lớn vấn đề bảo mật được tìm ra là do các nhà sản xuất các trạm không dây (các điểm truy cập) cố gắng làm cho sản phẩm của họ trở nên thân thiện với người dùng. Thông thường, nếu người dùng lấy thiết bị ra khỏi hộp và cắm vào ổ cắm điện, nó sẽ hoạt động ngay lập tức-gần như không có bảo mật nào, làm lộ bí mật cho tất cả mọi người trong phạm vi radio. Nếu sau đó nó được cắm vào Ethernet, tất cả các Ethernet lưu lượng cũng đột nhiên xuất hiện tại bãi đỗ xe. Không dây là giấc mơ của những kẻ không chuyên: dữ liệu miễn phí mà không cần phải làm bất kỳ việc gì. Do đó, không cần phải nói rằng bảo mật thậm chí còn quan trọng hơn đối với các hệ thống không dây so với các hệ thống có dây. Trong phần này, chúng ta sẽ xem xét một số cách thức mà các mạng không dây xử lý vấn đề bảo mật, tập trung vào WiFi (802.11 ). Một số thông tin bổ sung được đưa ra bởi Osterhage (2018).

Một phần của tiêu chuẩn 802.11, ban đầu được gọi là 802.11i, quy định giao thức bảo mật cấp liên kết dữ liệu để ngăn nút không dây đọc hoặc can thiệp vào tin nhắn được gửi giữa hai nút không dây. Nó cũng có tên thương mại WPA2 (WiFi Protected Access 2).

Chúng ta sẽ mô tả ngắn gọn về 802.11i, nhưng trước hết cần lưu ý rằng nó là sự thay thế cho WEP (Wired Equivalent Privacy-Bảo mật tương đương có dây), thế hệ đầu tiên của các giao thức bảo mật 802.11. WEP được thiết kế bởi một ủy ban tiêu chuẩn mạng, một quy trình hoàn toàn khác với cách NIST chọn thiết kế AES bằng cách sử dụng một mô hình công cộng toàn cầu. Kết quả thật kinh khủng. Nó có gì sai? Hóa ra, gần như mọi thứ đều nằm ở góc độ bảo mật. Chẳng hạn,

Những lỗi thiết kế này và các lỗi khác khiến WEP dễ dàng bị phá vỡ. Ví dụ thực tế đầu tiên về việc WEP bị phá vỡ là khi Adam Stubblefield là thực tập sinh tại A T&T (Stubblefield et al., 2002).

Nhóm 802.11i được tập hợp vội vã khi rõ ràng WEP đã bị phá vỡ nghiêm trọng.Nó đã tạo ra một tiêu chuẩn chính thức vào tháng 6 năm 2004.

Bây giờ chúng ta sẽ mô tả 802.11i, nó cung cấp bảo mật thực sự nếu được thiết lập và sử dụng đúng cách. Có hai trường hợp WPA2 thường được dùng. Đầu tiên là một thiết lập doanh nghiệp, trong đó một công ty có một máy chủ xác thực riêng biệt, có cơ sở dữ liệu tên người dùng và mật khẩu để xác định liệu một máy khách không dây có được phép truy cập mạng hay không. Trong thiết lập này, máy khách dùng giao thức chuẩn để xác thực chính mình vào mạng. Các chuẩn chính là 802.1X, với điểm truy cập cho phép máy khách tiếp tục đối thoại với máy chủ xác thực và quan sát kết quả, và EAP (Extensible Authentication Protocol) (RFC 3748) cho biết máy khách và máy chủ xác thực tương tác với nhau như thế nào. Thật ra, EAP là một khung và các chuẩn khác định nghĩa thông điệp giao thức. Tuy nhiên, chúng ta sẽ không đi sâu vào chi tiết của trao đổi này, vì chúng không quan trọng lắm để tổng quan.

Kịch bản thứ hai là trong một thiết lập gia đình điển hình, trong đó không có máy chủ xác thực. Thay vào đó, có một mật khẩu chung duy nhất được khách hàng sử dụng để truy cập mạng không dây. Thiết lập này ít phức tạp hơn so với có một máy chủ xác thực, đó là lý do tại sao nó được sử dụng ở nhà và trong các doanh nghiệp nhỏ, nhưng nó cũng kém an toàn hơn. Sự khác biệt chính là với một máy chủ xác thực, mỗi khách hàng nhận được một khóa để mã hóa lưu lượng mà các khách hàng khác không biết. Với một mật khẩu chung duy nhất, các khóa khác nhau được lấy cho mỗi khách hàng, nhưng tất cả khách hàng đều có cùng mật khẩu và có thể lấy khóa của nhau nếu họ muốn.

Các khoá dùng để mã hoá lưu lượng được tính như một phần của bắt tay xác thực. Bắt tay xảy ra ngay sau khi khách hàng liên lạc với mạng không dây và xác thực với máy phục vụ xác thực, nếu có. Khi bắt tay bắt đầu, khách hàng có mật khẩu mạng dùng chung hoặc mật khẩu của nó cho máy phục vụ xác thực. Mật khẩu này được dùng để lấy khoá chủ. Tuy nhiên, khoá chủ không được dùng trực tiếp để mã hoá gói tin. Thực hành mật mã tiêu chuẩn là lấy khoá phiên chạy cho mỗi thời gian sử dụng, thay đổi khoá cho các phiên chạy khác nhau, và ít để cho người khác quan sát khoá chủ nhất có thể. Chính khoá phiên chạy này được tính trong bắt tay.

Khóa phiên chạy được tính bằng cách bắt tay bốn gói được hiển thị trong Hình 8-44. Đầu tiên, AP (điểm truy cập) gửi một số ngẫu nhiên để nhận diện. Khách hàng cũng chọn nonce của riêng nó. Nó dùng nonces, địa chỉ MAC của nó và của AP, và khóa chủ để tính một khóa phiên chạy, và các phím khác.

/$K_S$
/
. Khóa phiên làm việc được chia thành nhiều phần, mỗi phần được sử dụng cho những mục đích khác nhau, nhưng chúng tôi đã bỏ qua chi tiết này. Giờ đây khách hàng có các khóa phiên làm việc, nhưng AP thì không. Vì vậy, khách hàng gửi các nonce của mình tới AP, và AP thực hiện cùng một phép tính để tìm ra cùng các khóa phiên làm việc. Các nonce có thể được gửi rõ ràng vì các khóa không thể được tìm ra từ chúng nếu không có thông tin bí mật bổ sung. Thông điệp từ khách hàng được bảo vệ bằng một kiểm tra tính toàn vẹn gọi là MIC (Message Integrity Check-Kiểm tra tính toàn vẹn thông điệp) dựa trên khóa phiên làm việc. AP có thể kiểm tra xem MIC có đúng không, và do đó, khách hàng có thể gửi các nonce của mình tới AP.

thư thực sự phải đến từ máy khách, sau khi nó tính toán các khoá phiên chạy. MIC chỉ là một tên khác cho mã xác thực thư, như trong HMAC. Thuật ngữ MIC thường được dùng thay thế cho các giao thức mạng vì khả năng nhầm lẫn với địa chỉ MAC (Medium Access Control).

![](images/7e7f8071b067f1dc730108922feea07ee2881f370da7477c9bc7cbcf47d3fa09.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A ["Khóa phiên chạy tính toán KST từ địa chỉ MAC, nonces và khoá chủ"] - - > B ["Khóa khách"]
B --> C["1: NonceAP"]
B --> D["2: NonceC, MIC"]
B --> E["3: KS (KG), MIC"]
B --> F["4: KS (ACK), MIC"]
C --> G["Điểm truy cập (AP)"]
D --> G
E --> G
F --> G
G - - > H ["Khóa phiên chạy KST giống như máy khách"]
H --> I["Xác minh AP có KS"]
I --> J["Phân phối khóa nhóm, KG"]
J --> K["Xác nhận"]
K --> L["Xác minh khách hàng có KS"]
```
</details>

Hình 8-44. Bắt tay thiết lập khóa 802.11i.

Trong hai thông điệp cuối, AP phân phối một khoá nhóm,

/$K_{G}$
/
( 1) Một chương trình quản lý mạng (AP) có thể được sử dụng để quản lý các gói tin (data) của khách hàng, và khách hàng nhận được tin nhắn. Nhận được tin nhắn này cho phép khách hàng xác minh rằng AP có khóa phiên chạy đúng, và ngược lại. Khóa nhóm được dùng để phát sóng và lưu lượng đa chuyến trên mạng LAN 802.11. Do kết quả của bắt tay là mỗi khách hàng đều có khóa mã hóa riêng, nên không có khóa nào trong số này có thể được AP sử dụng để phát gói tin cho tất cả khách hàng không dây; một bản sao riêng biệt sẽ cần phải được gửi cho mỗi khách hàng bằng khóa của nó. Thay vào đó, một khóa dùng chung được phân phối để lưu lượng phát sóng chỉ có thể được gửi một lần và nhận bởi tất cả khách hàng. Nó phải được cập nhật khi khách hàng rời khỏi và gia nhập mạng.

Cuối cùng, chúng ta đến phần mà các khóa thực sự được sử dụng để cung cấp bảo mật. Hai giao thức có thể được sử dụng trong 802.11i để cung cấp bảo mật tin nhắn, tính toàn vẹn và xác thực. Giống như WPA, một trong các giao thức, được gọi là TKIP (Temporary Key Integrity Protocol-Giao thức toàn vẹn khóa tạm thời), là một giải pháp tạm thời. Nó được thiết kế để cải thiện bảo mật trên thẻ 802.11 cũ và chậm, để ít nhất một số bảo mật tốt hơn WEP có thể được tung ra như một nâng cấp firmware. Tuy nhiên, nó cũng đã bị hỏng, vì vậy bạn tốt hơn với giao thức khác, được đề xuất, CCMP. CCMP là viết tắt của gì? Nó là viết tắt của chế độ đếm tên hơi ngoạn mục với giao thức mã xác thực tin nhắn xâu chuỗi khối Cipher. Chúng tôi sẽ chỉ gọi nó là CCMP. Bạn có thể gọi nó bất cứ điều gì bạn muốn.

CCMP hoạt động theo cách khá đơn giản. Nó dùng mã hóa AES với khóa 128-bit và kích cỡ khối. Khóa này đến từ khóa phiên chạy. Để cung cấp các thông tin về các phiên chạy, hãy nhấn vào nút " Session " (Hỗ trợ ), chọn " Session " (Hỗ trợ ), và nhấn " Session " (Hỗ trợ).

Các thư được mã hóa bằng AES ở chế độ đối chiếu. Hãy nhớ rằng chúng ta đã thảo luận về các chế độ mật mã ở Mục 8.2.3. Các chế độ này ngăn không cho cùng một thư được mã hóa thành cùng một tập hợp bit mỗi lần. Chế độ đối chiếu trộn một bộ đếm vào mã hóa. Để đảm bảo tính toàn vẹn, thư, bao gồm cả các trường đầu đề, được mã hóa bằng chế độ xâu chuỗi khối mật mã và khối 128 bit cuối cùng được giữ lại làm MIC. Sau đó, cả thư (được mã hóa bằng chế độ đối chiếu) và MIC đều được gửi đi. Khách hàng và AP có thể thực hiện mã hóa này hoặc xác minh mã hóa này khi nhận được gói tin không dây. Đối với thư phát sóng hoặc đa sóng, quy trình tương tự được dùng với khóa nhóm.

# 8.11 BẢO MẬT EMAIL

Khi một email được gửi giữa hai trang web ở xa nhau, nó sẽ đi qua hàng chục máy tính trên đường đi. Bất kỳ máy nào trong số này cũng có thể đọc và ghi lại tin nhắn để sử dụng trong tương lai. Trên thực tế, sự riêng tư không tồn tại, bất chấp những gì nhiều người nghĩ. Tuy nhiên, nhiều người muốn có thể gửi email mà người nhận muốn đọc chứ không phải ai khác: sếp của họ và thậm chí cả chính phủ của họ. Mong muốn này đã kích thích một số người và nhóm áp dụng các nguyên tắc mật mã mà chúng tôi đã nghiên cứu trước đó để gửi email nhằm tạo ra email an toàn. Trong các phần sau, chúng tôi sẽ nghiên cứu một hệ thống email an toàn được sử dụng rộng rãi, PGP, và sau đó đề cập ngắn gọn một hệ thống khác, S/MIME.

# 8.11.1 Quyền riêng tư khá tốt

Ví dụ đầu tiên của chúng ta, PGP (Pretty Good Privacy) về cơ bản là sản phẩm trí tuệ của một người, Phil Zimmermann (1995). zimmermann là một người ủng hộ quyền riêng tư với phương châm là: "Nếu quyền riêng tư bị đặt ra ngoài vòng pháp luật, chỉ những kẻ ngoài vòng pháp luật mới có quyền riêng tư." Phát hành năm 1991, PGP là một gói bảo mật email hoàn chỉnh cung cấp quyền riêng tư, xác thực, chữ ký số và nén, tất cả ở dạng

PGP ban đầu mã hoá dữ liệu bằng cách sử dụng mật mã khối gọi là IDEA (Thuật toán mã hoá dữ liệu quốc tế), sử dụng các khóa 128 bit. Nó được phát minh ở Thụy Sĩ vào thời điểm DES bị coi là bị làm mờ và AES vẫn chưa được phát minh. Về mặt khái niệm, IDEA tương tự như DES và AES: nó trộn các bit trong một loạt các vòng, nhưng chi tiết về chức năng trộn khác với DES và AES. Sau đó, AE

PGP cũng đã bị lôi kéo vào tranh cãi kể từ ngày đầu (Levy, 1993). bởi Zimmermann đã không làm gì để ngăn chặn những người khác đặt PGP trên Internet, nơi mọi người trên toàn thế giới có thể có nó, Chính phủ Hoa Kỳ tuyên bố

Zimmermann đã vi phạm luật Hoa Kỳ cấm xuất khẩu vũ khí.Cuộc điều tra của Chính phủ Hoa Kỳ về Zimmermann đã kéo dài 5 năm nhưng cuối cùng đã bị huỷ bỏ, có lẽ vì hai lý do.Thứ nhất, Zimmermann đã không đưa PGP lên Internet, vì vậy luật sư của ông tuyên bố rằng

/$he$
/
Thứ hai, cuối cùng chính phủ nhận ra rằng thắng kiện đồng nghĩa với việc thuyết phục bồi thẩm đoàn rằng một trang web có chứa chương trình bảo mật có thể tải về được sẽ bị luật buôn lậu vũ khí cấm xuất khẩu các trang thiết bị chiến tranh như xe tăng, tàu ngầm, máy bay quân sự và vũ khí hạt nhân che đậy. Nhiều năm công khai tiêu cực có lẽ cũng không giúp ích được gì nhiều.

Nói một cách nhẹ nhàng, các quy định xuất khẩu rất kỳ lạ. Chính phủ coi việc đưa mã lên một trang web là một hành vi xuất khẩu bất hợp pháp và quấy rối, đe dọa Zimmermann trong 5 năm. Mặt khác, khi ai đó xuất bản toàn bộ mã nguồn PGP, viết bằng chữ C, dưới dạng một cuốn sách (với phông chữ lớn và tổng kiểm tra trên mỗi trang để dễ dàng scan) và sau đó xuất khẩu cuốn sách, điều đó cũng tốt với chính phủ vì sách không được phân loại là vũ khí. Thanh kiếm mạnh hơn bút, ít nhất là với nước Mỹ.

Một vấn đề khác mà PGP gặp phải liên quan đến vi phạm bằng sáng chế.Công ty sở hữu bằng sáng chế RSA, RSA Security, Inc., cáo buộc rằng việc sử dụng thuật toán RSA của PGP vi phạm bằng sáng chế của mình, nhưng vấn đề đó đã được giải quyết với các bản phát hành bắt đầu từ 2.6.Hơn nữa, PGP đã sử dụng một thuật toán mã hoá được cấp bằng sáng chế khác, IDEA, mà việc sử dụng đã gây ra một số vấn đề lúc đầu.

Vì PGP là mã nguồn mở và có sẵn miễn phí, nhiều người và nhóm đã sửa đổi nó và sản xuất một số phiên bản. Một số được thiết kế để tránh các luật về vũ khí, số khác tập trung vào việc tránh sử dụng các thuật toán được cấp bằng sáng chế, và số khác muốn biến nó thành một sản phẩm thương mại mã nguồn đóng. Mặc dù các luật về vũ khí hiện nay đã được tự do hóa một chút (nếu không, các sản phẩm sử dụng AES sẽ không thể xuất khẩu từ Mỹ) và bằng sáng chế của RSA hết hạn vào tháng 9 năm 2000, di sản của tất cả các vấn đề này là một số phiên bản PGP không tương thích đang được lưu hành, dưới nhiều tên gọi khác nhau. Thảo luận dưới đây tập trung vào PGP cổ điển, phiên bản cổ nhất và đơn giản nhất, ngoại trừ việc chúng tôi sử dụng AES và SHA-2 thay vì IDEA và MD5 trong lời giải thích của mình. Một phiên bản phổ biến khác, Open PGP, được mô tả trong RFC 2440. Một phiên bản khác là GNU Privacy Guard.

PGP cố ý sử dụng các thuật toán mật mã hiện có thay vì phát minh ra các thuật toán mới. Nó chủ yếu dựa trên các thuật toán đã chịu được sự đánh giá ngang hàng rộng rãi và không được thiết kế hoặc chịu ảnh hưởng của bất kỳ cơ quan chính phủ nào cố gắng làm suy yếu chúng. Đối với những người không tin tưởng chính phủ, đặc tính này là một lợi thế lớn.

PGP hỗ trợ nén văn bản, bảo mật và chữ ký số, đồng thời cung cấp các tiện ích quản lý khóa rộng rãi, nhưng lạ thay, không phải là tiện ích email. Nó giống như một bộ tiền xử lý lấy văn bản thuần túy làm đầu vào và tạo ra văn bản mật mã có chữ ký trong base64 làm đầu ra. Đầu ra này sau đó có thể được gửi qua email, tất nhiên. Một số triển khai PGP gọi một đại lý người dùng là bước cuối cùng để thực sự gửi tin nhắn.

Để xem PGP hoạt động như thế nào, hãy xem ví dụ của Hình 8-45. Ở đây, Alice muốn gửi một tin nhắn văn bản thuần túy có chữ ký,

/$P$
/
PGP hỗ trợ các phương pháp mã hóa khác nhau như RSA và mật mã đường cong elliptic, nhưng ở đây chúng ta giả định rằng cả Alice và Bob đều có quyền riêng tư

/$(D_X)$
/
và công khai

/$(E_X)$
/
Khoá RSA. Chúng ta cũng giả định rằng mỗi người biết khoá chung của người kia; chúng ta sẽ sớm tìm hiểu về quản lý khoá PGP.

![](images/05a286482b4b1599a8eaf98ef7fcd8f2ec7289ec424bb2ba8e8b690474df5980.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Tin nhắn văn bản gốc từ Alice"] --> B["SHA-2"]
B --> C["RSA"]
C - - > D ["Tính liên kết của P và chuỗi duy nhất đã ký của P"]
D --> E["P1"]
E --> F["Zip"]
F --> G["P1.Z"]
G --> H["AES"]
H - > I ["Sự kết hợp của P1.Z được mã hoá bằng AES và K M được mã hoá bằng E B"]
Tôi --> J["Căn cứ 64"]
J --> K["ASCII gửi văn bản tới mạng"]
L["Khóa RSA riêng của Alice, D_A"] --> C
M["K_M : Khóa tin nhắn một lần cho AES"] --> C
N["Khóa RSA công khai của Bob, E_B"] --> O["RSA"]
O --> H
P["P"] --> B
Q["X"] --> C
```
</details>

Hình 8-45. PGP đang hoạt động để gửi tin nhắn.

Alice bắt đầu bằng cách gọi chương trình PGP trên máy tính của cô. PGP đầu tiên rửa tin nhắn của cô,

/$P$
/
, sử dụng SHA-2, sau đó mã hoá chuỗi duy nhất được tạo ra bằng khóa RSA riêng của cô ấy,

/$D_A$
/
. Khi Bob cuối cùng nhận được thông điệp, anh ta có thể giải mã băm bằng khoá công khai của Alice và xác minh rằng băm là chính xác.Ngay cả khi một người khác (ví dụ: Trudy) có thể có được băm ở giai đoạn này và giải mã nó bằng khoá công khai đã biết của Alice, sức mạnh của SHA-2 đảm bảo rằng sẽ không thể tạo ra một thông điệp khác với cùng một mã băm SHA-2.

Chuỗi duy nhất đã mã hoá và thư gốc bây giờ được nối với nhau thành một thư duy nhất, P1, và sau đó được nén bằng chương trình ZIP, sử dụng thuật toán Ziv-Lempel (Ziv và Lempel, 1977 ). Gọi kết xuất của bước này là P1.Z.

Tiếp theo, PGP nhắc Alice nhập một số đầu vào ngẫu nhiên. Cả nội dung và tốc độ gõ đều được sử dụng để tạo ra một khóa tin nhắn AES 256 bit,

/$K_{M}$
/
(được gọi là khoá phiên trong tài liệu PGP, nhưng đây thực sự là một cách gọi sai vì không có phiên).

/$K_{M}$
/
hiện được sử dụng để mã hóa

/$P1.Z$
/
với AES. Ngoài ra,

/$K_{M}$
/
được mã hóa bằng khóa chung của Bob,

/$E_{B}$
/
. Hai thành phần này sau đó được ghép nối và chuyển đổi sang cơ số 64, như chúng ta đã thảo luận trong phần về MIME ở Chương 7. Thông điệp thu được chỉ chứa các chữ cái, chữ số và các ký hiệu +, /, và =, có nghĩa là nó có thể được đưa vào thân RFC 822 và được mong đợi sẽ đến mà không bị sửa đổi.

Khi Bob nhận được tin nhắn, anh ta đảo ngược mã hóa base64 và giải mã khóa AES bằng khóa RSA riêng của mình. Sử dụng khóa này, anh ta giải mã tin nhắn để có được P1.Z. Sau khi giải nén nó, Bob phân tách văn bản gốc từ mã băm đã mã hóa

Nếu mã băm văn bản thuần túy phù hợp với tính toán SHA-2 của anh ta, anh ta biết rằng

/$P$
/
là thông điệp chính xác và nó đến từ Alice.

Cần lưu ý rằng RSA chỉ được sử dụng ở hai nơi: để mã hóa chuỗi băm SHA-2 256 bit và mã hóa khóa 256 bit. Mặc dù RSA chậm, nhưng nó chỉ phải mã hóa một vài bit, không phải một khối lượng dữ liệu lớn. Hơn nữa, tất cả 512 bit văn bản thuần túy đều cực kỳ ngẫu nhiên, vì vậy Trudy sẽ phải làm việc đáng kể để xác định xem một khóa đã đoán có đúng hay không. Việc mã hóa hạng nặng được thực hiện bởi AES, nhanh hơn nhiều so với RSA. Do đó, PGP cung cấp bảo mật, nén và chữ ký số, và làm điều đó hiệu quả hơn nhiều so với sơ đồ được minh họa trong Hình 8-22.

PGP hỗ trợ nhiều độ dài khóa RSA. Tùy thuộc vào người dùng để chọn cái nào thích hợp nhất. Ví dụ, nếu bạn là người dùng thông thường, độ dài khóa 1024 bit có thể đã đủ. Nếu bạn lo lắng về các tổ chức ba chữ cái tinh vi do chính phủ tài trợ, có lẽ 2048 bit là tối thiểu. Băn khoăn về người ngoài hành tinh có công nghệ 10.000 năm trước khi chúng ta đọc email của bạn? Luôn có tùy chọn sử dụng khóa 4096 bit. Mặt khác, vì RSA chỉ được dùng để mã hóa vài bit, có lẽ bạn nên luôn chọn khóa chống người ngoài hành tinh.

Định dạng của một tin nhắn PGP cổ điển được hiển thị trong Hình 8-46. Nhiều định dạng khác cũng đang được sử dụng. Tin nhắn có ba phần, chứa khóa IDEA, chữ ký và tin nhắn tương ứng. Phần khóa không chỉ chứa khóa, mà còn chứa định danh khóa, vì người dùng được phép có nhiều khóa công khai.

![](images/be7076c2e11d115341c4c39b1ada2f6afdab3addedef557a207476f8bbbecb55.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Phần khóa tin nhắn"] --> B["Phần chữ ký"]
B --> C["Nén, mã hóa bởi AES"]
C --> D["Phần tin nhắn"]
D --> E["ID của E_B"]
E --> F["K_M"]
F --> G["Sig. hdr"]
G --> H["Thời gian"]
H --> I["ID của E_A"]
Tôi --> J["Các loại"]
J --> K["Băm RSA"]
K --> L["Msg hdr"]
L --> M["Tên tệp"]
M --> N["Thời gian"]
N --> O["Tin nhắn"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu D điền:#ccf,đột quỵ:#333
kiểu O điền:#cfc,đột quỵ:#333
```
</details>

Hình 8-46. Một tin nhắn PGP.

Phần chữ ký chứa một dòng đầu, ở đây chúng ta không cần quan tâm. Dòng đầu này được theo sau bởi dấu vết thời gian, định danh cho khóa công khai của người gửi có thể được dùng để giải mã chuỗi băm chữ ký, một số thông tin kiểu nhận diện thuật toán được dùng (cho phép dùng SHA-4 và RSA2 khi chúng được phát minh), và chính chuỗi băm đã mã hóa.

Phần tin nhắn cũng chứa một tiêu đề, tên mặc định của tệp sẽ được sử dụng nếu người nhận viết tệp vào đĩa, dấu thời gian tạo tin nhắn và cuối cùng (không ngạc nhiên), chính tin nhắn.

Quản lý khóa đã nhận được sự chú ý lớn trong PGP vì nó là điểm yếu của tất cả các hệ thống bảo mật. Quản lý khóa hoạt động như sau. Mỗi người dùng duy trì hai cấu trúc dữ liệu cục bộ: vòng khóa riêng tư và vòng khóa công khai. Vòng khóa riêng tư chứa một hoặc nhiều cặp khóa riêng tư/công khai cá nhân. Lý do hỗ trợ nhiều cặp cho mỗi người dùng là cho phép người dùng thay đổi khóa công khai theo định kỳ hoặc khi khóa công khai bị xâm phạm, mà không làm mất hiệu lực tin nhắn đang chuẩn bị hoặc đang chuyển tiếp. Mỗi cặp có một định danh liên kết với nó để người gửi tin nhắn có thể cho người nhận biết khóa công khai nào được sử dụng để mã hóa nó. Định danh tin nhắn bao gồm 64 bit thứ tự thấp của khóa công khai. Người dùng tự chịu trách nhiệm tránh xung đột trong định danh khóa công khai của họ. Các khóa riêng tư trên đĩa được mã hóa bằng mật khẩu đặc biệt (dài tùy ý) để bảo vệ chúng khỏi các cuộc tấn công lén lút.

Vòng khóa công khai chứa các khóa công khai của các phóng viên của người dùng. Cần thiết để mã hóa các khóa tin nhắn liên quan đến mỗi tin nhắn. Mỗi mục trên vòng khóa công khai không chỉ chứa khóa công khai, mà còn có định danh 64-bit của nó và chỉ ra người dùng tin tưởng khóa mạnh đến đâu.

Vấn đề được giải quyết ở đây là như sau. Giả sử các khóa công khai được duy trì trên các trang web. Một cách để Trudy đọc email bí mật của Bob là tấn công trang web và thay thế khóa công khai của Bob bằng một trong những lựa chọn của cô. Khi Alice sau đó tìm được khóa được cho là thuộc về Bob, Trudy có thể tổ chức một nhóm nhóm (MITM) tấn công Bob.

Để ngăn chặn các cuộc tấn công như vậy, hoặc ít nhất là giảm thiểu hậu quả của chúng, Alice cần biết phải tin tưởng bao nhiêu vào mục " chìa khóa của Bob " trên vòng khóa công khai của mình. Nếu cô biết rằng Bob đã đích thân đưa cho cô một đĩa CD-ROM (hoặc một thiết bị lưu trữ hiện đại hơn) chứa chìa khóa, cô có thể đặt giá trị tin tưởng lên mức cao nhất. Chính cách tiếp cận phi tập trung, do người dùng kiểm soát đối với quản lý khóa công khai này đã tách PGP khỏi các sơ đồ PKI tập trung.

Tuy nhiên, đôi khi người ta có được khoá công khai bằng cách truy vấn một máy chủ khoá đáng tin cậy.Vì lý do này, sau khi X.509 được chuẩn hoá, PGP hỗ trợ các chứng chỉ này cũng như cơ chế vòng khoá công khai PGP truyền thống.Tất cả các phiên bản hiện tại của PGP đều hỗ trợ X.509.

# 8.11.2 S/MIME

IETF đã mạo hiểm vào lĩnh vực bảo mật email, có tên S/MIME (Secure/MIME), được mô tả trong các tài liệu từ RFC 2632 đến RFC 2643. Nó cung cấp khả năng xác thực, toàn vẹn dữ liệu, bảo mật và không từ chối. Nó cũng khá linh hoạt, hỗ trợ nhiều thuật toán mật mã. Không có gì ngạc nhiên khi S/MIME tích hợp tốt với MIME, cho phép tất cả các loại thư được bảo vệ. Ví dụ

S/MIME không có hệ thống cấp bậc chứng nhận cứng nhắc bắt đầu từ một root duy nhất, đây là một trong những vấn đề chính trị đã làm sụp đổ một hệ thống trước đó có tên PEM (Privacy Enhanced Mail).

miễn là một chứng nhận có thể truy ngược về một mỏ neo tin tưởng nào đó mà người dùng tin tưởng, nó được coi là hợp lệ. S/MIME sử dụng các thuật toán và giao thức chuẩn mà chúng tôi đã kiểm tra cho đến nay, vì thế chúng tôi sẽ không thảo luận thêm về nó ở đây. Để biết chi tiết, xin tham khảo RFCs.

# 8.12 BẢO MẬT WEB

Chúng tôi vừa nghiên cứu hai lĩnh vực quan trọng cần bảo mật: truyền thông và email. Bạn có thể xem chúng như món súp và món khai vị. Giờ là lúc cho khóa học chính: An ninh mạng. Ngày nay, mạng là nơi mà hầu hết các thành viên của Trudies thường lui tới và làm những công việc bẩn thỉu. Trong các phần sau, chúng ta sẽ xem xét một số vấn đề liên quan đến an ninh mạng.

Bảo mật web có thể được chia làm ba phần. Thứ nhất, các đối tượng và tài nguyên được đặt tên an toàn như thế nào? Thứ hai, làm thế nào để thiết lập các kết nối được xác thực, an toàn? Thứ ba, điều gì sẽ xảy ra khi một trang web gửi cho khách hàng một đoạn mã thực thi? Sau khi xem xét một số mối đe dọa, chúng ta sẽ kiểm tra tất cả các vấn đề này.

# 8.12.1 Các mối đe dọa

Gần như tuần nào cũng có người đọc được tin về các vấn đề an ninh của trang web trên báo. Tình hình thực sự rất tồi tệ. Chúng ta hãy cùng xem một vài ví dụ về những gì đã xảy ra. Đầu tiên, trang chủ của nhiều tổ chức đã bị tấn công và được thay thế bằng trang chủ mới do những kẻ lập dị này chọn. (Báo chí thường gọi những người đột nhập vào máy tính là " hacker ", nhưng nhiều lập trình viên lại gọi đó là những lập trình viên xuất sắc. Chúng tôi thích gọi những kẻ lập dị này là " kẻ lập dị " hơn. Các trang web bị bẻ khóa bao gồm các trang thuộc Yahoo!, Quân đội Mỹ, Equifax, CIA, NASA và New York Times. Trong hầu hết các trường hợp, những kẻ lập dị chỉ đăng một số dòng chữ hài hước và các trang web đã được sửa chữa trong vòng vài giờ.

Giờ chúng ta hãy xem xét một số trường hợp nghiêm trọng hơn nhiều. Nhiều trang web đã bị tấn công từ chối dịch vụ, trong đó phần mềm bẻ khóa tràn ngập lưu lượng truy cập, khiến nó không thể trả lời các truy vấn chính đáng. Thông thường, cuộc tấn công được thực hiện từ một số lượng lớn các máy mà phần mềm bẻ khóa đã xâm nhập (các cuộc tấn công DDoS ). Những cuộc tấn công này phổ biến đến mức chúng thậm chí không còn được đưa tin nữa, nhưng chúng có thể khiến các trang web bị tấn công mất hàng triệu đô-la doanh thu.

Năm 1999, một hacker người Thụy Điển đã đột nhập vào trang web Hotmail của Microsoft và tạo ra một trang web phản chiếu cho phép bất kỳ ai gõ tên của người dùng Hotmail và sau đó đọc tất cả các email hiện tại và lưu trữ của người đó.

In another case, a 19-year-old Russian cracker named Maxim broke into an e-commerce Web site and stole 300,000 credit card numbers. Then he approached the site owners and told them that if they did not pay him \$100,000, he would post all the credit card numbers to the Internet. They did not give in to his blackmail,

Và hắn đã đăng số thẻ tín dụng, gây thiệt hại lớn cho nhiều nạn nhân vô tội.

Theo một cách khác, một sinh viên 23 tuổi ở California gửi email thông cáo báo chí cho một hãng thông tấn nói dối rằng Tập đoàn Emulex sẽ báo lỗ hàng quý lớn và CEO sẽ từ chức ngay lập tức. Chỉ trong vài giờ, cổ phiếu của công ty đã giảm xuống mức 2,500 đô-la.

/$60\%$
/
, causing stockholders to lose over \$2 billion. The perpetrator made a quarter of a million dollars by selling the stock short just before sending the announcement. While this event was not a Web site break-in, it is clear that putting such an announcement on the home page of any big corporation would have a similar effect.

Thật không may, chúng ta có thể tiếp tục như thế này trong nhiều trang khác. Nhưng giờ là lúc để xem xét một số vấn đề kỹ thuật liên quan đến bảo mật Web. Để biết thêm thông tin về các loại vấn đề bảo mật, xem Du (2019), Schneier (2004) và Stuttard and Pinto (2007).

# 8.12.2 Đặt tên an toàn và DNSSEC

Chúng ta hãy xem lại vấn đề giả mạo DNS và bắt đầu với một điều rất cơ bản: Alice muốn truy cập trang web của Bob. Cô ấy gõ URL của Bob vào trình duyệt của mình và vài giây sau, một trang web xuất hiện. Nhưng đó có phải là của Bob không? Có thể là có và có thể là không. Trudy có thể lại thực hiện những mánh cũ của mình. Ví dụ, cô ấy có thể chặn tất cả các gói dữ liệu đi của Alice và kiểm tra chúng. Khi cô ấy bắt được một yêu cầu HTTP GET hướng đến trang web của Bob, cô ấy có thể tự mình truy cập trang web của Bob để lấy trang đó, sửa đổi nó theo ý muốn và trả lại trang web giả cho Alice. Alice sẽ không khôn ngoan hơn. Tệ hơn nữa, Trudy có thể giảm giá tại cửa hàng điện tử của Bob để làm cho hàng hóa của anh ta trông rất hấp dẫn, từ đó lừa Alice gửi số thẻ tín dụng của mình đến " Bob " để mua một số hàng hóa.

Một nhược điểm của kiểu tấn công " người ở giữa " này là Trudy phải ở vị trí có thể chặn được dòng xe đi của Alice và làm giả dòng xe đến của cô. Trên thực tế, cô phải nghe lén điện thoại của Alice hoặc Bob, vì nghe lén sợi trục khá khó khăn. Mặc dù có thể nghe trộm chủ động, nhưng việc này tốn khá nhiều công sức, và dù Trudy thông minh nhưng cô cũng lười biếng.

Ngoài ra, có nhiều cách dễ hơn để lừa Alice, chẳng hạn như lừa DNS mà chúng ta đã gặp ở Mục 8.2.3. Nói ngắn gọn, kẻ tấn công sử dụng lừa DNS để lưu trữ bản đồ dịch vụ không chính xác trong máy chủ tên trung gian, chỉ ra địa chỉ IP của kẻ tấn công. Khi người dùng muốn liên lạc với dịch vụ, họ tìm địa chỉ, nhưng thay vì nói chuyện với máy chủ hợp pháp, cuối cùng lại nói chuyện với kẻ tấn công.

Vấn đề thực sự là DNS được thiết kế vào thời điểm Internet là cơ sở nghiên cứu cho vài trăm trường đại học, và cả Alice, Bob, hay Trudy đều không được mời đến dự tiệc. Lúc đó, an ninh không phải là vấn đề; làm cho Internet hoạt động lại là vấn đề. Môi trường đã thay đổi triệt để qua nhiều năm, nhưng những người tham gia vẫn không thể tìm ra cách để giải quyết vấn đề.

Vì vậy, vào năm 1994, IETF đã thành lập một nhóm làm việc để làm cho DNS về cơ bản an toàn. Dự án này (đang tiếp tục) được gọi là DNSSEC (bảo mật DNS); đầu ra đầu tiên của nó được trình bày trong RFC 2535 và sau đó được cập nhật trong RFC 4033, RFC 4034 và RFC 4035. Thật không may, DNSSEC chưa được triển khai đầy đủ, vì vậy nhiều máy chủ DNS vẫn dễ bị tấn công giả mạo.

DNSSEC về mặt khái niệm cực kỳ đơn giản. Nó dựa vào mật mã khóa công khai. Mỗi vùng DNS (như đã thảo luận trong Chương 7) có một cặp khóa công khai/riêng tư. Mọi thông tin được gửi bởi máy phục vụ DNS được ký với khóa riêng của vùng gốc, để người nhận có thể xác minh tính xác thực của nó.

DNSSEC cung cấp ba dịch vụ cơ bản:

1. Bằng chứng về nguồn gốc của dữ liệu.   
2. Phân phối khóa công khai.   
3. Giao dịch và yêu cầu xác thực.

Dịch vụ chính là dịch vụ đầu tiên, xác minh dữ liệu trả về đã được chấp thuận bởi chủ sở hữu vùng. Dịch vụ thứ hai hữu ích cho việc lưu trữ và lấy khóa công khai một cách an toàn. Dịch vụ thứ ba cần thiết để bảo vệ chống lại các cuộc tấn công phát lại và giả mạo. Ghi chú rằng tính bảo mật không phải là một dịch vụ cung cấp, vì mọi thông tin trong DNS được coi là công khai. Vì việc phân pha trong DNSSEC được dự kiến sẽ mất vài năm, khả năng các máy chủ nhận biết bảo mật kết hợp với các máy chủ có khả năng bảo mật là rất cần thiết, ngụ ý rằng giao thức không thể thay đổi. Bây giờ chúng ta hãy xem xét một số chi tiết.

Các bản ghi DNS được nhóm lại thành các tập hợp có tên RRSET (Resource Record SETs), với mọi bản ghi có cùng tên, cùng lớp, và cùng kiểu được gộp lại trong một tập hợp. Một RRSET có thể chứa nhiều bản ghi A, v. d., nếu một tên DNS được phân giải thành một địa chỉ IP chính và một địa chỉ IP phụ. Các RRSET được mở rộng với vài kiểu bản ghi mới (xem bên dưới). Mỗi RRSET được băm mật mã (v. d., dùng SHA-2). hash được ký bởi khoá riêng của vùng (v. d., dùng RSA). Đơn vị truyền cho khách hàng là RRSET đã ký. Khi nhận được một RRSET đã ký, khách hàng có thể xác minh xem nó có được ký bởi khoá riêng của vùng xuất phát hay không. Nếu chữ ký đồng ý, dữ liệu được chấp nhận. Vì mỗi RRSET chứa chữ ký riêng của nó, các RRSET có thể được lưu trữ ở bất cứ đâu, ngay cả tại các máy phục vụ không đáng tin, mà không gây nguy hiểm cho an ninh.

DNSSEC giới thiệu vài kiểu bản ghi mới. Cái đầu tiên là bản ghi DNSKEY. Bản ghi này chứa khóa công khai của một vùng, người dùng, máy hay điều chính khác, thuật toán mật mã dùng để ký, giao thức dùng để truyền, và vài bít khác. Khóa công khai được cất giữ không có gì. Chứng nhận X.509 không được dùng vì số lượng lớn. Trường thuật toán chứa số 1 cho chữ ký MD5/RSA và giá trị khác cho các tổ hợp khác. Trường giao thức có thể ngụ ý việc sử dụng IPsec hay giao thức bảo mật khác, nếu có.

Kiểu bản ghi mới thứ hai là bản ghi RRSIG. Nó giữ chuỗi duy nhất đã ký theo thuật toán được ghi rõ trong bản ghi DNSKEY. Chữ ký được áp dụng

cho mọi hồ sơ trong RRSET, bao gồm mọi hồ sơ DNSKEY có mặt, nhưng tự loại trừ. Nó cũng giữ các lần chữ ký bắt đầu thời hạn hiệu lực và khi hết hạn, cũng như tên người ký và một vài mục khác.

Thiết kế DNSSEC sao cho khoá riêng của vùng có thể được giữ ngoại tuyến để bảo vệ nó.Một hoặc hai lần một ngày, nội dung của cơ sở dữ liệu của vùng có thể được vận chuyển thủ công (ví dụ: trên một thiết bị lưu trữ an toàn như CD-ROM cũ, nhưng khá đáng tin cậy) đến một máy đã ngắt kết nối mà trên đó khoá riêng được đặt.Tất cả RRSET có thể được ký ở đó và các thiết bị khác có thể được gửi đến một máy tính đã kết nối.

/$RRSIG$
/
Trong một số trường hợp, các bản ghi được tạo ra có thể được chuyển về máy chủ chính của khu vực trên một thiết bị an toàn. Bằng cách này, khóa cá nhân có thể được lưu trữ trên một thiết bị lưu trữ được khóa trong két sắt, trừ khi nó được đưa vào máy đã ngắt kết nối để ký các RRSET mới trong ngày. Sau khi hoàn thành việc ký, tất cả các bản sao của khóa sẽ bị xóa khỏi bộ nhớ, đĩa và thiết bị lưu trữ sẽ được trả lại két sắt. Quy trình này làm giảm tính bảo mật điện tử thành bảo mật vật lý, điều mà mọi người hiểu cách xử lý.

Phương pháp gán RRSET này tăng tốc độ rất nhiều quá trình trả lời truy vấn vì không cần mật mã hóa khi đang chạy. Sự cân bằng là cần một lượng lớn không gian đĩa để lưu trữ mọi khóa và chữ ký trong cơ sở dữ liệu DNS. Một số bản ghi sẽ tăng kích thước gấp mười lần do chữ ký.

Khi tiến trình khách có RRSET đã ký, nó phải áp dụng khoá công khai của vùng gốc để giải mã băm, tính toán chính băm đó, và so sánh hai giá trị. Nếu chúng đồng ý, dữ liệu được coi là hợp lệ. Tuy nhiên, thủ tục này đặt câu hỏi làm thế nào khách có được khoá công khai của vùng. Một cách là lấy nó từ một máy phục vụ đáng tin cậy, dùng kết nối an toàn (v. d., dùng IPsec).

Tuy nhiên, trên thực tế, người ta mong đợi rằng khách hàng sẽ được cấu hình trước với các khóa công khai của tất cả các tên miền cấp cao nhất. Nếu Alice muốn truy cập trang web của Bob, cô có thể yêu cầu DNS cho RRSET của bob.com, trong đó sẽ chứa địa chỉ IP của anh ta và một bản ghi DNSKEY chứa khóa công khai của Bob. RRSET này sẽ được ký bởi tên miền com cấp cao nhất, vì vậy Alice có thể dễ dàng xác minh tính hợp lệ của nó. Một ví dụ về RRSET này có thể chứa những gì được hiển thị trong Hình 8-47.

<table><tr><td>Domain name</td><td>Time to live</td><td>Class</td><td>Type</td><td>Value</td></tr><tr><td>bob.com.</td><td>86400</td><td>IN</td><td>A</td><td>36.1.2.3</td></tr><tr><td>bob.com.</td><td>86400</td><td>IN</td><td>DNSKEY</td><td>3682793A7B73F731029CE2737D...</td></tr><tr><td>bob.com.</td><td>86400</td><td>IN</td><td>RRSIG</td><td>86947503A8B848F5272E53930C...</td></tr></table>

Hình 8-47. Một ví dụ về RRSET cho trang bob. com. Bản ghi DNSKEY là khóa công khai của Bob. Bản ghi RRSIG là phần mềm băm A và DNSKEY đã được ký của máy chủ com cấp cao nhất để kiểm tra tính xác thực của chúng.

Bây giờ được trang bị một bản sao đã xác minh của khoá công khai của Bob, Alice có thể yêu cầu máy chủ DNS của Bob (do Bob điều hành) cho địa chỉ IP của www.bob.com. RRSET này sẽ được ký bởi khoá riêng của Bob, vì vậy Alice có thể xác minh chữ ký trên RRSET mà Bob trả lại. Nếu Trudy bằng cách nào đó hoặc người khác tìm cách tiêm một RRSET giả vào bất kỳ trong số các máy chủ DNS của Bob, thì Alice có thể truy cập vào RRSET của Bob.

các kho lưu trữ, Alice có thể dễ dàng phát hiện sự thiếu xác thực của nó vì bản ghi RRSIG chứa trong đó sẽ không chính xác.

Tuy nhiên, DNSSEC cũng cung cấp một cơ chế mật mã để liên kết câu trả lời với một truy vấn cụ thể, nhằm ngăn chặn kiểu tấn công giả mạo mà chúng ta đã thảo luận ở đầu chương này. Biện pháp chống giả mạo (không bắt buộc) này bổ sung vào câu trả lời một chuỗi băm của thông điệp truy vấn được ký với khóa riêng tư của người trả lời. Vì Trudy không biết khóa riêng tư của máy chủ mạng cấp cao nhất, cô không thể giả mạo câu trả lời cho một truy vấn do nhà mạng của Alice gửi đến đó. Chắc chắn cô có thể nhận lại câu trả lời trước, nhưng nó sẽ bị từ chối do chữ ký không hợp lệ trên truy vấn băm.

DNSSEC cũng hỗ trợ một vài kiểu bản ghi khác. Lấy thí dụ, bản ghi CERT có thể được dùng để cất giữ (v. d., X. 509) chứng nhận. Bản ghi này được cung cấp vì một số người muốn chuyển đổi DNS thành một PKI. Việc này có thực sự xảy ra hay không vẫn còn phải xem. Ở đây chúng tôi sẽ dừng thảo luận về DNSSEC. Để tìm chi tiết hơn, xin tham khảo RFC.

# 8.12.3 Bảo mật lớp vận chuyển

Đặt tên bảo mật là một khởi đầu tốt, nhưng an ninh Web còn nhiều yếu tố khác. Bước tiếp theo là các kết nối an toàn. Giờ chúng ta sẽ xem xét cách thức đạt được các kết nối an toàn. Không có gì liên quan đến bảo mật là đơn giản và điều này cũng không đơn giản.

Khi Web xuất hiện trước công chúng, ban đầu nó chỉ được dùng để phân phối các trang tĩnh. Tuy nhiên, không lâu sau đó, một số công ty đã có ý tưởng sử dụng nó cho các giao dịch tài chính, như mua hàng hóa bằng thẻ tín dụng, ngân hàng trực tuyến và giao dịch chứng khoán điện tử. Các ứng dụng này tạo ra nhu cầu về các kết nối an toàn. Năm 1995, Netscape Communications Corp., nhà cung cấp trình duyệt chiếm ưu thế, đã đáp ứng nhu cầu này bằng cách giới thiệu một gói bảo mật gọi là SSL (Secure Sockets Layer) và bây giờ gọi là TLS (Transport Layer Security).

SSL xây dựng kết nối an toàn giữa hai ổ cắm, bao gồm

1. Đàm phán tham số giữa máy khách và máy chủ.   
2. Xác thực máy chủ bởi khách hàng.   
3. Liên lạc bí mật.   
4. Bảo vệ tính toàn vẹn dữ liệu.

Chúng ta đã thấy những vật này trước đây, vì vậy không cần phải làm rõ chúng ở đây.

Vị trí của SSL trong ngăn xếp giao thức thông thường được minh họa trong Hình 8-48. Thực tế, nó là một lớp mới xen kẽ giữa lớp ứng dụng và lớp vận chuyển, chấp nhận các yêu cầu từ trình duyệt và gửi chúng xuống TCP để truyền đến máy chủ. Một khi kết nối an toàn đã được thiết lập, công việc chính của SSL là xử lý nén và mã hóa. Khi HTTP được sử dụng trên các thiết bị khác, các thiết bị này sẽ được chuyển đến TCP để chuyển đổi sang TCP.

SSL, nó được gọi là HTTPS (Chứng thực HTTP), mặc dù nó là giao thức HTTP tiêu chuẩn. Đôi khi nó có sẵn ở một cổng mới (443) thay vì cổng 80. Ngoài ra, SSL không bị giới hạn trong trình duyệt Web, nhưng đó là ứng dụng phổ biến nhất của nó. Nó cũng có thể cung cấp xác thực lẫn nhau.

<table><tr><td>Application (HTTP)</td></tr><tr><td>Security (SSL)</td></tr><tr><td>Transport (TCP)</td></tr><tr><td>Network (IP)</td></tr><tr><td>Data link (PPP)</td></tr><tr><td>Physical (modem, ADSL, cable TV)</td></tr></table>

Hình 8-48. Lớp (và giao thức) cho trình duyệt của người dùng gia đình bằng SSL.

Giao thức SSL đã trải qua nhiều phiên bản. Bên dưới chúng ta sẽ chỉ thảo luận phiên bản 3, là phiên bản được dùng rộng rãi nhất. SSL hỗ trợ nhiều tùy chọn khác nhau. Những tùy chọn này bao gồm sự có hay không có nén, thuật toán mật mã cần dùng, và một số vấn đề liên quan đến hạn chế xuất khẩu mật mã. Tùy chọn cuối cùng chủ yếu nhằm đảm bảo mật mã nghiêm túc chỉ được dùng khi cả hai đầu kết nối đều ở Hoa Kỳ. Trong trường hợp khác, khóa bị giới hạn thành 40 bit, mà các nhà mật mã coi là trò đùa. Netscape bị buộc phải đặt hạn chế này để có giấy phép xuất khẩu từ Chính phủ Hoa Kỳ.

SSL bao gồm hai cơ quan con, một cơ quan cho việc thiết lập kết nối an toàn và một cơ quan cho việc sử dụng nó. Chúng ta hãy bắt đầu bằng cách xem các kết nối an toàn được thiết lập như thế nào. Giao thức con thiết lập kết nối được hiển thị trong Hình 8-49. Nó bắt đầu bằng tin nhắn 1 khi Alice gửi yêu cầu cho Bob để thiết lập kết nối. Yêu cầu chỉ định phiên bản SSL mà Alice có và sở thích của cô ấy đối với các thuật toán nén và mật mã. Nó cũng chứa một nonce, một cơ

/$R_{A}$
/
, sẽ được sử dụng sau này.

Bây giờ đến lượt Bob. Trong tin nhắn 2, Bob đưa ra một lựa chọn trong số các thuật toán khác nhau mà Alice có thể hỗ trợ và gửi nonce của riêng mình,

/$R_B$
/
. Sau đó, trong thông điệp 3, anh ta gửi một chứng nhận chứa khóa công khai của mình. Nếu chứng nhận này không được ký bởi một số cơ quan có tiếng, anh ta cũng gửi một chuỗi chứng nhận có thể được theo dõi lại một trong số đó. Tất cả trình duyệt, bao gồm trình duyệt của Alice, được tải sẵn khoảng 100 khóa công khai, vì vậy nếu Bob có thể thiết lập một chuỗi neo vào một trong số này, Alice sẽ có thể xác minh khóa công khai của Bob. Tại thời điểm này, Bob có thể gửi một số thông điệp khác (chẳng hạn như yêu cầu chứng nhận khóa công khai của Alice ). Khi hoàn thành, anh ta gửi thông điệp 4 để thông báo cho Alice rằng đến lượt cô ấy.

Alice trả lời bằng cách chọn một phím premaster 384-bit ngẫu nhiên và gửi nó cho Bob đã mã hóa bằng phím công khai của anh ta (thông điệp 5 ). Phím phiên thực tế được sử dụng để mã hóa dữ liệu có nguồn gốc từ phím premaster kết hợp với cả hai nonces một cách phức tạp. Sau khi thông điệp 5 đã được nhận, cả Alice và Bob đều có thể

![](images/c1fbfd8794c07cfc0cf229f938356008d34217ad08a3147d1a4e3da2e705dbcd.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] --|1 Phiên bản SSL, tùy chọn, R_A| B["Bob"]
A -->|2 Phiên bản SSL, các lựa chọn, R_B| B
A -->|3 Chuỗi chứng chỉ X.509| B
A --|4 Máy chủ đã hoàn thành| B
A -->|5 E_B (khóa chính)| B
A -->|6 Thay đổi mật mã| B
A -->|7 Xong| B
A -->|8 Thay đổi mật mã| B
A -->|9 Xong| B
```
</details>

Hình 8-49. Một phiên bản đơn giản của giao thức con thiết lập kết nối SSL.

tính toán khóa phiên chạy. Vì lý do này, Alice bảo Bob chuyển sang mật mã mới (thông điệp 6) và cũng nói rằng cô ấy đã hoàn thành giao thức con thiết lập (thông điệp 7 ). Bob sau đó thừa nhận cô ấy (thông điệp 8 và 9).

Tuy nhiên, mặc dù Alice biết Bob là ai, nhưng Bob không biết Alice là ai (trừ khi Alice có khóa công khai và chứng nhận tương ứng cho nó, một tình huống không chắc cho cá nhân).

Như đã đề cập ở trên, SSL hỗ trợ nhiều thuật toán mật mã. Một trong số chúng sử dụng ba DES với ba khóa riêng biệt để mã hóa và SHA để toàn vẹn tin nhắn. Sự kết hợp này tương đối chậm, vì vậy nó được sử dụng chủ yếu cho ngân hàng và các ứng dụng khác mà bảo mật tốt là điều bắt buộc. Đối với các ứng dụng thương mại điện tử thông thường, RC4 thường được sử dụng với một khóa 128-bit để mã hóa và MD5 được sử dụng để xác thực tin nhắn. RC4 lấy khóa 128-bit làm hạt giống và mở rộng nó thành một số lớn hơn nhiều để sử dụng nội bộ. Sau đó nó sử dụng số nội bộ này để tạo ra một keystream. Keystream được XORed với văn bản thuần túy để cung cấp một mật mã dòng cổ điển, như chúng ta đã thấy trong Hình 8-18. Các phiên bản xuất khẩu cũng sử dụng RC4 với các khóa 128-bit, nhưng 88 bit được công bố để làm cho mật mã dễ bị phá vỡ.

Đối với vận chuyển thực tế, giao thức con thứ hai được sử dụng, như thể hiện trong Hình 8-50. Tin nhắn từ trình duyệt được chia thành các đơn vị lên đến 16 KB. Khi dữ liệu

khả năng nén được bật, mỗi đơn vị sau đó được nén riêng. Sau đó, một khóa bí mật bắt nguồn từ hai nonces và tiền tố được nối với văn bản đã nén và kết quả được băm với thuật toán băm đã đồng ý (thường là MD5 ). Băm này được thêm vào mỗi mảnh như MAC. Mảnh đã nén cộng với MAC sau đó được mã hóa với thuật toán mã hóa đối xứng đã đồng ý (thường bằng XORing nó với keystream RC4).

![](images/445128c5939d1db5304093c7ea87bfdfa324223c3f3c0d3eb6759134c57aa888.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tin nhắn từ trình duyệt"] --> B["Phân mảnh"]
A --> C["Phần 1"]
A --> D["Phần 2"]
B --> E["Nén"]
E --> F["MAC đã thêm"]
F --> G["Mã Hóa"]
G --> H["Đã thêm tiêu đề"]
D --> I["Mã xác thực tin nhắn"]
```
</details>

Hình 8-50. Truyền dữ liệu bằng SSL.

Tuy nhiên, có một lời cảnh báo. Vì đã chứng minh được rằng RC4 có một số khóa yếu có thể dễ dàng được phân tích mật mã, nên tính bảo mật của SSL sử dụng RC4 đã bị lung lay trong một thời gian (Fluhrer et al., 2001 ). Các trình duyệt cho phép người dùng chọn bộ mật mã nên được cấu hình để sử dụng liên tục ba DES với các khóa 168-bit và SHA-2, mặc dù sự kết hợp này chậm hơn RC4 và MD5. Hoặc

Một vấn đề với SSL là Alice & Bob có thể không có chứng chỉ, và ngay cả khi họ có, họ không phải lúc nào cũng xác minh rằng các khóa được sử dụng phù hợp với họ.

Năm 1996, Netscape Communications Corp. chuyển SSL sang IETF để chuẩn hoá.Kết quả là TLS (Bảo mật lớp vận chuyển).

TLS được xây dựng trên SSL phiên bản 3. Những thay đổi cho SSL là tương đối nhỏ, nhưng vừa đủ để SSL phiên bản 3 và TLS không thể tương tác. Lấy thí dụ, cách khóa phiên chạy được bắt nguồn từ khóa tiền nhiệm và nonces đã được thay đổi để làm cho khóa mạnh hơn (tức là khó phân tích mật mã hơn).

Không tương thích, hầu hết các trình duyệt thực hiện cả hai giao thức, với TLS trở lại SSL trong quá trình đàm phán nếu cần thiết.Điều này được gọi là SSL/TLS.Việc triển khai TLS đầu tiên xuất hiện vào năm 1999 với phiên bản 1.2 được xác định vào tháng 8 năm 2008 và phiên bản 1.3 vào tháng 3 năm 2018. Nó bao gồm hỗ trợ cho các bộ mật mã mạnh hơn (đặc biệt là AES), cũng như mã hoá SNI (Server Name Indication), có thể được sử dụng để xác định trang web người dùng đang truy cập nếu nó được truyền trong văn bản không tương thích.

# 8.12.4 Chạy mã không đáng tin cậy

Đặt tên và kết nối là hai lĩnh vực được quan tâm liên quan đến an ninh Web. Nhưng còn nhiều lĩnh vực khác nữa. Một vấn đề đặc biệt khó khăn là chúng ta ngày càng cho phép mã nước ngoài không đáng tin cậy chạy trên các máy tính cục bộ. Giờ chúng ta sẽ xem xét sơ qua một số vấn đề nảy sinh từ mã không đáng tin cậy và một số cách tiếp cận để giải quyết vấn đề này.

# Mã script trong trình duyệt

Trong những ngày đầu, khi các trang web chỉ là các tập tin HTML tĩnh, chúng không chứa mã thực thi. Giờ đây, chúng thường chứa các chương trình nhỏ, thường được viết bằng JavaScript (và đôi khi được biên dịch để hội tụ Web hiệu quả hơn ). Tải và thực thi mã di động rõ ràng là một rủi ro bảo mật lớn, vì vậy, nhiều phương pháp đã được đưa ra để giảm thiểu rủi ro này.

JavaScript không có bất kỳ mô hình bảo mật chính thức nào, nhưng nó có một lịch sử lâu dài về các triển khai bị rò rỉ. Mỗi nhà cung cấp xử lý bảo mật theo một cách khác nhau. Cách bảo vệ chính là, trừ các lỗi, ngôn ngữ không thể làm những điều rất xấu-đọc hoặc viết các tập tin tùy ý, truy cập dữ liệu nhạy cảm của các trang web khác, v. v. Chúng tôi thường nói rằng những đoạn mã như vậy chạy trong môi trường được đánh bóng. Vấn đề là các lỗi vẫn tồn tại.

Vấn đề cơ bản là để cho mã nước ngoài chạy trên máy tính của bạn sẽ gây ra rắc rối. Xét về mặt an ninh, điều này cũng giống như việc mời một tên trộm vào nhà và sau đó cố gắng quan sát hắn cẩn thận để hắn không thể trốn khỏi bếp vào phòng khách. Nếu có điều gì đó bất ngờ xảy ra và bạn bị phân tâm trong giây lát, những điều tồi tệ có thể xảy ra. Sự căng thẳng ở đây là mã di động cho phép đồ họa nhấp nháy và tương tác nhanh, và nhiều nhà thiết kế trang web cho rằng điều này quan trọng hơn nhiều so với bảo mật, đặc biệt khi đó là máy tính của ai đó gặp rủi ro.

Ví dụ: hãy tưởng tượng rằng một trang web chứa dữ liệu cá nhân của bạn cho phép bạn cung cấp phản hồi dưới dạng văn bản tùy ý mà mọi người dùng khác đều có thể nhìn thấy. Ý tưởng ở đây là người dùng giờ đây có thể nói với công ty họ thích hay ghét dịch vụ của họ như thế nào. Tuy nhiên, trừ khi trang web đó kiểm tra dữ liệu dưới dạng phản hồi một cách cẩn thận, kẻ tấn công cũng có thể đặt một lượng nhỏ JavaScript vào trường văn bản. Bây giờ hãy tưởng tượng bạn truy cập trang web và xem phản hồi do những người dùng khác cung cấp. JavaScript sẽ được gửi đến trình duyệt của bạn, trình duyệt không biết rằng bạn đang sử dụng nó.

nó được cho là phản hồi. Nó chỉ thấy JavaScript, giống như tìm thấy trên nhiều trang Mạng khác, và bắt đầu thực thi nó. JavaScript độc hại có thể đánh cắp mọi dữ liệu nhạy cảm với sự riêng tư (ví dụ, cookie) mà trình duyệt của bạn duy trì cho trang Mạng này và gửi nó cho kẻ phạm tội. Điều này được gọi là một cuộc tấn công CSS (viết kịch bản xuyên địa điểm ). Các cuộc tấn công CSRF (giả mạo yêu cầu xuyên địa điểm) có liên quan, thậm chí có thể cho phép kẻ tấn công giả mạo là người dùng.

Một vấn đề khác có thể nảy sinh là công cụ JavaScript có thể không an toàn như nó nên thế. Ví dụ, có thể có một lỗi trong trình duyệt mà mã độc JavaScript có thể sử dụng để chiếm quyền kiểm soát trình duyệt, hoặc thậm chí là toàn bộ hệ thống. Đây được gọi là một lần tải về: bạn truy cập vào một trang web và không nhận ra rằng bạn bị nhiễm bệnh. Điều này thậm chí không có nghĩa là trang web đó là độc hại-có thể là JavaScript đã được sử dụng trong một quảng cáo hoặc trong một số lĩnh vực phản hồi, như chúng ta đã thấy trước đây. Một cuộc tấn công nổi tiếng, được gọi là Chiến dịch Aurora, là cuộc tấn công vào Google và một số công ty công nghệ khác, nơi mà những kẻ tấn công sử dụng một lần tải về để lan truyền thông tin đến công ty nhằm tìm cách truy cập vào kho mã của họ.

# Tiện ích mở rộng trình duyệt

Ngoài việc mở rộng trang web bằng mã, còn có một thị trường bùng nổ các phần mở rộng, tiện ích bổ sung và plug-in cho trình duyệt. Chúng là các chương trình máy tính mở rộng chức năng của trình duyệt web. Plug-in thường cung cấp khả năng giải thích hoặc hiển thị một loại nội dung nhất định, chẳng hạn như PDF hoặc Flash animations. Phần mở rộng và tiện ích bổ sung cung cấp các tính năng trình duyệt mới, chẳng hạn như quản lý mật khẩu tốt hơn hoặc cách tương tác với các trang bằng cách đánh dấu hoặc cho phép dễ dàng mua sắm các mặt hàng liên quan.

Cài đặt một phần mở rộng, bổ sung hay plug-in đơn giản như là tìm thấy cái gì đó bạn muốn khi duyệt và theo liên kết để cài đặt chương trình. Hành động này sẽ làm cho mã được tải về trên Internet và cài đặt vào trình duyệt. Tất cả các chương trình này được viết vào các khung khác nhau tùy thuộc vào trình duyệt đang được tăng cường. Tuy nhiên, với xấp xỉ đầu tiên, chúng trở thành một phần của cơ sở điện toán đáng tin cậy của trình duyệt. Tức là, nếu mã được cài đặt bị lỗi, toàn bộ trình duyệt có thể bị tổn hại.

Ngoài ra còn có hai chế độ lỗi khác. Thứ nhất là chương trình có thể hoạt động độc hại, ví dụ, bằng cách thu thập thông tin cá nhân và gửi nó đến một máy chủ từ xa. Với tất cả các trình duyệt biết, người dùng đã cài đặt phần mở rộng cho chính mục đích này. Vấn đề thứ hai là các plug-in cho trình duyệt khả năng giải thích các loại nội dung mới. Thông thường nội dung này là một ngôn ngữ lập trình toàn diện. PDF và Flash là những ví dụ điển hình. Khi người dùng xem các trang có nội dung PDF và Flash, các plug-in trong trình duyệt của họ đang thực thi mã PDF và Flash. Mã đó tốt hơn nên an toàn; thường có lỗ hổng mà nó có thể khai thác. Vì tất cả những lý do này, các add-on và plug-in chỉ nên được cài đặt khi cần thiết và chỉ từ các nhà cung cấp đáng tin cậy.

# Trojan và phần mềm độc hại khác

Phần mềm độc hại và mã độc (malware) là một dạng mã độc khác. Người dùng thường cài đặt mã độc mà không nhận ra vì họ nghĩ rằng mã đó lành tính, hoặc vì họ mở tệp đính kèm dẫn đến việc thực thi mã lén lút, sau đó cài đặt thêm một số phần mềm độc hại khác. Khi mã độc bắt đầu thực thi, nó thường bắt đầu bằng cách lây nhiễm các chương trình khác (trên đĩa hoặc chạy các chương trình trong bộ nhớ ). Khi một trong những chương trình này chạy, nó đang chạy mã độc. Nó có thể lây lan sang các máy khác, mã hóa tất cả tài liệu trên đĩa (để đòi tiền chuộc), theo dõi hoạt động của bạn và nhiều thứ khó chịu khác. Một số phần mềm độc hại lây nhiễm khu vực khởi động của đĩa cứng, vì vậy khi máy được khởi động, phần mềm độc hại sẽ chạy. Phần mềm độc hại trở thành một vấn đề lớn trên Internet và gây thiệt hại trị giá hàng tỷ đô la. Không có giải pháp rõ ràng. Có lẽ một thế hệ hệ điều hành hoàn toàn mới dựa trên các hạt nhân siêu nhỏ an toàn và sự ngăn cách chặt chẽ giữa người dùng, quy trình và tài nguyên có thể giúp ích.

# 8.13 CÁC VẤN ĐỀ XÃ HỘI

Internet và công nghệ bảo mật của nó là một lĩnh vực mà các vấn đề xã hội, chính sách công và công nghệ gặp phải, thường gây ra hậu quả lớn. Dưới đây chúng ta sẽ xem xét ngắn gọn ba lĩnh vực: quyền riêng tư, tự do ngôn luận và bản quyền. Không cần phải nói, chúng ta chỉ có thể tìm hiểu bề nổi. Để đọc thêm, hãy xem Anderson (2008a), Baase và Henry (2017), Bernal (2018) và Schneier (2004).

# 8.13.1 Giao tiếp bí mật và ẩn danh

Liệu con người có quyền được riêng tư? Câu hỏi hay. Tu chính án thứ tư của Hiến pháp Hoa Kỳ cấm chính phủ lục soát nhà cửa, giấy tờ và đồ đạc của người dân mà không có lý do chính đáng, và tiếp tục hạn chế các trường hợp mà theo đó lệnh khám xét sẽ được ban hành. Do đó, quyền riêng tư đã nằm trong chương trình nghị sự của công chúng trong hơn 200 năm, ít nhất là ở Mỹ.

Điều đã thay đổi trong thập kỷ qua là chính phủ có thể dễ dàng theo dõi công dân của mình và công dân có thể ngăn chặn việc theo dõi đó. Vào thế kỷ 18, để chính phủ có thể tìm kiếm giấy tờ của một công dân, họ phải cử một cảnh sát cưỡi ngựa đến trang trại của công dân đó để yêu cầu xem một số tài liệu nhất định. Đó là một thủ tục rườm rà. Ngày nay, các công ty điện thoại và nhà cung cấp Internet sẵn sàng nghe trộm khi có lệnh khám xét. Điều này giúp cho cuộc sống của cảnh sát dễ dàng hơn nhiều và không có nguy cơ bị ngã ngựa.

Việc sử dụng rộng rãi điện thoại thông minh đã mở ra một hướng đi mới cho hoạt động can thiệp của chính phủ. Nhiều người mang theo điện thoại thông minh chứa đựng thông tin về toàn bộ cuộc sống của họ. Một số điện thoại thông minh có thể được mở khóa bằng phần mềm nhận dạng khuôn mặt. Điều này dẫn đến hậu quả là nếu một cảnh sát muốn nghi phạm mở khóa điện thoại của mình và nghi phạm từ chối, tất cả những gì cảnh sát phải làm là giữ điện thoại trước mặt nghi phạm, và bingo, điện thoại được mở khóa. Rất ít người nghĩ đến tình huống này khi cho phép nhận dạng khuôn mặt (hoặc người tiền nhiệm của nó, nhận dạng vân tay).

Mật mã học đã thay đổi tất cả những điều đó. Bất cứ ai gặp khó khăn trong việc tải về và cài đặt PGP và sử dụng một khóa có sức mạnh của người ngoài hành tinh được bảo vệ cẩn mật đều có thể khá chắc chắn rằng không ai trong vũ trụ này có thể đọc email của mình, lệnh khám xét hoặc không có lệnh khám xét. Các chính phủ hiểu rõ điều này và không thích nó. Sự riêng tư thực sự có nghĩa là họ khó có thể theo dõi các tội phạm thuộc mọi loại tội phạm, nhưng cũng khó hơn nhiều để theo dõi các nhà báo và các đối thủ chính trị. Do đó, một số chính phủ hạn chế hoặc cấm sử dụng hoặc xuất khẩu mật mã. Ví dụ, ở Pháp, trước năm 1999, tất cả mật mã đều bị cấm trừ khi chính phủ được trao chìa khóa.

Pháp không phải là nước duy nhất. Tháng 4/1993, Chính phủ Mỹ thông báo ý định tạo ra một bộ xử lý mã hóa phần cứng, chip giật dây, tiêu chuẩn cho tất cả các giao tiếp qua mạng. Người ta nói rằng điều này sẽ đảm bảo sự riêng tư của người dân. Họ cũng đề cập rằng con chip này cung cấp cho chính phủ khả năng giải mã mọi giao thông thông qua một chương trình gọi là ký quỹ chìa khóa, cho phép chính phủ truy cập vào tất cả các chìa khóa. Tuy nhiên, chính phủ đã hứa chỉ rình mò khi có lệnh khám xét hợp lệ. Không cần phải nói, một cuộc tranh cãi lớn xảy ra sau đó, với những người ủng hộ quyền riêng tư lên án toàn bộ kế hoạch và các quan chức thực thi pháp luật ca ngợi nó. Cuối cùng, chính phủ đã lùi bước và từ bỏ ý tưởng này.

Một lượng lớn thông tin về quyền riêng tư điện tử có sẵn tại trang web của Quỹ Biên giới Điện tử, www.eff.org.

# Người gửi thư ẩn danh

PGP, SSL và các công nghệ khác giúp hai bên thiết lập giao tiếp an toàn, xác thực, không bị giám sát và can thiệp bởi bên thứ ba. Tuy nhiên, đôi khi sự riêng tư được phục vụ tốt nhất bằng cách không có xác thực, trên thực tế, bằng cách ẩn danh giao tiếp. Sự ẩn danh có thể được mong muốn cho các tin nhắn điểm-điểm, nhóm tin tức hoặc cả hai.

Hãy cùng xem xét một số ví dụ. Thứ nhất, những người bất đồng chính kiến sống dưới chế độ độc tài thường muốn giao tiếp ẩn danh để tránh bị bỏ tù hoặc giết hại. Thứ hai, những hành vi sai trái trong nhiều doanh nghiệp, giáo dục, chính phủ và các tổ chức khác thường bị tiết lộ bởi những người tố giác, những người thường thích ẩn danh để tránh bị trừng phạt. Thứ ba, những người có quan điểm xã hội, chính trị hoặc tôn giáo không được ưa chuộng có thể muốn giao tiếp với nhau qua email hoặc các phương tiện khác.

Thứ tư, người ta có thể muốn thảo luận về chứng nghiện rượu, bệnh tâm thần, quấy rối tình dục, lạm dụng trẻ em hoặc là thành viên của một nhóm thiểu số bị ngược đãi trong một nhóm tin mà không cần phải công khai. Tất nhiên, có rất nhiều ví dụ khác.

Chúng ta hãy xem xét một ví dụ cụ thể. Vào những năm 1990, một số người chỉ trích một nhóm tôn giáo phi truyền thống đã đăng tải quan điểm của họ lên một nhóm tin USENET thông qua một người gửi thư nặc danh. Máy chủ này cho phép người dùng tạo tên giả và gửi email đến máy chủ, sau đó máy chủ gửi lại hoặc đăng lại bằng tên giả, do đó không ai có thể biết tin nhắn thực sự đến từ đâu. Một số bài đăng tiết lộ những gì nhóm tôn giáo tuyên bố là bí mật thương mại và tài liệu có bản quyền. Nhóm tôn giáo phản ứng bằng cách nói với chính quyền địa phương rằng bí mật thương mại của họ đã bị tiết lộ và vi phạm bản quyền, cả hai đều là tội ác ở nơi máy chủ đặt. Một vụ kiện tiếp theo và người vận hành máy chủ buộc phải chuyển thông tin bản đồ tiết lộ danh tính thực của những người đã đăng bài. (Thật tình, đây không phải là lần đầu tiên một nhóm tôn giáo không hài lòng khi ai đó tiết lộ bí mật thương mại của họ: William Tyndale bị thiêu sống năm 1536 vì dịch Kinh Thánh sang tiếng Anh).

Một bộ phận quan trọng trong cộng đồng Internet hoàn toàn bị xúc phạm bởi hành vi vi phạm tính bảo mật này. Kết luận mà mọi người rút ra là một nhà gửi thư nặc danh lưu trữ bản đồ giữa địa chỉ email thực và tên giả (nay gọi là nhà gửi thư loại 1) không đáng giá một chút nào. Vụ việc này đã kích thích nhiều người thiết kế các nhà gửi thư nặc danh có thể chịu được các cuộc tấn công bằng trát hầu tòa.

Những người gửi lại mới này, thường được gọi là người gửi lại cypherpunk, hoạt động như sau.Người dùng tạo một email, hoàn chỉnh với tiêu đề RFC 822 (ngoại trừ From:, tất nhiên), mã hoá nó bằng khoá công khai của người gửi và gửi nó đến người gửi.Ở đó, các tiêu đề RFC 822 bên ngoài bị tước bỏ, nội dung được giải mã và tin nhắn được gửi lại.Người gửi lại không có tài khoản và không lưu lại nhật ký, vì vậy ngay cả khi máy chủ bị tịch thu sau đó, nó cũng không giữ lại dấu vết của tin nhắn đã đi qua nó.

Nhiều người dùng muốn ẩn danh nối tiếp yêu cầu của họ thông qua nhiều người gửi thư nặc danh, như trong Hình 8-51. Ở đây, Alice muốn gửi cho Bob một tấm thiệp Valentine thực sự, thực sự, thực sự ẩn danh, vì vậy cô ấy sử dụng ba người gửi thư. Cô ấy soạn tin nhắn, và Bob sẽ gửi cho cô ấy một tấm thiệp Valentine.

/$M$
/
Rồi cô ta mã hóa toàn bộ bằng khoá công khai của nhà gửi thư 3, và gửi một dòng đầu có chứa địa chỉ email của Bob.

/$E_3$
/
(được thể hiện bằng cách nở theo chiều ngang).

Rồi cô ta chuyển mã tin nhắn này bằng khoá công khai của nhà gửi thư 2,

/$E_2$
/
(được thể hiện bằng cách nở dọc) và thêm một tiêu đề văn bản thuần túy chứa địa chỉ email của người gửi thư 2. Tin nhắn này được hiển thị giữa 1 và 2 trong Hình 8-51. Cuối cùng, cô mã hóa toàn bộ tin nhắn bằng khóa công khai của người gửi thư 1,

/$E_1$
/
Đây là tin nhắn hiển thị bên phải của Alice trong hình và đây là tin nhắn cô ấy thực sự truyền đi.

![](images/861334449ae391c3c7f364022bafea33d7b711d81416d2398a2d623deec5616a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Alice"] --> B["1"]
B --> C["2"]
C --> D["3"]
D --> E["Bob"]
B --> F["Người gửi thư ẩn danh"]
F --> B
B --> G["Được mã hóa bằng E1"]
B --> H["Được mã hóa bằng E2"]
B --> I["Được mã hóa bằng E3"]
G - - > J ["To 1 To 2 To 3 To Bob M"]
H --> K["To 2 To 3 To Bob M"]
I --> L["To 3 To Bob M"]
```
</details>

Hình 8-51. Alice sử dụng ba chiếc thùng thư để gửi cho Bob một thông điệp như thế nào.

Khi tin nhắn đến kho hàng 1, phần đầu bên ngoài bị xoá bỏ. Thân thư được giải mã và gửi qua email cho kho hàng 2. Hai kho hàng còn lại cũng tiến hành các bước tương tự.

Mặc dù rất khó để ai đó lần theo được thông điệp cuối cùng về Alice, nhưng nhiều nhà gửi lại có những biện pháp phòng ngừa an toàn bổ sung. Ví dụ, họ có thể giữ các thông điệp một thời gian ngẫu nhiên, thêm hoặc xóa các mục ở cuối thông điệp và sắp xếp lại các thông điệp, tất cả đều khiến mọi người khó có thể biết thông điệp nào được gửi đi bởi một nhà gửi tương ứng với thông điệp đầu vào nào, nhằm ngăn cản phân tích giao thông. Để mô tả loại nhà gửi này, xem bài báo kinh điển của Mazieres và Kaashoek (1998).

Vô danh không bị giới hạn trong email. Các dịch vụ cũng tồn tại cho phép lướt Web vô danh dùng cùng dạng đường dẫn lớp, trong đó một nút chỉ biết nút kế tiếp trong chuỗi. Phương pháp này được gọi là định tuyến hành tây vì mỗi nút bóc một lớp hành tây khác để xác định nơi tiếp theo chuyển tiếp gói tin. Người dùng cấu hình trình duyệt của mình để dùng dịch vụ ẩn danh làm ủy nhiệm. Tor là một ví dụ nổi tiếng về hệ thống như vậy (Bernaschi et al., 2019).

# 8.13.2 Tự do ngôn luận

Việc sử dụng nặc danh khiến người khác khó thấy được thông tin về các cuộc trò chuyện riêng tư của họ. Vấn đề xã hội quan trọng thứ hai là tự do ngôn luận, và ngược lại, kiểm duyệt, là việc chính phủ muốn hạn chế những gì cá nhân có thể đọc và xuất bản. Với việc Web chứa hàng triệu người, các nhà nghiên cứu đã phát hiện ra rằng việc sử dụng nặc danh có thể gây ra những hậu quả nghiêm trọng.

Tuỳ thuộc vào bản chất và ý thức hệ của chế độ, tài liệu bị cấm có thể bao gồm các trang web có chứa:

1. Tài liệu không phù hợp với trẻ em hoặc thanh thiếu niên.   
2. Kỳ thị nhằm vào các dân tộc, tôn giáo, giới tính hoặc các nhóm khác.
3. Thông tin về dân chủ và các giá trị dân chủ.   
4. Các tài khoản về các sự kiện lịch sử mâu thuẫn với phiên bản của chính phủ.   
5. Tài liệu hướng dẫn chọn khóa, chế tạo vũ khí hạt nhân, mã hoá thông điệp...

Phản ứng thông thường là cấm các trang web “xấu”.

Đôi khi kết quả không như mong đợi. Ví dụ, một số thư viện công cộng đã cài đặt bộ lọc Web trên máy tính để giúp thư viện thân thiện với trẻ em bằng cách chặn các trang khiêu dâm. Bộ lọc phủ quyết các trang trong danh sách đen, nhưng cũng kiểm tra các trang có từ ngữ thô tục trước khi hiển thị. Trong một trường hợp ở hạt Loudoun, Virginia, bộ lọc đã chặn một người bảo trợ tìm kiếm thông tin về ung thư vú vì bộ lọc thấy từ "vú vú". Người bảo trợ thư viện kiện hạt Loudoun. Tuy nhiên, ở Livermore, California, một phụ huynh kiện thư viện công cộng vì không cài đặt bộ lọc sau khi đứa con trai 12 tuổi của cô bị bắt gặp đang xem khiêu dâm ở đó. Thư viện phải làm gì?

Nhiều người không hiểu rằng World Wide Web là một trang web toàn cầu. Nó bao trùm toàn thế giới. Không phải tất cả các quốc gia đều đồng ý về những gì nên được phép trên Web. Ví dụ, vào tháng 11 năm 2000, một toà án Pháp đã ra lệnh cho Yahoo!, một tập đoàn nằm ở California, ngăn người dùng Pháp xem các cuộc đấu giá các kỷ vật của Đức Quốc xã trên trang web của Yahoo! vì sở hữu các vật phẩm đó vi phạm luật pháp Pháp. Yahoo! đã kháng cáo lên một toà án Hoa Kỳ, và toà này đứng về phía họ, nhưng vấn đề luật pháp của ai được áp dụng ở đâu vẫn chưa được giải quyết.

Tình cờ, trong nhiều năm, Yahoo! là một trong những công ty Internet yêu thích, nhưng không có gì kéo dài mãi mãi và vào năm 2017, Verizon đã thông báo sẽ mua nó với giá gần 5 tỷ đô la. Giá đã giảm 350 triệu đô la do hậu quả trực tiếp của một loạt các vụ vi phạm dữ liệu tại Yahoo!, do đó tài khoản của hàng tỷ người dùng bị ảnh hưởng. Vấn đề an ninh.

Quay trở lại với vụ kiện ở tòa án, hãy tưởng tượng xem. Điều gì sẽ xảy ra nếu một số tòa án ở Utah ra lệnh cho Pháp chặn các trang web buôn bán rượu vì họ không tuân thủ các luật nghiêm ngặt hơn của Utah về rượu? Giả sử Trung Quốc yêu cầu cấm tất cả các trang web liên quan đến dân chủ vì lợi ích của Nhà nước. Liệu luật tôn giáo của Iran có áp dụng cho Thụy Điển tự do hơn? Liệu Ả-rập Xê-út có thể chặn các trang web liên quan đến quyền phụ nữ? Toàn bộ vấn đề này là một chiếc hộp Pandora thực sự.

Một nhận xét có liên quan từ John Gilmore là: "Mạng lưới diễn giải kiểm duyệt như thiệt hại và các tuyến đường xung quanh nó." Để thực hiện cụ thể, hãy xem xét dịch vụ vĩnh cửu (Anderson, 1996).

không thể xuất bản hay viết lại, như thường thấy ở Liên Xô dưới thời Josef Stalin. Để dùng dịch vụ vĩnh cửu, người dùng chỉ định tài liệu sẽ được bảo tồn trong bao lâu, trả phí tương ứng với thời gian và kích cỡ của nó, rồi tải lên. Sau đó, không ai có thể gỡ bỏ hay chỉnh sửa nó, ngay cả người tải lên cũng không.

Làm thế nào để thực hiện một dịch vụ như vậy? Mô hình đơn giản nhất là sử dụng một hệ thống ngang hàng, trong đó tài liệu lưu trữ sẽ được đặt trên hàng chục máy chủ tham gia, mỗi máy chủ sẽ nhận được một phần phí, và do đó là động lực để tham gia hệ thống. Các máy chủ nên được phân tán trên nhiều khu vực pháp lý để có thể phục hồi tối đa. Danh sách 10 máy chủ được lựa chọn ngẫu nhiên sẽ được lưu trữ an toàn ở nhiều nơi, do đó nếu một số bị xâm phạm, những máy chủ khác vẫn tồn tại. Một cơ quan có thẩm quyền phá hủy tài liệu không bao giờ có thể chắc chắn rằng nó đã tìm thấy tất cả các bản sao. Hệ thống cũng có thể tự sửa chữa theo nghĩa là nếu biết một số bản sao đã bị phá hủy, các trang web còn lại sẽ cố gắng tìm kho lưu trữ mới để thay thế chúng.

Dịch vụ vĩnh cửu là đề xuất đầu tiên về một hệ thống chống kiểm duyệt. Kể từ đó, những hệ thống khác đã được đề xuất và trong một số trường hợp được triển khai. Nhiều tính năng mới đã được thêm vào, như mã hoá, ẩn danh và chịu lỗi. Thông thường các tập tin cần lưu trữ bị chia thành nhiều mảnh, mỗi mảnh được lưu trữ trên nhiều máy chủ. Một số hệ thống này là Freenet (Clarke et al., 2002), PASIS (Wylie et al., 2000) và Pub

Mối quan tâm ngày càng tăng không chỉ là việc lọc hoặc kiểm duyệt thông tin, mà còn là sự lan truyền của cái gọi là thông tin sai lệch, hay thông tin bị cố tình bịa đặt là sai. Thông tin sai lệch giờ đây là một chiến thuật mà những kẻ tấn công có thể sử dụng để gây ảnh hưởng đến kết quả chính trị, xã hội và tài chính. Năm 2016, những kẻ tấn công nổi tiếng đã tạo ra các trang web thông tin sai lệch liên quan đến các ứng cử viên tổng thống Mỹ và phổ biến chúng trên các phương tiện truyền thông xã hội. Trong các bối cảnh khác, thông tin sai lệch đã được sử dụng để cố gắng gây ảnh hưởng đến giá bất động sản cho các nhà đầu tư. Thật không may, phát hiện thông tin sai lệch là một thách thức, và làm như vậy trước khi nó lan rộng còn khó khăn hơn.

# Steganography

Ở những quốc gia có nhiều kiểm duyệt, những người bất đồng chính kiến thường cố gắng sử dụng công nghệ để trốn tránh nó. Mật mã học cho phép gửi các tin nhắn bí mật (mặc dù có thể không hợp pháp), nhưng nếu chính phủ nghĩ rằng Alice là Người Xấu, việc cô ấy đang liên lạc với Bob có thể khiến anh ta cũng bị đưa vào danh sách này, vì các chính phủ đàn áp hiểu khái niệm đóng cửa ngoại lai, ngay cả khi họ thiếu các nhà toán học. Những người gửi thư nặc danh có thể giúp đỡ, nhưng nếu họ bị cấm ở trong nước và các tin nhắn gửi ra nước ngoài cần giấy phép xuất khẩu của chính phủ, họ không thể giúp được gì nhiều. Nhưng Web có thể.

Những người muốn giao tiếp bí mật thường cố gắng che giấu sự thật rằng bất kỳ giao tiếp nào cũng đang diễn ra. Khoa học che giấu thông điệp được gọi là Steganography, từ tiếng Hy Lạp có nghĩa là "văn bản được bao phủ." Trên thực tế, người Hy Lạp cổ đại đã sử dụng nó. Herodotus đã viết về một vị tướng cạo đầu một người đàn ông, một người đàn ông đã từng làm việc cho một công ty điện thoại, một công ty điện thoại, một công ty điện thoại, một công ty điện thoại, một công ty điện thoại, một công

Những kỹ thuật hiện đại về mặt khái niệm cũng giống như vậy, chỉ có điều chúng có băng thông rộng hơn, độ trễ thấp hơn và không đòi hỏi phải có thợ cắt tóc.

Hãy xem Hình 8-52 (a ). Bức ảnh này, do một trong các tác giả (AST) chụp ở Kenya, có ba con ngựa vằn đang chiêm ngưỡng một cây keo. Hình 8-52 (b) có vẻ giống ba con ngựa vằn và cây keo, nhưng nó có thêm một điểm hấp dẫn. Nó chứa văn bản hoàn chỉnh, không giới hạn của năm vở kịch của Shakespeare được ghi lại trong đó: Hamlet, King Lear, Macbeth, The Merchant of Venice và Julius Caesar. Tổng cộng, những vở kịch này có tổng cộng hơn

(a)

(b)

Hình 8-52. (a) Ba con ngựa vằn và một cái cây. (b) Ba con ngựa vằn, một cái cây và toàn bộ văn bản của năm vở kịch của William Shakespeare.

Làm thế nào để kênh steganographic này hoạt động? Các hình ảnh màu gốc là

/$1024 \times 768$
/
mỗi điểm ảnh gồm ba số 8-bit, mỗi số là cường độ màu đỏ, xanh lục và xanh lam của điểm ảnh đó. Màu sắc của điểm ảnh được hình thành bởi sự chồng chập tuyến tính của ba màu. Phương pháp mã hóa Steganographic sử dụng bit thứ tự thấp của mỗi giá trị màu RGB như một kênh bí mật. Như vậy, mỗi điểm ảnh có chỗ cho 3 bit thông tin bí mật, 1 bit trong giá trị màu đỏ, 1 bit trong giá trị màu xanh lam và 1 bit trong giá trị màu xanh lam. Với một ảnh có kích thước này, có thể lên tới 2000 bit.

/$1024 \times 768 \times 3$
/
bit hoặc 294.912 byte thông tin bí mật có thể được lưu trữ trong đó.

Toàn văn bản của năm bản nhạc và một thông báo ngắn cộng lại lên đến 734.891 byte. Văn bản này đầu tiên được nén thành khoảng 274 KB bằng thuật toán nén tiêu chuẩn. Đầu ra nén sau đó được mã hóa bằng IDEA và chèn vào các bit thứ tự thấp của mỗi giá trị màu. Như có thể thấy (hoặc thực ra không thể thấy) sự tồn tại của thông tin là hoàn toàn vô hình. Nó cũng vô hình như thế trong phiên bản ảnh lớn, đầy màu sắc. Mắt không thể dễ dàng phân biệt màu 21

Xem hai hình ảnh đen trắng với độ phân giải thấp không thể đánh giá đúng công dụng của kỹ thuật này. Để có cảm giác tốt hơn về cách thức hoạt động của steganography, chúng tôi đã chuẩn bị một cuộc biểu tình, bao gồm cả màu đầy đủ cao--

Hình ảnh độ phân giải của Fig. 8-52 (b) với năm vở kịch được nhúng trong đó. Bản trình diễn, bao gồm các công cụ để chèn và trích xuất văn bản vào hình ảnh, có thể được tìm thấy tại trang web của cuốn sách.

Để sử dụng kỹ thuật ghi âm để giao tiếp mà không bị phát hiện, những người bất đồng chính kiến có thể tạo ra một trang web đầy những hình ảnh chính xác về chính trị, chẳng hạn như ảnh của Nhà lãnh đạo vĩ đại, các môn thể thao địa phương, các ngôi sao điện ảnh và truyền hình, v. v. Tất nhiên, những hình ảnh này sẽ bị đục lỗ bởi các thông điệp ghi âm. Nếu các thông điệp được nén trước và sau đó được mã hóa, ngay cả những người nghi ngờ sự hiện diện của họ cũng sẽ gặp khó khăn to lớn trong việc phân biệt thông điệp với nhiễu trắng. Tất nhiên, các hình ảnh nên được quét mới; sao chép một bức ảnh từ Internet và thay đổi một số bit là một dấu hiệu rõ ràng. Để xem cách bạn có thể nhúng một bản ghi âm vào một hình ảnh tĩnh, xem Chaudhary và Chaudbe (2018).

Hình ảnh không phải là vật mang duy nhất cho thông điệp steganographic. Tập tin âm thanh cũng hoạt động tốt. Thông tin bị ẩn có thể được mang trong cuộc gọi IP bằng cách thao tác sự trễ gói tin, làm méo âm thanh, hoặc thậm chí trong trường đầu của gói tin (Lubacz et al., 2010 ). Ngay cả bố cục và thứ tự của các thẻ trong một tập tin HTML cũng có thể mang thông tin.

Mặc dù chúng tôi đã kiểm tra kỹ thuật ghi hình trong bối cảnh tự do ngôn luận, nhưng nó có nhiều cách sử dụng khác. Một cách sử dụng phổ biến là để chủ sở hữu hình ảnh mã hóa thông điệp bí mật trong đó nêu rõ quyền sở hữu của họ. Nếu hình ảnh đó bị đánh cắp và đặt trên trang web, chủ sở hữu hợp pháp có thể tiết lộ thông điệp ghi hình tại tòa án để chứng minh hình ảnh đó là của ai. Kỹ thuật này được gọi là đánh dấu nước. Nó được thảo luận trong Muyco và Hernandez (2019).

Steganography là một lĩnh vực nghiên cứu tích cực, với toàn bộ các hội nghị dành cho chủ đề này. Một số bài báo thú vị bao gồm Hegarty và Keane (2018), Kumar (2018) và Patil et al. (2019).

# 8.13.3 Bản quyền

Quyền riêng tư và kiểm duyệt chỉ là hai lĩnh vực mà công nghệ đáp ứng được chính sách công. Thứ ba là luật bản quyền. Bản quyền là việc trao cho người sáng tạo ra Sở hữu trí tuệ, bao gồm nhà văn, nhà thơ, nhà viết kịch, nghệ sĩ, nhà soạn nhạc, nhạc sĩ, nhiếp ảnh gia, nhà quay phim, biên đạo múa và những người khác quyền độc quyền khai thác tác phẩm của họ trong một khoảng thời gian nhất định, điển hình là thời gian tác giả cộng thêm 50 năm hoặc 75 năm trong trường hợp sở hữu doanh nghiệp. Sau khi bản quyền tác phẩm hết hạn, nó được chuyển vào phạm vi công cộng và bất cứ ai cũng có thể sử dụng hoặc bán nó theo ý muốn. Ví dụ, Dự án Gutenberg (www.gutenberg.org) đã đưa hơn 50.000 tác phẩm thuộc phạm vi công cộng (ví dụ, của Shakespeare, Mark Twain và Charles Dickens) lên Web. Năm 1998, Quốc hội Hoa Kỳ đã gia hạn bản quyền ở Mỹ thêm 20 năm theo yêu cầu của Hollywood, tuyên bố rằng nếu không có sự gia hạn này, sẽ không ai tạo ra bất cứ thứ gì nữa. Do đó, việc bảo vệ bộ phim Chuột Mickey gốc (1928) được bảo vệ cho đến năm 2024, sau thời gian đó, các nhà khoa học đã có thể sử dụng bản quyền của mình để tạo ra các tác phẩm có giá trị.

bất cứ ai cũng có thể thuê rạp chiếu phim và chiếu nó một cách hợp pháp mà không cần phải có sự cho phép từ Công ty Walt Disney. Ngược lại, bằng sáng chế chỉ tồn tại trong 20 năm và mọi người vẫn phát minh ra nhiều thứ.

Quyền tác giả đã trở thành vấn đề hàng đầu khi Napster, một dịch vụ trao đổi nhạc, có 50 triệu thành viên. Mặc dù Napster không thực sự sao chép bất kỳ bản nhạc nào, nhưng tòa án cho rằng việc nắm giữ một cơ sở dữ liệu trung tâm về những người có bài hát nào là hành vi vi phạm, nghĩa là nó đang giúp người khác vi phạm. Mặc dù không ai nghiêm túc tuyên bố bản quyền là một ý tưởng tồi (mặc dù nhiều người cho rằng thuật ngữ này quá dài, thiên vị các tập đoàn lớn hơn công chúng), nhưng thế hệ chia sẻ âm nhạc tiếp theo đã đặt ra những vấn đề đạo đức lớn.

Ví dụ, hãy xem xét một mạng lưới ngang hàng, trong đó mọi người chia sẻ các tập tin hợp pháp (nhạc công cộng, video gia đình, các vùng tôn giáo không phải là bí mật kinh doanh, v. v.) và có thể một vài tập tin có bản quyền. Giả sử rằng mọi người đều trực tuyến mọi lúc thông qua ADSL hoặc cáp. Mỗi máy có một chỉ mục về những gì trên đĩa cứng, cộng với một danh sách các thành viên khác. Ai đó đang tìm kiếm một mục cụ thể có thể chọn ngẫu nhiên một thành viên và xem liệu anh ta có nó hay không. Nếu không, anh ta có thể kiểm tra tất cả các thành viên trong danh sách của người đó, và tất cả các thành viên trong danh sách của họ, v. v. Máy tính rất giỏi trong loại công việc này. Sau khi tìm thấy mục, người yêu cầu chỉ cần sao chép nó.

Nếu tác phẩm có bản quyền, rất có thể người yêu cầu đã vi phạm (mặc dù đối với các chuyển nhượng quốc tế, vấn đề là luật của nước nào được áp dụng, bởi vì ở một số quốc gia, tải lên là bất hợp pháp nhưng tải xuống thì không).

Nhưng vấn đề bản quyền vẫn còn nhiều khó khăn hơn. Hiện đang có một cuộc chiến lớn giữa Hollywood và ngành công nghiệp máy tính. Hollywood muốn được bảo vệ nghiêm ngặt mọi tài sản trí tuệ, nhưng hãng này không muốn trở thành cảnh sát của Hollywood. Tháng 10/1998, Quốc hội đã thông qua DMCA (Đạo luật Bản quyền Thiên niên kỷ Kỹ thuật số), theo đó, phá vỡ bất kỳ cơ chế bảo vệ nào trong tác phẩm có bản quyền hoặc chỉ dẫn người khác cách phá vỡ nó là một tội ác. Một đạo luật tương tự cũng được ban hành tại Liên minh châu Âu. Trong khi hầu như không ai nghĩ rằng cướp biển ở Viễn Đông nên được phép sao chép tác phẩm có bản quyền, nhiều người nghĩ rằng DMCA đã hoàn toàn thay đổi sự cân bằng giữa lợi ích của chủ sở hữu bản quyền và lợi ích của công chúng.

Một ví dụ điển hình: vào tháng 9 năm 2000, một tập đoàn ngành công nghiệp âm nhạc có nhiệm vụ xây dựng một hệ thống bán nhạc trực tuyến không thể phá vỡ đã tài trợ một cuộc thi mời mọi người thử phá vỡ hệ thống (đây chính xác là điều cần làm với bất kỳ hệ thống an ninh mới nào ). Một nhóm các nhà nghiên cứu an ninh từ nhiều trường đại học, dẫn đầu bởi Giáo sư Edward Felten của Princeton, đã chấp nhận thách thức và phá vỡ hệ thống. Sau đó, họ đã viết một bài báo về những phát hiện của mình và đệ trình nó lên một hội nghị an ninh USENIX, nơi nó được xem xét và chấp nhận. Trước khi cuộc thi diễn ra, một nhóm các nhà nghiên cứu an ninh đã được mời tham gia một cuộc thi khác.

bài báo đã được trình bày, Felten nhận được một lá thư từ Hiệp hội Công nghiệp Ghi âm Hoa Kỳ đe doạ sẽ kiện theo DMCA nếu họ xuất bản bài báo.

Phản ứng của họ là đệ đơn kiện lên tòa án liên bang để xem liệu việc xuất bản các tài liệu khoa học về nghiên cứu an ninh có còn hợp pháp hay không. Lo sợ phán quyết cuối cùng của tòa án chống lại nó, ngành công nghiệp này miễn cưỡng rút lại mối đe dọa và tòa án bác bỏ vụ kiện của Felten. Không nghi ngờ gì nữa, ngành công nghiệp này bị thúc đẩy bởi sự yếu kém trong vụ kiện: họ đã mời mọi người cố gắng phá vỡ hệ thống của mình và sau đó đe dọa sẽ kiện một số người trong số họ vì đã chấp nhận thách thức của

Meanwhile, peer-to-peer networks have been used to exchange copyrighted content. In response, copyright holders have used the DMCA to send automated notices called DMCA takedown notices to users and ISPs. The copyright holders initially notified (and sued) individuals directly, which proved unpopular and ineffective. Now they are suing the ISPs for not terminating customers who are violating the DMCA. This is a tricky proposition, since peer-to-peer networks often have peers that lie about what they are sharing (Cuevas et al., 2014; and Santos et al., 2011) and your printer may even be mistaken for a culprit (Piatek et al., 2008), but the copyright holders are having some success with this approach: in December 2019, a federal court ordered Cox Communications to pay \$1 billion to the copyright holders for not properly responding to takedown notices.

Một vấn đề liên quan là mức độ của học thuyết sử dụng hợp lý, được đưa ra bởi các phán quyết của tòa án ở nhiều quốc gia. Học thuyết này cho rằng người mua tác phẩm có bản quyền có quyền hạn chế nhất định trong việc sao chép tác phẩm, bao gồm quyền trích dẫn một phần tác phẩm vì mục đích khoa học, sử dụng tác phẩm làm tài liệu giảng dạy ở trường học hoặc cao đẳng, và trong một số trường hợp sao chép để sử dụng cho cá nhân trong trường hợp phương tiện gốc không thành công. Các bài kiểm tra xem điều gì tạo nên sử dụng hợp lý bao gồm (1) việc sử dụng có mang tính thương mại hay không, (2) tỷ lệ phần trăm của toàn bộ tác phẩm được sao chép, và (3) ảnh hưởng của việc sao chép đối với doanh số bán tác phẩm. Vì DMCA và luật pháp của Liên minh châu Âu cấm phá vỡ các chương trình bảo vệ bản sao, các luật này cũng cấm sử dụng hợp lý. Trên thực tế, DMCA tước đi quyền lịch sử của người dùng để trao cho người bán nội dung quyền lực hơn. Một cuộc chiến không thể tránh khỏi.

Một phát triển khác làm giảm sự cân bằng giữa người sở hữu bản quyền và người dùng của DMCA là tin tưởng điện toán, theo đề xuất của các cơ quan trong ngành như TCG (Tập đoàn Điện toán Tin cậy), dẫn đầu bởi các công ty như Intel và Microsoft. Ý tưởng này nhằm hỗ trợ giám sát cẩn thận hành vi của người dùng theo nhiều cách khác nhau (ví dụ như chơi nhạc lậu) ở mức dưới hệ điều hành để ngăn chặn hành vi không mong muốn. Điều này được thực hiện với một con chip nhỏ, được gọi là TPM (Mô-đun Nền tảng Tin cậy), rất khó để làm giả. Một số máy tính cá nhân ngày nay được trang bị TPM. Hệ thống này cho phép phần mềm do chủ sở hữu nội dung viết ra có thể thao tác với máy tính theo cách mà người dùng không thể thay đổi. Điều này đặt ra câu hỏi ai là người được tin tưởng trong điện toán đáng tin cậy. Chắc chắn không phải là người dùng. Không cần phải nói, hậu quả xã hội của kế hoạch này là vô cùng lớn. Thật tuyệt khi ngành công nghiệp cuối cùng cũng chú ý đến TPM.

nhưng đáng tiếc là người lái xe đang thực thi luật bản quyền hơn là đối phó với virus, những kẻ ăn cắp, những kẻ xâm nhập, và các vấn đề an ninh khác mà hầu hết mọi người đều quan tâm.

Tóm lại, các nhà lập pháp và luật sư sẽ bận rộn cân bằng lợi ích kinh tế của chủ sở hữu bản quyền với lợi ích cộng đồng trong nhiều năm tới. Không gian ảo không khác gì thịt: nó liên tục đẩy một nhóm này chống lại nhóm khác, dẫn đến tranh giành quyền lực, kiện tụng, và (hy vọng) cuối cùng là một số giải pháp, ít nhất là cho đến khi một số công nghệ đột phá mới xuất hiện.

# 8.14 TÓM TẮT

An ninh giao thoa với các đặc tính quan trọng như tính bảo mật, tính toàn vẹn và tính sẵn có (CIA ). Không may là rất khó để nắm bắt theo nghĩa là rất khó để xác định chính xác mức độ an toàn của một hệ thống. Điều chúng ta có thể làm là áp dụng nghiêm ngặt các nguyên tắc an ninh như của Saltzer và Schroeder.

Trong khi đó, đối thủ sẽ cố gắng gây tổn hại cho hệ thống bằng cách kết hợp các khối kiến trúc cơ bản: trinh sát (điều gì đang diễn ra ở đâu trong điều kiện nào), đánh hơi (nghe trộm giao thông), giả vờ là người khác và gián đoạn (từ chối dịch vụ).

Mật mã học là một công cụ có thể được sử dụng để giữ bí mật thông tin và đảm bảo tính toàn vẹn và xác thực của nó. Tất cả các hệ thống mật mã hiện đại đều dựa trên nguyên tắc của Kerckhoffs là có một thuật toán đã được biết đến rộng rãi và một khóa bí mật. Nhiều thuật toán mật mã sử dụng các phép biến đổi phức tạp liên quan đến thay thế và hoán vị để biến văn bản thuần túy thành văn bản mật mã. Tuy nhiên, nếu mật mã lượng tử có thể được thực hiện, việc sử dụng các miếng đệm một lần có thể cung cấp

Các thuật toán mật mã có thể được chia thành các thuật toán khóa đối xứng và các thuật toán khóa công khai. Các thuật toán khóa đối xứng xoay các bit trong một loạt các vòng được đánh giá bằng khóa để biến văn bản thuần túy thành văn bản mật mã. AES (Rijndael) và triple DES là một số thuật toán khóa đối xứng phổ biến nhất hiện nay. Các thuật toán này có thể được sử dụng trong chế độ sổ mật mã điện tử, chế độ xâu chuỗi khối mật mã, chế độ mật mã luồng, chế độ đếm và các chế độ khác.

Các thuật toán khóa công có thuộc tính là các khóa khác nhau được sử dụng để mã hoá và giải mã và khóa giải mã không thể được lấy từ khóa mã hoá. Những thuộc tính này làm cho nó có thể công bố khóa công khai. Một trong những thuật toán khóa công chính là RSA, có được sức mạnh từ thực tế là rất khó phân tích nhân tử số lớn. Các thuật toán dựa trên ECC cũng được sử dụng.

Các văn bản pháp lý, thương mại và các văn bản khác cần phải được ký. Theo đó, nhiều lược đồ khác nhau đã được nghĩ ra cho chữ ký số, sử dụng cả thuật toán khóa đối xứng và khóa công khai. Thông thường, các thông điệp cần được ký được băm bằng các thuật toán như SHA-2 hoặc SHA-3, và sau đó các băm được ký thay vì các thông điệp ban đầu.

Quản lý khoá công có thể được thực hiện bằng cách sử dụng chứng nhận, là tài liệu ràng buộc một người chủ với khoá công khai. Chứng nhận được ký bởi một cơ quan đáng tin cậy hoặc bởi một người nào đó (đệ quy) được phê duyệt bởi một cơ quan đáng tin cậy. Người chủ của chuỗi phải có được trước, nhưng trình duyệt thường có nhiều chứng nhận người chủ được xây dựng trong đó.

Những công cụ mật mã này có thể được dùng để bảo mật lưu lượng mạng. IPsec hoạt động trong lớp mạng, mã hóa luồng gói tin từ máy chủ này sang máy chủ khác. Tường lửa có thể che chắn lưu lượng đi vào hay ra khỏi tổ chức, thường dựa vào giao thức và cổng được dùng. Mạng riêng ảo có thể mô phỏng một mạng thuê đường cũ để cung cấp một số thuộc tính bảo mật mong muốn. Cuối cùng, mạng không dây cần bảo mật tốt, để mọi người không đọc hết các thư, và các giao thức như 802.11i cung cấp nó. Phòng thủ sâu, dùng nhiều cơ chế phòng thủ, luôn luôn là một ý hay.

Khi hai bên thiết lập một phiên chạy, họ phải xác thực lẫn nhau, và nếu cần thiết, thiết lập một khóa phiên chạy dùng chung. Có nhiều giao thức xác thực khác nhau, bao gồm một số dùng một bên thứ ba đáng tin cậy, Diffie-Hellman, Kerberos, và mật mã hóa khóa công khai.

Bảo mật email có thể đạt được bằng cách kết hợp các kỹ thuật mà chúng ta đã nghiên cứu trong chương này. Ví dụ, PGP nén các tin nhắn, sau đó mã hóa chúng bằng khóa bí mật và gửi khóa bí mật được mã hóa bằng khóa công khai của người nhận. Ngoài ra, nó cũng băm tin nhắn và gửi mã băm đã ký để xác minh tính toàn vẹn của tin nhắn.

Bảo mật web cũng là một chủ đề quan trọng, bắt đầu với đặt tên an toàn. DNSSEC cung cấp một cách để ngăn chặn việc giả mạo DNS. Hầu hết các trang web thương mại điện tử sử dụng TLS để thiết lập các phiên bảo mật, xác thực giữa máy khách và máy chủ. Nhiều kỹ thuật khác nhau được sử dụng để xử lý mã di động, đặc biệt là sandboxing và ký mã.

Cuối cùng, Internet đặt ra nhiều vấn đề trong đó công nghệ tương tác mạnh mẽ với chính sách công. Một số lĩnh vực bao gồm quyền riêng tư, tự do ngôn luận và bản quyền. Để giải quyết những vấn đề này đòi hỏi sự đóng góp của nhiều ngành. Với tốc độ phát triển của công nghệ và tốc độ phát triển của luật pháp và chính sách công, chúng ta sẽ cố gắng hết sức và dự đoán rằng những vấn đề này sẽ không được giải quyết trước khi ấn bản tiếp theo của cuốn sách này được in. Trong trường hợp chúng tôi sai, chúng tôi sẽ mua cho tất cả độc

# VẤN ĐỀ

1. Xem xét nguyên tắc hòa giải hoàn chỉnh. Yêu cầu hệ thống phi chức năng nào có thể bị ảnh hưởng nếu tuân thủ nghiêm ngặt nguyên tắc này?

2. Bản ghi mạng sau đây thể hiện kiểu quét nào? Hãy hoàn thành câu trả lời của bạn càng chính xác càng tốt, chỉ ra những máy nào bạn nghĩ đã khởi động và những cổng nào bạn nghĩ đang đóng hay mở.

<table><tr><td>Time</td><td>From</td><td>To</td><td>Flags</td><td>Other info</td></tr><tr><td>21:03:59.711106</td><td>brutus.net.53 &gt;</td><td>host201.caesar.org.21:</td><td>F 0:0(0) win 2048</td><td>(ttl 48, id 55097)</td></tr><tr><td>21:04:05.738307</td><td>brutus.net.53 &gt;</td><td>host201.caesar.org.21:</td><td>F 0:0(0) win 2048</td><td>(ttl 48, id 50715)</td></tr><tr><td>21:05:10.399065</td><td>brutus.net.53 &gt;</td><td>host202.caesar.org.21:</td><td>F 0:0(0) win 3072</td><td>(ttl 49, id 32642)</td></tr><tr><td>21:05:16.429001</td><td>brutus.net.53 &gt;</td><td>host202.caesar.org.21:</td><td>F 0:0(0) win 3072</td><td>(ttl 49, id 31501)</td></tr><tr><td>21:09:12.202997</td><td>brutus.net.53 &gt;</td><td>host024.caesar.org.21:</td><td>F 0:0(0) win 2048</td><td>(ttl 52, id 47689)</td></tr><tr><td>21:09:18.215642</td><td>brutus.net.53 &gt;</td><td>host024.caesar.org.21:</td><td>F 0:0(0) win 2048</td><td>(ttl 52, id 26723)</td></tr><tr><td>21:10:22.664153</td><td>brutus.net.53 &gt;</td><td>host003.caesar.org.21:</td><td>F 0:0(0) win 3072</td><td>(ttl 53, id 24838)</td></tr><tr><td>21:10:28.691982</td><td>brutus.net.53 &gt;</td><td>host003.caesar.org.21:</td><td>F 0:0(0) win 3072</td><td>(ttl 53, id 25257)</td></tr><tr><td>21:11:10.213615</td><td>brutus.net.53 &gt;</td><td>host102.caesar.org.21:</td><td>F 0:0(0) win 4096</td><td>(ttl 58, id 61907)</td></tr><tr><td>21:11:10.227485</td><td>host102.caesar.org.21 &gt;</td><td>brutus.net.53:</td><td>R 0:0(0) ack 4294947297</td><td>win 0 (ttl 25, id 38400)</td></tr></table>

3. Bản ghi mạng sau đây thể hiện kiểu quét nào? Hãy hoàn thành câu trả lời của bạn càng chính xác càng tốt, chỉ ra những máy nào bạn nghĩ đã khởi động và những cổng nào bạn nghĩ đang đóng hay mở.

<table><tr><td>Time</td><td>From</td><td>To</td><td>Flags</td><td>Other info</td></tr><tr><td>20:31:49.635055</td><td>IP 127.0.0.1.56331</td><td>&gt;127.0.0.1.22:</td><td colspan="2">Flags [FPU], seq 149982695, win 4096, urg 0, leng</td></tr><tr><td>20:31:49.635123</td><td>IP 127.0.0.1.56331</td><td>&gt;127.0.0.1.80:</td><td colspan="2">Flags [FPU], seq 149982695, win 3072, urg 0, leng</td></tr><tr><td>20:31:49.635162</td><td>IP 127.0.0.1.56331</td><td>&gt;127.0.0.1.25:</td><td colspan="2">Flags [FPU], seq 149982695, win 4096, urg 0, leng</td></tr><tr><td>20:31:49.635200</td><td>IP 127.0.0.1.25</td><td>&gt;127.0.0.1.56331:</td><td colspan="2">Flags [R.], seq 0, ack 149982696, win 0, length 0</td></tr><tr><td>20:31:49.635241</td><td>IP 127.0.0.1.56331</td><td>&gt;127.0.0.1.10000:</td><td colspan="2">Flags [FPU], seq 149982695, win 3072, urg 0, leng</td></tr><tr><td>20:31:49.635265</td><td>IP 127.0.0.1.10000</td><td>&gt;127.0.0.1.56331:</td><td colspan="2">Flags [R.], seq 0, ack 149982696, win 0, length 0</td></tr><tr><td>20:31:50.736353</td><td>IP 127.0.0.1.56332</td><td>&gt;127.0.0.1.80:</td><td colspan="2">Flags [FPU], seq 150048230, win 1024, urg 0, leng</td></tr><tr><td>20:31:50.736403</td><td>IP 127.0.0.1.56332</td><td>&gt;127.0.0.1.22:</td><td colspan="2">Flags [FPU], seq 150048230, win 3072, urg 0, leng</td></tr></table>

4. Một cuộc tấn công DoS phức tạp về mặt thuật toán là gì?

5. Alice muốn liên lạc với trang web www.vu.nl, nhưng mục nhập tên miền này trong máy chủ tên của cô đã bị đánh độc để các gói tin kết thúc ở một cỗ máy do kẻ tấn công điều khiển. Kẻ tấn công có thể thỏa hiệp về tính Bảo mật, Chính trực và Trung thực ở mức độ nào trong các trường hợp sau: ( a) liên lạc không được mã hóa (http) giữa Alice và www.vu.nl, (b) liên lạc được mã hóa (https) giữa Alice và www.vu.nl khi trang web sử dụng chứng chỉ tự ký, (c) liên lạc được mã hóa (https) giữa Alice và www.vu.nl khi trang web sử dụng chứng chỉ được ký bởi một cơ quan chứng nhận hợp pháp?

6. Tường lửa vô trạng ngăn cản các yêu cầu khởi tạo kết nối TCP từ một địa điểm bên ngoài tới bất kỳ máy chủ cục bộ nào. Giải thích tại sao sự phòng thủ này không hiệu quả lắm đối với những kẻ tấn công tinh vi.

7. Giải thích sai sót tỷ lệ cơ sở bằng cách sử dụng phương pháp IDS của câu hỏi trước.

8. Bạn đang thực hiện một cuộc tấn công không theo đường dẫn TCP vào máy Herbert và đã xác định được rằng Herbert đã đăng nhập từ máy của anh ta vào máy phục vụ FTP tại vusec. net (ghi lại: FTP dùng cổng đích 21 cho các lệnh ). Cả hai máy chạy Linux và thực hiện RFC 5961 nguyên thủy, như đã thảo luận trong văn bản. Sử dụng kỹ thuật khai thác TCP không theo đường dẫn, bây giờ bạn cũng muốn khám phá cổng nguồn của kết nối điều khiển FTP (ở đầu Herbert ). Giả sử mọi số cổng đều có thể về nguyên tắc và bạn có thể gửi vô hạn gói tin mỗi giây. Hãy chỉ ra cách chúng ta có thể dùng tìm kiếm nhị phân để tìm số cổng chính xác một cách nhanh chóng. Sử dụng kỹ thuật này, bạn cần gửi bao nhiêu gói tin giả mạo trong trường hợp xấu nhất? Hãy giải thích.

9. Phá vỡ mật mã thay thế đơn chữ cái sau đây. Văn bản thuần túy chỉ bao gồm các chữ cái là một đoạn trích từ một bài thơ của Lewis Carroll.

mvyy bek mnyx n yvjyr snijrh invq n muvjvdt je n idnvy jurhri n fehfevir pyeir oruvdq ki ndq uri jhrnqvdt ed zb jnvy Irr uem rntrhyb jur yeoijrhi ndq jur jkhjyri nyy nqlndpr Jurb nhr mnvjvdt ed jur iuvdtyr mvyy bek pezr ndq wevd jur qndpr mvyy bek, medj bek, mvyy bek, medj bek, mvyy bek wevd jur qndpr mvyy bek, medj bek, mvyy bek, medj bek, medj bek wevd jur qndpr

10. Mật mã afin là phiên bản của mật mã thay thế đơn chữ cái, trong đó các chữ cái có kích thước m được ánh xạ đầu tiên tới các số nguyên trong khoảng từ 0 đến m-1. Sau đó, số nguyên đại diện cho từng chữ cái văn bản thuần tuý được chuyển thành số nguyên đại diện cho chữ cái văn bản mật mã tương ứng. Chức năng mã hoá cho một chữ cái là :

/$\mathrm{E}(x) = (ax + b) \mod m$
/
Trong đó m là kích thước của bảng chữ cái, a và b là chìa khóa của mật mã, và chúng cùng nguyên tố. Trudy phát hiện ra rằng Bob tạo ra một văn bản mật mã bằng cách sử dụng mật mã afin. Cô nhận được một bản sao của văn bản mật mã, và phát hiện ra chữ cái thường gặp nhất của văn bản mật mã là "R", và chữ cái thường gặp thứ hai của văn bản mật mã là "K". Hãy chỉ cho Trudy cách phá mã và lấy được văn bản gốc.

11. Phá vỡ mật mã chuyển vị cột sau đây. Văn bản thô được lấy từ một cuốn sách giáo khoa mạng máy tính phổ biến, vì vậy " kết nối " có thể là một từ. Văn bản thô bao gồm toàn bộ các chữ cái (không có khoảng trống ). Văn bản mật mã được chia thành các khối bốn ký tự để dễ đọc.

Tôi không nhận được tin nhắn của bạn tôi thấy bạn có thể nhận được tin nhắn của bạn tôi có thể nhận được tin nhắn của bạn

Alice sử dụng mật mã chuyển vị để mã hóa các thông điệp của cô cho Bob. Để tăng tính an toàn, cô mã hóa khóa mật mã chuyển vị bằng mật mã thay thế, và giữ mật mã đã được mã hóa trong máy tính của mình. Trudy đã tìm cách lấy được khóa mật mã chuyển vị đã được mã hóa. Liệu Trudy có thể giải mã các thông điệp của Alice cho Bob không? Tại sao hay tại sao không?

Tìm một miếng đệm một lần 77-bit tạo ra dòng chữ "Donald Duck" từ văn bản mật mã của Hình 8-11.

14. Bạn là một điệp viên, và thuận tiện hơn, bạn có một thư viện với vô số sách để tùy ý sử dụng. Người điều hành thư viện cũng có thư viện như vậy để tùy ý sử dụng. Ban đầu, bạn đồng ý sử dụng Chúa tể những chiếc nhẫn như một tập giấy một lần. Hãy giải thích cách bạn có thể sử dụng những tài sản này để tạo ra một tập giấy một lần dài vô hạn.

Mật mã lượng tử đòi hỏi phải có một khẩu súng photon có thể bắn một photon mang 1 bit theo yêu cầu. Trong bài toán này, hãy tính xem một bit chứa bao nhiêu photon trên một liên kết sợi 250-Gbps. Giả sử chiều dài của một photon bằng bước sóng của nó, mà để giải bài toán này là 1 micron. Đồng thời, giả sử tốc độ ánh sáng trong sợi là 1 micron.

/$20\mathrm{cm / nsec}$
/
.   
Nếu Trudy bắt và tái tạo các photon khi mật mã lượng tử đang được sử dụng, cô ấy sẽ làm sai một số trong số chúng và gây ra lỗi xuất hiện trong pad một lần của Bob. Trung bình, phần nào trong số các bit pad một lần của Bob sẽ bị lỗi?
Nguyên lý cơ bản của mật mã học nói rằng mọi thông điệp đều phải có tính dự phòng. Nhưng chúng ta cũng biết rằng tính dự phòng giúp kẻ xâm nhập biết được liệu một khóa đã đoán có đúng hay không. Hãy xem xét hai dạng dự phòng. Thứ nhất, dạng đầu tiên là " dự phòng ". Thứ hai, " dự phòng " là " dự phòng ". Thứ ba, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng ". Thứ tư, " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là " dự phòng " là "

/$n$
/
Thứ hai, cuối cùng

/$n$
/
các bit của thư chứa một băm trên thư. Từ quan điểm bảo mật, hai cái này có tương đương không? Thảo luận câu trả lời của bạn.
Hãy xem xét một hệ thống ngân hàng sử dụng định dạng sau cho các tin nhắn giao dịch: hai byte cho ID người gửi, hai byte cho ID người nhận và bốn byte cho số tiền được chuyển. Các giao dịch được mã hóa trước khi gửi. Bạn có thể thêm gì vào các tin nhắn này để chúng tuân thủ hai nguyên tắc mật mã được thảo luận trong chương này?
Một nhóm người xấu đang làm những việc xấu xa không muốn cảnh sát nghe lén các cuộc liên lạc kỹ thuật số của họ. Để đảm bảo điều này không xảy ra, họ sử dụng một hệ thống tin nhắn được mã hóa đầu cuối sử dụng một mật mã không thể phá vỡ. Hãy nghĩ đến hai cách tiếp cận vẫn có thể cho phép cảnh sát nghe trộm các cuộc trò chuyện của họ.
Giả sử chúng ta có một cỗ máy phá mật mã với một triệu bộ xử lý có thể phân tích một chìa khóa trong một nano giây. Nó sẽ cần đến một bộ xử lý có khả năng phân tích một chìa khóa trong một nano giây.

/$10^{16}$
/
Để đạt được mục tiêu này, chúng ta cần máy tính là một phần của hệ thống AES.

/$10^{16}$
/
Nếu định luật Moore (công suất máy tính tăng gấp đôi sau mỗi 18 tháng) tiếp tục được áp dụng, sẽ mất bao nhiêu năm trước khi một máy tính song song có thể giảm thời gian phá mật mã xuống còn một năm?
AES hỗ trợ khóa 256-bit. AES-256 có bao nhiêu khóa? Hãy xem bạn có thể tìm được một số khóa trong vật lý, hóa học hoặc thiên văn học có cùng kích thước không. Sử dụng Internet để tìm kiếm những con số lớn. Rút ra kết luận từ nghiên cứu của bạn.
22. Hãy xem xét việc xâu chuỗi khối văn bản mật mã. Thay vì một bit 0 đơn lẻ được chuyển thành bit 1, một bit 0 bổ sung được đưa vào luồng văn bản mật mã sau khối

/$C_i$
/
. Kết quả là bao nhiêu văn bản thuần tuý sẽ bị bóp méo?
23. So sánh giữa việc xâu chuỗi khối mật mã và chế độ phản hồi mật mã về số lượng các thao tác mã hóa cần thiết để truyền một tập tin lớn. Cái nào hiệu quả hơn và bằng bao nhiêu?
Alice và Bob đang giao tiếp bằng mật mã khóa công khai. Ai có thể lấy được văn bản gốc, và ai có thể truy xuất được mã khóa công khai.

/$P$
/
, từ

/$E_B(D_A(P))$
/
, và cần phải thực hiện những bước nào?   
25. Vài năm nữa, bạn sẽ là trợ giảng cho Mạng Máy tính. Bạn giải thích cho sinh viên rằng trong mật mã học RSA, khóa công khai và khóa riêng tư bao gồm các khóa sau :

/$(e,n)$
/
và

/$(d,n)$
/
tương ứng. Các giá trị có thể có của

/$e$
/
và

/$d$
/
phụ thuộc vào một giá trị

/$z$
/
,

Một trong những sinh viên nhận xét rằng sơ đồ này là phức tạp không cần thiết, và đề xuất đơn giản hóa nó. Thay vì chọn d là số nguyên tố tương đối với z, d được chọn là số nguyên tố tương đối với n. Sau đó e được tìm thấy sao cho

/$e \times d = 1$
/
Theo cách này, không cần thiết phải có chữ z nữa. Sự thay đổi này ảnh hưởng như thế nào đến nỗ lực cần thiết để giải mật mã?

26. Các khóa RSA của Trudy như sau:

/$n_t = 33$
/
,

/$d_t = 3$
/
,

/$e_t = 7$
/
. Trudy phát hiện ra rằng khóa công khai của Bob là

/$n_b = 33$
/
,

/$e_b = 3$
/
.

(a) Làm thế nào Trudy có thể sử dụng thông tin này để đọc các tin nhắn đã được mã hoá hướng đến Bob?
(b) Dựa trên kết luận của bạn từ phần (a), tính toán số cặp khoá công khai bảo mật cho một cặp khoá cụ thể

/$p$
/
và

/$q$
/
.

Alice và Bob sử dụng mã hóa khóa công khai RSA để liên lạc với nhau. Trudy phát hiện ra rằng Alice và Bob có chung một trong những số nguyên tố được sử dụng để xác định số

/$n$
/
Trong khi đó, Trudy phát hiện ra rằng

/$n_a = p_a \times q$
/
và

/$n_b = p_b \times q$
/
Làm sao Trudy có thể sử dụng thông tin này để phá vỡ mật mã của Alice?

Hình 8-23 cho thấy Alice có thể gửi cho Bob một tin nhắn có chữ ký như thế nào. Nếu Trudy thay thế Bob bằng một tin nhắn có chữ ký, Bob sẽ nhận được một tin nhắn có chữ ký.

/$P$
/
Nhưng chuyện gì sẽ xảy ra nếu Trudy thay thế cả hai

/$P$
/
và chữ ký?

29. Chữ ký số có một nhược điểm tiềm tàng do người dùng lười biếng. Trong các giao dịch thương mại điện tử, một hợp đồng có thể được soạn thảo và người dùng yêu cầu ký mã băm SHA. Nếu người dùng không xác minh được hợp đồng và mã băm tương ứng, người dùng có thể vô tình ký một hợp đồng khác. Giả sử Mafia cố gắng lợi dụng nhược điểm này để kiếm tiền. Họ thiết lập một trang web trả phí (ví dụ: khiêu dâm, cờ bạc, v.v.) và yêu cầu khách hàng mới cho số thẻ tín dụng. Sau đó, họ gửi một hợp đồng nói rằng khách hàng muốn sử dụng dịch vụ của họ và thanh toán bằng thẻ tín dụng và yêu cầu khách hàng ký hợp đồng, biết rằng hầu hết khách hàng sẽ chỉ ký mà không xác minh được hợp đồng và mã băm tương ứng. Hãy chỉ ra cách Mafia có thể mua kim cương từ một thợ kim hoàn trên Internet hợp pháp và tính phí cho những khách hàng không nghi ngờ.

30. Một lớp toán có 25 học sinh. Giả sử tất cả các học sinh đều sinh vào nửa đầu năm học-từ ngày 1 tháng 1 đến ngày 30 tháng 6-thì xác suất có ít nhất hai học sinh trùng ngày sinh là bao nhiêu? Giả sử không ai sinh vào ngày nhuận.

31. Sau khi Ellen thú nhận với Marilyn về việc lừa cô về nhiệm kỳ của Tom, Marilyn đã giải quyết vấn đề này bằng cách ghi nội dung các tin nhắn trong tương lai vào một máy ghi âm và nhờ thư ký mới của cô chỉ việc gõ chúng. Marilyn sau đó lên kế hoạch kiểm tra các tin nhắn trên thiết bị đầu cuối của mình sau khi chúng được nhập để đảm bảo chúng chứa đúng từ của cô. Liệu thư ký mới có thể sử dụng cuộc tấn công vào ngày sinh nhật để làm sai lệch một tin nhắn không, và nếu có thì làm thế nào? Gợi ý: Cô ấy có thể.

32. Hãy xem xét nỗ lực thất bại của Alice trong việc lấy khóa công khai của Bob trong Hình 8-25. Giả sử Bob và Alice đã chia sẻ một khóa bí mật, nhưng Alice vẫn muốn có khóa công khai của Bob. Liệu có cách nào để lấy được nó một cách an toàn không? Nếu có, làm thế nào?

33. Alice muốn liên lạc với Bob bằng cách sử dụng mật mã khoá công khai. Cô thiết lập một kết nối với một người mà cô hy vọng là Bob. Cô hỏi anh ta về khoá công khai của mình và anh ta gửi cho cô ta bằng văn bản thuần tuý cùng với một chứng chỉ X.509 có chữ ký của CA gốc. Alice đã có khoá công khai của CA gốc. Alice phải thực hiện những bước nào để xác minh rằng cô đang nói chuyện với Bob? Giả sử rằng Bob không quan tâm anh ta đang nói chuyện với ai (ví dụ, Bob là một dịch vụ công).

Giả sử một hệ thống sử dụng PKI dựa trên một hệ thống phân cấp cấu trúc cây của các CA. Alice muốn giao tiếp với Bob và nhận được một chứng nhận từ Bob được ký bởi một CA X sau khi thiết lập một kênh giao tiếp với Bob. Giả sử Alice chưa bao giờ nghe nói đến X. Alice phải thực hiện những bước nào để xác minh rằng cô đang nói chuyện với Bob?
35. Liệu IPsec sử dụng AH có thể được sử dụng trong chế độ vận chuyển nếu một trong các máy nằm sau một hộp NAT? Hãy giải thích câu trả lời của bạn.
36. Alice muốn gửi một tin nhắn cho Bob bằng mã băm SHA-2. Cô ấy sẽ trao đổi với bạn về thuật toán chữ ký thích hợp cần sử dụng. Bạn có gợi ý gì không?
37. Sử dụng HMAC có ưu điểm hơn so với RSA để ký mã hiệu SHA-2.
38. Hãy cho một lý do tại sao tường lửa có thể được cấu hình để kiểm tra lưu lượng truy cập vào. Hãy cho một lý do tại sao nó có thể được cấu hình để kiểm tra lưu lượng truy cập ra. Bạn có nghĩ rằng việc kiểm tra có khả năng thành công không?
39. Giả sử một tổ chức sử dụng một mạng VPN an toàn để kết nối an toàn các trang web của mình qua Internet. Jim, một người dùng trong tổ chức, sử dụng mạng VPN để liên lạc với sếp của mình, Mary. Hãy mô tả một kiểu liên lạc giữa Jim và Mary mà không cần sử dụng mã hóa hoặc các cơ chế bảo mật khác, và một kiểu liên lạc khác mà cần mã hóa hoặc các cơ chế bảo mật khác. Xin hãy giải thích câu trả lời của bạn.
40. Thay đổi một thông điệp trong giao thức của Hình 8-31 một cách nhỏ để nó chống lại sự phản hồi. Giải thích tại sao sự thay đổi của bạn có hiệu quả.
41. Việc trao đổi khóa Diffie-Hellman đang được sử dụng để thiết lập một khóa bí mật giữa Alice và Bob. Alice gửi Bob (227, 5, 82).

/$x$
/
, là 12, và con số bí mật của Bob,

/$y$
/
, là 3. Hãy cho thấy Alice và Bob tính toán khóa bí mật như thế nào.
42. Nếu Alice và Bob chưa bao giờ gặp nhau, không chia sẻ bí mật nào và không có chứng chỉ nào, họ vẫn có thể thiết lập một khóa bí mật dùng chung bằng cách sử dụng thuật toán Diffie-Hellman. Hãy giải thích tại sao rất khó để bảo vệ mình trước một cuộc tấn công của kẻ-giữa-con-người.
43. Trong giao thức của Hình 8-36, tại sao

/$A$
/
được gửi ở dạng bản rõ cùng với khóa phiên được mã hóa?   
44. Các dấu thời gian và dấu hiệu không được sử dụng để bảo mật, tính chính trực, tính sẵn sàng, xác thực hay không chối bỏ? Hãy giải thích câu trả lời của bạn.
( 217) Trong giao thức của Hình 8-36, chúng tôi đã chỉ ra rằng bắt đầu mỗi tin nhắn văn bản thuần túy với 32 bit là một rủi ro bảo mật. Giả sử mỗi tin nhắn bắt đầu bằng một số ngẫu nhiên cho mỗi người dùng, thực tế là một khóa bí mật thứ hai chỉ người dùng và KDC biết. Liệu điều này có loại bỏ được cuộc tấn công văn bản thuần túy đã biết không? Tại sao? '
46. Tính bảo mật, tính toàn vẹn, tính sẵn sàng, tính xác thực và tính không chối bỏ là những đặc tính bảo mật cơ bản. Đối với mỗi đặc tính này, cần giải thích liệu mật mã khóa công khai có thể cung cấp được không. Nếu có, cần giải thích cách thức thực hiện.
47. Hãy xem xét các vấn đề bảo mật cơ bản được liệt kê trong bài toán trên. Đối với mỗi đặc tính này, hãy giải thích xem liệu có thể cung cấp thông tin bằng cách nhập tin nhắn hay không. Nếu có, hãy giải thích bằng cách nào.

48. Trong giao thức Needham-Schroeder, Alice tạo ra hai thử thách,

/$R_A$
/
và

/$R_{A2}$
/
Có vẻ như quá sức. Liệu một người có thể không làm được việc này?
49. Giả sử một tổ chức sử dụng Kerberos để xác thực. Về mặt bảo mật và tính sẵn có của dịch vụ, nếu AS hoặc TGS bị giảm thì ảnh hưởng sẽ là gì?
50. Alice đang sử dụng giao thức xác thực khóa công khai của Hình 8-40 để xác thực giao tiếp với Bob. Tuy nhiên, khi gửi tin nhắn 7, Alice quên mã hóa.

/$R_B$
/
. Bây giờ Trudy đã biết giá trị của

/$R_B$
/
Liệu Alice và Bob có cần lặp lại quy trình xác thực với các thông số mới để đảm bảo an toàn liên lạc? Hãy giải thích câu trả lời của bạn.
51. Trong giao thức xác thực khóa công khai của Hình 8-40, trong tin nhắn 7,

/$R_B$
/
được mã hóa bằng

/$K_S$
/
Liệu việc mã hóa này có cần thiết hay nó sẽ đủ để gửi lại dưới dạng văn bản thuần túy? Hãy giải thích câu trả lời của bạn.
52. Thiết bị đầu cuối tại điểm bán hàng sử dụng thẻ sọc từ và mã PIN có một lỗi nghiêm trọng: Thương nhân độc hại có thể sửa đổi thiết bị đọc thẻ của mình để ghi lại toàn bộ thông tin trên thẻ và mã PIN nhằm đăng tải thêm các giao dịch (giả mạo) trong tương lai. Thiết bị đầu cuối thế hệ mới sẽ sử dụng thẻ có CPU, bàn phím đầy đủ và hiển thị nhỏ trên thẻ. Phải xây dựng một giao thức cho hệ thống này mà thương nhân độc hại không thể phá vỡ.
53. Bạn nhận được email từ ngân hàng nói rằng hành vi bất thường đã được phát hiện trên tài khoản của bạn. Tuy nhiên, khi bạn theo đường dẫn được đính kèm trong email và đăng nhập vào trang web của họ, nó không hiển thị bất kỳ giao dịch nào. Bạn đăng xuất trở lại. Có lẽ đó là một sai lầm. Một ngày sau, bạn quay lại trang web của ngân hàng và đăng nhập. Lần này, nó cho thấy tất cả tiền của bạn đã được chuyển vào một tài khoản không xác định. Điều gì đã xảy ra?
54. Đưa ra hai lý do tại sao PGP nén tin nhắn.   
55. Có thể đa dịch một tin nhắn PGP không? Những hạn chế nào sẽ được áp dụng?
56. Giả sử rằng mọi người trên Internet đều sử dụng PGP, liệu một tin nhắn PGP có thể được gửi tới một địa chỉ Internet tùy ý và được giải mã chính xác bởi tất cả những người liên quan? Hãy thảo luận câu trả lời của bạn.
57. Giao thức truyền dữ liệu SSL có hai nonces và một chìa khóa dự phòng. Giá trị của việc sử dụng các nonces, nếu có, là bao nhiêu?
58. Hãy xem xét một hình ảnh của

/$2048 \times 1536$
/
Bạn muốn ẩn một tập tin có kích cỡ 2.5 MB. Bạn có thể ẩn bằng phương pháp thủ công phần nào trong ảnh này? Bạn có thể ẩn phần nào nếu bạn đã nén tập tin thành một phần tư kích cỡ ban đầu? Hiển thị các phép tính của bạn.
Hình 8-52 (b) chứa đoạn văn ASCII của năm vở kịch của Shakespeare. Liệu có thể giấu âm nhạc trong ngựa vằn thay vì văn bản? Nếu có, nó sẽ hoạt động như thế nào và bạn có thể giấu bao nhiêu trong hình này? Nếu không, tại sao không?
60. Bạn được đưa ra một tập tin văn bản có kích cỡ 60 MB, mà sẽ được ẩn bằng phương pháp steganography (đoạn mã) trong các bit thứ tự thấp của mỗi màu trong một tập tin ảnh. Ảnh cần thiết kích cỡ nào để mã hóa toàn bộ tập tin? Ảnh cần thiết kích cỡ nào nếu tập tin được nén trước đến một phần ba kích cỡ gốc? Hãy trả lời bằng điểm ảnh, và hiển thị phép tính của bạn. Giả sử rằng các ảnh có tỉ lệ khung hình là 3: 2, v. d. , nếu bạn muốn ẩn một ảnh nào đó, hãy dùng tùy chọn % 1 .

/$3000 \times 2000$
/
pixel.

61. Alice là một người dùng nặng tay một nhà gửi thư nặc danh loại 1. Cô sẽ đăng nhiều tin nhắn lên nhóm tin yêu thích của mình, alt.fanclub.alice, và mọi người sẽ biết tất cả đều là của Alice vì chúng đều mang cùng một bút danh. Giả sử rằng nhà gửi thư hoạt động đúng, Trudy không thể mạo danh Alice. Sau khi tất cả các nhà gửi thư loại 1 đều bị đóng cửa, Alice chuyển sang một nhà gửi thư cypherpunk và bắt đầu một chủ đề mới trong nhóm tin của mình. Tìm cách để cô ngăn Trudy đăng tin nhắn mới lên nhóm tin, giả mạo Alice.
62. Năm 2018, các nhà nghiên cứu tìm thấy hai điểm yếu trong các bộ xử lý hiện đại mà họ gọi là Spectre và Meltdown. Tìm hiểu cách thức tấn công Meltdown hoạt động và giải thích nguyên tắc bảo mật nào không được tuân thủ đầy đủ bởi các nhà thiết kế bộ xử lý, gây ra sự ra đời của các điểm yếu này. Giải thích câu trả lời của bạn. Đưa ra động cơ khả dĩ để không tuân thủ nghiêm ngặt các nguyên tắc này.
63. Khi ra nước ngoài, bạn kết nối với mạng WiFi trong khách sạn bằng một mật khẩu duy nhất. Giải thích cách kẻ tấn công nghe trộm thông tin liên lạc của bạn.
64. Tìm kiếm trên Internet một số vụ án liên quan đến quyền tác giả và quyền sử dụng hợp lý và viết một báo cáo dài một trang tóm tắt những phát hiện của bạn.
65. Viết một chương trình mã hóa đầu vào của nó bằng cách XOR nó bằng một keystream. Tìm hoặc viết một chương trình tạo số ngẫu nhiên tốt nhất có thể để tạo ra keystream. Chương trình nên hoạt động như một bộ lọc, lấy văn bản thuần túy trên đầu vào tiêu chuẩn và tạo ra văn bản mật mã trên đầu ra tiêu chuẩn (và ngược lại ). Chương trình nên lấy một tham số, chìa khóa để tạo ra các chương trình tạo số ngẫu nhiên.
66. Viết một thủ tục để tính toán mã băm SHA-2 của một khối dữ liệu. Thủ tục này nên có hai tham số: một con trỏ tới bộ đệm đầu vào và một con trỏ tới bộ đệm đầu ra 20 byte. Để xem đặc tả chính xác của SHA-2, hãy tìm kiếm trên Mạng FIPS 180-1, đó là đặc tả đầy đủ.
67. Ghi một hàm nhận luồng ký tự ASCII và mã hóa đầu vào này bằng mật mã thay thế với chế độ Cipher Block Chaining (chọn lọc khối mật mã ). Kích cỡ khối nên là 8 byte. Chương trình nên lấy văn bản thô từ đầu vào tiêu chuẩn và in văn bản mật mã trên đầu ra tiêu chuẩn. Đối với vấn đề này, bạn có quyền chọn bất kỳ hệ thống hợp lý nào để xác định rằng đã tới cuối đầu vào, và/hoặc khi nào nên thêm đệm để hoàn thành khối. Bạn có thể chọn bất kỳ định dạng đầu ra nào, miễn là nó rõ ràng. Chương trình nên nhận hai tham số:

1. Một con trỏ tới vectơ khởi tạo; và   
2. Một con số,

/$k$
/
, đại diện cho sự thay đổi mật mã thay thế, sao cho mỗi ký tự ASCII sẽ được mã hóa bởi

/$k$
/
ký tự đứng trước nó trong bảng chữ cái.

Ví dụ, nếu x = 3, thì "A" được mã hoá bởi "D", "B" được mã hoá bởi "E", v.v. Đưa ra giả định hợp lý liên quan đến việc đạt được ký tự cuối cùng trong bộ ASCII. Đảm bảo ghi rõ trong mã của bạn bất kỳ giả định nào bạn đưa ra về thuật toán nhập và mã hoá.

# 9

# DANH SÁCH ĐỌC VÀ THƯ VIỆN

Giờ chúng ta đã hoàn thành phần nghiên cứu về mạng máy tính, nhưng đây mới chỉ là phần mở đầu. Nhiều chủ đề thú vị đã không được xử lý chi tiết như mong đợi, và một số chủ đề khác đã bị bỏ qua hoàn toàn do thiếu chỗ. Trong chương này, chúng tôi sẽ đưa ra một số gợi ý để đọc tiếp và danh mục tham khảo, vì lợi ích của độc giả muốn tiếp tục nghiên cứu về mạng máy tính.

# 9.1 GỢI Ý ĐỌC THÊM

Có một tài liệu rộng lớn về tất cả các khía cạnh của mạng máy tính. Hai tạp chí xuất bản các bài báo trong lĩnh vực này là Giao dịch IEEE/ACM về Mạng và Tạp chí IEEE về các khu vực được chọn trong Commun..

Các tạp chí định kỳ của Nhóm quan tâm đặc biệt về Truyền thông dữ liệu (SIGCOMM) và Cơ động của các hệ thống, người dùng, dữ liệu và tính toán (SIGMOBILE) xuất bản nhiều bài báo quan tâm, đặc biệt là về các chủ đề mới nổi. Chúng là Đánh giá truyền thông máy tính và Đánh giá điện toán di động và Commun.

IEEE cũng xuất bản ba tạp chí-IEEE Internet Computing, IEEE Network Magazine, và IEEE Communications Magazine-bao gồm các cuộc khảo sát, hướng dẫn, và các tình huống nghiên cứu về mạng. Hai tạp chí đầu tiên nhấn mạnh kiến trúc, các tiêu chuẩn, và phần mềm, và tạp chí cuối cùng hướng tới công nghệ truyền thông (quang học sợi, vệ tinh, và vân vân).

Có một số hội nghị hàng năm hoặc sáu tháng thu hút nhiều bài báo trên mạng. Đặc biệt, hãy tìm hội nghị SIGCOMM, NSDI

(Hội nghị chuyên đề về thiết kế và thực hiện hệ thống mạng), MobiSys (Hội nghị về hệ thống, ứng dụng và dịch vụ di động), SOSP (Hội nghị chuyên đề về nguyên tắc hệ điều hành) và OSDI (Hội nghị chuyên đề về thiết kế và thực hiện hệ điều hành).

Dưới đây là một số gợi ý để bạn đọc bổ sung, tập trung vào các chương của cuốn sách này. Một số gợi ý là sách hoặc các chương trong sách, kèm theo một số hướng dẫn và khảo sát. Tài liệu tham khảo đầy đủ được liệt kê tại Mục 9.2.

# 9.1.1 Giới thiệu và Tác phẩm chung

Comer, Sách Internet, tái bản lần thứ 4.

Bất cứ ai muốn tìm một phần giới thiệu dễ hiểu về Internet đều nên xem ở đây. Comer mô tả lịch sử, sự phát triển, công nghệ, giao thức và dịch vụ của Internet theo những điều mà người mới bắt đầu có thể hiểu được, nhưng có quá nhiều tài liệu được đề cập đến nên cuốn sách cũng rất thú vị đối với những độc giả chuyên ngành.

Đánh giá giao tiếp máy tính, Số phát hành kỷ niệm 50 năm, tháng 10 năm 2019

ACM SIGCOMM đã 50 tuổi vào năm 2019, và số đặc biệt này sẽ xem xét những ngày đầu và cách mạng và SIGCOMM đã thay đổi trong những năm qua. Một số ghế SIGCOMM đầu tiên đã viết các bài báo về cách mọi thứ đã và nên đi đến đâu trong tương lai. Một chủ đề khác là mối quan hệ giữa nghiên cứu học thuật về mạng và ngành công nghiệp. Sự phát triển của bản tin cũng được thảo luận.

Crocker, S. D., "The Arpanet và ảnh hưởng của nó đến tình trạng mạng lưới"

Để kỷ niệm 50 năm thành lập ARPANET, tiền thân của Internet, IEEE Computer đã mời sáu nhà thiết kế của ARPANET tham dự một cuộc họp bàn tròn (ảo) để thảo luận về ARPANET và tác động (lớn) của nó đối với thế giới. Các nhà thiết kế có mặt tại cuộc họp bàn tròn là Ben Barker, Vint Cerf, Steve Crocker, Bob Kahn Len Kleinrock và Jeff Rulifson. Cuộc thảo luận đầy những hiểu biết thú vị, bao gồm cả thực

Crovella và Krishnamurthy, Đo lường Internet

Làm thế nào chúng ta biết được Internet hoạt động tốt đến mức nào? Câu hỏi này không phải là dễ trả lời bởi vì không ai chịu trách nhiệm về Internet. Cuốn sách này mô tả các kỹ thuật đã được phát triển để đo lường hoạt động của Internet, từ cơ sở hạ tầng mạng đến các ứng dụng.

IEEE Internet Computing, tháng 1-tháng 2. 2000

Ấn bản đầu tiên của IEEE Internet Computing trong thiên niên kỷ mới đã làm chính xác những gì bạn mong đợi: nó hỏi những người đã giúp tạo ra Internet trong

Các chuyên gia là Paul Baran, Lawrence Roberts, Leonard Kleinrock, Stephen Crocker, Danny Cohen, Bob Metcalfe, Bill Gates, Bill Joy và những người khác. Hãy xem những dự đoán của họ đã diễn ra tốt đẹp như thế nào hai thập kỷ sau đó.

Kurose và Ross, Mạng máy tính: Cách tiếp cận từ trên xuống

Cuốn sách này có nội dung tương tự như cuốn sách này ngoại trừ việc sau một chương giới thiệu, nó bắt đầu từ đầu của ngăn xếp giao thức (lớp ứng dụng) và đi xuống đến lớp liên kết. Không có chương nào về lớp vật lý, nhưng có các chương riêng biệt về bảo mật và đa phương tiện.

McCullough: Internet đã thay đổi như thế nào: từ Netscape đến iPhone

Đối với bất kỳ ai quan tâm đến lịch sử dễ dàng của Internet từ đầu những năm 1990 cho đến nay, đây là nơi để xem. Nó bao gồm nhiều công ty và thiết bị đã đóng vai trò quan trọng trong sự phát triển và tăng trưởng của Internet, bao gồm Netscape, Internet Explorer, AOL, Yahoo, Amazon, Google, Napster, Netflix, PayPal, Facebook và iPhone.

Naughton, Lược Sử Tương Lai

Ai đã phát minh ra Internet? Nhiều người đã nhận được sự công nhận. Và đúng như vậy, vì nhiều người đã góp phần vào nó, theo nhiều cách khác nhau. Paul Baran, người đã viết một báo cáo mô tả chuyển mạch gói, những người tại nhiều trường đại học khác nhau đã thiết kế kiến trúc ARPANET, những người tại BBN đã lập trình các IMP đầu tiên, Bob Kahn và Vint Cerf đã phát minh ra TCP/IP, v. v. Những cuốn sách này kể câu chuyện về Internet, ít nhất là cho đến năm 2000, đầy những giai thoại.

Severance, Giới thiệu về Mạng: Internet hoạt động như thế nào

Nếu bạn muốn tìm hiểu về mạng chỉ trong 100 trang, thay vì 1000 trang, thì đây là nơi để bạn tìm hiểu. Nó là một cách đọc nhanh chóng, dễ dàng và tiếp cận được hầu hết các chủ đề chính, bao gồm kiến trúc mạng, lớp liên kết, IP, DNS, lớp vận chuyển, lớp ứng dụng, SSL và mô hình OSI. Các hình vẽ tay rất thú vị.

# 9.1.2 Lớp vật lý

Boccardi và cộng sự, “Năm hướng công nghệ đột phá cho 5G”

Những người đề xuất mạng di động 5G nói rằng chúng sẽ thay đổi thế giới. Nhưng bằng cách nào? Bài báo này nói về năm cách 5G có thể phá vỡ. Chúng bao gồm kiến trúc lấy thiết bị làm trung tâm, sử dụng sóng mm, MIMO, thiết bị thông minh hơn và hỗ trợ tự nhiên cho giao tiếp giữa máy móc với máy móc.

Hu và Li, “Internet dựa trên vệ tinh: Hướng dẫn”

Truy cập Internet qua vệ tinh khác với sử dụng đường truyền mặt đất. Không chỉ có vấn đề về độ trễ, mà việc định tuyến và chuyển mạch cũng khác nhau. Trong bài báo này, các tác giả nghiên cứu các vấn đề liên quan đến việc sử dụng vệ tinh để truy cập Internet.

Hui, Giới thiệu về Truyền thông Cáp quang

Tiêu đề tóm gọn lại rất tốt. Có các chương về sợi quang, nguồn sáng, máy dò, bộ khuếch đại quang học, hệ thống truyền dẫn quang học, và nhiều chương nữa. Nó hơi mang tính kỹ thuật, vì vậy cần có một nền tảng kỹ thuật để hiểu đầy đủ nó.

Lamparter và cộng sự, “Đa Gigabit qua Mạng truy cập đồng”

Mọi người đều đồng ý rằng cách tốt nhất để cung cấp dữ liệu tốc độ cao cho gia đình là cáp quang cho gia đình. Tuy nhiên, tái kết nối thế giới là một đề xuất đắt đỏ. Trong bài báo này, các tác giả thảo luận về các dạng kết nối lai có thể có ý nghĩa hơn trong ngắn hạn và trung hạn, bao gồm cả cáp quang cho tòa nhà, đưa cáp vào các tòa nhà lớn (các tòa nhà chung cư và tòa nhà văn phòng, nhưng sử dụng lại dây cáp và cơ sở hạ tầng hiện có trong các tòa nhà.

Pearson, Truyền thông sợi quang cho người mới bắt đầu: Những điều cơ bản

Nếu bạn muốn tìm hiểu thêm về sợi quang trong thời gian gấp, cuốn sách nhỏ 42 trang này có thể phù hợp với bạn. Nó thảo luận về lý do tại sao sợi quang là con đường đi, các loại tín hiệu, quang điện tử, thiết bị thụ động, chế độ sợi, cáp, đầu nối, đầu nối và thử nghiệm.

Stockman và Coomans, "Fiber to the Tap: Đẩy mạng cáp đồng trục đến giới hạn của chúng"

Các tác giả tin rằng giới hạn của mạng truyền hình cáp chưa đạt được, và có thể lên tới nhiều gigabit/giây. Trong bài báo này, họ thảo luận về các phần khác nhau của hệ thống cáp và cách họ nghĩ có thể đạt được tốc độ như vậy. Bài báo đòi hỏi một số kiến thức cơ bản về kỹ thuật để hiểu đầy đủ về nó.

# 9.1.3 Lớp liên kết dữ liệu

Lin và Costello, Mã hóa kiểm soát lỗi, tái bản lần thứ 2.

Các mã để phát hiện và sửa lỗi là trung tâm của các mạng máy tính đáng tin cậy. Cuốn sách giáo khoa phổ biến này giải thích một số mã quan trọng nhất, từ các mã Hamming tuyến tính đơn giản đến các mã kiểm tra tính chẵn lẻ mật độ thấp phức tạp hơn. Nó cố gắng làm như vậy với đại số tối thiểu cần thiết, nhưng vẫn còn nhiều.

Kurose và Ross, Mạng máy tính

Chương 6 của cuốn sách này là về lớp liên kết dữ liệu. Nó cũng bao gồm một phần về chuyển đổi trong các trung tâm dữ liệu.

Stallings, Dữ liệu và Truyền thông Máy tính, tái bản lần thứ 10.

Phần hai bao gồm truyền dữ liệu kỹ thuật số và một loạt các liên kết, bao gồm phát hiện lỗi, kiểm soát lỗi với truyền lại và kiểm soát dòng chảy.

# 9.1.4 Lớp con kiểm soát truy cập trung bình

Alloulah và Huang, “Hệ thống trong nhà có sóng milimet trong tương lai”

Khi tần số vô tuyến ở và dưới 5 GHz bị tắc nghẽn, các kỹ sư truyền thông đang tìm kiếm tần số cao hơn để có được băng thông không sử dụng nhiều hơn. Phần 30-300 GHz của phổ có khả năng có sẵn, nhưng ở những tần số đó sóng vô tuyến bị hấp thụ bởi nước (ví dụ như mưa) làm cho chúng phù hợp hơn để sử dụng trong nhà. Bài báo này thảo luận về một số vấn đề và ứng dụng cho 802.11ad và các hệ thống khác hoạt động bằng sóng mm này.

Bing, Công nghệ và ứng dụng Wi-Fi

IEEE 802.11 đã trở thành tiêu chuẩn cho giao tiếp không dây, và cuốn sách này là một tài liệu tham khảo tốt cho độc giả thú vị trong việc tìm hiểu thêm về nó. Cuốn sách bao gồm các dải tần số, hệ thống đa ăng ten, và các tiêu chuẩn 802.11 khác nhau. Nó cũng xem xét các lựa chọn thay thế như LTE-U và LAA. Nó kết thúc bằng một chương về kỹ thuật điều chế.

Colbach, Hướng dẫn Bluetooth: Thiết kế, Giao thức và Thông số kỹ thuật cho BLE

Bluetooth được sử dụng rộng rãi để kết nối các thiết bị di động bằng cách sử dụng tín hiệu vô tuyến tầm ngắn. Cuốn sách này sẽ thảo luận chi tiết về Bluetooth, bao gồm kiến trúc, giao thức và ứng dụng của nó. Bluetooth 1.0 thông qua Bluetooth 5 cũng được đề cập.

Kasim, Cung cấp Ethernet của nhà cung cấp dịch vụ

Ngày nay, Ethernet không chỉ là một công nghệ vùng cục bộ. Thời trang mới là sử dụng Ethernet như một liên kết đường dài cho Ethernet cấp sóng mang. Cuốn sách này tập hợp các bài tiểu luận để đi sâu vào chủ đề này.

Perlman, Kết nối, tái bản lần thứ 2.

Để có được một cách giải quyết có thẩm quyền nhưng thú vị về cầu, bộ định tuyến và định tuyến nói chung, cuốn sách của Perlman là nơi để xem xét. Tác giả đã thiết kế các thuật toán được sử dụng trong IEEE 802 trải dài trên cây cầu và bà là một trong những chuyên gia hàng đầu thế giới về các khía cạnh khác nhau của mạng.

Spurgeon và Zimmerman, Ethernet: Hướng dẫn dứt khoát, tái bản lần thứ 2.

Sau một số tài liệu giới thiệu về cáp, khung, đàm phán và điện trên Ethernet và các hệ thống tín hiệu, có các chương về các hệ thống Ethernet 10-Mbs, 100-Mbps, 1000-Mbps, 10-Gbps, 40-Gbps và 100-Gbps. Rồi đến các chương về cáp, chuyển mạch, hiệu suất và khắc phục sự cố. Đây là một cuốn sách thực hành hơn là lý thuyết.

# 9.1.5 Lớp Mạng

Comer, Kết nối mạng với TCP/IP, Tập. 1, tái bản lần thứ 5.

Comer đã viết tác phẩm cuối cùng về bộ giao thức TCP/IP, hiện đang trong phiên bản thứ năm. Hầu hết nửa đầu tiên đề cập đến IP và các giao thức liên quan trong lớp mạng. Các chương khác chủ yếu đề cập đến các lớp cao hơn và cũng đáng đọc.

Hallberg, Chất lượng dịch vụ trong mạng gói hiện đại

Phần lớn lưu lượng truy cập Internet là đa phương tiện, khiến chất lượng dịch vụ trở thành một lĩnh vực nóng. Cuốn sách này đề cập đến nhiều chủ đề liên quan, bao gồm các dịch vụ tích hợp, dịch vụ phân biệt, xếp hàng và lập lịch gói, tránh tắc nghẽn, đo lường chất lượng dịch vụ, v. v...

Grayson và cộng sự, Thiết kế IP cho Mạng di động

Mạng điện thoại và Internet đang trên đà va chạm, với mạng điện thoại di động đang được triển khai với IP bên trong. Cuốn sách này sẽ chỉ ra cách thiết kế một mạng sử dụng các giao thức IP hỗ trợ dịch vụ điện thoại di động.

Nucci và Papagiannaki, Thiết kế, Đo lường và Quản lý Mạng IP Quy mô lớn

Chúng ta đã nói rất nhiều về cách mạng hoạt động, nhưng không phải là cách bạn thiết kế, triển khai và quản lý một mạng nếu bạn là một ISP. Cuốn sách này sẽ lấp đầy khoảng trống đó, xem xét các phương pháp hiện đại cho kỹ thuật giao thông và cách ISP cung cấp dịch vụ bằng cách sử dụng mạng.

Perlman, Kết nối, tái bản lần thứ 2.

Trong Chương 12 đến Chương 15, Perlman mô tả nhiều vấn đề liên quan đến thiết kế thuật toán định tuyến unicast và multicast, cho cả mạng diện rộng và mạng LAN. Nhưng phần hay nhất của cuốn sách là Chương 18, trong đó tác giả rút ra nhiều năm kinh nghiệm về giao thức mạng thành một chương giàu thông tin và thú vị. Đối với các nhà thiết kế giao thức, việc đọc chương này là bắt buộc.

Stevens, Minh họa TCP/IP, Tập. 1

Các chương 3-10 cung cấp một cách xử lý toàn diện IP và các giao thức liên quan (ARP, RARP và ICMP), được minh hoạ bằng các ví dụ.

Feamster và cộng sự. “Con đường đến SDN”

Bài khảo sát này mô tả lịch sử tri thức và nguồn gốc của các mạng được xác định bằng phần mềm, bắt nguồn từ sự kiểm soát tập trung của mạng điện thoại. Nó cũng khám phá các điều kiện khác nhau, kỹ thuật và chính trị, dẫn đến sự gia tăng của SDN vào cuối những năm 2000.

Swami và cộng sự, “Cơ chế phòng chống DDoS dựa trên mạng được xác định bằng phần mềm”

Phần mềm xác định mạng tương tác với bảo mật, cụ thể là tấn công DDoS theo hai cách. Thứ nhất, mã SDN có thể tự nó là mục tiêu tấn công. Thứ hai, mã SDN có thể giúp bảo vệ mạng chống lại các cuộc tấn công DDoD. Bài khảo sát này xem xét nhiều bài báo giải quyết cả hai vấn đề này.

# Varghese, Thuật toán mạng

Chúng ta đã dành nhiều thời gian để nói về cách các bộ định tuyến và các thành phần mạng khác tương tác với nhau. Cuốn sách này khác: nó nói về cách các bộ định tuyến được thiết kế để chuyển tiếp các gói tin ở tốc độ phi thường. Để có cái nhìn sâu sắc về vấn đề này và các câu hỏi liên quan, đây là cuốn sách để đọc. Tác giả là một chuyên gia về các thuật toán thông minh được sử dụng trong thực tế để triển khai các thành phần mạng tốc độ cao trong phần mềm và phần cứng.

# 9.1.6 Lớp vận chuyển

Comer, Kết nối mạng với TCP/IP, Tập. 1, tái bản lần thứ 5.

Như đã đề cập ở trên, Comer đã viết tác phẩm cuối cùng về bộ giao thức TCP/IP. Nửa sau của cuốn sách là về UDP và TCP.

Pyles và cộng sự, Hướng dẫn về TCP/IP: IPv6 và IPv4

Một cuốn sách khác về TCP, IP, và các giao thức liên quan.Ngược lại với những cuốn khác, cuốn sách này có khá nhiều tài liệu về IPv6, bao gồm các chương về chuyển sang IPv6 và triển khai IPv6.

Stevens, Minh họa TCP/IP, Tập. 1

Các chương 17-24 cung cấp một cách xử lý toàn diện TCP được minh hoạ bằng các ví dụ.

Feamster và Livingood, "Đo tốc độ Internet: Những thách thức hiện tại và khuyến nghị trong tương lai"

Các tác giả thảo luận về những thách thức liên quan đến đo tốc độ Internet khi các mạng truy cập tiếp tục phát triển nhanh hơn. Để đọc thêm về chủ đề này, bài báo mô tả các nguyên tắc thiết kế đo tốc độ Internet và những thách thức trong lĩnh vực này sẽ tiếp tục phát triển khi các mạng truy cập phát triển nhanh hơn.

# 9.1.7 Lớp ứng dụng

Ahsan và a., “Tiến tới Hollywood”

DASH và HLS sử dụng HTTP để tương thích với Web, nhưng cả hai đều được xây dựng trên TCP, ưu tiên giao hàng theo đơn hàng đáng tin cậy hơn giao hàng kịp thời. Bài báo này cho thấy bằng cách sử dụng một biến thể của TCP, hiệu suất phát video trực tuyến có thể được cải thiện tại các quầy hàng do chặn trực tuyến có thể được loại bỏ.

Berners-Lee và cộng sự, “The World Wide Web”

Hãy cùng xem lại một chuyến đi về quá khứ để tìm hiểu quan điểm về Web và nơi mà nó đang đi bởi người phát minh ra nó và một số đồng nghiệp của ông tại CERN. Bài báo tập trung vào kiến trúc Web, URL, HTTP và HTML, cũng như các hướng đi trong tương lai, và so sánh nó với các hệ thống thông tin phân tán khác.

Chakraborty và cộng sự, Công nghệ VoIP: Ứng dụng và thách thức

Hệ thống điện thoại analog ngày nay đang dần chết đi hoặc ở một số nước đã chết. Nó đang được thay thế bằng VoIP. Nếu bạn quan tâm đến cách thức hoạt động của VoIP, đây là nơi thích hợp để tìm hiểu. Trong số các chủ đề được đề cập có công nghệ VoIP, giao thức, vấn đề chất lượng dịch vụ, VoIP qua không dây, hiệu suất, tối ưu hóa, giải quyết tắc nghẽn, v. v...

Dizdarevic và cộng sự, " Một cuộc khảo sát về các giao thức truyền thông cho Internet vạn vật "

Internet Vạn Vật là một chủ đề sắp ra mắt nhưng các giao thức để " mọi thứ " giao tiếp với máy chủ và đám mây bị phân mảnh. Thông thường chúng chạy trong lớp ứng dụng phía trên TCP, nhưng có rất nhiều trong số chúng, bao gồm REST HTTP, MQTT, CoAP, AMQP, DDS, XMPP, và thậm chí HTTP/2.0. Bài báo này thảo luận về tất cả chúng và xem xét các vấn đề như hiệu suất, độ trễ, năng lượng, bảo

Truy cập ngày 27 tháng 10 năm 2012. ^ Goralski, The Illustrated Network: How TCP/IP Works in a Modern Network

Tiêu đề của cuốn sách này có phần gây hiểu nhầm. Trong khi TCP chắc chắn được đề cập chi tiết, thì nhiều giao thức mạng và công nghệ khác cũng vậy. Trong số các chủ đề khác, nó bao gồm các giao thức và lớp, TCP/IP, công nghệ liên kết, mạng quang học, IPv4 và IPv6, ARP, định tuyến, ghép kênh, soi, BGP, multicast, MPLS, DHCP, DNS, FTP, SMTP, HTT

Held, A Practical Guide to Content Delivery Networks, 2nd ed.

Cuốn sách này trình bày một cách thực tế về cách thức hoạt động của CDN, nhấn mạnh những cân nhắc thực tế trong việc thiết kế và vận hành một CDN hoạt động tốt.

Li et al., "Hai thập kỷ truyền video trên Internet: Một cái nhìn hồi tưởng"

Truyền hình trực tuyến đã chiếm lĩnh Internet. Hầu hết băng thông của nó hiện được dành cho Netflix, YouTube và các dịch vụ truyền hình trực tuyến khác. Bài viết này xem xét một số lịch sử và công nghệ được sử dụng cho truyền hình trực tuyến.

Simpson, Video qua IP, tái bản lần thứ 2.

Tác giả đã có cái nhìn tổng quan về cách thức sử dụng công nghệ IP để di chuyển video qua các mạng lưới, cả trên Internet và trong các mạng riêng được thiết kế để mang video. Thú vị thay, cuốn sách này hướng đến việc học chuyên nghiệp về video về mạng lưới, chứ không phải ngược lại.

Wittenburg, Tìm hiểu công nghệ thoại qua IP

Cuốn sách này sẽ trình bày cách thức hoạt động của voice over IP, từ việc truyền tải dữ liệu âm thanh với các giao thức IP và các vấn đề về chất lượng dịch vụ, cho đến bộ giao thức SIP và H. 323. Cuốn sách này cần được trình bày chi tiết, nhưng có thể truy cập và chia nhỏ thành các đơn vị dễ tiêu hóa.

# 9.1.8 An ninh mạng

Anderson, “Tạo sự bền vững về an ninh”

Internet Vạn Vật sẽ thay đổi cách chúng ta nhìn nhận về an ninh. Ngày xưa, một nhà sản xuất ô tô đã gửi một vài mẫu xe mới đến các cơ quan chính phủ để thử nghiệm. Nếu nó được phê duyệt, họ sẽ sản xuất hàng triệu bản sao giống hệt nhau. Khi ô tô được kết nối với Internet và nhận được cập nhật phần mềm mỗi tuần, mô hình cũ không còn hoạt động nữa. Trong bài viết này, Anderson thảo luận về nhiều vấn đề an toàn và an ninh liên quan đang sắp xảy ra.

Anderson, Kỹ thuật bảo mật, hạng 2. biên tập.

Cuốn sách này trình bày một sự pha trộn tuyệt vời giữa các kỹ thuật bảo mật, được diễn đạt bằng cách hiểu cách mọi người sử dụng (và lạm dụng) chúng. Nó mang tính kỹ thuật cao hơn Bí mật và Dối trá, nhưng ít kỹ thuật hơn An ninh mạng (xem bên dưới ). Sau phần giới thiệu về các kỹ thuật bảo mật cơ bản, toàn bộ chương sẽ được dành cho các ứng dụng khác nhau, bao gồm ngân hàng, chỉ huy và kiểm soát hạt nhân, in ấn bảo mật, sinh trắc học, bảo mật vật lý, chiến tranh điện tử, chiến tranh viễn thông

Fawaz và Shin, "An ninh và riêng tư trong Internet vạn vật"

Internet Vạn Vật là một khu vực bùng nổ. Hàng chục tỷ thiết bị sẽ sớm được kết nối với Internet, bao gồm ô tô, máy điều hòa nhịp tim, khóa cửa và rất nhiều thứ khác. An ninh và quyền riêng tư là tối quan trọng trong nhiều ứng dụng IoT, nhưng có xu hướng bị bỏ qua trong hầu hết các cuộc thảo luận về chủ đề này. Các tác giả thảo luận về tình hình và đề xuất một giải pháp.

Ferguson và cộng sự, Kỹ thuật mật mã

Nhiều cuốn sách nói cho bạn biết các thuật toán mật mã phổ biến hoạt động như thế nào. Cuốn sách này sẽ cho bạn biết cách sử dụng mật mã-tại sao các giao thức mật mã được thiết kế theo cách của chúng và làm thế nào để kết hợp chúng lại với nhau thành một hệ thống đáp ứng các mục tiêu bảo mật của bạn. Đây là một cuốn sách khá nhỏ gọn, rất cần thiết cho bất kỳ ai thiết kế các hệ thống phụ thuộc vào mật mã.

Fridrich, Steganography trong truyền thông kỹ thuật số

Kĩ thuật Steganography bắt đầu từ thời Hy Lạp cổ đại, nơi sáp được nung chảy ra khỏi những tấm bảng trắng để những thông điệp bí mật có thể được áp dụng vào phần gỗ bên dưới trước khi sáp được áp dụng lại. Ngày nay, video, âm thanh và các nội dung khác trên Internet

cung cấp các nhà mang tin mật khác nhau. Các kỹ thuật hiện đại khác nhau để che giấu và tìm kiếm thông tin trong hình ảnh được thảo luận ở đây.

Kaufman và cộng sự, An ninh mạng, tái bản lần thứ 2.

Cuốn sách đầy uy tín và dí dỏm này là nơi đầu tiên để tìm kiếm thêm thông tin kỹ thuật về các thuật toán và giao thức an ninh mạng. Các thuật toán và giao thức khóa bí mật và công khai, băm tin nhắn, xác thực, Kerberos, PKI, IPsec, SSL/TLS, và bảo mật email đều được giải thích cẩn thận và khá dài, với nhiều ví dụ. Chương 26, về văn hóa dân gian về an ninh, là một viên ngọc quý thực sự. Trong lĩnh vực an ninh, quỷ dữ nằm ở các chi tiết. Bất cứ ai có ý định thiết kế một hệ thống an ninh thực sự sẽ được sử dụng sẽ học được rất nhiều từ những lời khuyên trong thế giới thực trong chương này.

Schneier, Bí mật và lời nói dối

Nếu bạn đọc kỹ thuật mật mã từ đầu đến cuối, bạn sẽ biết mọi điều cần biết về các thuật toán mật mã. Nếu sau đó bạn đọc từ đầu đến cuối cuốn Bí mật và dối trá (có thể được thực hiện trong thời gian ngắn hơn rất nhiều), bạn sẽ biết rằng các thuật toán mật mã không phải là toàn bộ câu chuyện. Hầu hết các điểm yếu về bảo mật không phải do các thuật toán bị lỗi hay thậm chí do các khóa quá ngắn, mà do các sai sót trong môi trường bảo mật. Để có một cuộc thảo luận không mang tính kỹ thuật và hấp dẫn về bảo mật máy tính theo nghĩa rộng nhất, cuốn sách này là một cuốn sách rất hay.

Skoudis và Liston, Counter Hack được tải lại, tái bản lần thứ 2.

Cách tốt nhất để ngăn chặn một hacker là suy nghĩ như một hacker. Cuốn sách này cho thấy cách các hacker nhìn nhận một mạng lưới, và lập luận rằng bảo mật nên là một chức năng của toàn bộ thiết kế mạng, chứ không phải là một suy nghĩ sau khi dựa trên một công nghệ cụ thể. Nó bao gồm hầu hết các cuộc tấn công phổ biến, bao gồm cả các loại "kỹ thuật xã hội" lợi dụng người dùng không phải lúc nào cũng quen thuộc với các biện pháp bảo mật máy tính.

Ye et al., "Một cuộc khảo sát về phát hiện phần mềm độc hại bằng cách sử dụng kỹ thuật khai thác dữ liệu"

Phần mềm độc hại có mặt ở khắp mọi nơi và hầu hết các máy tính đều chạy phần mềm chống virus hoặc phần mềm chống phần mềm độc hại. Làm thế nào các nhà cung cấp các chương trình này phát hiện và phân loại phần mềm độc hại? Bài khảo sát này xem xét các ngành công nghiệp phần mềm độc hại và phần mềm độc hại và cách phát hiện phần mềm độc hại bằng cách khai thác dữ liệu.

# 9.2 THƯ VIỆN CHỮ CÁI

Truy cập ngày 27 tháng 10 năm 2007. ^ ABRAMSON, N.: "Internet Access Using VSATs," IEEE Commun. Magazine, vol. 38, pp. 60-68, July 2000.
ADAR, E., và HUBERMAN, BA: "Trượt xe miễn phí trên Gnutella," Thứ Hai đầu tiên, tháng 10 năm 2000.
AHMED, A., SHAFIQ, Z., HARKEERAT, B., và KHAKPOUR, A.: "Chịu đựng từ Buffering? Phát hiện các khiếm khuyết QoE trong các dòng video trực tiếp," Int 'l Conf. trên Giao thức mạng, IEEE, 2017.

AHSAN, A., McQUISTIN, S.M., PERKINS, C., and OTT, J.: "DASHing Towards Hollywood," Proc. 9 ACM Multimedia Systems Conf., ACM, pp. 1-12, 2018.
ALLMAN, M., và PAXSON, V.: "On Estimating End-to-End Network Path Properties," Proc. SIGCOMM '99 Conf., ACM, tr. 263-274, 1999.
ALLOULAH, M., và HUANG, H.: "Hệ thống trong nhà Millimeter-Wave tương lai: Một dự thảo về giao tiếp và cảm biến chung," IEEE Computer, tập 52, trang 16-24, tháng 7 năm 2019.
ALTAMINI, S., và SHIRMOHAMMADI, S.: "Hợp tác máy chủ khách hàng và Truyền tải video DASH công bằng," Hội thảo lần thứ 29 về Hỗ trợ hệ điều hành và mạng cho Audio và Video kỹ thuật số, ACM, trang 1-6, tháng 6 năm 2019.
ANDERSON, C.: The Long Tail: Why the Future of Business is Selling Less of More, revised updated ed., New York: Hyperion, 2008a.
ANDERSON, RJ: "Làm cho an ninh bền vững", Commun. of the ACM, tập 61, trang 24-25, tháng 3 năm 2018.
ANDERSON, R.J.: Security Engineering: A Guide to Building reliable Distributed Systems, xuất bản lần thứ 2, New York: John Wiley & Sons, 2008b.
ANDERSON, R.J.: "Phản ứng miễn phí trực tuyến và ngoại tuyến," IEEE Computer, tập 25, trang 28-30, tháng 6 năm 2002.
ANDERSON, R.J.: "Dịch vụ vĩnh cửu," Proc. Pragocrypt Conf., Nhà xuất bản CTU, trang 242-252, 1996.
ANDREWS, J.G., BUZZO, S., CHOI, W., HANLY, S.V., LOZANO, A., SOONG, A.C.K., và ZHANG, J.C.: "5G sẽ là gì?", IEEE J. về các khu vực được chọn trong Commun., tập 32, trang 1065-1082, tháng 6 năm 2014.
ANTONAKAKIS, M., PERDISCI, R., DAGON, D., LEE, W., và FEAMSTER, N.: "Xây dựng một hệ thống danh tiếng năng động cho DNS," Hội nghị chuyên đề về bảo mật USENIX, trang 273-290, 2010.
APTHORPE, N., HUANG, D., REISMAN D., NARAYANAN, A., và FEAMSTER, N.: "Giữ cho ngôi nhà thông minh trở nên riêng tư với thông minh hình dạng giao thông", Quy trình tố tụng về Công nghệ nâng cao quyền riêng tư, trang 128-48, 2019.
ASHRAF, Z: Mạng riêng ảo về lý thuyết và thực hành, Munich: Grin Verlag, 2018.
ATENCIO, L.: Niềm vui của JavaScript, Shelter Island, NY: Ấn phẩm Manning, 2020.
AXELSSON, S.: "The Base-rate Fallacy and It's Implications of the Difficulty of Intrusion Detection," Proc. Conf. on Computer and Commun. Security, ACM, pp. 1-7, 1999.
BAASE, S., và HENRY, T.: A Gift of Fire: Social, Legal, and Ethical Issues for Computing Technology, xuất bản lần thứ 5, Upper Saddle River, NJ: Pearson Education, 2017.
BALLARDIE, T., FRANCIS, P., và CROWCROFT, J.: "Core Based Trees (CBT)," Proc. SIGCOMM '93 Conf., ACM, trang 85-95, 1993.
BARAN, P.: "Về Truyền thông Phân tán: I. Giới thiệu về Mạng Truyền thông Phân tán," Bản ghi nhớ RM-420-PR, Tập đoàn Rand, tháng 8 năm 1964.

BASU, S., SUNDARRAJAN, A., GHADERTI, J., SHAKKOTTAI, S., và SITARAMAN, R.: "Adaptive TTL-Based Caching for Content Delivery," IEEE/ACM Trans. on Networking, tập 26, trang 1063-1077, tháng 6 năm 2018.
BELLMAN, R.E.: Dynamic Programming, Princeton, NJ: Princeton University Press, 1957.
BELLOVIN, S.: "Cờ bảo mật trong Header IPv4," RFC 3514, tháng 4 năm 2003.
BELSNES, D.: "Kiểm soát dòng chảy trong mạng chuyển gói", Commun. Networks, Uxbridge, England: Online, trang 349-361, 1975.
BENNET, C.H., và BRASSARD, G.: "Đồng mã học lượng tử: Phân phối khóa công cộng và bỏ tiền xu," Proc. Int 'l Conf. on Computer Systems and Signal Processing, tr. 175-179, 1984.
BERESFORD, A., và STAJANO, F.: "Bảo mật vị trí trong tính toán lan toả," IEEE Piversive Computing, tập 2, trang 46-55, tháng 1 năm 2003.
BERNAL, P.: Internet, Warts and All, Cambridge, U.K.: Cambridge University Press, 2018.
BERNASCHI, M., CELESTINI, A., GUARINO, S., LOMBARDI, F., và MASTROSTEFANO, E.: "Những con nhện như hành tây: trên Mạng lưới dịch vụ ẩn Tor," Proc. World Wide Web Conf., ACM, trang 105-115, tháng 5 năm 2019.
BERNERS-LEE, T., CAILLIAU, A., LOUTONEN, A., NIELSEN, H.F., và SECRET, A.: "The World Wide Web," Commun. of the ACM, vol. 37, pp. 76-82, tháng 8 năm 1994.
BERTSEKAS, D., và GALLAGER, R.: Data Networks, xuất bản lần thứ 2, Upper Saddle River, NJ: Prentice Hall, 1992.
BHATTI, S.N.và CROWCROFT, J.: "Dòng nhạy cảm QoS: Các vấn đề trong xử lý gói IP," IEEE Internet Computing, tập 4, trang 48-57, tháng 7-8 năm 2000.
BIHAM, E., và SHAMIR, A.: "Phân tích đứt gãy vi phân của hệ thống mật mã khóa bí mật," Proc. 17th Ann. Int 'l Cryptology Conf., Springer-Verlag LNCS 1294, trang 513-525, 1997.
BING, B.: Công nghệ và ứng dụng Wi-Fi, Seattle: Amazon, 2017.   
BIRD, R., GOPAL, I., HERZBERG, A., JANSON, P.A., KUTTEN, S., MOLVA, R., và YUNG, M.: "Systematic Design of a Family of Attack-Resistant Authentication Protocols," IEEE J. on Selected Areas in Commun., vol. 11, pp. 679-693, tháng 6 năm 1993.
BIRRELL, A.D., và NELSON, B.J.: "Thực hiện các cuộc gọi thủ tục từ xa," ACM Trans. trên Hệ thống máy tính, tập 2, trang 39-59, tháng 2 năm 1984.
BIRYUKOV, A., SHAMIR, A., và WAGNER, D.: "Phân tích mã hoá thời gian thực của A5/1 trên PC," Proc. Hội thảo Int 'l lần thứ bảy về mã hoá phần mềm nhanh, Springer-Verlag LNCS 1978, trang 1-8, 2000.
BISCHOF, Z., BUSTAMANTE, F., and FEAMSTER, N.: "Đặc điểm và cải thiện độ tin cậy của truy cập Internet băng thông rộng\ * (CQ Liên đoàn nghiên cứu thứ 46 về Commun., Information, và Chính sách Internet (TPRC), SSRN, 2018.
BOCCARDI, F., HEATH, R.W., LOZANO, A., MARZETTA, T.L., và POPOVSKI, P.: "Năm hướng dẫn công nghệ gây rối cho 5G," IEEE Commun. Magazine, tập 52, trang 74-80, tháng 2 năm 2014.

BOGGS, D., MOGUL, J., và KENT, C.: "Measured Capacity of an Ethernet: Myths and Reality," Proc. SIGCOMM '88 Conf., ACM, trang 222-234, 1988.
BORISOV, N., GOLDBERG, I., và WAGNER, D.: "Chặn giao tiếp di động: Tình trạng bất an của 802.11," Seventh Int 'l Conf. về Điện toán di động và Mạng, ACM, trang 180-188, 2001.
BOSSHART, P., DALY, D., GIBB, G., IZZARD, M., McKEOWN, N., REXFORD, J., và WALKER, D.: "P4: Giao thức lập trình-Xử lý gói tin độc lập," Computer Commun. Review, tập 44, trang 87-95, tháng 4 năm 2014.
BOSSHART, P., GIBB, G., KIM, H.-S., VARGHESE, G., MCKEOWN, N., IZZARD, M., MUJICA, F., và HOROWITZ, M.: "Forwarding Metamorphosis: Fast Programmable Match-Action Processing in Hardware for SDN," Computer Commun. Review, vol. 43, pp.
BRADEN, R.: "Các yêu cầu đối với máy chủ Internet ?? Lớp giao tiếp," RFC 1122, tháng 10 năm 1989.
BRADEN, R., BORMAN, D., and PARTRIDGE, C.: "Computing the Internet Checksum," RFC 1071, tháng 9 năm 1988.
Truy cập ngày 27 tháng 10 năm 2012. ^ BRESLAU, L., CAO, P., FAN, L., PHILLIPS, G., and SHENKER, S.: "Web Caching and Zipf-like Distributions: Evidence and Implications," Proc. INFOCOM Conf., IEEE, pp. 126-134, 1999.
BRONZINO, F., SCHMITT, P., AYOUBI, S., MARTINS, G., TEIXEIRA, R., và FEAMSTER, N.: "Chuyển giao chất lượng video truyền trực tuyến từ lưu lượng mã hoá: Kinh nghiệm triển khai và mô hình thực tế," ACM SIGMETRICS, 2020.
BUSH, V.: "Như chúng ta có thể nghĩ," Atlantic Monthly, tập 176, trang 101-108, tháng 7 năm 1945.
CALDER, M., FAN, X., HU, Z., KATZ-BASETT, E., HEIDEMANN, J. và GOVINDAN, R.: "Bản đồ mở rộng cơ sở hạ tầng phục vụ của Google," ACM SIGCOMM Internet Measurement Conf., ACM, trang 313-326, 2013.
CAPETANAKIS, J.I.: "Thuật toán cây cho các kênh phát gói," IEEE Trans. on Information Theory, tập IT-5, trang 505-515, tháng 9 năm 1979.
CASADO, M., FREDMAN, M.J., PETIT, J., LUO, J., McKEOWN, N., và SCHENKER, S.: "Ethane: Kiểm soát Enterprise," Proc. SIGCOMM 2007 Conf., ACM, trang 1-12, 2007.
CASTAGNOLI, G., BRAUER, S., và HERRMANN, M.: "Định thời của dự phòng chu kỳ-Check Codes với 24 và 32 bit chẵn lẻ," IEEE Trans. on Commun., vol. 41, pp. 883-892, tháng 6 năm 1993.
CERF, V., và KAHN, R.: "Một giao thức kết nối mạng gói," IEEE Trans. on Commun., vol. COM-2, pp. 637-648, tháng 5 năm 1974.
CHAKRABORTY, T., MISRA, S., và PRASAD, R.: VoIP Technology: Applications and Challenges, Berlin: Springer, 2019.
CHANG, F., DEAN, J., GHEMAWAT, S., HSIEH, W., WALLACH, D., BURROWS, M., CHANDRA, T., FIKES, A., và GRUBER, R.: "Bigtable: Một hệ thống lưu trữ phân tán cho dữ liệu có cấu trúc," Proc. OSDI 2006 Symp.,

CHASE, J.S., GALLATIN, A.J., và YOCUM, K.G.: "End System Optimizations for High-Speed TCP," IEEE Commun. Magazine, vol. 39, pp. 68-75, tháng 4 năm 2001.
CHAUDHARY, A và CHAUBE, MK: "Hiding MP3 in Colour Image Using Whale Optimization," Proc. Second Int 'l Conf. on Vision, Image, and Signal Processing, ACM, Art. 54, 2018.
CHEN, S., và NAHRSTEDT, K.: "Tổng quan về định tuyến QoS cho các mạng thế hệ tiếp theo," Tạp chí Mạng IEEE, tập 12, trang 64-69, tháng 11/12/1998.
CHEN, X., FEIBISH, S., KORAL, Y., REXFORD, J., ROTTENSTREICH, O., MONETTI, S., WANG, T.: "Fine-Grained Queue Measurement in the Data Plane," CoNext, ACM, tháng 12 năm 2019.
Truy cập ngày 27 tháng 10 năm 2012. ^ CHIU, D., and JAIN, R.: "Analysis of the Increase and Reduction Algorithms for Congestion Avoidance in Computer Networks," Comput. Netw. ISDN Syst., vol. 17, pp. 1-4, June 1989.
CLANCY, T.C., McGWIER, R.W., và CHEN, L.: "Post-Quantum Cryptography and 5G Security: A Tutorial," Proc. WiSec, ACM, trang 285-287, 2019.
CLARK, D.D.: "The Design Philosophy of the DARPA Internet Protocols," Proc. SIGCOMM '88 Conf., ACM, pp. 106-114, 1988.
CLARK, DD: "Chiến lược cửa sổ và nhận thức trong TCP," RFC 813, tháng 7 năm 1982.
CLARK, D.D., JACOBSON, V., ROMKEY, J., và SALWEN, H.: "An Analysis of TCP Processing Overhead," IEEE Commun. Magazine, vol. 27, pp. 23-29, tháng 6 năm 1989.
CLARK, D.D., SHENKER, S., và ZHANG, L.: "Hỗ trợ ứng dụng thời gian thực trong mạng gói dịch vụ tích hợp," Proc. SIGCOMM '92 Conf., ACM, trang 14-26, 1992.
CLARKE, A.C.: “Rơle ngoài Trái đất,” Thế giới không dây, 1945.
CLARKE, I., MILLER, S.G., HONG, T.W., SANDBERG, O., and WILEY, B.: "Protecting Free Expression Online with Freenet," IEEE Internet Computing, tập 6, trang 40-49, tháng 1-tháng 2 năm 2002.
CODING, M: JavaScript cho người mới bắt đầu, Seattle: Amazon, 2019.
COHEN, B.: "Các khuyến khích xây dựng sự bền vững trong BitTorrent," Proc. Hội thảo đầu tiên về kinh tế của các hệ thống ngang hàng, tháng 6 năm 2003.
COLBACH, B.: Bluetooth Tutorial: Design, Protocol and Specifications for BLE - Bluetooth Low Energy 4.0 and Bluetooth 5, Seattle: Amazon Kindle, 2019.
COMER, D.E.: The Internet Book, ấn bản thứ 4, Upper Saddle River, NJ: Prentice Hall, 2007.
Truy cập ngày 27 tháng 10 năm 2013. ^ COMER, D.E.: Internetworking with TCP/IP, vol. 1, 6th ed., Upper Saddle River, NJ: Prentice Hall, 2013.
CRAVER, S.A., WU, M., LIU, B., STUBBLEFIELD, A., SWARTZLANDER, B., WALLACH, D.W., DEAN, D., và FELTEN, E.W.: "Đọc giữa dòng: Những bài học từ Thử thách SDMI," Hội nghị An ninh USENIX lần thứ 10, U
CROCKER, SD: "The Arpanet and Its Impact on the State of Networking," IEEE Computer, tập 52, trang-14-23, tháng 10 năm 2019.
