Mạng sẽ hội tụ để phân bổ băng thông một cách công bằng và hiệu quả. Kiểm soát tắc nghẽn TCP dựa trên việc thực hiện phương pháp này bằng cách sử dụng một cửa sổ và với mất gói tin như tín hiệu nhị phân. Để làm như vậy, TCP duy trì một cửa sổ tắc nghẽn có kích thước là số byte người gửi có thể có trong mạng bất cứ lúc nào. Tỷ lệ tương ứng là kích thước cửa sổ chia cho thời gian khứ hồi của kết nối. TCP điều chỉnh kích thước cửa sổ theo quy tắc AIMD.

Hãy nhớ rằng cửa sổ tắc nghẽn được duy trì bên cạnh cửa sổ điều khiển luồng, nó chỉ ra số byte mà bộ nhận có thể đệm. Cả hai cửa sổ được theo dõi song song, và số byte có thể được gửi là nhỏ hơn trong hai cửa sổ. Vì thế, cửa sổ hiệu quả là nhỏ hơn cái mà người gửi nghĩ là đúng và cái mà người nhận nghĩ là đúng. Cần có hai người để chịu trách nhiệm. TCP sẽ ngừng gửi dữ liệu nếu cửa sổ điều khiển luồng hoặc tắc nghẽn tạm thời đầy. Nếu người nhận nói "send 64 KB " (gửi 64 KB) nhưng người gửi biết rằng các vụ nổ có số lượng hơn 32 KB làm nghẽn mạng, nó sẽ gửi 32 KB. Mặt khác, nếu người nhận nói "send 64 KB " (gửi 64 KB) và người gửi biết rằng các vụ nổ có số lượng lên đến 128 KB có thể qua dễ dàng, nó sẽ gửi đầy đủ 64 KB được yêu cầu. Cửa sổ điều khiển luồng đã được mô tả trước đó, và trong phần tiếp theo chúng ta sẽ chỉ mô tả cửa sổ tắc nghẽn.

Kiểm soát tắc nghẽn hiện đại đã được bổ sung vào TCP phần lớn nhờ nỗ lực của Van Jacobson (1988).

Bản sửa lỗi cấp cao mà Jacobson đã thực hiện là để xấp xỉ một cửa sổ tắc nghẽn AIMD. Phần thú vị, và phần lớn sự phức tạp của kiểm soát tắc nghẽn TCP, là cách ông thêm điều này vào một triển khai hiện tại mà không thay đổi bất kỳ định dạng tin nhắn nào, khiến nó có thể được triển khai ngay lập tức. Để bắt đầu, ông quan sát thấy rằng mất gói tin là một tín hiệu tắc nghẽn phù hợp. Tín hiệu này đến muộn một chút (vì mạng đã bị tắc nghẽn) nhưng nó khá đáng tin cậy. Sau cùng, rất khó để xây dựng một bộ định tuyến mà không thả gói tin khi nó bị quá tải. Thực tế này khó có thể thay đổi. Ngay cả khi bộ nhớ terabyte dường như đệm một số lượng lớn gói tin, chúng ta có thể sẽ có mạng terabit/sec để lấp đầy bộ nhớ đó.

Tuy nhiên, sử dụng mất gói tin như một tín hiệu tắc nghẽn phụ thuộc vào lỗi truyền tải là tương đối hiếm.Điều này thường không phải là trường hợp cho các liên kết không dây như 802.11, đó là lý do tại sao chúng bao gồm cơ chế truyền lại của riêng chúng ở lớp liên kết.Bởi vì truyền lại không dây, mất gói tin lớp mạng do lỗi truyền tải thường được che đậy trên các mạng không dây.Nó cũng hiếm trên các liên kết khác vì dây và sợi quang thường có tỷ lệ lỗi bit thấp.

Tất cả các thuật toán TCP Internet giả định rằng các gói tin bị mất là do tắc nghẽn và theo dõi thời gian chờ và tìm kiếm các dấu hiệu của sự cố cách các thợ mỏ theo dõi

Bộ đếm thời gian truyền lại là cần thiết để phát hiện chính xác và kịp thời các tín hiệu mất gói tin. Chúng ta đã thảo luận về cách bộ đếm thời gian truyền lại TCP bao gồm ước tính thời gian trung bình và sự thay đổi trong thời gian khứ hồi. Sửa lại bộ đếm thời gian này, bằng cách bao gồm yếu tố thay đổi, là một bước quan trọng trong công trình của Jacobson. Với thời gian chờ truyền lại tốt, người gửi TCP có thể theo dõi số lượng byte nổi bật đang tải mạng. Nó chỉ đơn giản xem xét sự khác biệt giữa các

Bây giờ có vẻ như nhiệm vụ của chúng ta dễ dàng. Tất cả những gì chúng ta cần làm là theo dõi cửa sổ tắc nghẽn, sử dụng chuỗi và số nhận diện, và điều chỉnh cửa sổ tắc nghẽn bằng quy tắc AIMD. Như bạn có thể đã mong đợi, nó phức tạp hơn thế. Việc xem xét đầu tiên là cách các gói tin được gửi vào mạng, thậm chí trong thời gian ngắn, phải được khớp với đường dẫn mạng. Nếu không lưu lượng truy cập sẽ gây ra tắc nghẽn. Ví dụ, xem xét một máy chủ có cửa sổ tắc nghẽn 64 KB gắn với Ethernet 1-Gbps chuyển mạch. Nếu máy chủ gửi toàn bộ cửa sổ cùng một lúc, bùng phát lưu lượng truy cập này có thể đi qua một đường ADSL 1-Mbps chậm hơn dọc theo đường dẫn. Bùng phát chỉ nửa mili giây trên đường 1-Gbps sẽ làm tắc nghẽn đường 1-Mbps trong nửa giây, phá vỡ hoàn toàn các giao thức như voice over IP. Hành vi này có thể là một ý tưởng tốt cho một giao thức được thiết kế để gây ra tắc nghẽn, nhưng không phải cho một giao thức kiểm soát nó.

Tuy nhiên, chúng ta có thể sử dụng các gói tin nhỏ để tạo lợi thế. Hình 6-43 cho thấy điều gì xảy ra khi một người gửi trên mạng nhanh (liên kết 1-Gbps) gửi một gói tin nhỏ gồm bốn gói tin đến một người nhận trên mạng chậm (liên kết 1-Mbps) đó là phần cổ chai hoặc chậm nhất của đường dẫn. Ban đầu, bốn gói tin di chuyển qua liên kết nhanh như người gửi có thể gửi. Tại bộ định tuyến, chúng được xếp hàng trong khi được gửi bởi vì mất nhiều thời gian để gửi gói tin qua liên kết chậm hơn là nhận gói tin tiếp theo qua liên kết nhanh. Nhưng hàng đợi không lớn vì chỉ có một số ít gói tin được gửi cùng một lúc. Lưu ý độ dài tăng lên của các gói tin trên liên kết chậm. Cùng một gói tin, 1 KB, bây giờ dài hơn vì mất nhiều thời gian để gửi nó trên liên kết chậm hơn so với liên kết nhanh.

![](images/1c50a78459385d2b0d65383424bdc2a07c408acff6baf47e5c9cd54c440d7c56.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A ["1: Gói tin bùng phát trên liên kết nhanh"] - - > B ["2: Hàng đợi bùng phát tại bộ định tuyến và thoát ra liên kết chậm"]
B - - > C ["3: Nhận gói tin acks với tốc độ liên kết chậm"]
C - - > D ["4: Đồng hồ Ack bảo tồn thời gian liên kết chậm tại người gửi"]
D --> A
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

Hình 6-43. Một loạt các gói tin từ một người gửi và đồng hồ ack trả về.

Cuối cùng các gói tin đến được người nhận, nơi mà chúng được thừa nhận. Thời gian cho các lời thừa nhận phản ánh thời gian mà các gói tin đến

người nhận sau khi vượt qua liên kết chậm. Chúng được trải ra so với các gói tin ban đầu trên liên kết nhanh. Khi những lời cảm ơn này đi qua mạng và trở lại người gửi, họ giữ lại thời gian này.

Quan sát chính là điều này: lời xác nhận trở về cho người gửi với tốc độ mà gói tin có thể được gửi qua liên kết chậm nhất trong đường dẫn. Đây chính xác là tốc độ mà người gửi muốn dùng. Nếu nó đưa gói tin mới vào mạng với tốc độ này, chúng sẽ được gửi nhanh như liên kết chậm cho phép, nhưng chúng sẽ không xếp hàng và làm cong bộ định tuyến nào trên đường dẫn. Thời gian này được gọi là đồng hồ ack. Nó là một phần thiết yếu của TCP. Bằng cách dùng đồng hồ ack, TCP làm mịn lưu lượng và tránh hàng đợi không cần thiết tại bộ định tuyến.

Điều thứ hai cần cân nhắc là quy tắc AIMD sẽ mất rất nhiều thời gian để đạt được một điểm hoạt động tốt trên các mạng nhanh nếu cửa sổ nghẽn được bắt đầu từ một kích thước nhỏ. Hãy xem xét một đường dẫn mạng khiêm tốn có thể hỗ trợ 10 Mbps với một RTT 100 msec. Cửa sổ nghẽn thích hợp là sản phẩm hoãn băng thông, là 1 Mbit hay 100 gói tin với 1250 byte mỗi gói. Nếu cửa sổ nghẽn bắt đầu ở 1 gói tin và tăng thêm 1 gói tin mỗi RTT, sẽ là 100 RTTs hoặc 10 giây trước khi kết nối chạy với tốc độ phù hợp. Đó là một khoảng thời gian dài để chờ đợi để đạt được tốc độ phù hợp cho một cuộc truyền tải. Chúng ta có thể giảm thời gian khởi động này bằng cách bắt đầu với một cửa sổ ban đầu lớn hơn, ví dụ 50 gói tin. Nhưng cửa sổ này sẽ quá lớn cho các liên kết chậm hoặc ngắn. Nó sẽ gây ra nghẽn nếu được sử dụng cùng một lúc, như chúng ta vừa mô tả.

Thay vào đó, giải pháp Jacobson chọn để xử lý cả hai cân nhắc này là sự kết hợp của tăng tuyến tính và tăng nhân. Khi một kết nối được thiết lập, người gửi khởi tạo cửa sổ tắc nghẽn thành một giá trị ban đầu nhỏ tối đa bốn phân đoạn; chi tiết được mô tả trong RFC 3390, và việc sử dụng bốn phân đoạn là một sự gia tăng từ một giá trị ban đầu trước đó của một phân đoạn dựa trên kinh nghiệm. Người gửi sau đó gửi cửa sổ ban đầu. Các gói tin sẽ mất một thời gian khứ hồi để được thừa nhận. Đối với mỗi phân đoạn được thừa nhận trước khi bộ đếm thời gian truyền lại bị tắt, người gửi thêm một byte của một phân đoạn vào cửa sổ tắc nghẽn. Thêm vào đó, vì phân đoạn đó đã được thừa nhận, giờ đây có ít hơn một phân đoạn trong mạng. Kết quả là mỗi phân đoạn được thừa nhận cho phép gửi thêm hai phân đoạn. Cửa sổ tắc nghẽn sẽ nhân đôi mỗi thời gian khứ hồi.

Thuật toán này được gọi là khởi động chậm, nhưng nó không hề chậm chút nào-nó tăng trưởng theo cấp số nhân-ngoại trừ khi so sánh với thuật toán trước đó cho phép gửi toàn bộ một cửa sổ điều khiển dòng chảy cùng một lúc. Bắt đầu chậm được thể hiện trong Hình 6-44. Trong thời gian khứ hồi đầu tiên, người gửi sẽ gửi một gói tin vào mạng (và người nhận nhận được một gói tin ). Hai gói tin được gửi trong thời gian khứ hồi tiếp theo, sau đó bốn gói tin trong thời gian khứ hồi thứ ba.

Khởi động chậm hoạt động tốt trên một phạm vi tốc độ liên kết và thời gian khứ hồi, và sử dụng đồng hồ ack để khớp tốc độ truyền người gửi với đường dẫn mạng. Hãy xem cách trả lại lời cảm ơn từ người gửi đến người nhận trong Hình 6-44. Khi người gửi nhận được một lời cảm ơn, nó tăng cửa sổ tắc nghẽn thêm một và ngay lập tức gửi hai gói tin vào mạng. (Một gói tin

![](images/08853c46a9fa59722f147cac905eedffc398c99f760fb042a9a488b029bb9f04.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Người gửi TCP"] --|cwnd = 1| B["Bộ thu TCP"]
B -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2, 4 gói tin (đĩa đầy) | A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin (đĩa đầy)| B
B -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin| B
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 6 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 8 gói tin| A
B -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin| B
B -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2 gói tin| B
B -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 1 gói tin| B
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 6 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 8 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2 gói tin| A
A -->|các đường gạch gạch biểu thị các đường dẫn gói tin cho 1 RTT, 1 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 6 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 8 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 4 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 6 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 8 gói tin| A
A -->|các đường gạch gạch biểu thị đường dẫn gói tin cho 1 RTT, 2 gói tin| A
A -->|các đường gạch gạch biểu thị các cặp đường đi: cwnd = 1, cwnd = 2, cwnd = 3, cwnd = 4, cwnd = 5, cwnd = 6, cwnd = 7, cwnd = 8|
B - >|Data: cwnd = 1, cwnd = 2, cwnd = 3, cwnd = 4, cwnd = 5, cwnd = 6, cwnd = 7, cwnd = 8|
```
</details>

Hình 6-44. Bắt đầu chậm từ cửa sổ tắc nghẽn ban đầu của một đoạn.

( 1) Số gói tin không được nhận diện này luôn được đưa ra bởi cửa sổ tắc nghẽn.) Tuy nhiên, hai gói tin này sẽ không nhất thiết phải đến được đầu nhận với khoảng cách gần như khi chúng được gửi đi. Ví dụ, giả sử người gửi trên Ethernet 100-Mbps. Mỗi gói tin 1250 byte sẽ có 100 byte.

/$\mu$
/
Vì vậy, sự chậm trễ giữa các gói có thể nhỏ như 100

/$\mu$
/
giây. Tình trạng thay đổi nếu các gói tin này đi qua một liên kết ADSL 1-Mbps ở bất cứ đâu trên đường dẫn. Bây giờ cần 10 msec để gửi cùng một gói tin. Điều này có nghĩa là khoảng cách tối thiểu giữa hai gói tin đã tăng lên 100 lần. Trừ khi các gói tin phải đợi cùng nhau trong một hàng đợi trên một liên kết sau, khoảng cách sẽ vẫn còn lớn.

Trong Hình 6-44, hiệu ứng này được hiển thị bằng cách buộc khoảng cách tối thiểu giữa các gói dữ liệu đến với người nhận. Khoảng cách tương tự được giữ khi người nhận gửi lời cảm ơn, và do đó khi người gửi nhận được lời cảm ơn. Nếu đường dẫn mạng chậm, lời cảm ơn sẽ đến chậm (sau sự trễ của RTT ). Nếu đường dẫn mạng nhanh, lời cảm ơn sẽ đến nhanh (lại, sau RTT ). Tất cả người gửi phải làm là theo thời gian của đồng hồ ack khi nó tiêm các gói mới, đó là điều

Bởi vì khởi động chậm gây ra tăng trưởng theo cấp số nhân, cuối cùng (và sớm hơn là muộn) nó sẽ gửi quá nhiều gói tin vào mạng quá nhanh. Khi điều này xảy ra, hàng đợi sẽ tăng lên trong mạng. Khi hàng đợi đầy, một hoặc nhiều gói tin sẽ bị mất. Sau khi điều này xảy ra, người gửi TCP sẽ bị trì hoãn khi một sự thừa nhận không đến đúng lúc. Có bằng chứng về khởi động chậm phát triển quá nhanh trong Hình 6-44. Sau ba RTT, bốn gói tin trong mạng. Bốn gói tin này mất toàn bộ RTT để đến người nhận. Đó là, một cửa sổ tắc nghẽn gồm bốn gói tin là kích thước phù hợp cho kết nối này. Tuy nhiên, khi những gói tin này được thừa nhận, khởi động chậm tiếp tục tăng cửa sổ tắc nghẽn, đạt tám gói tin trong một RTT khác. Chỉ có bốn trong số các gói tin này có thể đến người nhận trong một

RTT, dù có bao nhiêu gói tin được gửi đi chăng nữa. Tức là, ống dẫn mạng đã đầy. Gói tin thêm do người gửi đặt vào mạng sẽ tích tụ trong hàng đợi bộ định tuyến, vì chúng không thể được gửi đến người nhận đủ nhanh. Tắc nghẽn và mất gói tin sẽ sớm xảy ra.

Để điều khiển khởi động chậm, người gửi giữ một ngưỡng cho kết nối được gọi là ngưỡng khởi động chậm. Giá trị này được đặt cao tùy ý, theo kích cỡ của cửa sổ điều khiển luồng, để nó không hạn chế kết nối. TCP tiếp tục tăng cửa sổ tắc nghẽn khi khởi động chậm cho đến khi có thời hạn hoặc cửa sổ tắc nghẽn vượt quá ngưỡng (hoặc cửa sổ của người nhận được lấp đầy).

Khi nào phát hiện mất gói tin, v. d., bằng thời hạn, ngưỡng khởi động chậm được đặt thành một nửa cửa sổ tắc nghẽn, và toàn bộ tiến trình được khởi động lại. Ý tưởng là cửa sổ hiện thời quá lớn, vì nó gây ra tắc nghẽn trước, mà bây giờ được phát hiện bằng thời hạn. Một nửa cửa sổ, đã được dùng thành công trước, có lẽ là ước lượng tốt hơn cho cửa sổ tắc nghẽn gần với dung lượng đường dẫn mà không gây mất mát. Trong ví dụ của chúng ta trong Hình 6-44, tăng cửa sổ tắc nghẽn lên tám gói tin có thể gây mất mát, trong khi cửa sổ tắc nghẽn của bốn gói tin trong RTT trước là giá trị đúng. Cửa sổ tắc nghẽn sau đó được đặt lại thành giá trị nhỏ ban đầu của nó, và khởi động chậm lại.

Bất cứ khi nào ngưỡng khởi động chậm được vượt qua, TCP chuyển từ khởi động chậm sang tăng phụ gia. Trong chế độ này, cửa sổ tắc nghẽn được tăng một đoạn mỗi lần khứ hồi. Giống như khởi động chậm, điều này thường được thực hiện với sự gia tăng cho mỗi đoạn được ghi nhận, thay vì tăng một lần mỗi RTT. Gọi cửa sổ tắc nghẽn cwnd và kích thước đoạn tối đa MSS. Một ước tính phổ biến là tăng cwnd bằng cách tăng kích thước đoạn tối đa MSS.

/$(MSS \times MSS)/cwnd$
/
Có thể nhận thấy sự gia tăng này không cần phải nhanh chóng. Toàn bộ ý tưởng là để một kết nối TCP dành nhiều thời gian với cửa sổ tắc nghẽn gần với giá trị tối ưu-không quá nhỏ đến mức thông lượng sẽ thấp, và không quá lớn đến mức tắc nghẽn sẽ xảy ra.

Tăng phụ gia được hiển thị trong Hình 6-45 cho cùng tình huống như khởi động chậm. Vào cuối mỗi RTT, cửa sổ tắc nghẽn của người gửi đã phát triển đủ để nó có thể tiêm một gói tin bổ sung vào mạng. So với khởi động chậm, tốc độ tăng trưởng tuyến tính chậm hơn nhiều. Nó tạo ra ít khác biệt cho các cửa sổ tắc nghẽn nhỏ, như trường hợp ở đây, nhưng một khác biệt lớn trong thời gian để phát triển cửa sổ tắc nghẽn lên 100 phân đoạn, ví dụ.

Có cái khác chúng ta có thể làm để cải tiến hiệu suất. Khuyết điểm trong sơ đồ cho đến lúc này là chờ đợi thời hạn. Thời hạn khá dài vì chúng phải bảo thủ. Sau khi mất gói tin, người nhận không thể nhận qua nó, nên số nhận sẽ được cố định, và người gửi sẽ không thể gửi gói tin mới vào mạng vì cửa sổ tắc nghẽn vẫn còn đầy. Tình trạng này có thể tiếp tục trong một thời gian tương đối dài cho đến khi bộ đếm thời gian khởi chạy và gói tin bị mất được gửi lại. Ở giai đoạn đó, TCP khởi động chậm lại.

Có một cách nhanh chóng cho người gửi nhận ra rằng một trong những gói tin của nó đã bị mất. Khi các gói tin ngoài gói tin bị mất đến người nhận, chúng kích hoạt

![](images/edc3dbd639639e8fa96cd3ef91e5bebfa5d84246899ef973f0ba608f4c280b08.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Người gửi TCP"] --> B["CÁC NHẬN"]
B --> C["cwnd = 1"]
B --> D["cwnd = 2"]
B --> E["cwnd = 3"]
B --> F["cwnd = 4"]
B --> G["cwnd = 5"]
H["Bộ thu TCP"] --> I["Dữ liệu"]
I --> J["1 RTT, 1 gói"]
I --> K["1 RTT, 2 gói"]
I --> L["1 RTT, 3 gói"]
I --> M["1 RTT, 4 gói"]
I --> N["1 RTT, 4 gói (ống đầy)"]
```
</details>

Hình 6-45. Sự gia tăng phụ gia từ cửa sổ tắc nghẽn ban đầu của một đoạn.

các lời xác nhận trả về cho người gửi. Những lời xác nhận này có cùng số xác nhận. Chúng được gọi là xác nhận trùng lặp. Mỗi lần người gửi nhận được một xác nhận trùng lặp, có khả năng một gói khác đã đến người nhận và gói bị mất vẫn chưa xuất hiện.

Vì gói tin có thể đi trên những đường dẫn khác nhau trong mạng, chúng có thể đến không đúng thứ tự. Điều này sẽ gây ra những lời xác nhận trùng lặp, ngay cả khi không có gói tin nào bị mất. Tuy nhiên, điều này không phổ biến trong phần lớn thời gian trên Mạng. Khi có sự sắp xếp lại trên nhiều đường dẫn, các gói tin nhận được thường không được sắp xếp lại quá nhiều. Như vậy, TCP có phần tùy tiện giả định rằng ba lời xác nhận trùng lặp ngụ ý một gói tin đã bị mất. Danh tính của gói tin bị mất cũng có thể được suy ra từ số xác nhận. Nó là gói tin tiếp theo theo thứ tự. Gói tin này sau đó có thể được truyền lại ngay lập tức, trước khi thời hạn truyền lại bị ngắt.

Phỏng đoán này được gọi là truyền lại nhanh. Sau khi nó cháy, ngưỡng khởi động chậm vẫn còn được đặt thành một nửa cửa sổ tắc nghẽn hiện thời, cũng như với thời hạn. Khởi động chậm có thể được khởi động lại bằng cách đặt cửa sổ tắc nghẽn thành một gói tin. Với kích cỡ cửa sổ này, một gói tin mới sẽ được gửi sau một thời gian khứ hồi cần thiết để nhận ra gói tin được truyền lại cùng với mọi dữ liệu đã được gửi trước khi phát hiện mất.

Một minh hoạ về thuật toán tắc nghẽn mà chúng tôi đã xây dựng cho đến nay được hiển thị trong Hình 6-46. Phiên bản TCP này được gọi là TCP Tahoe sau khi phát hành Tahoe 4.2BSD năm 1988, trong đó nó được bao gồm. Kích thước đoạn tối đa ở đây là 1 KB. Ban đầu, cửa sổ tắc nghẽn là 64 KB, nhưng một thời gian chờ xảy ra, vì vậy ngưỡng được đặt thành 32 KB và cửa sổ tắc nghẽn là 1 KB để truyền 0. Cửa sổ tắc

Cửa sổ được tăng lên mỗi khi một sự thừa nhận mới đến thay vì liên tục, dẫn đến các mô hình cầu thang rời rạc. Sau khi ngưỡng được thông qua, cửa sổ phát triển tuyến tính. Nó được tăng lên một đoạn mỗi RTT.

![](images/0e6501e08ac18c62fc0ba2b744e7f254b8edabad097a32edc3c5b8201a783131.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Vòng truyền (RTT) | Cửa sổ tắc nghẽn (KB hoặc gói tin) |
| ------------------------- | ---------------------------------- |
| 0 | 0 |
| 2 | 2 |
| 4 | 8 |
| 6 | 32 |
| 8 | 34 |
| 10 | 36 |
| 12 | 37 |
| 14 | 39 |
| 16 | 0 |
| 18 | 8 |
| 20 | 20 |
| 22 | 22 |
| 24 | 24 |
</details>

Hình 6-46. Khởi động chậm, tiếp theo là tăng phụ gia trong TCP Tahoe.

Việc truyền trong vòng 13 không may (cần phải biết) và một gói bị mất trong mạng. Việc này được phát hiện khi có ba lần xác nhận trùng lặp đến. Vào lúc đó, gói tin bị mất được truyền lại, ngưỡng được đặt thành một nửa cửa sổ hiện thời (bây giờ là 40 Kb, nửa này là 20 Kb) và khởi chạy chậm được khởi chạy lại. Việc khởi động lại với cửa sổ tắc nghẽn của gói tin mất một thời gian khứ hồi để mọi dữ liệu đã truyền trước đó rời mạng và được nhận diện, bao gồm gói tin được truyền lại. Cửa sổ tắc nghẽn phát triển với khởi động chậm như trước, cho đến khi nó đạt ngưỡng mới 20 Kb. Vào lúc đó, sự phát triển trở lại tuyến tính. Nó sẽ tiếp tục theo cách này cho đến khi phát hiện một gói tin mất khác qua các xác nhận trùng lặp hay thời hạn (hoặc cửa sổ của người nhận trở thành giới hạn).

TCP Tahoe (bao gồm các bộ hẹn giờ truyền lại tốt) cung cấp một thuật toán kiểm soát tắc nghẽn làm việc giải quyết vấn đề sụp đổ tắc nghẽn. Jacobson nhận ra rằng có thể làm tốt hơn nữa. Tại thời điểm truyền lại nhanh, kết nối đang chạy với một cửa sổ tắc nghẽn quá lớn, nhưng nó vẫn đang chạy với một đồng hồ ack hoạt động. Mỗi khi một lời nhắc lặp lại khác đến, có khả năng một gói tin khác đã rời khỏi mạng. Sử dụng các lời nhắc lặp lại để đếm các gói tin trong mạng, làm cho nó có thể để

Phục hồi nhanh là sự tự nghiệm thực hiện hành vi này. Nó là một chế độ tạm thời nhằm mục đích duy trì đồng hồ ack chạy với một cửa sổ tắc nghẽn đó là ngưỡng mới, hoặc một nửa giá trị của cửa sổ tắc nghẽn tại thời điểm

truyền lại nhanh. Để làm vậy, đếm các lời xác nhận trùng lặp (bao gồm cả ba lời xác nhận đã kích hoạt truyền lại nhanh) cho đến khi số gói tin trong mạng đã giảm xuống ngưỡng mới. Việc này mất nửa thời gian khứ hồi. Từ đó trở đi, một gói tin mới có thể được gửi cho mỗi lời xác nhận trùng lặp đã nhận. Một thời gian khứ hồi sau khi truyền lại nhanh, gói tin bị mất sẽ được xác nhận. Vào lúc đó, luồng xác nhận trùng lặp sẽ ngừng và chế độ phục hồi nhanh sẽ được thoát. Cửa sổ tắc nghẽn sẽ được đặt thành ngưỡng khởi động chậm mới và tăng lên theo tuyến tính.

Kết quả của sự tự nghiệm này là TCP tránh khởi động chậm, trừ khi kết nối được khởi động đầu tiên và khi có thời hạn. Thời hạn sau vẫn có thể xảy ra khi có nhiều gói tin bị mất và truyền nhanh không phục hồi đầy đủ. Thay vì khởi động chậm lặp đi lặp lại, cửa sổ tắc nghẽn của kết nối đang chạy theo một mô hình răng cưa tăng phụ gia (một đoạn trong mỗi RTT) và giảm nhân (một nửa trong một RTT ). Đây chính xác là quy tắc AIMD mà chúng tôi tìm cách thực hiện.

Hành vi răng cưa này được hiển thị trong Hình 6-47. Nó được sản xuất bởi TCP Reno, đặt tên theo bản phát hành 4.3BSD Reno năm 1990 mà nó được bao gồm. TCP Reno về cơ bản là TCP Tahoe cộng với phục hồi nhanh. Sau một khởi động chậm ban đầu, cửa sổ tắc nghẽn leo lên tuyến tính cho đến khi một gói tin bị mất được phát hiện bởi các lời xác nhận trùng lặp. Gói tin bị mất được gửi lại và phục hồi nhanh được dùng để giữ cho đồng hồ a

![](images/ddd21a1a175972ed7c4a3cf01404bb6b5b5bb2492b30ed1ebc60e9a725bb1e06.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Vòng truyền (RTT) | Cửa sổ tắc nghẽn (KB hoặc gói tin) |
| ------------------------- | ---------------------------------- |
| 0 | 0 |
| 4 | 15 |
| 8 | 32 |
| 12 | 38 |
| 16 | 20 |
| 32 | 36 |
| 36 | 17 |
| 48 | 28 |
</details>

Hình 6-47. Phục hồi nhanh và kiểu răng cưa của TCP Reno.

TCP Reno với các cơ chế của nó để điều chỉnh cửa sổ tắc nghẽn đã hình thành cơ sở cho kiểm soát tắc nghẽn TCP trong hơn hai thập kỷ. Hầu hết các thay đổi trong những năm can thiệp đã điều chỉnh các cơ chế này trong nhỏ

Ví dụ, bằng cách thay đổi lựa chọn của cửa sổ ban đầu và loại bỏ sự mơ hồ khác nhau. Một số cải tiến đã được thực hiện để phục hồi từ hai hoặc nhiều tổn thất trong một cửa sổ gói tin. Ví dụ, phiên bản TCP NewReno sử dụng một phần nâng cao của số ghi nhận sau khi truyền lại để tìm và sửa chữa một tổn thất khác (Hoe, 1996), như mô tả trong RFC 3782. Kể từ giữa những năm 1990, một số biến thể đã xuất hiện theo các nguyên tắc chúng tôi đã mô tả nhưng sử dụng các quy luật điều khiển hơi khác nhau. Ví dụ, Linux sử dụng một biến thể gọi là CUBIC TCP (Ha et al., 2008) và Windows bao gồm một biến thể gọi là Hợp chất TCP (Tan et al., 2006).

Hai thay đổi lớn hơn cũng đã ảnh hưởng đến việc thực hiện TCP. Thứ nhất, phần lớn sự phức tạp của TCP đến từ suy luận từ một chuỗi các lời xác nhận trùng lặp mà gói tin nào đã đến và gói tin nào đã bị mất. Số xác nhận tích luỹ không cung cấp thông tin này. Một sửa chữa đơn giản là sử dụng SACK, liệt kê tới ba phạm vi byte đã nhận được. Với thông tin này, người gửi có thể trực tiếp quyết định gói tin nào cần truyền lại và theo dõi gói tin đang bay để thực hiện cửa sổ tắc nghẽn.

Khi người gửi và người nhận thiết lập kết nối, mỗi người gửi tùy chọn TCP cho phép SACK để báo hiệu rằng họ hiểu các lời xác nhận chọn lọc. Khi SACK được bật cho kết nối, nó hoạt động như trong Hình 6-48. Người nhận dùng trường số Xác nhận TCP theo cách thông thường, như một xác nhận tích lũy của byte có thứ tự cao nhất đã nhận. Khi nó nhận gói tin 3 không đúng thứ tự (vì gói tin 2 bị mất) nó gửi tùy chọn SACK cho dữ liệu đã nhận, cùng với xác nhận tích lũy (lặp lại) cho gói tin 1. Tùy chọn SACK cho phạm vi byte đã nhận được trên số đã xác nhận tích lũy. Phạm vi đầu tiên là gói tin đã kích hoạt xác nhận trùng lặp. Phạm vi tiếp theo, nếu có, là khối cũ hơn. Có tối đa ba phạm vi thường được dùng. Vào lúc gói tin 6 được nhận, hai phạm vi byte SACK được dùng để ngụ ý gói tin 6 và gói tin 3 đến 4 đã được nhận, thêm vào tất cả gói tin cho đến gói tin 1. Từ thông tin trong mỗi tùy chọn SACK mà nó nhận được, người gửi có thể quyết định gói tin nào cần gửi lại. Trong trường hợp này, gửi lại gói tin 2 và 5 là một ý hay.

![](images/082ab9f666d60960ca5565b58f829c61d26138adea5da1fb31ec700414c53e59.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Sender"] -->|Truyền lại 2 và 5!| B["Mất gói tin"]
B --> C["Người nhận"]
gói con 1
D ["6"] --> E ["5"] --> F ["4"] --> G ["3"] --> H ["2"] --> I ["1"]
kết thúc
sơ đồ con Packet2
J["ACK: 1"] --> K["ACK: 1"]
L["SACK: 3"] --> M["ACK: 1"]
N["SACK: 3-4"] --> O["ACK: 1"]
P["SACK: 6, 3-4"] --> Q["ACK: 1"]
kết thúc
```
</details>

Hình 6-48. Sự thừa nhận có chọn lọc

SACK là thông tin tư vấn nghiêm ngặt. Việc phát hiện tổn thất thực tế bằng cách sử dụng xác nhận trùng lặp và điều chỉnh cửa sổ tắc nghẽn chỉ tiến hành

như trước. Tuy nhiên, với SACK, TCP có thể phục hồi dễ dàng hơn từ tình huống nhiều gói tin bị mất cùng lúc, vì người gửi TCP biết gói tin nào chưa được nhận. SACK hiện được triển khai rộng rãi. Nó được mô tả trong RFC 2883, và kiểm soát tắc nghẽn TCP bằng SACK được mô tả trong RFC 3517.

Thay đổi thứ hai là việc sử dụng ECN bên cạnh việc mất gói tin như một tín hiệu tắc nghẽn. ECN là một cơ chế lớp IP để thông báo cho các máy chủ về tắc nghẽn mà chúng ta đã mô tả trong Mục 5.3.2. Với nó, máy nhận TCP có thể nhận tín hiệu tắc nghẽn từ IP.

Việc sử dụng ECN được bật cho kết nối TCP khi cả bên gửi và bên nhận đều chỉ ra khả năng sử dụng ECN bằng cách đặt bit ECE và CWR trong khi thiết lập kết nối. Nếu dùng ECN, mỗi gói tin mang đoạn TCP được đánh dấu trong tiêu đề IP để chỉ ra nó có thể mang tín hiệu ECN. Bộ định tuyến hỗ trợ ECN sẽ đặt tín hiệu tắc nghẽn trên gói tin có thể mang cờ ECN khi có tắc nghẽn, thay vì bỏ các gói tin đó sau khi có tắc nghẽn.

Bộ nhận TCP được thông báo nếu bất kỳ gói tin nào đến mang tín hiệu tắc nghẽn ECN. Bộ nhận sau đó sử dụng cờ ECE (ECN Echo) để báo cho người gửi TCP rằng gói tin của nó bị tắc nghẽn. Người gửi nói với bộ nhận rằng nó đã nghe tín hiệu bằng cách sử dụng cờ CWR (Congestion Window Reduced).

Người gửi TCP phản ứng với các thông báo tắc nghẽn này giống như phản ứng với mất gói tin được phát hiện qua các xác nhận trùng lặp. Tuy nhiên, tình hình hoàn toàn tốt hơn. Các gói tin tắc nghẽn đã được phát hiện và không có gói tin nào bị tổn hại. ECN được mô tả trong RFC 3168. Nó yêu cầu hỗ trợ cả máy chủ và bộ định tuyến, và chưa được sử dụng rộng rãi trên Internet.

Để biết thêm thông tin về bộ hành vi kiểm soát tắc nghẽn hoàn chỉnh được thực hiện trong TCP, xem RFC 5681.

# 6.5.11 TCP CUBIC

Để đối phó với các sản phẩm trễ băng thông ngày càng lớn, TCP CUBIC đã được phát triển (Ha et al., 2008 ). Như mô tả trước đây, các mạng có các sản phẩm trễ băng thông lớn phải mất nhiều thời gian khứ hồi để đạt được dung lượng sẵn có của đường dẫn đầu cuối. Cách tiếp cận chung đằng sau TCP CUBIC là tăng cửa sổ tắc nghẽn theo cách là hàm của thời gian kể từ lần xác nhận lặp lại cuối cùng, chứ không chỉ đơn giản dựa trên sự xuất hiện của AC

CUBIC cũng điều chỉnh cửa sổ tắc nghẽn của nó khác nhau như là một hàm của thời gian. Trái ngược với phương pháp kiểm soát tắc nghẽn AIMD tiêu chuẩn như chúng ta đã mô tả ở trên, cửa sổ tắc nghẽn tăng theo hàm bậc ba, ban đầu có sự tăng trưởng trong cửa sổ tắc nghẽn, tiếp theo là giai đoạn cao nguyên, và cuối cùng là giai đoạn tăng trưởng nhanh hơn. Hình 6-49 cho thấy sự phát triển của cửa sổ tắc nghẽn TCP CUBIC theo thời gian. Một lần nữa, một trong những khác biệt chính giữa

kể từ sự kiện tắc nghẽn cuối cùng, tăng nhanh chóng, sau đó ổn định đến cửa sổ tắc nghẽn mà người gửi đạt được trước sự kiện tắc nghẽn cuối cùng, và sau đó một lần nữa tăng để thăm dò tỷ lệ tối ưu trên tỷ lệ đó cho đến khi một sự kiện tắc nghẽn khác xảy ra.

![](images/131f3a5ba7720cfca50b8a3aa14b24aa445de864c0c45a69c63259e97fa948f6.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian kể từ sự kiện tắc nghẽn cuối cùng | Cửa sổ tắc nghẽn |
| --------------------------------- | ----------------- |
| 0 | 0 |
| 1 | Thấp |
| 2 | Trung bình |
| 3 | Cao |
| 4 | Cao |
| 5 | Cao |
| 6 | Cao |
| 7 | Cao |
| 8 | Cao |
| 9 | Cao |
| 10 | Cao |
| 11 | Cao |
| 12 | Cao |
| 13 | Cao |
| 14 | Cao |
| 15 | Cao |
| 16 | Cao |
| 17 | Cao |
| 18 | Cao |
| 19 | Cao |
| 20 | Cao |
| 21 | Cao |
| 22 | Cao |
| 23 | Cao |
| 24 | Cao |
| 25 | Cao |
| 26 | Cao |
| 27 | Cao |
| 28 | Cao |
| 29 | Cao |
| 30 | Cao |
| 31 | Cao |
| 32 | Cao |
| 33 | Cao |
| 34 | Cao |
| 35 | Cao |
| 36 | Cao |
| 37 | Cao |
| 38 | Cao |
| 39 | Cao |
| 40 | Cao |
| 41 | Cao |
| 42 | Cao |
| 43 | Cao |
| 44 | Cao |
| 45 | Cao |
| 46 | Cao |
| 47 | Cao |
| 48 | Cao |
| 49 | Cao |
| 50 | Cao |
| 51 | Cao |
| 52 | Cao |
| 53 | Cao |
| 54 | Cao |
| 55 | Cao |
| 56 | Cao |
| 57 | Cao |
| 58 | Cao |
| 59 | Cao |
| 60 | Cao |
| 61 | Cao |
| 62 | Cao |
| 63 | Cao |
| 64 | Cao |
| 65 | Cao |
| 66 | Cao |
| 67 | Cao |
| 68 | Cao |
| 69 | Cao |
| 70 | Cao |
| 71 | Cao |
| 72 | Cao |
| 73 | Cao |
| 74 | Cao |
| 75 | Cao |
| 76 | Cao |
| 77 | Cao |
| 78 | Cao |
| 79 | Cao |
| 80 | Cao |
| 81 | Cao |
| 82 | Cao |
| 83 | Cao |
| 84 | Cao |
| 85 | Cao |
| 86 | Cao |
| 87 | Cao |
| 88 | Cao |
| 89 | Cao |
| 90 | Cao |
| 91 | Cao |
| 92 | Cao |
| 93 | Cao |
| 94 | Cao |
| 95 | Cao |
| 96 | Cao |
| 97 | Cao |
| 98 | Cao |
| 99 | Cao |
| 100 | Cao |
</details>

Hình 6-49. Sự phát triển của cửa sổ tắc nghẽn TCP CUBIC.

TCP CUBIC được triển khai theo mặc định trong các hạt nhân Linux 2.6.19 trở lên, cũng như các phiên bản hiện đại của Windows.

# 6.6 GIAO THỨC VẬN CHUYỂN VÀ KIỂM SOÁT TUYỆT VỜI

Khi dung lượng mạng tăng lên, một số chế độ hoạt động thông thường của TCP không còn đạt hiệu suất tối ưu nữa. Đặc biệt, các giao thức định hướng kết nối như TCP có thể gặp các vấn đề về thiết lập kết nối cao, cũng như hiệu suất trên mạng có bộ đệm lớn. Trong phần còn lại của phần này, chúng ta thảo luận một số phát triển gần đây trong các giao thức vận chuyển để giải quyết các vấn đề này.

# 6.6.1 QUIC: Kết nối Internet UDP nhanh

QUIC, ban đầu được đề xuất là (Quick UDP Internet Connections) là một giao thức vận chuyển nhằm cải thiện một số đặc tính thông lượng và độ trễ của TCP.Nó đã được sử dụng trong hơn một nửa các kết nối từ trình duyệt Chrome đến các dịch vụ của Google trước khi nó được chuẩn hoá.Tuy nhiên, hầu hết các trình duyệt web khác ngoài Google Chrome không hỗ trợ giao thức này.

Như tên gọi, QUIC chạy trên UDP và mục tiêu chính của nó là làm cho các giao thức ứng dụng như giao thức Web (được thảo luận trong Chương 7) nhanh hơn. Chúng ta sẽ thảo luận chi tiết hơn về cách QUIC tương tác với các giao thức ứng dụng của Web trong Chương 7. Như chúng ta sẽ sớm thấy, một ứng dụng như Web dựa vào các giao thức ứng dụng như Web, chẳng hạn như Web, để tạo ra các giao thức ứng dụng nhanh hơn.

QUIC thiết lập nhiều kết nối song song để tải một trang web riêng lẻ.Bởi vì nhiều kết nối đó là đến một máy chủ chung, việc thiết lập một kết nối mới để tải từng đối tượng Web riêng lẻ có thể dẫn đến chi phí đáng kể.Kết quả là, QUIC nhằm mục đích ghép các kết nối này trên một dòng UDP duy nhất, đồng thời đảm bảo rằng nếu một lần truyền đối tượng Web bị trì hoãn, cuối cùng nó không chặn việc truyền các đối tượng khác.

Bởi vì QUIC dựa trên UDP, nó không tự động đạt được sự vận chuyển đáng tin cậy.Nếu một số dữ liệu bị mất trong một luồng, giao thức có thể tiếp tục truyền dữ liệu cho các luồng khác một cách độc lập, điều này cuối cùng có thể cải thiện hiệu suất của các liên kết với tỷ lệ lỗi truyền cao.QUIC cũng thực hiện nhiều tối ưu hoá khác để cải thiện hiệu suất, chẳng hạn như cõng thông tin mã hoá cấp ứng dụng khi thiết lập kết nối vận chuyển và mã hoá từng gói tin riêng lẻ để việc mất một gói tin không ngăn chặn việc giải mã các gói tin tiếp theo.QUIC cũng cung cấp các cơ chế để cải thiện tốc độ chuyển mạng (ví dụ, từ kết nối di động sang kết nối WiFi), sử dụng định danh kết nối như một cách để duy trì trạng thái khi các điểm cuối thay đổi mạng.

# 6.6.2 BBR: Kiểm soát tắc nghẽn dựa trên băng thông cổ chai

Khi bộ đệm cổ chai là lớn, các thuật toán kiểm soát tắc nghẽn dựa trên tổn thất như được mô tả trước đó cuối cùng sẽ lấp đầy các bộ đệm này gây ra một hiện tượng được gọi là bộ đệm.Ý tưởng đằng sau bộ đệm khá đơn giản: khi các thiết bị mạng trong dọc theo đường dẫn mạng có bộ đệm quá lớn, một người gửi TCP với một cửa sổ tắc nghẽn lớn có thể gửi với tốc độ vượt quá khả năng của mạng trước khi nó nhận được tín hiệu mất mát. Bộ đệm ở giữa mạng có thể lấp đầy, trì hoãn các sự kiện tắc nghẽn cho những người gửi đang gửi quá nhanh (nghĩa là không thả gói tin) và quan trọng là tăng độ trễ mạng cho những người gửi có gói tin xếp hàng phía sau các gói tin trong một bộ đệm lớn (Gettys, 2011).

Giải quyết bộ đệm có thể đạt được bằng nhiều cách. Một cách tiếp cận có thể là đơn giản là giảm kích thước bộ đệm trong các thiết bị mạng; thật không may, điều này đòi hỏi các nhà cung cấp và nhà sản xuất thiết bị mạng, từ các điểm truy cập không dây đến các bộ định tuyến xương sống, phải giảm kích thước bộ đệm trong thiết bị của họ. Ngay cả khi chiến thắng, vẫn còn quá nhiều thiết bị cũ trong mạng để chỉ dựa vào cách tiếp cận này. Một cách tiếp cận khác là phát triển một giải pháp thay thế cho kiểm soát tắc nghẽn dựa trên tổn thất, đó là cách tiếp cận của BBR.

Ý tưởng chính đằng sau BBR là đo băng thông cổ chai và độ trễ lan truyền vòng và sử dụng ước tính các tham số này để gửi tại chính xác điểm hoạt động thích hợp. BBR do đó liên tục theo dõi băng thông cổ chai và độ trễ lan truyền vòng. TCP đã theo dõi thời gian vòng; BBR mở rộng chức năng hiện có bằng cách theo dõi tốc độ phân phối của giao thức vận chuyển theo thời gian. BBR tính toán hiệu quả băng thông cổ chai như là một phần của giao thức vận chuyển.

tối đa của tỷ lệ giao hàng đo được trong một khoảng thời gian nhất định-thường là sáu đến mười chuyến khứ hồi.

Triết lý chung của BBR là, cho đến sản phẩm trễ băng thông của đường dẫn, thời gian khứ hồi sẽ không tăng lên vì không có sự đệm thêm nào; mặt khác, tốc độ giao hàng sẽ vẫn tỷ lệ nghịch với thời gian khứ hồi và tỷ lệ thuận với số gói tin trong chuyến bay (cửa sổ ). Khi số gói tin trong chuyến bay vượt quá sản phẩm trễ băng thông, độ trễ bắt đầu tăng khi các gói tin được xếp hàng và tốc độ giao hàng chững lại. Chính tại thời điểm này, BBR tìm cách vận hành. Hình 6-50 cho thấy

![](images/54aaeaab551b15aaf5032cc013a59c06e937a26cdf3ec303105ecdbb9a07c608.jpg)  
Hình 6-50. Điểm vận hành BBR.

Do đó, chìa khóa của BBR là liên tục cập nhật các ước tính về băng thông cổ chai và độ trễ khứ hồi cho phù hợp. Mỗi lần ghi nhận cung cấp thông tin mới, cập nhật về thời gian khứ hồi và tốc độ giao hàng trung bình, đồng thời kiểm tra để đảm bảo tốc độ giao hàng không bị giới hạn bởi ứng dụng (như đôi khi xảy ra trong các giao thức phản hồi yêu cầu ). Phần thứ hai của BBR là tự điều chỉnh nhịp dữ liệu sao cho phù hợp với tốc độ băng thông cổ chai. Tốc độ điều chỉnh nhịp là tham số quan

BBR giảm thiểu sự chậm trễ bằng cách dành phần lớn thời gian của nó với chính xác một băng thông-khoảng thời gian của sản phẩm bị chậm trong chuyến bay, tiến bộ ở tốc độ chính xác băng thông cổ chai. Hội tụ với tốc độ cổ chai là khá nhanh.

Google đã triển khai BBR khá phổ biến, cả trên mạng xương sống nội bộ lẫn trong nhiều ứng dụng. Tuy nhiên, một câu hỏi mở là kiểm soát tắc nghẽn dựa trên BBR cạnh tranh tốt như thế nào với kiểm soát tắc nghẽn thông thường dựa trên TCP. Ví dụ, trong một thí nghiệm gần đây, các nhà nghiên cứu phát hiện ra một người gửi BBR đang tiêu thụ 40% dung lượng liên kết khi chia sẻ đường dẫn mạng với 16 kết nối vận chuyển khác, mỗi kết nối nhận được ít hơn 4% băng thông còn lại (Ware et

# 6.6.3 Tương lai của TCP

Là con ngựa thồ của Internet, TCP đã được sử dụng cho nhiều ứng dụng và được mở rộng theo thời gian để mang lại hiệu suất tốt trên một loạt các mạng lưới. Nhiều phiên bản được triển khai với các triển khai hơi khác so với các thuật toán cổ điển mà chúng tôi đã mô tả, đặc biệt là kiểm soát tắc nghẽn và chống lại các cuộc tấn công. Có khả năng TCP sẽ tiếp tục phát triển với Internet. Chúng tôi sẽ đề cập đến hai vấn đề cụ thể.

Đầu tiên là TCP không cung cấp ngữ nghĩa vận chuyển mà tất cả các ứng dụng đều muốn. Ví dụ, một số ứng dụng muốn gửi tin nhắn hoặc bản ghi mà ranh giới cần được bảo tồn. Các ứng dụng khác làm việc với một nhóm các cuộc hội thoại liên quan, chẳng hạn như trình duyệt Web chuyển nhiều đối tượng từ cùng một máy chủ. Vẫn còn các ứng dụng khác muốn kiểm soát tốt hơn các đường dẫn mạng mà họ sử dụng. TCP với giao diện ổ cắm tiêu chuẩn của nó không đáp ứng tốt các nhu cầu này. Về cơ bản, ứng dụng có gánh nặng xử lý bất kỳ vấn đề nào không được giải quyết bởi TCP. Điều này đã dẫn đến các đề xuất cho các giao thức mới có giao diện hơi khác nhau. Hai ví dụ là SCTP và SST. Tuy nhiên, bất cứ khi nào ai đó đề xuất thay đổi một cái gì đó đã hoạt động tốt trong thời gian dài, luôn có một cuộc chiến lớn giữa các nhà sử dụng đang yêu cầu nhiều tính năng hơn "và " Nếu nó không hỏng, đừng sửa nó ".

# 6.7 VẤN ĐỀ HIỆU SUẤT

Các vấn đề về hiệu suất là cực kỳ quan trọng trong mạng máy tính. Khi hàng trăm hoặc hàng nghìn máy tính được kết nối với nhau, các tương tác phức tạp, với những hậu quả không lường trước được, là phổ biến. Thông thường, sự phức tạp này dẫn đến sự kém hiệu quả của các hệ thống máy tính.

Trong các phần sau, chúng ta sẽ xem xét nhiều vấn đề liên quan đến hiệu suất mạng để xem những loại vấn đề nào tồn tại và có thể làm gì để giải quyết chúng.

Thật không may, hiểu được hiệu suất mạng là một nghệ thuật hơn là khoa học. Có rất ít lý thuyết cơ bản thực sự có ích trong thực tế. Điều tốt nhất chúng ta có thể làm là đưa ra một số quy tắc kinh nghiệm có được từ kinh nghiệm thực tế và đưa ra các ví dụ lấy từ thế giới thực. Chúng tôi đã trì hoãn cuộc thảo luận này cho đến khi chúng tôi nghiên cứu lớp vận chuyển vì hiệu suất mà các ứng dụng nhận được phụ thuộc vào hiệu suất kết hợp của các lớp vận chuyển, mạng và liên kết, và có thể sử dụng TCP làm ví

Trong các phần tiếp theo, chúng ta sẽ xem xét tám khía cạnh của hiệu suất mạng:

1. Vấn đề về hiệu suất.   
2. Đo lường hiệu suất mạng.   
3. Đo thông lượng mạng truy cập.   
4. Đo lường chất lượng trải nghiệm.   
5. Thiết kế máy chủ cho mạng nhanh.   
6. Xử lý phân đoạn nhanh.   
7. Nén tiêu đề.   
8. Các giao thức cho các mạng “dài béo”.

Những khía cạnh này xem xét hiệu suất mạng cả ở máy chủ và trên toàn mạng, và khi các mạng được tăng tốc độ và kích thước.

# 6.7.1 Sự cố về hiệu suất trong Mạng máy tính

Một số vấn đề về hiệu suất, chẳng hạn như tắc nghẽn, là do quá tải nguồn lực tạm thời. Nếu lưu lượng truy cập đột ngột đến bộ định tuyến nhiều hơn khả năng xử lý của bộ định tuyến, tắc nghẽn sẽ tăng lên và hiệu suất sẽ bị ảnh hưởng. Chúng tôi đã nghiên cứu chi tiết về tắc nghẽn trong chương này và Chương 5.

Hiệu suất cũng giảm khi có sự mất cân bằng tài nguyên cấu trúc.Ví dụ, nếu một đường truyền gigabit được gắn vào một PC cấp thấp, máy chủ nghèo sẽ không thể xử lý các gói tin đến đủ nhanh và một số sẽ bị mất.Các gói tin này cuối cùng sẽ được truyền lại, thêm sự chậm trễ, lãng phí băng thông và nói chung là giảm hiệu suất.

Quá tải cũng có thể được kích hoạt đồng bộ. Ví dụ, nếu một đoạn chứa tham số sai (chẳng hạn cổng mà nó được định sẵn), trong nhiều trường hợp, người nhận sẽ cẩn trọng gửi lại thông báo lỗi. Giờ hãy xem điều gì có thể xảy ra nếu một đoạn sai được phát tới 1000 máy: mỗi máy có thể gửi lại một thông báo lỗi. Cơn bão phát đi có thể làm tê liệt mạng lưới.

UDP bị vấn đề này cho đến khi giao thức ICMP được thay đổi để khiến các máy chủ không phản hồi các lỗi trong các phân đoạn UDP được gửi đến địa chỉ phát sóng.Các mạng không dây phải đặc biệt cẩn thận để tránh các phản hồi phát sóng không được kiểm tra vì phát sóng xảy ra tự nhiên và băng thông không dây bị hạn chế.

Một ví dụ thứ hai về quá tải đồng bộ là những gì xảy ra sau khi điện bị hỏng. Khi điện trở lại, tất cả các máy tính bắt đầu khởi động lại cùng một lúc. Một chuỗi khởi động lại điển hình có thể yêu cầu trước tiên đến một số máy chủ (DHCP) để tìm hiểu danh tính thực của một người, và sau đó đến một số máy chủ tập tin để có được một bản sao của hệ điều hành. Nếu hàng trăm máy trong trung tâm dữ liệu đều làm điều này cùng một lúc, máy chủ có thể sẽ sụp đổ dưới tải.

Ngay cả khi không có quá tải đồng bộ và sự hiện diện của đủ tài nguyên, hiệu suất kém có thể xảy ra do thiếu điều chỉnh hệ thống.Ví dụ, nếu một máy có nhiều CPU và bộ nhớ nhưng không đủ bộ nhớ đã được phân bổ cho không gian đệm, điều khiển dòng chảy sẽ làm chậm tiếp nhận đoạn và hạn chế hiệu suất.Đây là một vấn đề cho nhiều kết nối TCP khi Internet trở nên nhanh hơn nhưng kích thước mặc định của cửa sổ điều khiển dòng chảy vẫn cố định ở 64 KB.

Một vấn đề điều chỉnh khác là đặt thời gian chờ. Khi một đoạn được gửi đi, một bộ đếm thời gian được đặt để bảo vệ khỏi mất đoạn đó. Nếu thời gian chờ được đặt quá ngắn, việc truyền lại không cần thiết sẽ xảy ra, gây tắc nghẽn dây dẫn. Nếu thời gian chờ được đặt quá dài, những trễ không cần thiết sẽ xảy ra sau khi một đoạn bị mất. Những tham số có thể điều chỉnh khác bao gồm thời gian chờ dữ liệu để gồng mình lên trước khi gửi một sự xác nhận riêng, và bao nhiêu lần truyền lại trước khi bỏ cuộc.

Một vấn đề hiệu suất khác xảy ra với các ứng dụng thời gian thực như âm thanh và video là jitter. Trung bình, có đủ băng thông không đủ để đạt hiệu suất tốt. Cũng cần có độ trễ truyền dẫn ngắn. Để đạt được độ trễ ngắn một cách nhất quán, cần phải thiết kế cẩn thận tải trọng trên mạng, hỗ trợ chất lượng dịch vụ tại các lớp liên kết và mạng, hoặc cả hai.

# 6.7.2 Đo hiệu suất mạng

Các nhà khai thác mạng cũng như người dùng đều muốn đo lường hiệu suất của mạng. Ví dụ, một phép đo phổ biến là đo thông lượng mạng truy cập (đôi khi được gọi đơn giản là "tốc độ" ). Ví dụ, nhiều người dùng Internet đã sử dụng các công cụ như Speedtest (www.speedtest.net) để đo lường hiệu suất của mạng truy cập. Cách tiếp cận thông thường để thực hiện các bài kiểm tra này từ lâu là gửi càng nhiều lưu lượng trên mạng càng nhanh càng tốt (về cơ bản là "đóng ống dẫn" ). Tuy nhiên, khi tốc độ truy cập mạng tăng lên, việc đo tốc độ của liên kết truy cập trở nên khó khăn hơn, vì việc lấp đầy ống dẫn đòi hỏi nhiều dữ liệu hơn, và các nút thắt mạng giữa máy khách và máy chủ được kiểm tra di chuyển đến nơi khác trong mạng. Có lẽ quan trọng hơn, tốc độ ngày càng ít liên quan đến hiệu suất mạng hơn.

Do đó, đo lường hiệu suất mạng đang tiếp tục phát triển, đặc biệt là trong kỷ nguyên của mạng truy cập gigabit.

# 6.7.3 Đo thông lượng mạng truy cập

Phương pháp thông thường để đo thông lượng mạng đơn giản là gửi càng nhiều dữ liệu dọc theo đường dẫn mạng càng tốt trong một khoảng thời gian nhất định, và chia lượng dữ liệu được truyền cho thời gian truyền dữ liệu, do đó cho ra một tính toán thông lượng trung bình. Mặc dù có vẻ đơn giản và nói chung là thích hợp, phương pháp này gặp một số thiếu sót: quan trọng nhất, một kết nối TCP thường không thể làm cạn kiệt dung lượng của một liên kết mạng, đặc biệt khi tốc độ của các liên kết truy cập tiếp tục tăng.Ngoài ra, nếu kiểm thử bắt được phần đầu của việc truyền, thì kiểm thử có thể bắt được tốc độ truyền trước trạng thái ổn định (ví dụ TCP khởi động chậm), mà cuối cùng có thể dẫn đến một kiểm thử ước lượng thấp thông lượng mạng truy cập.Cuối cùng, các kiểm thử dựa trên máy khách (như speedtest.net hay bất kỳ loại kiểm thử thông lượng nào có thể chạy từ thiết bị khách) ngày càng dẫn đến việc đo các giới hạn hiệu suất khác ngoài mạng truy cập (ví dụ, radio của thiết bị, mạng truy cập không dây).

Để giải quyết những thiếu sót này, ngày càng nghiêm trọng khi tốc độ truy cập ngày càng vượt quá gigabit, một số phương pháp tốt nhất đã xuất hiện để đo thông lượng mạng truy cập (Feamster et al., 2020 ). Đầu tiên là sử dụng nhiều kết nối TCP song song để lấp đầy dung lượng của liên kết truy cập. Các thử nghiệm về thử nghiệm tốc độ ban đầu cho thấy bốn kết nối TCP thường đủ để lấp đầy dung lượng mạng truy cập (Sundaresan 2011); hầu hết các công cụ dựa trên

Một thực hành tốt thứ hai, ngày càng trở nên quan trọng khi thông lượng của liên kết truy cập ISP vượt quá thông lượng của mạng gia đình (và các phần khác của đường dẫn đầu cuối), là thực hiện các thử nghiệm thông lượng mạng truy cập trực tiếp từ bộ định tuyến nhà.Thực hiện các thử nghiệm theo cách này giảm thiểu khả năng các yếu tố bên ngoài (ví dụ: thiết bị khách, mạng không dây của người dùng) hạn chế thử nghiệm thông lượng.

Khi tốc độ tiếp tục tăng, có khả năng sẽ xuất hiện các phương pháp tốt hơn, chẳng hạn như đo nhiều điểm đến Internet song song từ một kết nối truy cập duy nhất. Cách tiếp cận như vậy có thể cần thiết, đặc biệt nếu phía máy chủ của các kết nối này trở thành nguồn gây ra nhiều tắc nghẽn thông lượng mạng hơn. Khi tốc độ tiếp tục tăng, cũng có sự quan tâm ngày càng tăng trong việc phát triển cái gọi là thử nghiệm thông lượng " thụ động ", không đưa lượng lớn lưu lượng truy cập bổ sung vào mạng mà quan sát lưu lượng khi nó đi qua đường

mạng và cố gắng ước tính thông lượng mạng dựa trên các quan sát thụ động (trong khi các phép đo thông lượng truy cập thụ động đáng tin cậy vẫn chưa tồn tại, cách tiếp cận như vậy cuối cùng có thể không giống với cách tiếp cận của BBR về giám sát độ trễ và tỷ lệ phân phối để ước tính băng thông cổ chai).

# 6.7.4 Đo lường chất lượng trải nghiệm

Cuối cùng, khi tốc độ mạng truy cập tăng lên, chỉ số hiệu suất nổi bật nhất có thể không phải là tốc độ của mạng truy cập xét về thông lượng, mà là liệu các ứng dụng có hoạt động như người dùng mong đợi hay không. Ví dụ, trong trường hợp video, trải nghiệm của người dùng thường không phụ thuộc vào thông lượng, vượt qua một điểm nhất định (Ramachandran et al., 2019). Cuối cùng, trải nghiệm của người dùng khi truyền video được xác định bởi các yếu tố như tốc độ video bắt đầu phát nhanh như thế nào (

Theo đó, đo lường hiệu suất mạng hiện đại đang vượt ra ngoài các bài kiểm tra tốc độ đơn giản, trong nỗ lực ước tính chất lượng trải nghiệm của người dùng, thường dựa trên quan sát thụ động lưu lượng mạng. Những ước tính này đang trở nên khá phổ biến đối với video phát trực tuyến (Ahmed et al., 2017; Krishnamoorthy et al., 2017; Mangla et al., 2018; và Bronzino et al., 2020).

Tất nhiên, chất lượng trải nghiệm của người dùng là thước đo liệu họ có hài lòng với dịch vụ mà họ đang sử dụng hay không.Các số liệu này cuối cùng là do con người xem xét và thậm chí có thể yêu cầu phản hồi của con người (ví dụ: khảo sát thời gian thực hoặc cơ chế phản hồi từ người dùng). các nhà cung cấp dịch vụ Internet tiếp tục quan tâm đến các cơ chế có thể suy luận hoặc dự đoán chất lượng trải nghiệm và sự tương tác của người dùng từ những thứ mà họ có thể đo lường trực tiếp (ví dụ: thông lượng ứng dụng, thời gian mất gói và thời gian ghé thăm, v.v.).

Chúng ta vẫn còn xa mới có thể nhìn thấy ước tính tự động về chất lượng trải nghiệm của người dùng dựa trên việc đo lường thụ động các tính năng trong lưu lượng mạng, nhưng khu vực này vẫn là một khu vực chín muồi để khám phá tại giao điểm của học máy và mạng. Cuối cùng, các ứng dụng có thể vượt ra ngoài mạng, vì các giao thức vận chuyển (và các nhà khai thác mạng) thậm chí có thể tối ưu hóa tài nguyên cho người dùng cần trải nghiệm chất lượng cao hơn. Ví dụ, người dùng đang phát video ở một khu vực xa xôi trong nhà nhưng đã bỏ đi có thể ít quan tâm đến chất lượng của luồng ứng dụng hơn là người dùng đang say sưa xem phim. Tất nhiên, việc phân biệt giữa người dùng đang xem video với người đi vào bếp uống nước và không thèm nhấn nút tạm dừng trước khi rời đi có thể khó khăn.

# 6.7.5 Thiết kế máy chủ cho mạng nhanh

Đo lường và sửa chữa có thể cải thiện hiệu suất đáng kể, nhưng chúng không thể thay thế cho thiết kế tốt ngay từ đầu. Một mạng lưới được thiết kế kém chỉ có thể được cải thiện đến vậy. Ngoài ra, nó phải được thiết kế lại từ đầu.

Trong phần này, chúng tôi sẽ trình bày một số quy tắc kinh nghiệm cho việc triển khai phần mềm các giao thức mạng trên máy chủ. Đáng ngạc nhiên là kinh nghiệm cho thấy đây thường là một nút cổ chai hiệu suất trên các mạng nhanh, vì hai lý do. Thứ nhất, NIC (Chứng thư giao diện mạng) và bộ định tuyến đã được thiết kế (với sự hỗ trợ phần cứng) để chạy ở "tốc độ dây." Điều này có nghĩa là chúng có thể xử lý các gói tin nhanh như các gói tin có thể đến được trên liên kết. Thứ hai

Giảm chi phí phần mềm sẽ cải thiện hiệu suất bằng cách tăng thông lượng và giảm độ trễ. Nó cũng có thể giảm năng lượng tiêu tốn cho mạng lưới, một yếu tố quan trọng đối với máy tính di động. Hầu hết những ý tưởng này đã được các nhà thiết kế mạng biết đến trong nhiều năm. Chúng lần đầu tiên được Mogul (1993) nêu rõ ràng; cách xử lý của chúng ta phần lớn tuân theo cách của ông. Một nguồn khác có liên quan là Metcalfe (1993).

# Tốc độ máy chủ quan trọng hơn tốc độ mạng

Kinh nghiệm lâu năm đã chỉ ra rằng trong gần như tất cả các mạng nhanh, hệ điều hành và giao thức chi phí chiếm ưu thế thời gian thực tế trên dây. Ví dụ, về lý thuyết, thời gian RPC tối thiểu trên Ethernet 1-Gbps là

/$1\mu \mathrm{sec}$
/
( 1) Tên của một chương trình RPC, tương ứng với một yêu cầu tối thiểu (64 byte) theo sau là một đáp ứng tối thiểu (64 byte ). Trong thực tế, vượt qua được chi phí phần mềm và có được thời gian RPC gần như là một thành tựu đáng kể. Trong thực tế, điều này hiếm khi xảy ra.

Tương tự, vấn đề lớn nhất khi chạy ở 1 Gbps là thường nhận các bit từ bộ đệm của người dùng vào mạng đủ nhanh và có máy chủ nhận xử lý chúng nhanh như khi chúng đi vào.Nếu bạn tăng gấp đôi tốc độ của máy chủ (CPU và bộ nhớ ), bạn thường có thể gần gấp đôi thông lượng.Gấp đôi dung lượng mạng không có tác dụng nếu cổ chai là trong các máy chủ.

# Giảm số lượng gói để giảm chi phí

Mỗi đoạn có một lượng chi phí nhất định (ví dụ: phần đầu) cũng như dữ liệu (ví dụ: trọng tải). Băng thông cần thiết cho cả hai thành phần. Xử lý cũng cần thiết cho cả hai thành phần (ví dụ: xử lý phần đầu và thực hiện tổng kiểm tra). Khi gửi 1 triệu byte, chi phí dữ liệu là như nhau bất kể kích thước đoạn là bao nhiêu. Tuy nhiên, sử dụng đoạn 128 byte có nghĩa là chi phí cho mỗi đoạn gấp 32 lần so với sử dụng đoạn 4KB. Băng thông và

Hiệu ứng này khuếch đại lên mỗi gói trong các lớp thấp hơn. Mỗi gói đến gây ra một ngắt mới nếu máy chủ theo kịp. Trên một bộ xử lý được truyền bằng ống hiện đại, mỗi ngắt phá vỡ đường ống CPU, can thiệp vào bộ nhớ đệm, đòi hỏi thay đổi bối cảnh quản lý bộ nhớ, làm rỗng bảng dự đoán nhánh, và buộc một số đáng kể các thanh ghi CPU phải được lưu. Việc giảm n lần các phân đoạn được gửi, do đó làm giảm ngắt và chi phí gói theo hệ số n.

Bạn có thể nói rằng cả con người và máy tính đều kém trong việc đa nhiệm. Quan sát này làm nền tảng cho mong muốn gửi các gói tin MTU lớn như sẽ đi dọc theo đường dẫn mạng mà không bị phân mảnh. Các cơ chế như thuật toán Nagle và giải pháp Clark cũng đang cố gắng tránh gửi các gói tin nhỏ.

# Giảm thiểu việc chạm vào dữ liệu

Cách đơn giản nhất để thực hiện ngăn xếp giao thức theo lớp là với một mô-đun cho mỗi lớp. Không may là điều này dẫn đến sao chép (hoặc ít nhất là truy cập dữ liệu trên nhiều lần truyền) vì mỗi lớp thực hiện công việc riêng của nó. Ví dụ, sau khi một gói tin được NIC nhận, nó thường được sao chép vào bộ đệm hạt nhân. Từ đó, nó được sao chép vào bộ đệm lớp mạng để xử lý lớp mạng, sau đó đến bộ đệm lớp vận chuyển để xử lý lớp vận chuyển, và cuối cùng đến quá trình ứng dụng nhận. Không có gì lạ khi một gói tin đến được sao chép ba hoặc bốn lần trước khi phân đoạn kèm theo nó được gửi đi.

Tất cả việc sao chép này có thể làm giảm hiệu suất rất nhiều vì các thao tác bộ nhớ là một thứ tự chậm hơn nhiều so với các lệnh register-register. Ví dụ, nếu 20% các lệnh thực sự đi vào bộ nhớ (tức là, là cache misses), có khả năng khi chạm vào các gói tin đến, thời gian thực thi lệnh trung bình được làm chậm lại theo hệ số 2.8 (

/$0.8 \times 1 + 0.2 \times 10$
/
Hỗ trợ phần cứng sẽ không giúp được gì ở đây. Vấn đề là hệ điều hành sao chép quá nhiều.

Một hệ điều hành thông minh sẽ giảm thiểu sao chép bằng cách kết hợp xử lý nhiều lớp.Ví dụ, TCP và IP thường được thực hiện cùng nhau (như "TCP/IP") để không cần phải sao chép trọng tải của gói tin khi xử lý chuyển từ mạng sang lớp vận chuyển.Một mẹo phổ biến khác là thực hiện nhiều thao tác trong một lớp trong một lần chuyển qua dữ liệu.Ví dụ, tổng kiểm tra thường được tính toán trong khi sao chép dữ liệu (khi nó phải được sao chép) và tổng kiểm tra mới được tính toán được gắn vào cuối.

# Giảm thiểu chuyển đổi ngữ cảnh

Một quy tắc liên quan là các công tắc ngữ cảnh (ví dụ, từ chế độ hạt nhân sang chế độ người dùng) là chết người.Chúng có các thuộc tính xấu của ngắt và sao chép kết hợp.Chi phí này là lý do tại sao các giao thức vận chuyển thường được thực hiện trong hạt nhân.Giống như giảm số lượng gói tin, các công tắc ngữ cảnh có thể được giảm bằng cách có thủ tục thư viện gửi dữ liệu làm bộ đệm nội bộ cho đến khi nó có một lượng đáng kể

Tương tự, ở phía nhận, các phân đoạn nhỏ đến nên được thu thập cùng nhau và truyền cho người dùng trong một lần thay vì riêng lẻ, để giảm thiểu chuyển ngữ cảnh.

Trong trường hợp tốt nhất, gói tin đến gây ra một chuyển đổi ngữ cảnh từ người dùng hiện tại sang hạt nhân, và sau đó chuyển sang quá trình nhận để cung cấp cho nó dữ liệu mới đến. Không may là, với một số hệ điều hành, các chuyển đổi ngữ cảnh bổ sung xảy ra. Ví dụ, nếu trình quản lý mạng chạy như một quá trình đặc biệt trong không gian người dùng, một gói tin đến có thể gây ra một chuyển đổi ngữ cảnh từ người dùng hiện tại sang hạt nhân, sau đó một chuyển đổi khác từ hạt nhân sang trình quản lý mạng, tiếp theo là một chuyển đổi khác trở lại hạt nhân, và cuối cùng là một chuyển đổi từ hạt nhân sang quá trình nhận. Trình tự này được hiển thị trong Hình 6-51. Tất cả các chuyển đổi ngữ cảnh này trên mỗi gói tin đều lãng phí thời gian CPU và có thể có ảnh hưởng tàn phá đến hiệu suất mạng.

![](images/84700d7718e74d669fc1293d332964b82910ca76a78a1cb05f6a5522d3027d5e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Quá trình người dùng đang chạy tại thời điểm gói tin đến"] - - > B ((1))
B --> C["Quản lý mạng"]
C --> D((2))
D --> E["Quy trình nhận"]
E --> F((3))
F --> G["(4)"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#ccf,đột quỵ:#333
kiểu D điền:#ccf,đột quỵ:#333
kiểu E điền:#ccf,đột quỵ:#333
kiểu F điền:#ccf,đột quỵ:#333
kiểu G điền:#ccf,đột quỵ:#333
```
</details>

Hình 6-51. Bốn công tắc ngữ cảnh để xử lý một gói tin với một trình quản lý mạng không gian người dùng.

# Tránh tắc nghẽn tốt hơn là phục hồi sau đó

Câu châm ngôn cổ xưa " Phòng ngừa thì đáng giá chữa trị " đã đúng với tình trạng tắc nghẽn mạng. Khi mạng bị tắc nghẽn, các gói tin bị mất, băng thông bị lãng phí, sự chậm trễ vô ích được đưa ra, và nhiều thứ khác nữa. Tất cả những chi phí này đều không cần thiết, và để phục hồi sau tắc nghẽn cần thời gian và sự kiên nhẫn. Không có tắc nghẽn ngay từ đầu sẽ tốt hơn. Tránh tắc nghẽn cũng giống như tiêm vắc-xin DTP: bạn sẽ đau một chút khi tiêm, nhưng sẽ ngăn ngừa được những tổn thương có thể

# Tránh hết thời gian chờ

Bộ đếm thời gian là cần thiết trong mạng, nhưng chúng nên được dùng một cách tiết kiệm và giảm thiểu thời gian chờ. Khi bộ đếm thời gian tắt, một số hành động thường được lặp lại. Nếu thật sự cần lặp lại hành động, thì cứ làm đi, nhưng lặp lại nó không cần thiết thì lãng phí.

Để tránh làm việc thêm, hãy cẩn thận với việc thiết lập thời gian theo hướng bảo thủ. Một bộ đếm thời gian quá lâu sẽ làm tăng thêm một chút độ trễ cho một kết nối trong trường hợp (không chắc) một đoạn bị mất. Một bộ đếm thời gian sẽ tắt khi đáng lẽ nó không nên sử dụng hết tài nguyên máy chủ, lãng phí băng thông và đặt thêm tải lên có lẽ hàng chục bộ định tuyến mà không có lý do chính đáng.

# 6.7.6 Xử lý phân đoạn nhanh

Bây giờ chúng ta đã đề cập đến các quy tắc chung, chúng ta sẽ xem xét một số phương pháp cụ thể để tăng tốc độ xử lý đoạn. Để biết thêm thông tin, xem Clark et al. (1989) và Chase et al. (2001).

Quá trình xử lý phân đoạn có hai thành phần: quá trình xử lý phân đoạn trên mỗi phân đoạn và quá trình xử lý trên mỗi byte. Cả hai đều phải được tấn công. Chìa khoá để xử lý phân đoạn nhanh là tách riêng trường hợp thông thường, thành công (truyền dữ liệu một chiều) và xử lý nó một cách đặc biệt. Nhiều giao thức có xu hướng nhấn mạnh phải làm gì khi có gì đó không ổn (v. d., một gói bị mất), nhưng để làm cho giao thức chạy nhanh, người thiết kế nên nhắm mục tiêu giảm thiểu thời gian xử lý

Mặc dù cần một dãy các đoạn đặc biệt để vào trạng thái được xác lập, một khi ở đó, xử lý đoạn rất đơn giản cho đến khi một bên bắt đầu đóng kết nối. Hãy bắt đầu bằng cách kiểm tra bên gửi trong trạng thái được xác lập khi có dữ liệu cần truyền. Để cho rõ, ở đây chúng ta giả định rằng thực thể vận chuyển nằm trong hạt nhân, mặc dù ý tưởng tương tự cũng được áp dụng nếu nó là một tiến trình không gian người dùng hay thư viện bên trong tiến trình gửi. Trong Hình 6-52, tiến trình gửi bẫy vào hạt nhân để thực hiện GỬI. Việc đầu tiên thực thể vận chuyển làm là kiểm tra xem đây có phải là trường hợp thông thường không: trạng thái được xác lập, không bên nào cố đóng kết nối, một đoạn đầy đủ thông thường (tức là không phải một đoạn ngoài băng tần) đang được gửi, và có đủ không gian cửa sổ sẵn sàng tại bộ nhận. Nếu mọi điều kiện được đáp ứng, không cần kiểm tra thêm nữa, và có thể thực hiện đường nhanh qua thực thể vận chuyển gửi. Thông thường, đường này được thực hiện hầu hết thời gian.

Trong trường hợp thông thường, tiêu đề của phân đoạn dữ liệu liên tiếp gần như giống nhau. Để tận dụng điều này, một tiêu đề nguyên mẫu được cất giữ trong thực thể vận chuyển. Khi bắt đầu đường nhanh, nó được sao chép càng nhanh càng tốt vào bộ đệm chà, từng từ một. Những trường thay đổi từ phân đoạn này sang phân đoạn khác bị ghi đè lên bộ đệm. Thường thì, những trường này dễ dàng được lấy từ biến trạng thái, như số thứ tự tiếp theo. Một con trỏ đến tiêu đề phân đoạn đầy đủ cộng với một con trỏ đến dữ liệu người dùng, sau đó được truyền đến lớp mạng. Ở đây, có thể theo chiến lược tương tự (không được hiển thị trong Hình 6-52 ). Cuối cùng, lớp mạng đưa gói tin kết quả đến lớp liên kết dữ liệu để truyền.

Để làm ví dụ cho việc nguyên tắc này hoạt động như thế nào trong thực tế, chúng ta hãy xem xét TCP/IP. Hình 6-53 (a) cho thấy tiêu đề TCP. Các trường giống nhau giữa các đoạn liên tiếp trên dòng chảy một chiều được tô đậm. Tất cả các thực thể vận chuyển gửi đều được tô đậm.

![](images/daf16e720d130dec6e18d2314653d75dfac959f7864d76ccf2750e312f6b492e.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["S"] --> B["Đang kiểm tra"]
B --> C["Bẫy vào kernel để gửi phân đoạn"]
C --> D["["]]
D --> E["["]]
E --> F["["]]
F --> G["["]]
G --> H["["]]
H --> I["["]]
Tôi --> J["["]]
J --> K["["]]
K --> L["["]]
L --> M["["]]
M --> N["["]]
N --> O["["]]
O --> P["["]]
P --> Q["["]]
Q --> R["["]]
R --> S["["]]
S --> T["["]]
T --> U["["]]
U --> V["["]]
V --> W["["]]
W --> X["["]]
X --> Y["["]]
Y --> Z["["]]
Z --> AA["["]]
AA --> AB["["]]
AB --> AC["["]]
AC --> AD["["]]
AD --> AE["["]]
AE --> AF["["]]
AF --> AG["["]]
AG --> AH["["]]
AH --> AI["["]]
AI --> AJ["["]]
AJ --> AK["["]]
AK --> AL["["]]
AL --> AM["["]]
AM --> AN["["]]
AN --> AO["["]]
AO --> AP["["]]
AP --> AQ["["]]
AQ --> AR["["]]
AR --> NHƯ["["]]
NHƯ --> TẠI["["]]
AT --> AU["["]]
AU --> AV["["]]
AV --> AW["["]]
AW --> AX["["]]
AX --> AY["["]]
```
</details>

Hình 6-52. Đường nhanh từ người gửi đến người nhận được hiển thị bằng một đường nặng. Các bước xử lý trên đường này được tô đậm.

cần phải làm là sao chép năm từ từ tiêu đề nguyên mẫu vào bộ đệm xuất, điền số thứ tự tiếp theo (bằng cách sao chép nó từ một từ trong bộ nhớ), tính tổng kiểm tra, và tăng số thứ tự trong bộ nhớ. Sau đó nó có thể đưa tiêu đề và dữ liệu cho một thủ tục IP đặc biệt được tối ưu hóa để gửi một đoạn tối đa, thông thường. IP sau đó sao chép tiêu đề nguyên mẫu năm từ của nó (xem Hình 6-53 (b) ) vào bộ đệm, điền trường Nhận dạng, và tính tổng kiểm tra của nó. Gói tin bây giờ sẵn sàng để truyền đi.

![](images/c13585016558005ef14d8f82f2aef6ef764938adb5b2a03008106e333a37ada5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Cổng nguồn"] --> B["Cổng đích"]
C["Số thứ tự"] --> D["Số xác nhận"]
E["Len"] --> F["Unused"]
F --> G["Tổng kiểm tra"]
G --> H["Kích thước cửa sổ"]
G --> I["Con trỏ khẩn cấp"]
```
</details>

(a)

![](images/f0d4e9b59bf43ae8188ca0928e75449218da2ada6f7a42b76ee6d79745516d8b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["VER."] --> B["IHL"]
B --> C["Diff.Serv."]
C --> D["Tổng chiều dài"]
E["Identification"] --> F["Fragment offset"]
G["TTL"] --> H["Giao thức"]
H --> I["Tổng kiểm tra tiêu đề"]
J["Địa chỉ nguồn"] --> K["Địa chỉ đích"]
```
</details>

(b)   
Hình 6-53. (a) phần đầu TCP. (b) phần đầu IP. Trong cả hai trường hợp, chúng được lấy từ nguyên mẫu mà không thay đổi.

Bây giờ chúng ta hãy xem xét xử lý đường dẫn nhanh ở phía nhận của Hình 6-52. Bước 1 là định vị bản ghi kết nối cho đoạn tới. Đối với TCP, bản ghi kết nối có thể được lưu trữ trong bảng băm mà một số chức năng đơn giản của hai địa chỉ IP và hai cổng là chìa khóa. Khi bản ghi kết nối đã được định vị, cả hai địa chỉ và cả hai cổng phải được so sánh để kiểm tra xem bản ghi đúng đã được tìm thấy chưa.

Một tối ưu hóa thường tăng tốc độ tìm kiếm bản ghi kết nối hơn nữa là duy trì con trỏ đến con trỏ cuối cùng được sử dụng và thử con trỏ đó trước. Clark và cộng sự (1989) đã thử điều này và quan sát thấy tỷ lệ trúng vượt quá 90%.

Phân đoạn được kiểm tra xem nó có phải là phân đoạn chuẩn không: trạng thái được THÀNH LẬP, không bên nào cố đóng kết nối, phân đoạn là đầy đủ, không đặt cờ đặc biệt, và số thứ tự là số mong đợi. Những kiểm tra này chỉ cần một ít hướng dẫn. Nếu mọi điều kiện được đáp ứng, một thủ tục TCP đường dẫn nhanh đặc biệt được gọi.

Đường dẫn nhanh cập nhật bản ghi kết nối và sao chép dữ liệu cho người dùng. Trong khi sao chép, nó cũng tính tổng kiểm tra, loại bỏ một lần chuyển dữ liệu thừa. Nếu tổng kiểm tra đúng, bản ghi kết nối được cập nhật và một xác nhận được gửi lại. Sơ đồ chung trước tiên là kiểm tra nhanh xem phần đầu có phải là cái được mong đợi không, và sau đó có một thủ tục đặc biệt xử lý trường hợp đó được gọi là dự đoán phần đầu. Nhiều triển khai TCP sử dụng nó. Khi tối ưu hóa này và mọi cái khác được thảo luận trong chương này được dùng chung, có thể chạy TCP ở tốc độ nhanh.

/$90\%$
/
của tốc độ của một bản sao bộ nhớ cục bộ sang bộ nhớ, giả sử bản thân mạng đủ nhanh.

Hai lĩnh vực khác có thể giúp tăng hiệu suất đáng kể là quản lý bộ đệm và quản lý bộ đếm thời gian. Vấn đề trong quản lý bộ đệm là tránh sao chép không cần thiết, như đã đề cập ở trên. Quản lý bộ đếm thời gian cũng quan trọng vì gần như tất cả các bộ đếm thời gian đều không hết hạn. Chúng được thiết lập để bảo vệ chống mất đoạn, nhưng hầu hết các đoạn và lời cảm ơn của chúng đến một cách chính xác. Do đó, điều quan trọng là tối ưu hóa quản lý bộ đếm thời gian trong trường hợp bộ đếm thời gian hiếm khi hết

Một kế hoạch phổ biến là sử dụng một danh sách liên kết các sự kiện hẹn giờ được sắp xếp theo thời gian hết hạn. Mục đầu chứa một bộ đếm cho biết có bao nhiêu con ve hết hạn. Mỗi mục tiếp theo chứa một bộ đếm cho biết có bao nhiêu con ve sau mục trước đó. Do đó, nếu thời gian hết hạn lần lượt là 3, 10 và 12 con ve, ba quầy lần lượt là 3, 7 và 2.

Mỗi lần đồng hồ gõ, bộ đếm trong mục đầu được giảm dần. Khi nó chạm số không, sự kiện của nó được xử lý và mục kế tiếp trong danh sách trở thành đầu. Bộ đếm của nó không cần thay đổi. Bằng cách này, chèn và xoá bộ đếm thời gian là thao tác tốn kém, với thời gian thực hiện tỷ lệ với độ dài của danh sách.

Một cách tiếp cận hiệu quả hơn nhiều có thể được sử dụng nếu khoảng thời gian đếm ngược tối đa được giới hạn và biết trước. Ở đây, một mảng gọi là bánh xe thời gian có thể được sử dụng, như trong Hình 6-54. Mỗi khe tương ứng với một nhịp của đồng hồ. Thời gian hiện tại là T = 4. Các đồng hồ được lên kế hoạch hết hạn ở 3,10 và 12 nhịp kể từ bây giờ. Nếu một bộ đếm thời gian mới đột nhiên được đặt để hết hạn trong bảy nhịp, một mục mới sẽ được tạo ra ở khe 11. Tương tự, nếu bộ đếm thời gian được đặt cho một thời gian tối đa, một mục mới sẽ được tạo ra.

/$T + 10$
/
( Hình 6-54) : Hình này có thể được tìm thấy trong một số trường hợp.

/$T + 15$
/
.

Khi đồng hồ kêu tích tắc, con trỏ thời gian hiện tại được nâng cấp theo một khe (hình tròn ). Nếu mục nhập hiện tại được chỉ vào khác không, tất cả các thời gian của nó sẽ được xử lý. Nhiều biến thể của ý tưởng cơ bản được thảo luận bởi Varghese và Lauck (1987).

![](images/baa5c61ad985fa35606e68c7c5e40480cf030417ae4c71e4054ab9b164f65b7c.jpg)

<chi tiết>
<summary>text_image</summary>

Khe cắm
0
1 0
2 0
3 0
4 0
5 0
6 0
7
8 0
9 0
10 0
11 0
12 0
13 0
14
15 0
Con trỏ tới danh sách các bộ định thời cho T+12
Thời điểm hiện tại, T
Con trỏ tới danh sách các bộ định thời cho T+3
Con trỏ tới danh sách các bộ định thời cho T+10
</details>

Hình 6-54. Một bánh xe thời gian.

# 6.7.7 Nén tiêu đề

Chúng ta đã tìm kiếm các mạng nhanh quá lâu. Vẫn còn nhiều thứ khác ngoài kia. Giờ hãy xem xét hiệu suất trên mạng không dây và các mạng khác có băng thông bị giới hạn. Giảm chi phí phần mềm có thể giúp các máy tính di động chạy hiệu quả hơn, nhưng nó không cải thiện hiệu suất khi các liên kết mạng là nút cổ chai.

Để sử dụng băng thông tốt, các tiêu đề giao thức và các payload nên được mang với số bit tối thiểu. Đối với các payload, điều này có nghĩa là sử dụng các mã hoá thông tin nhỏ gọn, chẳng hạn như hình ảnh ở định dạng JPEG chứ không phải là bitmap, hoặc các định dạng tài liệu như PDF bao gồm nén. Nó cũng có nghĩa là bộ nhớ đệm cấp ứng dụng, chẳng hạn như bộ nhớ đệm Web làm giảm việc truyền tải ngay từ đầu.

Còn đối với tiêu đề giao thức thì sao? Ở lớp liên kết, tiêu đề cho mạng không dây thường nhỏ gọn vì chúng được thiết kế với băng thông khan hiếm. Ví dụ, gói tin trong mạng hướng kết nối có định danh kết nối ngắn thay vì địa chỉ dài hơn. Tuy nhiên, các giao thức lớp cao hơn như IP, TCP và UDP có một phiên bản cho tất cả các lớp liên kết, và chúng không được thiết kế với các tiêu đề nhỏ gọn. Trên thực tế, xử lý hợp lý để giảm chi phí phần mềm thường dẫn đến các tiêu đề không nhỏ gọn như chúng có thể (ví dụ, IPv6 có một tiêu đề được đóng gói lỏng lẻo hơn IPv4).

Các tiêu đề lớp cao hơn có thể là một cú đánh hiệu suất đáng kể. Ví dụ, xem xét dữ liệu giọng nói qua IP được truyền đi với sự kết hợp của IP, UDP,

và RTP. Những giao thức này yêu cầu 40 byte header (20 cho IPv4, 8 cho UDP, và 12 cho RTP ). Với IPv6 tình hình còn tồi tệ hơn: 60 byte, bao gồm header IPv6 40 byte. Các header có thể trở thành phần lớn dữ liệu được truyền và tiêu thụ hơn một nửa băng thông.

Nén phần đầu được dùng để giảm băng thông được lấy trên liên kết bởi phần đầu giao thức nhiều lớp hơn. Các sơ đồ được thiết kế đặc biệt được dùng thay vào phương pháp dùng chung. Lý do là phần đầu ngắn, vì thế chúng không nén riêng lẻ được, và giải nén cần thiết nhận mọi dữ liệu trước. Sẽ không có trường hợp này nếu một gói tin bị mất.

Nén phần đầu có thể thu được nhiều lợi ích bằng cách sử dụng kiến thức về định dạng giao thức. Một trong những sơ đồ đầu tiên được Van Jacobson (1990) thiết kế để nén phần đầu TCP/IP qua các liên kết nối tiếp chậm. Nó có thể nén phần đầu TCP/IP điển hình có 40 byte xuống trung bình 3 byte. Mẹo cho phương pháp này được gợi ý trong Hình 6-53. Nhiều trường đầu không thay đổi từ gói tin này sang gói tin khác. Ví dụ, không cần phải gửi cùng một T

Tương tự, các trường khác thay đổi theo cách có thể dự đoán được. Ví dụ, trừ trường hợp mất mát, số thứ tự TCP sẽ tiến lên cùng với dữ liệu. Trong những trường hợp này, người nhận có thể dự đoán giá trị có thể xảy ra. Số thực tế chỉ cần được mang đi khi nó khác với những gì được mong đợi. Thậm chí sau đó, nó có thể được mang đi như một thay đổi nhỏ so với giá trị trước đó, như khi số ghi nhận tăng lên khi nhận dữ liệu mới theo hướng ngược lại.

Với nén phần đầu, có thể có các tiêu đề đơn giản trong các giao thức nhiều lớp hơn và các mã hóa nhỏ gọn trên các liên kết băng thông thấp. ROHC (RObust Header Compression-Bức nén tiêu đề đơn giản) là một phiên bản nén phần đầu hiện đại được định nghĩa như là một khung trong RFC 5795. Nó được thiết kế để chịu đựng tổn thất có thể xảy ra trên các liên kết không dây. Có một hồ sơ cho mỗi tập hợp các giao thức được nén, như IP/UDP/RTP. Các

Trong khi nén phần đầu được nhắm mục tiêu chủ yếu để giảm nhu cầu băng thông, nó cũng có thể hữu ích để giảm trễ. Trễ bao gồm trễ lan truyền, được cố định cho một đường dẫn mạng, và trễ truyền, phụ thuộc vào băng thông và lượng dữ liệu được gửi. Ví dụ, một liên kết 1-Mbps gửi 1 bit trong

/$1 \mu sec$
/
. Trong trường hợp truyền thông qua mạng không dây, mạng tương đối chậm nên độ trễ truyền dẫn có thể là một yếu tố quan trọng trong độ trễ tổng thể và độ trễ thấp nhất quán có ý nghĩa quan trọng đối với chất lượng dịch vụ.

Nén phần đầu có thể giúp giảm số lượng dữ liệu được gửi, và do đó giảm độ trễ truyền. Hiệu ứng tương tự có thể đạt được bằng cách gửi gói tin nhỏ hơn. Điều này sẽ đổi phần mềm chi phí tăng lên lấy giảm độ trễ truyền. Ghi chú rằng một nguồn trễ tiềm năng khác là độ trễ xếp hàng để

truy cập vào liên kết không dây. Điều này cũng có thể có ý nghĩa vì liên kết không dây thường được dùng nhiều như là tài nguyên giới hạn trong mạng. Trong trường hợp này, liên kết không dây phải có cơ chế chất lượng dịch vụ để cho các gói thời gian thực độ trễ thấp. Chỉ nén phần đầu là không đủ.

# 6.7.8 Giao thức cho mạng dài

Từ những năm 1990, đã có những mạng gigabit truyền dữ liệu trên khoảng cách lớn. Do sự kết hợp của một mạng nhanh, hay "ống béo", và độ trễ dài, những mạng này được gọi là mạng béo dài. Khi những mạng này xuất hiện, phản ứng đầu tiên của mọi người là sử dụng các giao thức hiện có trên chúng, nhưng nhiều vấn đề khác nhau đã nảy sinh nhanh chóng. Trong phần này, chúng ta sẽ thảo luận một số vấn đề với việc mở rộng tốc độ và độ trễ của các giao thức mạng.

Vấn đề đầu tiên là nhiều giao thức sử dụng dãy số 32 bit. Khi Internet bắt đầu, các đường dây giữa các bộ định tuyến chủ yếu là các đường dây thuê 56kbps, vì vậy một máy chủ chạy hết tốc lực mất hơn một tuần để đi qua các dãy số. Đối với các nhà thiết kế TCP, các nhà phát triển TCP, họ đã không thể tìm ra cách để sử dụng các đường dây này.

/$2^{32}$
/
là một xấp xỉ khá gần với vô hạn vì ít có nguy cơ các gói tin cũ vẫn còn khoảng một tuần sau khi chúng được truyền đi. Với Ethernet 10-Mbps, thời gian gói trở thành 57 phút, ngắn hơn nhiều, nhưng vẫn có thể quản lý được. Với một Ethernet 1-Gbps đổ dữ liệu ra Internet, thời gian gói là khoảng 34 giây, dưới thời gian gói tin tối đa 120 giây trên Internet. Đột nhiên, một gói tin cũ bị mất đi, và nó bị mất đi, và nó bị mất đi.

/$2^{32}$
/
là gần như không tốt một xấp xỉ đến vô cùng vì một người gửi nhanh có thể chu kỳ qua không gian chuỗi trong khi các gói cũ vẫn tồn tại.

Vấn đề là nhiều nhà thiết kế giao thức chỉ giả định, không nói rõ, rằng thời gian cần thiết để sử dụng hết toàn bộ không gian dãy sẽ vượt quá tuổi thọ gói tối đa. Do đó, không cần phải lo lắng về vấn đề các bản sao cũ vẫn còn tồn tại khi các số dãy bao quanh nó. Ở tốc độ gigabit, giả định không nói ra đó thất bại. May thay, nó chứng minh có thể mở rộng số dãy hiệu quả bằng cách xem dấu thời gian có thể được mang như một tùy chọn trong tiêu đề TCP của mỗi gói như là các bit bậc cao. Cơ chế này được gọi là PAWS, như đã mô tả ở trên.

Vấn đề thứ hai là kích thước của cửa sổ điều khiển dòng chảy phải được tăng lên rất nhiều. Ví dụ, hãy xem xét việc gửi một luồng dữ liệu 64-KB từ San Diego đến Boston để lấp đầy bộ đệm 64-KB của máy thu. Giả sử liên kết là 1 Gbps và độ trễ một chiều tốc độ ánh sáng trong sợi là 20 msec. Ban đầu, tại t = 0, đường ống trống rỗng, như minh họa trong Hình 6-55 (a).

/$\mu$
/
giây sau, trong Hình 6-55 (b), tất cả các đoạn đã được ra khỏi sợi. Đoạn dẫn bây giờ sẽ ở đâu đó trong vùng lân cận Brawley, vẫn sâu ở Nam California. Tuy nhiên, máy phát phải dừng lại cho đến khi nó được cập nhật cửa sổ.

Sau 20 msec, đoạn chính chạm Boston, như được hiển thị trong Hình 6-55 (c), và được thừa nhận. Cuối cùng, 40 msec sau khi bắt đầu, sự thừa nhận đầu tiên trở lại với người gửi và vụ nổ thứ hai có thể được truyền đi. Kể từ khi truyền

![](images/d8f8de3e25b5527fac2fa4a4a63791fcba3cc3bdba3cac666dfeda8b17ec479e.jpg)  
Hình 6-55. Trạng thái truyền 1 Mbit từ San Diego đến Boston. (a) Tại t = 0. (b) Sau 500, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (b) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ là 1 Mbit. (c) Ở t = 0, trạng thái truyền 1 Mbit sẽ

/$\mu$
/
giây. (c) Sau 20 mili giây. (d) Sau 40 mili giây.

dòng được sử dụng cho 1,25 msec trong 100, hiệu quả là khoảng 1,25%. tình trạng này là điển hình của một giao thức cũ chạy trên các dòng gigabit.

Một đại lượng hữu ích cần ghi nhớ khi phân tích hiệu suất mạng là sản phẩm trễ băng thông. Nó thu được bằng cách nhân băng thông (theo bit/giây) với thời gian trễ khứ hồi (theo sec ). Sản phẩm là dung lượng của đường ống từ người gửi đến người nhận và ngược lại (theo bit).

Đối với ví dụ của Fig. 6-55, sản phẩm hoãn băng thông là 40 triệu bit. Nói cách khác, người gửi sẽ phải truyền một vụ nổ 40 triệu bit để có thể tiếp tục chạy hết tốc độ cho đến khi nhận đầu tiên trở lại. Phải mất nhiều bit này để lấp đầy đường ống (theo cả hai hướng).

/$1.25\%$
/
hiệu quả: nó chỉ

/$1.25\%$
/
công suất của đường ống.

Kết luận có thể được rút ra ở đây là để có hiệu suất tốt, cửa sổ của bộ thu phải ít nhất là lớn bằng sản phẩm hoãn băng thông, và tốt nhất là hơi lớn hơn vì bộ thu có thể không phản hồi ngay lập tức. Đối với một đường gigabit xuyên lục địa, ít nhất 5 MB là cần thiết.

Một vấn đề thứ ba và liên quan là các chương trình truyền tải lại đơn giản, chẳng hạn như giao thức go-back-n, hoạt động kém trên các đường dây có sản phẩm trễ băng thông lớn.

Hãy xem xét, liên kết xuyên lục địa 1-Gbps với thời gian truyền vòng là 40 msec. Một người gửi có thể truyền 5 MB trong một vòng. Nếu một lỗi được phát hiện, nó sẽ là 40 msec trước khi người gửi được thông báo về nó. Nếu go-back-n được sử dụng, người gửi sẽ phải truyền lại không chỉ gói tin xấu, mà còn cả giá trị 5 MB của gói tin đến sau đó. Rõ ràng, đây là một sự lãng phí lớn tài nguyên. Các giao thức phức tạp hơn như lặp lại chọn lọc là cần thiết.

Vấn đề thứ tư là các đường dây gigabit về cơ bản khác với các đường dây megabit ở chỗ các đường dây gigabit dài bị giới hạn trễ hơn là băng thông bị giới hạn. Trong Hình 6-56, chúng tôi cho thấy thời gian cần thiết để chuyển một tệp 1 Mbit

/$4000\mathrm{km}$
/
Với tốc độ truyền tải lên tới 1 Mbps, thời gian truyền tải bị chi phối bởi tốc độ mà các bit có thể được gửi đi. Với 1 Gbps, độ trễ 40-msec chiếm ưu thế 1 msec để gửi các bit lên mạng. Tăng thêm băng thông hầu như không có tác dụng gì.

![](images/6efc9e02825d3d76babecd41c1a1767b7d834d446a9422f585534e2387682f2b.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tốc độ dữ liệu (bps) | Thời gian truyền file |
| --------------- | ------------------ |
| 1000 | 1000 giây |
| 10000 | 100 giây |
| 100000 | 10 giây |
| 1000000 | 1 giây |
| 10000000 | 100 mili giây |
| 100000000 | 10 mili giây |
| 1000000000 | 1 mili giây |
| 10000000000 | 1 mili giây |
| 100000000000 | 1 mili giây |
| 1000000000000 | 1 mili giây |
| 10000000000000 | 1 mili giây |
| 100000000000000 | 1 mili giây |
| 1000000000000000| 1 mili giây |
| 10000000000000000| 1 mili giây |
| 10000000000000000| 1 mili giây |
| 1000000000000000 | 1 mili giây |
| 10 |
</details>

Hình 6-56. Thời gian để truyền và ghi nhận một tập tin 1Mbit trên một đường dài 4000km.

Hình 6-56 có những hàm ý không hay cho các giao thức mạng. Nó nói rằng các giao thức dừng-và-chờ, chẳng hạn như RPC, có một giới hạn trên cố hữu về hiệu suất của chúng. Giới hạn này được quyết định bởi tốc độ ánh sáng. Không có tiến bộ công nghệ nào trong quang học có thể cải thiện được vấn đề (tuy nhiên, các định luật vật lý mới sẽ có ích ). Trừ phi có thể tìm thấy một số cách sử dụng khác cho một đường gigabit trong khi máy chủ đang đợi trả lời, còn không thì đường gigabit cũng không tốt hơn đường megabit, chỉ có điều đắt hơn.

Vấn đề thứ năm là tốc độ truyền thông đã được cải thiện nhanh hơn tốc độ máy tính. (Lưu ý đối với các kỹ sư máy tính: hãy ra ngoài và đánh bại những kỹ sư truyền thông đó! Chúng tôi đang trông cậy vào bạn.) Vào những năm 1970, ARPANET chạy với tốc độ 56 kb/g.

So sánh những con số này với máy tính 1000-MIPS trao đổi gói tin trên một đường truyền 1-Gbps. Số lượng các lệnh trên mỗi byte đã giảm hơn một hệ số 10. Con số chính xác vẫn còn gây tranh cãi tùy thuộc vào ngày tháng và kịch bản, nhưng kết luận là: có ít thời gian sẵn có để xử lý giao thức hơn trước đây, vì vậy giao thức phải trở nên đơn giản hơn.

Giờ chúng ta hãy chuyển từ các vấn đề sang cách giải quyết chúng. Nguyên tắc cơ bản mà tất cả các nhà thiết kế mạng tốc độ cao nên học thuộc lòng là:

Thiết kế cho tốc độ, không phải để tối ưu hóa băng thông.

Các giao thức cũ thường được thiết kế để giảm thiểu số bit trên dây, thường xuyên bằng cách sử dụng các trường nhỏ và đóng gói chúng lại thành các byte và từ. Mối quan tâm này vẫn còn đúng cho các mạng không dây, nhưng không phải cho mạng gigabit. Xử lý giao thức là vấn đề, vì vậy các giao thức nên được thiết kế để giảm thiểu nó. Các nhà thiết kế IPv6 hiểu rõ nguyên tắc này.

Một cách hấp dẫn để đi nhanh là xây dựng các giao diện mạng nhanh trên phần cứng. Khó khăn của chiến lược này là trừ khi giao thức quá đơn giản, phần cứng chỉ là một bo mạch cắm với CPU thứ hai và chương trình riêng của nó. Để đảm bảo bộ đồng xử lý mạng rẻ hơn CPU chính, nó thường là một con chip chậm hơn. Hệ quả của thiết kế này là phần lớn thời gian CPU chính (nhanh) không hoạt động, chờ đợi CPU thứ hai (chậm) thực hiện công việc quan trọng. Thật hoang đường khi nghĩ rằng CPU chính có công việc khác để làm trong khi chờ đợi. Hơn nữa, khi hai CPU đa năng giao tiếp, điều kiện đua có thể xảy ra, vì vậy cần có các giao thức phức tạp giữa hai bộ xử lý để đồng bộ hóa chúng chính xác và tránh đua. Thông thường, cách tiếp cận tốt nhất là làm cho các giao thức đơn giản và để CPU chính thực hiện công việc.

Bố cục gói tin là một yếu tố quan trọng trong mạng gigabit. Phần đầu nên chứa càng ít trường càng tốt, để giảm thời gian xử lý, và các trường này phải đủ lớn để thực hiện công việc và được sắp xếp theo từ để xử lý nhanh. Trong bối cảnh này, " đủ lớn " có nghĩa là các vấn đề như số thứ tự bao quanh trong khi gói tin cũ vẫn còn tồn tại, người nhận không thể quảng cáo đủ không gian cửa sổ vì trường cửa sổ quá nhỏ, v. v. không xảy ra.

Kích thước dữ liệu tối đa phải lớn, để giảm chi phí phần mềm và cho phép hoạt động hiệu quả. Đối với mạng tốc độ cao, 1500 byte là quá nhỏ, đó là lý do gigabit Ethernet hỗ trợ các frame lớn lên tới 9 KB và IPv6 hỗ trợ các packet jumbogram vượt quá 64 KB.

Bây giờ chúng ta hãy xem xét vấn đề phản hồi trong các giao thức tốc độ cao. Do vòng lặp trễ dài (tương đối) nên tránh phản hồi nếu có thể: người nhận mất quá nhiều thời gian để gửi tín hiệu cho người gửi. Một ví dụ về phản hồi là quản lý tốc độ truyền bằng cách sử dụng giao thức cửa sổ trượt. Các giao thức trong tương lai có thể chuyển sang các giao thức dựa trên tốc độ để tránh sự trễ (dài) vốn có trong người nhận gửi các cập nhật cửa sổ cho người gửi. Trong một giao thức như vậy, người gửi có thể

gửi tất cả những gì nó muốn, miễn là nó không gửi nhanh hơn một tỷ lệ nào đó mà người gửi và người nhận đã thoả thuận trước.

Một ví dụ thứ hai về phản hồi là thuật toán khởi động chậm của Jacobson. Thuật toán này tạo ra nhiều đầu dò để xem mạng có thể xử lý bao nhiêu. Với các mạng tốc độ cao, tạo ra nửa tá hoặc khoảng các đầu dò nhỏ để xem mạng phản ứng như thế nào sẽ lãng phí một lượng băng thông khổng lồ. Một kế hoạch hiệu quả hơn là có người gửi, người nhận và mạng đều dự trữ các tài nguyên cần thiết tại thời điểm thiết lập kết nối. Việc dự trữ tài nguyên trước cũng có lợi thế là giúp giảm jitter dễ dàng hơn. Nói tóm lại, việc đạt tốc độ cao sẽ đẩy thiết kế hướng tới hoạt động định hướng kết nối, hoặc một cái gì đó gần với nó.

Một tính năng có giá trị khác là khả năng gửi một lượng dữ liệu bình thường cùng với yêu cầu kết nối. Bằng cách này, một thời gian khứ hồi có thể được lưu.

# 6.8 TÓM TẮT

Lớp vận chuyển là chìa khóa để hiểu giao thức phân lớp. Nó cung cấp nhiều dịch vụ khác nhau, trong đó quan trọng nhất là một luồng byte định hướng kết nối, đáng tin cậy từ người gửi đến người nhận. Nó được truy cập thông qua các nguyên thủy dịch vụ cho phép thiết lập, sử dụng và giải phóng các kết nối. Một giao diện lớp vận chuyển phổ biến là giao diện được cung cấp bởi các ổ cắm Berkeley.

Giao thức vận chuyển phải có khả năng quản lý kết nối trên các mạng không đáng tin cậy. Việc thiết lập kết nối rất phức tạp do sự tồn tại của các gói tin trùng lặp bị trì hoãn có thể xuất hiện lại vào những thời điểm không thích hợp. Để xử lý chúng, cần phải có sự bắt tay ba chiều để thiết lập kết nối. Giải phóng một kết nối dễ dàng hơn thiết lập một kết nối nhưng vẫn còn rất ít do vấn đề hai lực lượng.

Ngay cả khi lớp mạng là hoàn toàn đáng tin cậy, lớp vận chuyển có rất nhiều việc phải làm.Nó phải xử lý tất cả các dịch vụ nguyên thuỷ, quản lý kết nối và thời gian, phân bổ băng thông với kiểm soát tắc nghẽn, và chạy một cửa sổ trượt kích thước thay đổi để kiểm soát dòng chảy.

Kiểm soát tắc nghẽn nên phân bổ công bằng tất cả băng thông sẵn có giữa các luồng cạnh tranh, và theo dõi thay đổi trong việc sử dụng mạng. Luật kiểm soát AIMD hội tụ để phân bổ công bằng và hiệu quả.

Internet có hai giao thức vận chuyển chính: UDP và TCP. UDP là một giao thức không kết nối chủ yếu là một trình bao bọc cho các gói tin IP với các tính năng bổ sung của ghép kênh và tách kênh nhiều quá trình sử dụng một địa chỉ IP duy nhất. UDP có thể được sử dụng cho tương tác máy chủ khách hàng, ví dụ, sử dụng RPC. Nó cũng có thể được sử dụng để xây dựng các giao thức thời gian thực như RTP.

Giao thức truyền tải Internet chính là TCP. Nó cung cấp một luồng byte hai chiều đáng tin cậy, được kiểm soát tắc nghẽn với tiêu đề 20 byte trên tất cả các phân đoạn. Rất nhiều công việc đã được thực hiện để tối ưu hóa hiệu suất TCP, sử dụng các thuật toán của Nagle, Clark, Jacobson, Karn và những người khác.

UDP và TCP đã tồn tại trong những năm qua rất tốt, nhưng vẫn còn chỗ để cải tiến để nâng cao hiệu suất và giải quyết các vấn đề gây ra bởi các mạng tốc độ cao hiện đại. TCP CUBIC, QUIC, và BBR là một vài trong số những cải tiến hiện đại.

Hiệu suất mạng thường bị chi phối bởi chi phí xử lý giao thức và phân đoạn, và tình trạng này trở nên tồi tệ hơn ở tốc độ cao hơn. Giao thức nên được thiết kế để giảm thiểu số lượng phân đoạn và hoạt động cho các đường dẫn trễ băng thông lớn. Đối với mạng gigabit, các giao thức đơn giản và xử lý được sắp xếp hợp lý là tốt nhất.

# VẤN ĐỀ

1. Trong ví dụ về nguyên thủy vận chuyển của Hình 6-2, LISTEN là một lời gọi chặn. Liệu điều này có thực sự cần thiết? Nếu không, hãy giải thích cách sử dụng một nguyên thủy không chặn. Điều này sẽ có lợi gì so với sơ đồ mô tả trong văn bản?
2. Các nguyên gốc của dịch vụ vận chuyển giả định sự bất đối xứng giữa hai điểm kết thúc trong khi thiết lập kết nối: một đầu (máy phục vụ) thực hiện LISTEN trong khi đầu kia (khách) thực hiện CONNECT. Tuy nhiên, trong các ứng dụng ngang hàng như hệ thống chia sẻ tập tin, v. d. BitTorrent, mọi điểm kết thúc đều ngang hàng. Không có chức năng máy phục vụ hay khách. Làm thế nào để sử dụng các nguyên gốc của dịch vụ vận chuyển để xây dựng các ứng dụng ngang hàng như vậy?
3. Một ứng dụng trò chuyện dùng TCP để gọi nhiều lần nhận (), và in dữ liệu nhận được ra dạng một tin nhắn mới. Bạn có nghĩ ra vấn đề gì với cách tiếp cận này không?
4. Trong mô hình cơ bản của Fig. 6-4, người ta giả định rằng các gói tin có thể bị mất bởi lớp mạng và do đó phải được thừa nhận riêng lẻ. Giả sử lớp mạng là 100% đáng tin cậy và không bao giờ mất gói tin. Cần thay đổi gì, nếu có, đối với Fig. 6-4?
5. Trong cả hai phần của Hình 6-6, có một nhận xét rằng giá trị của SERVER\ PORT phải giống nhau ở cả máy khách và máy chủ. Tại sao điều này lại quan trọng đến vậy?
6. Trong ví dụ về Máy phục vụ Tập tin Mạng (Hình 6-6), cuộc gọi hệ thống connect () trên máy khách có thể bị lỗi vì lý do nào khác hơn là vì hàng đợi lắng nghe đang đầy trên máy phục vụ không? Giả sử mạng là hoàn hảo.
7. Một tiêu chí để quyết định có nên để một máy chủ hoạt động liên tục hay để nó bắt đầu theo yêu cầu sử dụng một máy chủ quy trình là tần suất sử dụng dịch vụ được cung cấp. Bạn có thể nghĩ ra tiêu chí nào khác để đưa ra quyết định này không?
8. Giả sử sơ đồ điều khiển bằng đồng hồ để tạo ra các số thứ tự dãy đầu tiên được dùng với bộ đếm đồng hồ rộng 15-bit. Đồng hồ kêu tích tắc mỗi 100 msec, và tuổi thọ gói tin tối đa là 60 giây. Cần đồng bộ lại bao lâu?
(a) trong trường hợp xấu nhất?   
(b) khi dữ liệu tiêu thụ 240 số thứ tự/phút?

9. Các tình huống sau đây sẽ ảnh hưởng đến Hình 6-10(b) như thế nào?

(a) Số bit được sử dụng cho số đồng hồ/dãy tăng lên.
(b) Tăng thời gian tồn tại tối đa của gói.   
(c) Tốc độ đồng hồ tăng.

Phác thảo một hình mới cho mỗi kịch bản. Giải thích những gì sẽ xảy ra.

10. Tại sao thời gian tồn tại của gói tối đa,

/$T$
/
", phải đủ lớn để đảm bảo không chỉ gói mà cả lời cảm ơn của nó đã biến mất?
11. Hãy xem xét giao thức lớp vận chuyển định hướng kết nối, dùng đồng hồ thời gian trong ngày để xác định số thứ tự gói tin. Đồng hồ dùng bộ đếm 9-bit, và cứ 250 msec thì có một dấu tích. Thời gian tồn tại gói tin tối đa là 32 giây. Nếu người gửi gửi 3 gói tin mỗi giây, thì kết nối có thể kéo dài bao lâu mà không đi vào vùng cấm?
12. Hãy tưởng tượng rằng một cái bắt tay hai chiều thay vì ba chiều được sử dụng để thiết lập các kết nối. Nói cách khác, thông điệp thứ ba không cần thiết. Liệu có thể có các bế tắc không? Hãy đưa ra một ví dụ hoặc chỉ ra rằng không có.
13. Hãy tưởng tượng một cách khái quát

/$n$
/
-vấn đề quân đội, trong đó sự đồng thuận của bất kỳ hai quân đội xanh nào là đủ để chiến thắng. Liệu có một giao thức tồn tại cho phép xanh giành chiến thắng?
14. Hãy xem xét vấn đề phục hồi sau khi máy chủ bị hỏng (ví dụ Hình 6-18 ). Nếu khoảng cách giữa việc viết và gửi lời cảm ơn, hoặc ngược lại, có thể được thực hiện tương đối nhỏ, thì hai chiến lược tốt nhất giữa người gửi và người nhận là gì để giảm thiểu khả năng giao thức bị lỗi?
15. Trong Hình 6-20, giả sử rằng một luồng mới

/$E$
/
được thêm vào để lấy đường dẫn từ

/$R1$
/
đến

/$R2$
/
đến

/$R6$
/
. Việc phân bổ băng thông tối đa-phút thay đổi như thế nào cho 5 luồng?
16. Trong Hình 6-20, giả sử các dòng chảy được sắp xếp lại sao cho

/$A$
/
đi qua

/$R1$
/
,

/$R2$
/
, và

/$R3$
/
,

/$B$
/
đi qua

/$R1$
/
,

/$R5$
/
, và

/$R6$
/
,

/$C$
/
đi qua

/$R4$
/
,

/$R5$
/
, và

/$R6$
/
, và

/$D$
/
đi qua

/$R4$
/
,

/$R5$
/
, và

/$R6$
/
. Phân bổ băng thông tối đa tối thiểu là gì?   
17. Bàn về những ưu nhược điểm của phương thức tín dụng so với phương thức cửa sổ trượt.
18. Một số chính sách khác về công bằng trong kiểm soát ùn tắc là Giảm phụ gia tăng (AIAD); Giảm phụ gia tăng (MIAD); Giảm phụ gia tăng (MIMD).
19. Hãy xem xét một giao thức lớp vận chuyển sử dụng Additive Increase Square Root Reduction (AISRD).
20. Hai máy chủ cùng gửi dữ liệu qua một mạng có dung lượng 1 Mbps. Máy A dùng UDP và truyền gói 100 byte mỗi 1 msec. Máy B tạo dữ liệu với tốc độ 600 kbps và dùng TCP. Máy nào sẽ có thông lượng cao hơn?
Tại sao UDP tồn tại? Liệu có đủ để cho phép các tiến trình người dùng gửi các gói IP thô?
22. Hãy xem xét một giao thức cấp ứng dụng đơn giản được xây dựng trên nền tảng UDP, cho phép một ứng dụng khách truy xuất một tập tin từ một máy chủ từ xa đặt tại một địa chỉ nổi tiếng. Ứng dụng khách đầu tiên sẽ truy xuất tập tin từ một máy chủ từ xa có địa chỉ nổi tiếng.

gửi một yêu cầu có tên tập tin, và máy phục vụ đáp ứng một chuỗi gói dữ liệu chứa các phần khác nhau của tập tin đã yêu cầu. Để đảm bảo sự tin cậy và sự phân phối được sắp xếp theo thứ tự, máy khách và máy phục vụ dùng giao thức dừng-và-chờ. Bỏ qua vấn đề hiển nhiên về hiệu suất, bạn có thấy vấn đề với giao thức này không? Hãy suy nghĩ cẩn thận về khả năng các tiến trình bị hỏng.

23. Cả UDP và TCP đều dùng số cổng để nhận diện thực thể đích khi gửi một thông điệp. Hãy đưa ra hai lý do tại sao các giao thức này phát minh ra một ID trừu tượng mới (số cổng) thay vì dùng ID tiến trình, vốn đã tồn tại khi các giao thức này được thiết kế.
24. Một số triển khai RPC cung cấp một lựa chọn cho khách hàng sử dụng RPC thực hiện qua UDP hoặc RPC thực hiện qua TCP. Theo những điều kiện nào khách hàng sẽ thích sử dụng RPC hơn UDP và theo những điều kiện nào anh ta sẽ thích sử dụng RPC hơn TCP?
25. Hãy xem xét hai mạng,

/$N1$
/
và

/$N2$
/
, có cùng độ trễ trung bình giữa một nguồn

/$A$
/
và một đích đến

/$D$
/
. trong

/$N1$
/
, độ trễ của các gói tin khác nhau được phân phối thống nhất với độ trễ tối đa là 10 giây, trong khi trong

/$N2$
/
,

/$99\%$
/
của các gói tin có độ trễ ít hơn một giây và không có giới hạn độ trễ tối đa. Thảo luận cách RTP có thể được sử dụng trong hai trường hợp này để truyền trực tiếp âm thanh/video.
26. Tổng kích thước của MTU TCP tối thiểu bao gồm cả TCP và IP nhưng không bao gồm lớp liên kết dữ liệu là bao nhiêu?
27. Việc phân mảnh và lắp lại dữ liệu được xử lý bởi IP và không thể nhìn thấy được đối với TCP. Có phải điều này có nghĩa là TCP không phải lo lắng về dữ liệu đến không đúng thứ tự?
28. RTP dùng để truyền âm thanh chất lượng CD, làm thành một cặp mẫu 16-bit 44.100 lần/giây, mỗi kênh âm thanh nổi một mẫu. RTP phải truyền bao nhiêu gói tin một giây?
29. Liệu có thể đặt mã RTP vào nhân hệ điều hành cùng với mã UDP không? Hãy giải thích câu trả lời của bạn.
30. Một tiến trình trên máy chủ 1 đã được chỉ định cổng

/$p$
/
, và tiến trình trên máy chủ 2 đã được gán cổng

/$q$
/
. Có khả năng có hai hay nhiều kết nối TCP giữa hai cổng này cùng một lúc không?
31. Trong Hình 6-36, chúng ta thấy rằng ngoài trường ghi nhận 32-bit, còn có một bit ACK trong từ thứ tư. Điều này có thực sự thêm vào bất cứ điều gì không? Tại sao lại như vậy?
32. Trọng tải tối đa của một đoạn TCP là 65.495 byte. Tại sao lại chọn con số lạ lùng như vậy?
33. Hãy xem xét một kết nối TCP đang gửi dữ liệu với tốc độ cao đến nỗi nó bắt đầu tái sử dụng các số thứ tự trong vòng đời đoạn tối đa. Có thể ngăn chặn điều này bằng cách tăng kích cỡ đoạn không? Tại sao (không)?
Mô tả hai cách để đi vào trạng thái SYN RCVD của Hình 6-39.
35. Bạn đang chơi một trò chơi trực tuyến trên một mạng lưới có độ tin cậy cao. Trò chơi đòi hỏi bạn phải có một sự hiểu biết sâu sắc về các vấn đề liên quan đến công việc.

để nhanh chóng chạm vào các đối tượng trên màn hình. Tuy nhiên, trò chơi chỉ hiển thị kết quả của hành động của bạn trong các chớp. Có thể hành vi này được gây ra bởi một tùy chọn TCP? Bạn có thể nghĩ đến một nguyên nhân khác (liên quan đến mạng) không?

36. Xem xét hiệu quả của việc sử dụng khởi động chậm trên một đường dây có thời gian khứ hồi 10-msec và không có tắc nghẽn. Cửa sổ nhận là 24 KB và kích cỡ đoạn tối đa là 2 KB. Phải mất bao lâu để gửi được toàn bộ cửa sổ đầu tiên?
37. Giả sử cửa sổ tắc nghẽn TCP được đặt thành 18 KB và xảy ra một thời hạn. Cửa sổ này sẽ lớn đến mức nào nếu bốn vụ nổ truyền dẫn tiếp theo đều thành công? Giả sử kích cỡ đoạn tối đa là 1 KB.
38. Xem xét một kết nối sử dụng TCP Reno. Kết nối có kích cỡ cửa sổ tắc nghẽn ban đầu là 1 KB, và ngưỡng ban đầu là 64. Giả sử rằng sự gia tăng phụ gia sử dụng kích cỡ bước là 1 KB. Kích cỡ cửa sổ tắc nghẽn trong truyền dẫn vòng 8 là gì, nếu vòng truyền dẫn đầu tiên là số 0?
39. Nếu thời gian khứ hồi TCP, RTT, hiện tại là 30 msec và những lời cảm ơn sau đây lần lượt đến sau 26, 32 và 24 msec, thì ước lượng RTT mới sử dụng thuật toán Jacobson là gì? Hãy dùng

/$\alpha = 0.9$
/
.   
40. Một máy TCP đang gửi toàn bộ các cửa sổ 65.535 byte qua một kênh 1-Gbps có độ trễ một chiều 10-msec. Thông lượng tối đa đạt được là bao nhiêu? Hiệu suất đường dây là bao nhiêu?
41. Để khắc phục những hạn chế của IP phiên bản 4, đã có một nỗ lực lớn được thực hiện thông qua IETF, kết quả là thiết kế IP phiên bản 6 và vẫn còn có sự miễn cưỡng đáng kể trong việc áp dụng phiên bản mới này. Tuy nhiên, không cần nỗ lực lớn như vậy để khắc phục những hạn chế của TCP. Giải thích tại sao lại như vậy.
42. Trong một mạng có đoạn tối đa là 128 byte, tuổi thọ đoạn tối đa là 30 giây, và có số thứ tự 8-bit, tốc độ dữ liệu tối đa trên mỗi kết nối là bao nhiêu?
43. Hãy xem xét một kết nối TCP sử dụng vòng đời phân đoạn tối đa là 128 giây. Giả sử kết nối sử dụng tùy chọn dấu thời gian, với dấu thời gian tăng một lần mỗi giây. Bạn có thể nói gì về tốc độ dữ liệu tối đa?
44. Giả sử bạn đang đo thời gian để nhận một đoạn. Khi một ngắt xảy ra, bạn đọc đồng hồ hệ thống ra theo mili-giây. Khi đoạn được xử lý hoàn toàn, bạn đọc đồng hồ lại lần nữa. Bạn đo 0 msec 270.000 lần và 1 msec 730.000 lần. Mất bao lâu để nhận một đoạn?
45. Một CPU thực thi các lệnh với tốc độ 1000 MIPS. Dữ liệu có thể được sao chép 64 bit cùng lúc, với mỗi từ được sao chép có giá 10 lệnh. Nếu một gói tin sắp tới phải được sao chép bốn lần, hệ thống này có thể xử lý một dòng 1-Gbps không? Để đơn giản, giả sử rằng mọi lệnh, ngay cả những lệnh đọc hay ghi bộ nhớ, chạy với tốc độ đầy đủ 1000 MIPS.
46. Để tránh vấn đề số thứ tự bị quấn quanh trong khi các gói tin cũ vẫn còn tồn tại, người ta có thể dùng số thứ tự 64-bit. Tuy nhiên, về mặt lý thuyết, một sợi quang có thể chạy ở 75 Tbps. Cần có tuổi thọ gói tin tối đa nào để đảm bảo rằng các gói tin cũ vẫn còn tồn tại.

Mạng 75-Tbps trong tương lai không có vấn đề bao quanh ngay cả với số thứ tự 64-bit? Giả sử rằng mỗi byte có số thứ tự riêng của nó, như TCP có.

47. Hãy xem xét một máy tính 1000 MIPS có thể thực hiện một lệnh trong một nano giây. Giả sử nó cần 50 lệnh để xử lý một header gói tin, độc lập với kích thước tải trọng và 10 lệnh cho mỗi 8 byte tải trọng. Nó có thể xử lý bao nhiêu gói tin mỗi giây nếu các gói tin là (a) 128 byte và (b) 1024 byte? Lượng goodput (tính theo byte/giây) trong cả hai trường hợp là bao nhiêu?
48. Đối với mạng 1-Gbps hoạt động trên 4000km, độ trễ là yếu tố giới hạn, không phải băng thông. Hãy xem xét một MAN với nguồn và đích trung bình cách nhau 20km. Ở tốc độ dữ liệu nào mà độ trễ khứ hồi do tốc độ ánh sáng bằng độ trễ truyền dẫn cho một gói tin 1-KB?
49. Sản phẩm hoãn băng thông cho một kênh 50-Mbps trên một vệ tinh địa tĩnh là gì? Nếu các gói tin đều là 1500 byte (kể cả phần overhead ), thì cửa sổ trong các gói tin nên lớn đến mức nào?
50. Nêu một số nguyên nhân có thể dẫn đến việc kiểm tra tốc độ của mạng truy nhập dựa trên khách hàng có thể không đo được tốc độ thực của liên kết truy nhập.
51. Hãy xem xét tiêu đề TCP trong Hình 6-36. Mỗi khi một đoạn TCP được gửi đi, nó bao gồm 4 bit chưa sử dụng. Việc loại bỏ các bit này và chuyển tất cả các trường tiếp theo sang bên trái bốn bit có ảnh hưởng đến hiệu suất như thế nào?
Hình 6-6: Máy chủ tập tin còn lâu mới hoàn hảo và có thể cần một vài cải tiến. Hãy thực hiện những sửa đổi sau.

(a) Đưa cho ứng dụng khách một đối số thứ ba chỉ định một phạm vi byte.
(b) Thêm một cờ -w cho phép tệp được ghi vào máy chủ.

53. Một chức năng phổ biến mà mọi giao thức mạng cần là thao tác với các thông điệp. Hãy nhớ lại rằng các giao thức thao tác với thông điệp bằng cách thêm/xóa các tiêu đề. Một số giao thức có thể chia một thông điệp thành nhiều mảnh, và sau đó nối các mảnh này lại thành một thông điệp. Để làm được điều này, hãy thiết kế và triển khai thư viện quản lý thông điệp hỗ trợ việc tạo một thông điệp mới, gắn một tiêu đề vào một thông điệp, tách một tiêu đề khỏi một thông điệp, chia một thông điệp thành hai thông điệp, kết hợp hai thông điệp thành một thông điệp và lưu một bản sao của một thông điệp. Việc triển khai của bạn phải giảm thiểu tối đa việc sao chép dữ liệu từ bộ đệm này sang bộ đệm khác. Điều quan trọng là các thao tác thao tác với thông điệp không chạm vào dữ liệu trong một thông điệp, mà chỉ thao tác với con trỏ.

54. Thiết kế, triển khai hệ thống trò chuyện cho phép nhiều nhóm người dùng trò chuyện. Điều phối viên trò chuyện đặt tại một địa chỉ mạng nổi tiếng, sử dụng UDP để liên lạc với các ứng dụng khách trò chuyện, thiết lập các máy chủ trò chuyện cho mỗi phiên trò chuyện và duy trì thư mục phiên trò chuyện. Mỗi phiên trò chuyện có một máy chủ trò chuyện. Máy chủ trò chuyện sử dụng TCP để liên lạc với các ứng dụng khách. Ứng dụng khách trò chuyện cho phép người dùng bắt đầu, tham gia và kết thúc một phiên trò chuyện. Thiết kế và triển khai mã điều phối viên, máy chủ và ứng dụng khách.

# 7

# LỚP ỨNG DỤNG

Sau khi hoàn thành tất cả các bước sơ bộ, bây giờ chúng ta đến lớp nơi tất cả các ứng dụng được tìm thấy. Các lớp bên dưới lớp ứng dụng ở đó để cung cấp dịch vụ vận chuyển, nhưng chúng không thực hiện công việc thực tế cho người dùng. Trong chương này, chúng ta sẽ nghiên cứu một số ứng dụng mạng thực tế.

Ngay cả ở lớp ứng dụng cũng cần có các giao thức hỗ trợ để cho phép nhiều ứng dụng hoạt động. Do đó, chúng ta sẽ xem xét một trong những giao thức quan trọng này trước khi bắt đầu với chính các ứng dụng. Mục được đề cập là DNS (Hệ thống Tên miền), ánh xạ tên Internet đến các địa chỉ IP. Sau đó, chúng ta sẽ kiểm tra ba ứng dụng thực sự: thư điện tử, World Wide Web (thường được gọi đơn giản là "Web") và đa phương tiện, bao gồm cả phát video hiện đại. Chúng ta

# 7.1 HỆ THỐNG TÊN MIỀN (DNS)

Mặc dù các chương trình về mặt lý thuyết có thể tham khảo các trang web, hộp thư và các tài nguyên khác bằng cách sử dụng địa chỉ mạng (tức là IP) của máy tính nơi chúng được lưu trữ, những địa chỉ này rất khó để mọi người nhớ.Ngoài ra, duyệt các trang web của một công ty từ 128.111.24.41 là dễ bị tổn thương: nếu công ty di chuyển máy chủ Web sang một máy khác có địa chỉ IP khác, mọi người cần được thông báo địa chỉ IP mới.Mặc dù việc di chuyển một trang web từ một địa chỉ IP sang một máy chủ khác có địa chỉ IP khác, nhưng việc chuyển địa chỉ IP của một trang web sang một máy chủ khác có thể gây ra lỗi.

Một khái niệm khác có vẻ xa vời, trong thực tế khái niệm chung này xảy ra khá thường xuyên, dưới dạng cân bằng tải. Cụ thể, nhiều trang web hiện đại lưu trữ nội dung của họ trên nhiều máy, thường là các cụm phân bố theo địa lý. Tổ chức lưu trữ nội dung có thể muốn "di chuyển" giao tiếp của khách hàng từ máy chủ web này sang máy chủ web khác. DNS thường là cách thuận tiện nhất để làm điều này.

Các tên cấp cao, có thể đọc tách rời các tên máy khỏi địa chỉ máy. Do đó, máy chủ Web của tổ chức có thể được gọi là www.cs.uchicago.edu, bất kể địa chỉ IP của nó là gì. Bởi vì các thiết bị dọc theo đường dẫn mạng chuyển tiếp lưu lượng đến đích dựa trên địa chỉ IP, các tên miền có thể đọc được của con người này phải được chuyển đổi thành địa chỉ IP; DNS (Hệ thống Tên miền) là cơ chế làm điều đó. Trong các phần tiếp theo, chúng ta sẽ nghiên

# 7.1.1 Lịch sử và Tổng quan

Quay trở lại những ngày còn ở ARPANET, một tập tin, hosts.txt, liệt kê tất cả tên máy tính và địa chỉ IP của chúng. Mỗi đêm, tất cả các máy chủ đều lấy nó từ trang web mà nó được duy trì. Đối với một mạng lưới vài trăm máy chia sẻ thời gian lớn, phương pháp này hoạt động khá tốt.

Tuy nhiên, trước khi hàng triệu máy tính được kết nối với Internet, tất cả những người tham gia đều nhận ra rằng cách tiếp cận này không thể tiếp tục hoạt động mãi được. Vì một lý do, kích thước của tập tin sẽ trở nên quá lớn. Quan trọng hơn, xung đột tên máy chủ sẽ xảy ra liên tục trừ khi tên được quản lý tập trung, điều không thể tưởng tượng được trong một mạng lưới quốc tế khổng lồ do tải trọng và độ trễ. Hệ thống tên miền được phát minh vào năm 1983 để giải quyết những vấn đề này và nó đã trở thành một phần quan trọng của Internet kể từ đó.

DNS là một sơ đồ đặt tên phân cấp và một hệ thống cơ sở dữ liệu phân tán thực hiện sơ đồ đặt tên này. Nó chủ yếu được sử dụng để ánh xạ tên máy chủ đến địa chỉ IP, nhưng nó có một số mục đích khác, mà chúng ta sẽ phác thảo chi tiết hơn dưới đây. DNS là một trong những giao thức phát triển tích cực nhất trên Internet. DNS được định nghĩa trong RFC 1034, RFC 1035, RFC 2181, và được xây dựng chi tiết hơn trong nhiều

# 7.1.2 Quá trình tra cứu DNS

DNS hoạt động như sau. Để ánh xạ một tên vào địa chỉ IP, chương trình ứng dụng gọi thủ tục thư viện, (thường là gethostbyname hay tương đương) gửi hàm này tên như tham số. Quá trình này đôi khi được gọi là bộ giải quyết mẩu. Bộ giải quyết mẩu gửi một truy vấn chứa tên đến bộ giải quyết DNS cục bộ, thường được gọi là bộ giải quyết đệ quy cục bộ hay đơn giản là bộ giải quyết cục bộ.

bộ giải quyết, sau đó thực hiện một cái gọi là tra cứu đệ quy cho tên đối với một tập hợp các bộ giải quyết DNS. Bộ giải quyết đệ quy cục bộ cuối cùng trả về một đáp ứng với địa chỉ IP tương ứng cho bộ giải quyết mẩu, sau đó chuyển kết quả cho hàm đã truy vấn trước đó. Các thông điệp truy vấn và đáp ứng được gửi dưới dạng các gói UDP. Với kiến thức về địa chỉ IP, chương trình sau đó có thể giao tiếp với máy chủ tương ứng với tên DNS mà nó đã tra cứu. Chúng ta sẽ khám phá quá trình này chi tiết hơn trong chương này.

Thông thường, bộ giải quyết mẩu đưa ra tra cứu đệ quy cho bộ giải quyết cục bộ, nghĩa là nó chỉ đưa ra truy vấn và đợi đáp ứng từ bộ giải quyết cục bộ. Mặt khác, bộ giải quyết cục bộ đưa ra một chuỗi truy vấn đến máy chủ tên tương ứng cho mỗi phần của hệ thống phân cấp tên; máy chủ tên chịu trách nhiệm cho một phần cụ thể của hệ thống phân cấp thường được gọi là máy chủ tên có thẩm quyền cho miền đó. Như ta sẽ thấy sau, DNS dùng bộ nhớ đệm, nhưng bộ nhớ đệm có thể lỗi thời. Máy chủ tên có thẩm quyền, vâng, có thẩm quyền. Theo định nghĩa, nó luôn luôn đúng. Trước khi mô tả chi tiết hơn hoạt động của DNS, chúng ta mô tả hệ thống phân cấp máy chủ tên DNS và cách phân bổ tên.

Khi bộ giải quyết mẩu của máy gửi một truy vấn cho bộ giải quyết cục bộ, bộ giải quyết cục bộ xử lý độ phân giải cho đến khi nó có đáp án mong muốn, hoặc không có đáp án. Nó không trả về đáp án riêng phần. Mặt khác, máy phục vụ tên gốc (và mỗi máy phục vụ tên tiếp theo) không tiếp tục truy vấn đệ quy cho máy phục vụ tên cục bộ. Nó chỉ trả về đáp án riêng phần và chuyển tiếp truy vấn tiếp theo. Bộ giải quyết cục bộ chịu trách nhiệm tiếp tục giải quyết bằng cách gửi thêm truy vấn lặp lại.

Quá trình phân giải tên thường có cả hai cơ chế. Một truy vấn đệ quy có vẻ thích hợp hơn, nhưng nhiều máy phục vụ tên (đặc biệt là root) sẽ không xử lý chúng. Chúng quá bận rộn. Các truy vấn lặp đặt gánh nặng lên người khởi tạo. Lý do máy phục vụ tên cục bộ hỗ trợ truy vấn đệ quy là nó đang cung cấp một dịch vụ cho các máy trong miền của nó. Những máy đó không cần phải được cấu hình để chạy một máy phục vụ tên đầy đủ, chỉ để đến máy cục bộ. Một định danh giao dịch 16-bit được bao gồm trong mỗi truy vấn và được sao chép vào đáp án để máy phục vụ tên có thể khớp câu trả lời với truy vấn tương ứng, ngay cả khi nhiều truy vấn cùng lúc.

Mọi câu trả lời, bao gồm các câu trả lời riêng phần được trả về, được lưu tạm. Bằng cách này, nếu máy tính cs.vu.nl truy vấn cs.uchicago.edu, câu trả lời sẽ được lưu tạm. Nếu ngay sau đó, máy khác ở cs.vu.nl cũng truy vấn cs.uchicago.edu, câu trả lời sẽ đã được biết. Tốt hơn nữa, nếu máy khác truy vấn cùng miền, như noise.cs.uchicago.edu, truy vấn có thể được gửi trực tiếp đến máy phục vụ tên có thẩm quyền cho cs.uchicago.edu. Tương tự, truy vấn miền khác trong uchicago.edu có thể bắt đầu trực tiếp từ máy phục vụ tên uchicago.edu. Sử dụng câu trả lời được lưu tạm sẽ giảm đáng kể các bước trong truy vấn, và tăng hiệu suất. Kịch bản gốc chúng ta phác thảo thực ra là trường hợp tệ nhất xảy ra khi không có thông tin hữu ích nào trong bộ nhớ tạm.

Câu trả lời được lưu trữ không có thẩm quyền, vì những thay đổi được thực hiện tại cs.uchicago.edu sẽ không được truyền cho mọi bộ nhớ đệm trên thế giới mà có thể biết về nó. Vì lý do này, các mục nhập bộ nhớ tạm không nên tồn tại quá lâu. Đây là lý do trường Time\ to\live được bao gồm trong mỗi bản ghi tài nguyên DNS, một phần của cơ sở dữ liệu DNS mà chúng ta sẽ thảo luận ngắn. Nó cho máy phục vụ tên ở xa biết thời gian lưu trữ các bản ghi. Nếu một máy nào đó đã có cùng địa chỉ IP trong nhiều năm, có thể an toàn để lưu trữ thông tin đó trong một ngày. Để có thông tin dễ biến thiên hơn, có thể thanh lọc các bản ghi sau vài giây hay một phút.

Các truy vấn DNS có một định dạng đơn giản bao gồm nhiều thông tin khác nhau, bao gồm tên được truy vấn (QNAME), cũng như các thông tin phụ trợ khác, như một định danh giao dịch; định danh giao dịch thường được dùng để ánh xạ các truy vấn đến các đáp ứng. Ban đầu, ID giao dịch chỉ có 16 bit, và các truy vấn và đáp ứng không được bảo mật; sự lựa chọn thiết kế này khiến DNS dễ bị tấn công, bao gồm một cái gọi là tấn công nhiễm độc bộ nhớ đệm, mà chi tiết chúng ta sẽ thảo luận thêm trong Chương 8. Khi thực hiện một loạt tra cứu lặp đi lặp lại, một bộ giải quyết DNS đệ quy có thể gửi toàn bộ QNAME đến chuỗi các máy chủ tên có thẩm quyền trả lời các đáp ứng. Tại một số điểm, các nhà thiết kế giao thức chỉ ra rằng gửi toàn bộ QNAME đến mọi máy chủ tên có thẩm quyền trong một chuỗi các bộ giải quyết lặp đi lặp lại tạo thành một rủi ro riêng tư. Kết quả là, nhiều bộ giải quyết đệ quy bây giờ sử dụng một tiến trình gọi là tối thiểu hóa QNAME, theo đó bộ giải quyết cục bộ chỉ gửi một phần truy vấn mà máy chủ tên có thẩm quyền tương ứng có thông tin cần giải quyết. Ví dụ, với tối thiểu hóa QNAME, được cho một tên để giải quyết như www.cs.uchicago.edu, một bộ giải quyết cục bộ sẽ chỉ gửi chuỗi cs.uchicago.edu đến máy chủ tên có thẩm quyền cho uchicago.edu, trái ngược với tên miền đủ điều kiện (FQDN), để tránh tiết lộ toàn bộ FQDN cho máy chủ tên có thẩm quyền. Để biết thêm thông tin về tối thiểu hóa QNAME, xem RFC 7816.

Cho đến gần đây, các truy vấn và phản hồi DNS vẫn dựa vào UDP làm giao thức vận chuyển, dựa trên lý do các truy vấn và phản hồi DNS cần phải nhanh và nhẹ, và không thể xử lý được phần chi phí tương ứng của một bắt tay ba chiều TCP. Tuy nhiên, nhiều phát triển khác nhau, bao gồm sự mất an toàn của giao thức DNS và vô số các cuộc tấn công tiếp theo mà DNS phải chịu, từ ngộ độc bộ nhớ đệm đến tấn công từ chối dịch vụ phân tán (DDoS ),

Nếu bộ giải quyết mẩu DNS không nhận được phản hồi trong một khoảng thời gian tương đối ngắn (khoảng thời gian chờ), trình khách DNS lặp lại truy vấn, thử một máy chủ khác cho miền sau một số ít lần thử lại.Quá trình này được thiết kế để xử lý trường hợp máy chủ bị hỏng cũng như gói truy vấn hoặc phản hồi bị mất.

# 7.1.3 Không gian tên DNS và hệ thống phân cấp

Quản lý một tập hợp lớn các tên gọi thay đổi liên tục là một thách thức. Trong hệ thống bưu chính, việc quản lý tên gọi được thực hiện bằng cách yêu cầu các bức thư phải ghi rõ (một cách rõ ràng hoặc không rõ ràng) quốc gia, tiểu bang hoặc tỉnh, thành phố, địa chỉ đường phố và tên của người nhận. Sử dụng cách địa chỉ theo thứ bậc này đảm bảo rằng không có sự nhầm lẫn giữa Marvin Anderson ở đường Main ở White Plains, New York và Marvin Anderson ở đường Main ở Austin, Texas. DNS cũng hoạt động theo cách tương tự.

Đối với Internet, phần đầu của hệ thống phân cấp đặt tên được quản lý bởi một tổ chức có tên ICANN (Internet Corporation for Assigned Names and Numbers ). ICANN được thành lập với mục đích này vào năm 1998, như một phần của sự trưởng thành của Internet đối với một mối quan tâm kinh tế toàn cầu. Về mặt khái niệm, Internet được chia thành hơn 250 miền cấp cao nhất, trong đó mỗi miền bao gồm nhiều máy chủ. Mỗi miền được phân chia thành các miền con, và chúng được phân chia tiếp, v. v

![](images/145ab36a61724068530b0bc65864a43e89b313771a9116f64a2917fae9101c3c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Generic"] --> B["aero"]
A --> C["com"]
A --> D["edu"]
A --> E["gov"]
A --> F["bảo tàng"]
A --> G["org"]
A --> H["net"]
A --> I["au"]
A --> J["jp"]
A --> K["uk"]
A --> L["chúng tôi"]
A --> M["nl"]
N["Quốc gia"] --> O["cisco"]
N --> P["uchicago"]
N --> Q["acm ieee"]
N --> R["edu ac co"]
N --> S["uwa keio nec"]
N --> T["cs csl"]
N --> U["vu oce"]
N --> V["luật cs"]
N --> W["vui vẻ"]
B --> X["eng"]
C --> Y["cs eng"]
D --> Z["tiếng ồn"]
E --> AA["jack jill"]
F --> AB["ieee"]
G --> AC["jill"]
H --> AD["edu"]
Tôi --> AE["ac"]
J --> AF["co"]
K --> AG["uwa"]
L --> AH["keio"]
M --> AI["ncs"]
```
</details>

Hình 7-1. Một phần không gian tên miền Internet.

Tên miền cấp cao nhất có nhiều loại khác nhau: gTLD (Tên miền cấp cao nhất chung), ccTLD (mã quốc gia cấp cao nhất Doman) và các tên miền khác. Một số tên miền chung ban đầu, được liệt kê trong Hình 7-2, bao gồm tên miền gốc từ những năm 1980, cộng với tên miền cấp cao nhất bổ sung được giới thiệu cho ICANN. Tên miền quốc gia bao gồm một mục cho mỗi quốc gia, được định nghĩa theo ISO 3166. Tên miền quốc gia được

Trong năm 2011, chỉ có 22 gTLD, nhưng vào tháng 6 năm 2011, ICANN đã bỏ phiếu chấm dứt hạn chế tạo thêm gTLD, cho phép các công ty và các

ICANN bắt đầu chấp nhận các ứng dụng cho các tên miền cấp cao nhất, bao gồm các tên miền có chứa ký tự không phải tiếng Latinh (ví dụ: Cyrillic).

<table><tr><td>Domain</td><td>Intended use</td><td>Start date</td><td>Restricted?</td></tr><tr><td>com</td><td>Commercial</td><td>1985</td><td>No</td></tr><tr><td>edu</td><td>Educational institutions</td><td>1985</td><td>Yes</td></tr><tr><td>gov</td><td>Government</td><td>1985</td><td>Yes</td></tr><tr><td>int</td><td>International organizations</td><td>1988</td><td>Yes</td></tr><tr><td>mil</td><td>Military</td><td>1985</td><td>Yes</td></tr><tr><td>net</td><td>Network providers</td><td>1985</td><td>No</td></tr><tr><td>org</td><td>Non-profit organizations</td><td>1985</td><td>No</td></tr><tr><td>aero</td><td>Air transport</td><td>2001</td><td>Yes</td></tr><tr><td>biz</td><td>Businesses</td><td>2001</td><td>No</td></tr><tr><td>coop</td><td>Cooperatives</td><td>2001</td><td>Yes</td></tr><tr><td>info</td><td>Informational</td><td>2002</td><td>No</td></tr><tr><td>museum</td><td>Museums</td><td>2002</td><td>Yes</td></tr><tr><td>name</td><td>People</td><td>2002</td><td>No</td></tr><tr><td>pro</td><td>Professionals</td><td>2002</td><td>Yes</td></tr><tr><td>cat</td><td>Catalan</td><td>2005</td><td>Yes</td></tr><tr><td>jobs</td><td>Employment</td><td>2005</td><td>Yes</td></tr><tr><td>mobi</td><td>Mobile devices</td><td>2005</td><td>Yes</td></tr><tr><td>tel</td><td>Contact details</td><td>2005</td><td>Yes</td></tr><tr><td>travel</td><td>Travel industry</td><td>2005</td><td>Yes</td></tr><tr><td>xxx</td><td>Sex industry</td><td>2010</td><td>No</td></tr></table>

Hình 7-2. Các tên miền chung gốc, tính đến năm 2010. Tính đến năm 2020, có hơn 1.200 gTLD.

Việc có được tên miền cấp hai, chẳng hạn như tên-của-công-ty. com, rất dễ dàng. Các tên miền cấp cao nhất được điều hành bởi các công ty có tên là các cơ quan đăng ký. Chúng được chỉ định bởi ICANN. Ví dụ, cơ quan đăng ký cho com là Verisign. Ở cấp độ thấp hơn, các nhà đăng ký bán tên miền trực tiếp cho người dùng. Có rất nhiều nhà đăng ký như vậy và họ cạnh tranh nhau về giá cả cũng như dịch vụ. Các nhà đăng ký phổ biến bao gồm Domain.com, GoDaddy và

NameCheap. Hình 7-3 cho thấy mối quan hệ giữa cơ quan đăng ký và nhà đăng ký trong việc đăng ký tên miền.

![](images/45122ac46df31ce898c107d40fff13e86b55de63023aa9e16d47796fcab8934c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Đăng ký tên miền"] --> B["Nhà đăng ký"]
B --> C["XÁC MINH"]
C --> D["ICANN"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

Hình 7-3. Mối quan hệ giữa cơ quan đăng ký và người đăng ký.

Tên miền mà một máy tính nhằm mục đích tìm kiếm thường được gọi là FQDN (Tên miền đủ tiêu chuẩn) như www.cs.uchicago.edu hoặc cisco.com. FQDN bắt đầu bằng phần cụ thể nhất của tên miền và mỗi phần của hệ thống phân cấp được phân cách bằng dấu "." (Công nghệ, tất cả các FQDN đều kết thúc bằng dấu ".", biểu thị gốc của hệ thống phân cấp DNS, mặc dù hầu hết các hệ điều hành tự động hoàn thành phần tên miền đó.)

Mỗi miền được đặt tên theo đường dẫn từ nó lên gốc (không tên ). Các thành phần được phân cách bằng các dấu chấm (phát âm là "dot" ). Do đó, khoa kỹ thuật tại Cisco có thể là eng.cisco.com., chứ không phải là tên kiểu UNIX như /com/cisco/eng. Lưu ý rằng cách đặt tên theo thứ bậc này có nghĩa là eng.cisco.com. không mâu thuẫn với khả năng sử dụng eng trong eng.uchicago.edu., có thể được khoa tiếng Anh tại Đại học Chicago

Tên miền có thể là tuyệt đối hoặc tương đối. Tên miền tuyệt đối luôn kết thúc bằng một dấu chấm (ví dụ eng.cisco.com), trong khi tên miền tương đối thì không. Tên miền tương đối phải được giải thích trong một số bối cảnh để xác định ý nghĩa thực sự của chúng. Trong cả hai trường hợp, tên miền được đặt tên đều đề cập đến một nút cụ thể trong cây và tất cả các nút bên dưới nó.

Tên miền không nhạy cảm với trường hợp, nên edu, Edu, và EDU có nghĩa giống nhau. Tên thành phần có thể dài tới 63 ký tự, và tên đường dẫn đầy đủ không được vượt quá 255 ký tự. Việc DNS trong trường hợp không nhạy cảm đã được dùng để bảo vệ chống lại nhiều cuộc tấn công DNS, bao gồm các cuộc tấn công gây ngộ độc bộ nhớ đệm DNS, bằng cách dùng một kỹ thuật gọi là mã hóa 0x20 (Dagon et al., 2008), mà chúng ta sẽ thảo

Về nguyên tắc, tên miền có thể được đưa vào hệ thống phân cấp trong tên miền chung hoặc tên miền quốc gia.Ví dụ: tên miền cc.gatech.edu cũng có thể được liệt kê dưới tên miền quốc gia hoa kỳ là cc.gt.atl.ga.us.Tuy nhiên, trên thực tế, hầu hết các tổ chức ở Hoa Kỳ đều thuộc tên miền chung, nhưng tên miền quốc gia có thể được thêm vào tên miền quốc gia.

Hầu hết các công ty ngoài nước Mỹ đều thuộc lĩnh vực của quốc gia đó.Không có quy định nào cấm đăng ký dưới nhiều tên miền cấp cao nhất.Các công ty lớn thường làm như vậy (ví dụ: sony.com, sony.net và sony.nl).

Mỗi miền kiểm soát cách phân bổ các miền dưới nó.Ví dụ, Nhật Bản có các miền ac.jp và co.jp tương tự như edu và com.Hà Lan không phân biệt điều này và đặt tất cả các tổ chức trực tiếp dưới nl.Các trường đại học ở Úc đều nằm trong edu.au.Vì vậy, cả ba đều là các khoa CS và EE của trường đại học:

1. cs.chicago.edu (Đại học Chicago, Hoa Kỳ).   
2. cs.vu.nl (Vrije Universiteit, Hà Lan).   
3. ee.uwa.edu.au (Đại học Tây Úc).

Để tạo ra một miền mới, miền mà nó sẽ được đưa vào cần phải được cho phép. Chẳng hạn, nếu một nhóm nghiên cứu an ninh tại Đại học Chicago muốn được gọi là security.cs.uchicago.edu, thì nhóm đó phải được bất cứ ai quản lý cs.uchicago.edu cho phép. (May thay, người đó thường không ở xa lắm, nhờ vào kiến trúc quản lý liên kết của DNS ). Tương tự, nếu một trường đại học mới được thành lập, chẳng hạn Đại học Bắc Nam Dakota, thì nhóm đó phải yêu cầu người quản lý miền edu chỉ định nó là unsd.edu (nếu vẫn còn).

Đặt tên tuân theo ranh giới tổ chức, không phải mạng vật lý. Ví dụ, nếu các phòng khoa học máy tính và kỹ thuật điện nằm trong cùng một tòa nhà và chia sẻ cùng mạng LAN, tuy nhiên chúng vẫn có thể có các miền riêng biệt. Tương tự, ngay cả khi khoa học máy tính được chia tách trên Babbage Hall và Turing Hall, các máy chủ trong cả hai tòa nhà thường sẽ thuộc cùng một miền.

# 7.1.4 Truy vấn và phản hồi DNS

Bây giờ chúng tôi chuyển sang cấu trúc, định dạng và mục đích của các truy vấn DNS và cách các máy chủ DNS trả lời các truy vấn đó.

# Truy vấn DNS

Như đã thảo luận trước đây, một trình khách DNS thường phát ra một truy vấn cho một bộ giải quyết đệ quy cục bộ, thực hiện một truy vấn lặp để cuối cùng giải quyết truy vấn.Loại truy vấn phổ biến nhất là một truy vấn bản ghi A, yêu cầu ánh xạ từ tên miền đến địa chỉ IP cho một điểm cuối Internet tương ứng.DNS có một loạt các bản ghi tài nguyên khác (với các truy vấn tương ứng), như chúng ta thảo luận thêm trong phần tiếp theo về các bản ghi tài nguyên (nghĩa là phản hồi).

Mặc dù cơ chế chính của DNS từ lâu đã là ánh xạ tên người đọc được đến địa chỉ IP, trong những năm qua, truy vấn DNS đã được sử dụng cho nhiều mục đích khác nhau.Một cách sử dụng phổ biến khác cho truy vấn DNS là tìm kiếm miền trong DNSBL (danh sách đen dựa trên DNS), là danh sách thường được duy trì để theo dõi địa chỉ IP liên quan đến spam và phần mềm độc hại.Để tìm kiếm tên miền trong DNSBL, khách hàng có thể gửi truy vấn DNS A-record đến một máy chủ DNS đặc biệt, chẳng hạn như pbl.spamhaus.org ("danh sách đen chính sách"), tương ứng với danh sách địa chỉ IP không được cho là kết nối với máy chủ thư.Để tìm kiếm một địa chỉ IP cụ thể, khách hàng chỉ cần đảo ngược các octet cho địa chỉ IP và thêm kết quả vào pbl.spamhaus.org.

Ví dụ, để tìm kiếm 127.0.0.2, một ứng dụng khách sẽ chỉ cần đưa ra một truy vấn cho 2.0.0.127.pbl.spamhaus.org. Nếu địa chỉ IP tương ứng nằm trong danh sách, truy vấn DNS sẽ trả về một địa chỉ IP thường mã hoá một số thông tin bổ sung, chẳng hạn như xuất xứ của mục đó trong danh sách.Nếu địa chỉ IP không có trong danh sách, máy chủ DNS sẽ chỉ ra rằng bằng cách trả lời với đáp ứng NXDOMAIN tương ứng, tương ứng với "không có miền như vậy."

# Tiện ích mở rộng và cải tiến cho truy vấn DNS

Các truy vấn DNS đã trở nên phức tạp và phức tạp hơn theo thời gian, khi nhu cầu phục vụ khách hàng với thông tin ngày càng cụ thể và có liên quan theo thời gian đã tăng lên, và khi mối quan tâm về bảo mật đã phát triển.Hai phần mở rộng quan trọng đối với các truy vấn DNS trong những năm gần đây là việc sử dụng EDNS0 CS Extended DNS Client Subnet hoặc đơn giản là EDNS Client Subnet tuỳ chọn, theo đó bộ giải quyết đệ quy cục bộ của khách hàng truyền mạng con địa chỉ IP của bộ giải quyết mẩu đến máy chủ tên có thẩm quyền.

Cơ chế CS EDNS0 cho phép máy chủ tên có thẩm quyền cho tên miền biết địa chỉ IP của khách hàng thực hiện truy vấn ban đầu. Biết được thông tin này thường cho phép máy chủ DNS có thẩm quyền thực hiện ánh xạ hiệu quả hơn tới bản sao của dịch vụ được sao chép gần đó. Ví dụ: nếu khách hàng đưa ra truy vấn cho google. com, máy chủ tên có thẩm quyền của Google thường muốn trả về một tên tương ứng với máy chủ front-end gần với khách hàng. Tất nhiên, khả năng làm như vậy phụ thuộc vào việc biết vị trí của khách hàng trên mạng (và lý tưởng nhất là vị trí trên thế giới, về mặt địa lý ). Thông thường, máy chủ tên có thẩm quyền chỉ có thể thấy địa chỉ IP của bộ giải quyết đệ quy cục bộ.

Nếu trình khách khởi tạo truy vấn nằm gần bộ giải quyết cục bộ tương ứng, thì máy phục vụ có thẩm quyền cho miền đó có thể xác định ánh xạ trình khách thích hợp, đơn giản từ vị trí của bộ đệ quy cục bộ DNS. Tuy nhiên, càng ngày, trình khách bắt đầu sử dụng bộ giải quyết đệ quy cục bộ, có thể có địa chỉ IP khó định vị trình khách. Chẳng hạn, Google và Cloudflare đều vận hành bộ giải quyết DNS công cộng (lần lượt là 8.8.8.8 và 1.1.1.1 ). Nếu trình khách được cấu hình để sử dụng một trong các bộ giải quyết đệ quy cục bộ này, thì trình khách sẽ không thể truy cập được.

máy chủ tên có thẩm quyền không học được nhiều thông tin hữu ích từ địa chỉ IP của bộ giải quyết đệ quy.EDNS0 CS giải quyết vấn đề này bằng cách bao gồm mạng con IP trong truy vấn từ đệ quy cục bộ, để người có thẩm quyền có thể thấy mạng con IP của máy khách đã khởi xướng truy vấn.

Như đã lưu ý trước đây, các tên trong truy vấn DNS không nhạy với chữ cái. Đặc tính này đã cho phép các bộ giải quyết DNS hiện đại bao gồm các bit bổ sung của một ID giao dịch trong truy vấn bằng cách đặt mỗi ký tự trong một QNAME thành một chữ cái tùy ý. Một ID giao dịch 16 bit dễ bị tấn công bởi nhiều cuộc tấn công ngộ độc cache khác nhau, bao gồm cuộc tấn công Kaminsky được mô tả trong Chap. 8. Lỗ hổng này phát sinh một phần vì ID giao dịch DNS

Một sự thay thế đã được phát triển, thường được gọi là mã hoá 0x20, theo đó một đệ quy cục bộ sẽ bật tắt cách trên mỗi TÊN (v. d. uchicago.edu có thể trở thành uCHicaGO.EDu hay tương tự), cho phép mỗi chữ cái trong tên miền mã hoá thêm một bit cho ID giao dịch DNS. Tất nhiên, cái bẫy là không có bộ giải quyết nào khác nên thay đổi cách của TÊN trong các truy vấn hay đáp ứng lặp lại tiếp theo. Nếu vỏ được bảo tồn, thì đáp ứng tương ứng chứa TÊN với vỏ gốc được chỉ ra bởi bộ giải quyết đệ quy cục bộ, có tác dụng thêm bit vào định danh giao dịch một cách hiệu quả. Toàn bộ điều này là một sự hack xấu xí, nhưng đó là bản chất của việc cố thay đổi phần mềm được triển khai rộng rãi trong khi vẫn duy trì khả năng tương thích ngược.

# Bản ghi tài nguyên và phản hồi DNS

Mỗi miền, dù là một máy đơn hay một miền cấp cao nhất, có thể có một tập hợp các bản ghi tài nguyên được liên kết với nó. Những bản ghi này là cơ sở dữ liệu DNS. Đối với một máy đơn, bản ghi tài nguyên phổ biến nhất chỉ là địa chỉ IP của nó, nhưng nhiều loại bản ghi tài nguyên khác cũng tồn tại. Khi bộ giải quyết đưa tên miền cho DNS, nó nhận lại các bản ghi tài nguyên được liên kết với tên đó. Như vậy, chức năng chính của DNS là ánh xạ tên miền vào bản ghi tài nguyên.

Một bản ghi tài nguyên là một bản ghi năm bộ.Mặc dù các bản ghi tài nguyên được mã hoá ở dạng nhị phân, trong hầu hết các giải trình bày, các bản ghi tài nguyên được trình bày dưới dạng văn bản ASCII, với một dòng cho mỗi bản ghi tài nguyên, như sau:

# Tên miền\_name Thời gian\_to\_live Giá trị loại lớp

Tên miền cho biết miền mà bản ghi này áp dụng. Bình thường, có nhiều bản ghi cho mỗi miền, và mỗi bản sao của cơ sở dữ liệu chứa thông tin về nhiều miền. Trường này là khóa tìm kiếm chính được dùng để đáp ứng các truy vấn. Thứ tự của các bản ghi trong cơ sở dữ liệu không có ý nghĩa.

Trường Thời gian tới thời gian sống cho biết hồ sơ ổn định đến mức nào. Thông tin ổn định cao được gán một giá trị lớn, như 86400 (số giây trong 1 ngày).

có thể muốn thay đổi thường xuyên (ví dụ, để bật cân bằng tải một tên duy nhất qua nhiều địa chỉ IP) có thể được gán một giá trị nhỏ, chẳng hạn như 60 giây (1 phút).

Trường thứ ba của mỗi bản ghi tài nguyên là Lớp. Đối với thông tin Mạng, nó luôn luôn là IN. Đối với thông tin không phải Mạng, có thể dùng mã khác, nhưng trong thực tế hiếm khi thấy mã này.

Trường Kiểu cho biết loại bản ghi này là gì. Có nhiều loại bản ghi DNS. Các loại quan trọng được liệt kê trong Hình 7-4.

<table><tr><td>Type</td><td>Meaning</td><td>Value</td></tr><tr><td>SOA</td><td>Start of authority</td><td>Parameters for this zone</td></tr><tr><td>A</td><td>IPv4 address of a host</td><td>32-Bit integer</td></tr><tr><td>AAAA</td><td>IPv6 address of a host</td><td>128-Bit integer</td></tr><tr><td>MX</td><td>Mail exchange</td><td>Priority, domain willing to accept email</td></tr><tr><td>NS</td><td>Name server</td><td>Name of a server for this domain</td></tr><tr><td>CNAME</td><td>Canonical name</td><td>Domain name</td></tr><tr><td>PTR</td><td>Pointer</td><td>Alias for an IP address</td></tr><tr><td>SPF</td><td>Sender policy framework</td><td>Text encoding of mail sending policy</td></tr><tr><td>SRV</td><td>Service</td><td>Host that provides it</td></tr><tr><td>TXT</td><td>Text</td><td>Descriptive ASCII text</td></tr></table>

Hình 7-4. Các loại bản ghi tài nguyên DNS chính.

Bản ghi SOA cung cấp tên của nguồn thông tin chính về vùng của máy chủ tên (mô tả bên dưới), địa chỉ email của quản trị viên của nó, số sê-ri duy nhất và các cờ và thời gian chờ khác nhau.

# Các loại bản ghi phổ biến

Kiểu bản ghi quan trọng nhất là bản ghi A (Địa chỉ ). Nó chứa địa chỉ IPv4 32-bit của một giao diện cho một số máy chủ. Bản ghi AAAA tương ứng, hay "bộ tứ A," chứa địa chỉ IPv6 128-bit. Mỗi máy chủ Mạng phải có ít nhất một địa chỉ IP để các máy khác có thể giao tiếp với nó. Một số máy chủ có hai hoặc nhiều giao diện mạng, nên chúng sẽ có hai hoặc nhiều bản ghi tài nguyên loại A hay AAAA. Thêm vào đó, một dịch vụ riêng lẻ (v. d. google. com) có thể được lưu trữ trên nhiều máy phân bố địa lý trên khắp thế giới (Calder et al. , 2013).

Một loại bản ghi quan trọng là

/$NS$
/
bản ghi. Nó chỉ định một máy phục vụ tên cho miền hay miền con. Đây là một máy có bản sao cơ sở dữ liệu cho miền. Nó được dùng như là một phần của tiến trình tìm kiếm tên, mà chúng tôi sẽ mô tả ngắn gọn.

Một kiểu bản ghi khác là bản ghi MX. Nó xác định tên của máy sẵn sàng chấp nhận thư cho miền đã ghi rõ. Nó được dùng vì không phải máy nào cũng sẵn sàng chấp nhận thư. Lấy thí dụ, nếu ai muốn gửi thư cho, bill@microsoft.com, máy gửi cần tìm một máy chủ thư nào đó ở microsoft.com sẵn sàng chấp nhận thư. Bản ghi MX có thể cung cấp thông tin này.

Hồ sơ CNAME cho phép tạo ra các bí danh. Chẳng hạn, một người quen thuộc với việc đặt tên Internet nói chung muốn gửi một tin nhắn cho người dùng paul thuộc khoa khoa học máy tính của Đại học Chicago có thể đoán rằng địa chỉ paul@cs.chicago.edu sẽ hoạt động. Thực ra, địa chỉ này sẽ không hoạt động, vì tên miền của khoa khoa học máy tính là cs.uchicago.edu. Là một dịch vụ dành cho những người không biết điều này, Đại học Chicago có thể tạo một mục CNAME để chỉ cho người và chương trình đi đúng hướng. Một mục như thế này có thể làm được việc:

www.cs.uchicago.edu 120 IN CNAME hnd.cs.uchicago.edu

CNAME thường được sử dụng cho bí danh trang web, bởi vì các địa chỉ máy chủ Web phổ biến (thường bắt đầu bằng www) có xu hướng được lưu trữ trên các máy phục vụ nhiều mục đích và có tên chính không phải là www.

Bản ghi PTR chỉ đến một tên khác và thường được sử dụng để liên kết một địa chỉ IP với một tên tương ứng.Các tìm kiếm PTR liên kết một tên với một địa chỉ IP tương ứng thường được gọi là tìm kiếm ngược.

SRV là một kiểu bản ghi mới hơn cho phép xác định một máy cho một dịch vụ nào đó trong miền. Lấy thí dụ, máy phục vụ Mạng cho www.cs.uchicago.edu có thể được xác định là hnd.cs.uchicago.edu. Bản ghi này khái quát bản ghi MX thực hiện cùng nhiệm vụ nhưng nó chỉ dành cho máy phục vụ thư.

SPF cho phép một miền mã hóa thông tin về những máy nào trong miền sẽ gửi thư đến phần còn lại của Mạng. Nó giúp máy nhận kiểm tra thư có hợp lệ hay không. Nếu thư đang được nhận từ một máy tự gọi là " nhảm nhí " nhưng hồ sơ miền nói thư sẽ chỉ được gửi ra miền bởi một máy gọi là " smtp ", rất có thể thư là thư rác giả mạo.

Cuối cùng trong danh sách, các hồ sơ TXT ban đầu được cung cấp để cho phép các miền tự nhận dạng theo những cách tùy ý. Ngày nay, chúng thường mã hóa thông tin có thể đọc được bằng máy, điển hình là thông tin SPF.

Cuối cùng, chúng ta có trường Giá trị. Trường này có thể là một con số, một tên miền, hoặc một chuỗi ASCII. Ngữ nghĩa phụ thuộc vào kiểu bản ghi. Mô tả ngắn về trường Giá trị cho mỗi kiểu bản ghi chính được đưa ra trong Hình 7-4.

# Bản ghi DNSSEC

Việc triển khai DNS ban đầu không xem xét tính bảo mật của giao thức. Đặc biệt, máy phục vụ tên DNS hay bộ giải quyết có thể thao tác nội dung của bất kỳ bản ghi DNS nào, do đó làm cho trình khách nhận thông tin không đúng. RFC 3833

nhấn mạnh một số mối đe dọa bảo mật khác nhau đối với DNS và cách DNSSEC giải quyết các mối đe dọa này. Hồ sơ DNSSEC cho phép các phản hồi từ máy chủ tên DNS mang chữ ký số, mà bộ giải quyết cục bộ hoặc mẩu sau đó có thể xác minh để đảm bảo rằng các hồ sơ DNS không bị sửa đổi hoặc làm nhiễu. Mỗi máy chủ DNS tính toán một băm (một loại tổng kiểm tra dài) của RRSET (Tập hợp hồ sơ tài nguyên) cho mỗi tập hợp hồ sơ tài nguyên cùng loại, với các khóa mật mã riêng của nó. Các khóa công khai tương ứng có thể được sử dụng để xác minh chữ ký trên RRSET. (Đối với những người không quen thuộc với mật mã, Chap. 8 cung cấp một số nền tảng kỹ thuật.)

Việc kiểm tra chữ ký của RRSET với khóa công khai tương ứng của máy chủ tên tất nhiên đòi hỏi phải kiểm tra tính xác thực của khóa công khai của máy chủ đó. Việc kiểm tra này có thể được thực hiện nếu khóa công khai của khóa công khai của máy chủ tên có thẩm quyền được ký bởi máy chủ tên cha mẹ trong hệ thống phân cấp tên. Ví dụ: máy chủ tên có thẩm quyền.edu có thể ký khóa công khai tương ứng với máy chủ tên có thẩm quyền chicago.edu, v. v.

DNSSEC có hai bản ghi tài nguyên liên quan đến khóa công khai: ( 1) bản ghi RRSIG, tương ứng với chữ ký trên RRSET, được ký với khóa riêng của máy phục vụ tên có thẩm quyền tương ứng, và (2) bản ghi DNSKEY, là khóa chung cho RRSET tương ứng, được ký bởi khóa riêng của cha mẹ. Cấu trúc phân cấp này cho phép các khóa công khai DNSSEC cho hệ thống phân cấp máy phục vụ tên được phân phối theo băng tần. Chỉ các khóa công khai cấp root phải được phân phối ngoài băng tần, và các khóa đó có thể được phân phối theo cùng cách mà bộ giải quyết biết địa chỉ IP của máy phục vụ tên người chủ. Chương 8 thảo luận chi tiết hơn về DNSSEC.

# Vùng DNS

Hình 7-5. cho thấy một ví dụ về loại thông tin có sẵn trong bản ghi tài nguyên DNS điển hình cho một tên miền cụ thể. Hình này mô tả một phần của cơ sở dữ liệu (giả định) cho miền cs.vu.nl được hiển thị trong Hình 7-1, thường được gọi là tập tin vùng DNS hoặc đôi khi chỉ đơn giản là vùng DNS. Tập tin vùng này chứa bảy loại bản ghi tài nguyên.

Dòng không bình luận đầu tiên của Hình 7-5 cho chúng ta một số thông tin cơ bản về tên miền, điều này không làm chúng ta lo ngại thêm nữa. Sau đó đến hai mục cho vị trí đầu tiên và thứ hai để cố gắng gửi email đến person@cs.vu.nl. Zephyr (một máy đặc trưng) nên được thử trước. Nếu thất bại, hãy thử ở đầu trang. Dòng tiếp theo xác định tên máy chủ cho tên miền là sao.

Sau dòng trống (được thêm để có thể đọc) đến các dòng cho địa chỉ IP của ngôi sao, zephyr, và trên cùng. Theo sau chúng là bí danh www.cs.vu.nl, để địa chỉ này có thể được dùng mà không cần chỉ định máy nào. Tạo bí danh này cho phép cs.vu.nl thay đổi máy phục vụ Mạng chung của nó mà không làm sai địa chỉ người dùng dùng để tới nó. Đối số tương tự cũng đúng với ftp.cs.vu.nl.

<table><tr><td colspan="5">; Authoritative data for cs.vu.nl</td></tr><tr><td>cs.vu.nl.</td><td>86400</td><td>IN</td><td>SOA</td><td>star boss (9527,7200,7200,241920,86400)</td></tr><tr><td>cs.vu.nl.</td><td>86400</td><td>IN</td><td>MX</td><td>1 zephyr</td></tr><tr><td>cs.vu.nl.</td><td>86400</td><td>IN</td><td>MX</td><td>2 top</td></tr><tr><td>cs.vu.nl.</td><td>86400</td><td>IN</td><td>NS</td><td>star</td></tr><tr><td>star</td><td>86400</td><td>IN</td><td>A</td><td>130.37.56.205</td></tr><tr><td>zephyr</td><td>86400</td><td>IN</td><td>A</td><td>130.37.20.10</td></tr><tr><td>top</td><td>86400</td><td>IN</td><td>A</td><td>130.37.20.11</td></tr><tr><td>www</td><td>86400</td><td>IN</td><td>CNAME</td><td>star.cs.vu.nl</td></tr><tr><td>ftp</td><td>86400</td><td>IN</td><td>CNAME</td><td>zephyr.cs.vu.nl</td></tr><tr><td>flits</td><td>86400</td><td>IN</td><td>A</td><td>130.37.16.112</td></tr><tr><td>flits</td><td>86400</td><td>IN</td><td>A</td><td>192.31.231.165</td></tr><tr><td>flits</td><td>86400</td><td>IN</td><td>MX</td><td>1 flits</td></tr><tr><td>flits</td><td>86400</td><td>IN</td><td>MX</td><td>2 zephyr</td></tr><tr><td>flits</td><td>86400</td><td>IN</td><td>MX</td><td>3 top</td></tr><tr><td>rowboat</td><td></td><td>IN</td><td>A</td><td>130.37.56.201</td></tr><tr><td></td><td></td><td>IN</td><td>MX</td><td>1 rowboat</td></tr><tr><td></td><td></td><td>IN</td><td>MX</td><td>2 zephyr</td></tr><tr><td>little-sister</td><td></td><td>IN</td><td>A</td><td>130.37.62.23</td></tr><tr><td>laserjet</td><td></td><td>IN</td><td>A</td><td>192.31.231.216</td></tr></table>

Hình 7-5. Một phần cơ sở dữ liệu DNS khả dĩ (tập tin vùng) cho cs.vu.nl.

Phần cho các máy bay khởi động liệt kê hai địa chỉ IP và ba lựa chọn được đưa ra để xử lý email được gửi đến flits.cs.vu.nl. Lựa chọn đầu tiên là tự nhiên, nhưng nếu nó xuống, zephyr và đầu là lựa chọn thứ hai và thứ ba.

Ba dòng tiếp theo chứa một mục điển hình cho một máy tính, trong ví dụ này, rowboat.cs.vu.nl. Thông tin được cung cấp chứa địa chỉ IP và các thư thả chính và phụ. Sau đó đến một mục cho một máy tính không có khả năng tự nhận thư, tiếp theo là một mục có khả năng cho một máy in (laserjet) được kết nối với Internet.

Ít nhất về lý thuyết, một máy chủ tên duy nhất có thể chứa toàn bộ cơ sở dữ liệu DNS và trả lời mọi câu hỏi về nó. Trên thực tế, máy chủ này sẽ quá tải đến mức vô dụng. Hơn nữa, nếu nó bị sập, toàn bộ Internet sẽ bị tê liệt.

Để tránh những vấn đề liên quan đến việc chỉ có một nguồn thông tin duy nhất, không gian tên DNS được chia thành các vùng không chồng lấn. Một cách có thể để chia không gian tên của Fig. 7-1 được hiển thị trong Fig. 7-6. Mỗi vùng được khoanh tròn chứa một phần của cây.

Nơi mà các ranh giới vùng được đặt trong một vùng phụ thuộc vào quản trị viên của vùng đó. Quyết định này được đưa ra phần lớn dựa vào số máy phục vụ tên

![](images/34f7b33d957f887e94e1b63c0fe9013a348cecad1703d79d58e3f71285368b40.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Generic"] --> B["aero"]
A --> C["com"]
A --> D["edu"]
A --> E["gov"]
A --> F["bảo tàng"]
A --> G["org"]
A --> H["net"]
A --> I["au"]
A --> J["jp"]
A --> K["uk"]
A --> L["chúng tôi"]
A --> M["nl"]
M --> N["vu"]
M --> O["oce"]
N --> P["cs"]
N --> Q["luật"]
N --> R["flits"]
N --> S["fluit"]
C --> T["cisco"]
C --> U["eng"]
D --> V["uchicago"]
D --> W["eng"]
D --> X["cs"]
D --> Y["tiếng ồn"]
E --> Z["gov"]
E --> AA["bảo tàng"]
E --> AB["org"]
E --> AC["net"]
F --> AD["acm"]
F --> AE["jack"]
F --> AF["jill"]
J --> AG["ieee"]
J --> AH["jill"]
K --> AI["edu"]
K --> AJ["ac"]
K --> AK["co"]
K --> AL["uwa"]
J --> AM["keio"]
J --> AN["cs"]
J --> AO["nec"]
J --> AP["CSL"]
```
</details>

Hình 7-6. Một phần của không gian tên DNS được chia thành các vùng (được khoanh tròn).

( 1) Một phần của chương trình này là một chương trình được tạo ra bởi một bộ phận có tên gọi là cs.uchicago.edu. (- ND ). '

# 7.1.5 Độ phân giải tên

Mỗi vùng được liên kết với một hay nhiều máy phục vụ tên. Những máy này chứa cơ sở dữ liệu cho vùng đó. Bình thường, một vùng sẽ có một máy phục vụ tên chính, lấy thông tin từ tập tin trên đĩa, và một hay nhiều máy phục vụ tên phụ, lấy thông tin từ máy phục vụ tên chính. Để tăng độ tin cậy, một số máy phục vụ tên có thể nằm ngoài vùng.

Quá trình tìm kiếm tên và tìm địa chỉ được gọi là giải quyết tên. Khi bộ giải quyết có truy vấn về tên miền, nó chuyển truy vấn đến máy phục vụ tên cục bộ. Nếu miền được tìm thuộc quyền quản lý của máy phục vụ tên, như top.cs.vu.nl thuộc cs.vu.nl, nó trả lại hồ sơ tài nguyên có thẩm quyền. Hồ sơ có thẩm quyền là hồ sơ đến từ quyền quản lý hồ sơ, và vì thế luôn luôn đúng. Hồ sơ có thẩm quyền trái ngược với hồ sơ lưu trữ, có thể đã lạc hậu.

Điều gì xảy ra khi miền ở xa, như khi flits.cs.vu.nl muốn tìm địa chỉ IP của cs.uchicago.edu tại Đại học Chicago? Trong trường hợp này, và nếu không có thông tin lưu tạm về miền sẵn có cục bộ, máy phục vụ tên bắt đầu một truy vấn từ xa. Truy vấn này theo tiến trình được hiển thị trong Hình 7-7. Bước 1 hiển thị truy vấn được gửi đến máy phục vụ tên cục bộ. Nó chứa tên miền đã tìm, kiểu (A) và lớp (IN).

![](images/81d3bc90e85fe3c49d533cdd3187e68e63a96aadaea2b7f1f9d58a5dca7713ff.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["filts.cs.vu.nl Người khởi tạo"] --|1: noise.cs.uchicago.edu| B["Trình phân giải cục bộ (cs.vu.nl)"]
B -->|2: truy vấn| C["Máy chủ tên gốc (a.root-servers.net)"]
B -->|3: edu| D["Máy chủ tên Edu (a.edu-servers.net)"]
B --|4: truy vấn| E["máy chủ tên uchicago"]
B -->|5: uchicago.edu| F["máy chủ tên uchicago"]
B -->|6: truy vấn| G["..."]
B -->|7: cs.uchicago.edu| H["máy chủ tên uchicago"]
B -->|8: truy vấn| Tôi["máy chủ tên uchicago cs"]
A -->|10: 128.135.24.19| B
B -->|9: 128.135.24.19| H
```
</details>

Hình 7-7. Ví dụ về một bộ giải quyết tìm kiếm một tên từ xa trong 10 bước.

Bước tiếp theo là bắt đầu ở đầu của phân cấp tên, bằng cách hỏi một trong các máy phục vụ tên người chủ. Những máy phục vụ tên này có thông tin về mỗi miền cấp cao nhất. Bước này được hiển thị như là bước 2 trong Hình 7-7. Để liên lạc với máy phục vụ người chủ, mỗi máy phục vụ tên phải có thông tin về một hay nhiều máy phục vụ tên người chủ. Thông tin này thường có trong tập tin cấu hình hệ thống được nạp vào bộ nhớ tạm DNS khi khởi chạy máy phục vụ DNS. Nó chỉ là danh sách các bản ghi NS cho người chủ và các bản ghi A tương ứng.

Có 13 máy chủ DNS gốc, gọi một cách không tưởng là.root-servers.net thông qua m.root-servers.net. Mỗi máy chủ gốc có thể là một máy tính duy nhất một cách logic. Tuy nhiên, vì toàn bộ Internet phụ thuộc vào máy chủ gốc, chúng là những máy tính nhân bản mạnh mẽ và mạnh mẽ. Hầu hết các máy chủ đều có mặt ở nhiều vị trí địa lý và được truy cập bằng định tuyến anycast, trong đó một gói tin được gửi đến trường hợp gần nhất của địa chỉ đích; chúng tôi đã mô tả anycast

Trình phục vụ tên gốc rất ít khi biết địa chỉ của một máy tại uchicago.edu, và có lẽ cũng không biết tên máy phục vụ cho uchicago.edu. Nhưng nó phải biết tên máy phục vụ cho miền edu, nơi chứa cs.uchicago.edu. Nó trả về tên và địa chỉ IP cho phần này của câu trả lời trong bước 3.

Máy phục vụ tên cục bộ tiếp tục tìm kiếm. Nó gửi toàn bộ truy vấn đến máy phục vụ tên edu (a.edu-servers.net ). Máy phục vụ tên đó trả về máy phục vụ tên cho uchicago.edu. Hiển thị trong bước 4 và 5. Gần đây hơn, máy phục vụ tên cục bộ gửi truy vấn đến máy phục vụ tên uchicago.edu (bước 6 ). Nếu tên miền đang tìm kiếm nằm trong vùng tiếng Anh, câu trả lời sẽ được tìm, vì vùng uchicago.edu bao gồm vùng tiếng Anh. Khoa Khoa học Máy tính đã chọn chạy máy phục vụ tên riêng của nó. Truy vấn trả về tên và địa chỉ IP của máy phục vụ tên Uchicago.edu Khoa học Máy tính (bước 7).

Cuối cùng, trình phục vụ tên cục bộ truy vấn trình phục vụ tên Uchicago.edu Computer Science (bước 8 ). Trình phục vụ này có thẩm quyền cho miền cs.uchicago.edu, vì thế nó phải có câu trả lời. Nó trả lại câu trả lời cuối cùng (bước 9) mà trình phục vụ tên cục bộ chuyển tiếp như là đáp ứng với flits.cs.vu.nl (bước 10).

# 7.1.6 Bắt tay với DNS

Bạn có thể khám phá quá trình này bằng cách sử dụng các công cụ tiêu chuẩn như chương trình dig được cài đặt trên hầu hết các hệ thống UNIX. Ví dụ, gõ

dig ns @a.edu-servers.net cs.uchicago.edu

sẽ gửi một truy vấn cho cs.uchicago.edu đến máy phục vụ tên a.edu-servers.net và in ra kết quả cho máy phục vụ tên của nó. Việc này sẽ hiển thị cho bạn thông tin thu được trong Bước 4 trong ví dụ trên, và bạn sẽ tìm ra tên và địa chỉ IP của máy phục vụ tên uchicago.edu. Phần lớn các tổ chức sẽ có nhiều máy phục vụ tên, trong trường hợp một máy bị hỏng. Nửa tá không phải là hiếm. Nếu bạn có quyền truy cập hệ thống UNIX, Linux hay MacOS, hãy thử chạy thử chương trình dig để xem nó có thể làm gì. Bạn có thể học được nhiều về DNS từ việc dùng nó. (Chương trình dig cũng sẵn sàng cho Windows, nhưng bạn có thể phải tự cài đặt nó.).

Mặc dù mục đích của nó rất đơn giản, nhưng rõ ràng DNS là một hệ thống phân tán lớn và phức tạp bao gồm hàng triệu máy chủ tên làm việc cùng nhau. Nó tạo thành một liên kết chính giữa các tên miền có thể đọc được của con người và địa chỉ IP của máy. Nó bao gồm sao chép và bộ nhớ đệm để hiệu suất và độ tin cậy và được thiết kế rất mạnh mẽ.

Một số ứng dụng cần sử dụng tên linh hoạt hơn, ví dụ như đặt tên cho nội dung và xác định địa chỉ IP của máy chủ gần đó có nội dung đó. Điều này phù hợp với mô hình tìm kiếm và tải phim. Nội dung của phim mới là quan trọng, không phải máy tính có bản sao của phim, do đó, tất cả những gì cần là địa chỉ IP của máy tính gần đó có bản sao của phim. Mạng phân phối nội dung là một cách để lập bản đồ này. Chúng ta sẽ mô tả cách chúng xây dựng trên DNS trong chương này, Mục 7.5.

# 7.1.7 Quyền riêng tư DNS

Trong lịch sử, các truy vấn và phản hồi DNS không được mã hoá. Kết quả là, bất kỳ thiết bị hoặc thiết bị nghe trộm nào khác trên mạng (ví dụ: thiết bị khác, quản trị viên hệ thống, mạng café) đều có thể quan sát lưu lượng truy cập DNS của người dùng và xác định thông tin về người dùng đó. Ví dụ: tra cứu một trang web như uchicago.edu có thể chỉ ra rằng người dùng đang duyệt trang web của Đại học Chicago. Mặc dù thông tin đó có vẻ vô hại, nhưng tra cứu DNS với các trang web như webmd.com có thể chỉ ra rằng người dùng đang thực hiện nghiên cứu y tế. Sự kết hợp của tra cứu kết hợp với thông tin khác thậm chí có thể tiết lộ thông tin cụ thể hơn, thậm chí có thể là trang web chính xác mà người dùng đang truy cập.

Các vấn đề quyền riêng tư liên quan đến truy vấn DNS đã trở nên gây tranh cãi hơn khi xem xét các ứng dụng mới nổi, chẳng hạn như Internet of Things (IoT) và smart home. Ví dụ: các truy vấn DNS mà một thiết bị gặp vấn đề có thể tiết lộ thông tin về loại thiết bị mà người dùng có trong nhà thông minh của họ và mức độ tương tác của họ với các thiết bị đó. Ví dụ: các truy vấn DNS mà một máy ảnh hoặc màn hình ngủ được kết nối Internet có thể xác định duy nhất thiết bị (A

Một số phát triển gần đây sẵn sàng định hình lại hoàn toàn DNS. Đầu tiên là phong trào mã hoá các truy vấn và phản hồi DNS. Nhiều tổ chức khác nhau, bao gồm Cloudflare, Google và các tổ chức khác hiện đang cung cấp cho người dùng cơ hội chỉ đạo lưu lượng DNS của họ đến các bộ giải quyết đệ quy cục bộ của riêng họ, và cung cấp hỗ trợ cho vận chuyển được mã hoá (ví dụ: TLS, HTTPS) giữa bộ giải quyết mẩu DNS và bộ giải quyết cục bộ của họ

Nếu tất cả các truy vấn và phản hồi DNS được trao đổi với các nhà cung cấp đám mây thông qua việc vận chuyển được mã hóa theo mặc định, thì những tác động đối với kiến trúc Internet trong tương lai có thể cực kỳ quan trọng. Cụ thể, các nhà cung cấp dịch vụ Internet sẽ không còn khả năng quan sát các truy vấn DNS từ mạng nhà của thuê bao, vốn trước đây là một trong những cách chính mà các ISP theo dõi các mạng này để phòng chống nhiễm trùng và phần mềm độc hại (Antonakakis et al., 2010

Cuối cùng, có hai vấn đề hơi trực giao đang diễn ra. Đầu tiên là sự dịch chuyển DNS sang phương thức vận chuyển được mã hoá, điều mà hầu hết mọi người đều đồng ý là một thay đổi tích cực (ban đầu có những lo ngại về hiệu suất, mà hầu hết đã được giải quyết).

Ngay cả DoT và DoH cũng không giải quyết hoàn toàn tất cả các mối quan tâm về quyền riêng tư liên quan đến DNS, bởi vì toán tử của bộ giải quyết cục bộ vẫn phải được tin tưởng với thông tin nhạy cảm: cụ thể là các truy vấn DNS và địa chỉ IP của khách hàng đã đưa ra các truy vấn đó. Các cải tiến gần đây khác đối với DNS và DoH đã được đề xuất, bao gồm DNS oblivious (Schmitt et al., 2019) và DoH oblivious (Kinnear et

![](images/d3e2f3a921897d62bbcd1d1bfd7cce23cfe22f4372fbe09294d51d8151684e70.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Client"] --> B["Trình phân giải sơ khai"]
B --> C["Trình phân giải lặn"]
C --> D["Máy chủ có thẩm quyền ODNS (Chicago)"]
D -->|Xem địa chỉ IP của mẩu, nhưng không truy vấn.| C
D - - >|Có thể giải mã truy vấn nhưng không biết địa chỉ IP giải quyết stub.| E ["Out"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

Hình 7-8. DNS đáng quên.

Hầu hết các triển khai này vẫn còn non trẻ, dưới hình thức các nguyên mẫu ban đầu và các tiêu chuẩn dự thảo đang được thảo luận trong nhóm làm việc về quyền riêng tư DNS tại IETF.

# 7.1.8 Tranh chấp tên

Khi Internet ngày càng mang tính thương mại và quốc tế, nó cũng trở nên gây tranh cãi, đặc biệt là trong các vấn đề liên quan đến đặt tên. Cuộc tranh cãi này bao gồm cả ICANN. Ví dụ, việc tạo ra tên miền xxx đã mất vài năm và các vụ kiện tụng cũng phải giải quyết. Liệu việc tự ý đặt nội dung người lớn vào tên miền riêng của mình là tốt hay xấu? ( Một số người không muốn nội dung người lớn xuất hiện trên Internet, trong khi những người khác lại muốn đặt tất cả vào một tên miền để bộ lọc bảo mẫu có thể dễ dàng tìm thấy và chặn trẻ em ). Một số tên miền có thể tự tổ chức, trong khi những tên miền khác có những hạn chế về việc ai có thể có tên, như đã được đề cập trong Hình 7-8. Nhưng những hạn chế nào là phù hợp? Lấy tên miền chuyên nghiệp làm ví dụ. Nó dành cho những chuyên gia có trình độ. Nhưng chính xác thì ai mới là chuyên gia? Các bác sĩ và luật sư rõ ràng là những chuyên gia. Nhưng còn nhiếp ảnh gia, giáo viên piano, ảo thuật gia, thợ sửa ống nước, thợ cắt tóc, người diệt côn trùng, thợ xăm hình, lính đánh thuê và gái mại dâm tự do thì sao? Những nghề này có đủ điều kiện không? Theo ai?

There is also money in names. Tuvalu (a tiny island country midway between Hawaii and Australia) sold a lease on its tv domain for \$50 million, all because the country code is well-suited to advertising television sites. Virtually every common (English) word has been taken in the com domain, along with the most common misspellings. Try household articles, animals, plants, body parts, etc. The practice of registering a domain only to turn around and sell it off to an interested party at a much higher price even has a name. It is called cybersquatting. Many companies that were slow off the mark when the Internet era began found their obvious domain names already taken when they tried to acquire them. In general, as long as no trademarks are being violated and no fraud is involved, it is first-come, first-served with names. Nevertheless, policies to resolve naming disputes are still being refined.

# 7.2 THƯ ĐIỆN TỬ

Thư điện tử, hay còn gọi là thư điện tử, đã xuất hiện từ hơn bốn thập kỷ nay. Nhanh hơn và rẻ hơn thư giấy, thư điện tử đã trở thành một ứng dụng phổ biến kể từ những ngày đầu của Internet. Trước năm 1990, nó được sử dụng chủ yếu trong giới học thuật. Trong suốt thập niên 1990, nó được công chúng biết đến và phát triển theo cấp số nhân, đến mức số lượng thư điện tử được gửi mỗi ngày hiện nay nhiều hơn rất nhiều so với số lượng thư bằng thư giấy. Các hình thức truyền thông khác, chẳng hạn như tin nhắn nhanh và gọi thoại qua IP đã được sử dụng rộng rãi trong thập kỷ qua, nhưng thư điện tử vẫn là con ngựa thồ của truyền thông Internet. Nó được sử dụng rộng rãi trong ngành công nghiệp để liên lạc trong công ty, cho phép các nhân viên trên toàn thế giới hợp tác trong các dự án phức tạp. Thật không may, cũng giống như thư giấy, phần lớn thư điện tử-khoảng 9 trên 10 thư-là thư rác. Mặc dù các hệ thống thư điện tử có thể loại bỏ phần lớn chúng, nhưng vẫn có nhiều nghiên cứu về chúng, ví dụ, xem Dan et al. (2019) và Zhang et al. (2019).

Email, cũng như hầu hết các hình thức giao tiếp khác, đã phát triển các quy ước và phong cách riêng của nó. Nó rất tự nhiên và ít được sử dụng. Những người chưa bao giờ mơ đến việc gọi điện hay thậm chí viết thư cho một Người Rất Quan trọng sẽ không ngần ngại gửi một email lộn xộn cho anh ta hoặc cô ta. Bằng cách loại bỏ hầu hết các tín hiệu liên quan đến cấp bậc, tuổi tác và giới tính, các cuộc tranh luận email thường tập trung vào nội dung chứ không phải địa vị. Với email, một ý tưởng tuyệt vời từ một sinh viên mùa hè có thể có tác động nhiều hơn so với một ý tưởng ngớ ngẩn từ một phó chủ tịch điều hành.

Email chứa đầy biệt ngữ như BTW (By The Way), ROTFL (Rolling On The Floor Laughing) và IMHO (In My Humble Opinion).

Các giao thức email cũng phát triển trong quá trình sử dụng. Hệ thống email đầu tiên chỉ bao gồm các giao thức truyền tải tập tin, với quy ước dòng đầu tiên của mỗi tin nhắn (tức là tập tin) chứa địa chỉ người nhận. Theo thời gian, email chuyển hướng khỏi truyền tải tập tin và nhiều tính năng được thêm vào, như khả năng gửi một tin nhắn đến danh sách người nhận. Khả năng đa phương tiện trở nên quan trọng trong những năm 1990 để gửi tin nhắn bằng hình ảnh và các tài liệu phi văn bản khác. Các chương trình đọc email cũng trở nên phức tạp hơn nhiều, chuyển từ giao diện văn bản sang giao diện đồ họa và thêm khả năng truy cập thư từ máy tính xách tay bất cứ nơi nào. Cuối cùng, với sự phổ biến của thư rác, các hệ thống email giờ đây chú ý đến việc tìm kiếm và xóa các email không mong muốn.

Trong phần mô tả email, chúng tôi sẽ tập trung vào cách di chuyển thư giữa người dùng thay vì giao diện và cảm nhận của chương trình đọc thư. Tuy nhiên, sau khi mô tả kiến trúc tổng thể, chúng tôi sẽ bắt đầu với phần người dùng đối diện của hệ thống email, vì nó quen thuộc với hầu hết người đọc.

# 7.2.1 Kiến trúc và dịch vụ

Trong phần này, chúng tôi sẽ giới thiệu khái quát cách tổ chức hệ thống email và những gì chúng có thể làm. Kiến trúc của hệ thống email được trình bày trong Hình 7-9. Nó bao gồm hai loại hệ thống con: đại lý người dùng, cho phép mọi người đọc và gửi email, và đại lý truyền tin nhắn, di chuyển tin nhắn từ nguồn đến đích. Chúng tôi cũng sẽ đề cập đến các đại lý truyền tin nhắn một cách không chính thức như các máy chủ thư.

![](images/ab8694c69a3e3cd1ed0d712eae163fd50001b8f6b33953e6952324f7a0a91911.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Tác nhân người dùng người gửi"] --> B["Tác nhân chuyển tin nhắn"]
B --> C["SMTP"]
C --> D["Tác nhân chuyển tin nhắn"]
D --> E["Tác nhân người dùng nhận"]
F["Hộp thư"] --> C
G["1: Gửi thư"] --> B
H["2: Chuyển tin nhắn"] --> C
I["3: Giao hàng cuối cùng"] --> D
```
</details>

Hình 7-9. Kiến trúc của hệ thống email.

Tác nhân người dùng là một chương trình cung cấp giao diện đồ hoạ, hoặc đôi khi là giao diện dựa trên văn bản và lệnh cho phép người dùng tương tác với hệ thống email. Nó bao gồm một phương tiện để soạn thư và trả lời thư, hiển thị thư đến và sắp xếp thư bằng cách sắp xếp, tìm kiếm và loại bỏ chúng. Hành động gửi thư mới vào hệ thống thư được gọi là gửi thư.

Một số xử lý của người dùng có thể được thực hiện tự động, dự đoán những gì người dùng muốn. Ví dụ: thư đến có thể được lọc để trích xuất hoặc bỏ qua các tin nhắn có khả năng là spam. Một số đại lý người dùng bao gồm các tính năng nâng cao, chẳng hạn như sắp xếp các phản hồi email tự động ("Tôi đang có một kỳ nghỉ tuyệt vời và sẽ mất một thời gian trước khi tôi trả lời bạn.") Một đại lý người dùng chạy trên cùng một máy tính mà người dùng đọc thư của mình. Nó chỉ là một chương trình khác và chỉ có thể được chạy một vài lần.

Các tác nhân truyền tin nhắn thường là các tiến trình hệ thống. Chúng chạy ngầm trên các máy chủ thư và luôn sẵn sàng. Công việc của chúng là tự động chuyển thư qua hệ thống từ người khởi tạo đến người nhận bằng SMTP (Giao thức truyền thư đơn giản) được đề cập ở Mục 7.2.4. Đây là bước truyền tin nhắn.

SMTP ban đầu được chỉ định là RFC 821 và được sửa đổi thành RFC 5321 hiện tại. Nó gửi thư qua các kết nối và báo cáo lại trạng thái giao hàng và bất kỳ lỗi nào. Nhiều ứng dụng tồn tại trong đó xác nhận giao hàng là quan trọng và thậm chí có thể có ý nghĩa pháp lý ("Vâng, Thưa Quý Tòa, hệ thống email của tôi không đáng tin cậy lắm, vì vậy tôi đoán trát hầu tòa điện tử đã bị mất ở đâu đó").

Các đại lý truyền tin nhắn cũng triển khai danh sách gửi thư, trong đó một bản sao giống hệt nhau của một tin nhắn được gửi đến tất cả mọi người trong danh sách địa chỉ email.Các tính năng nâng cao bổ sung là bản sao carbon, bản sao carbon mù, email ưu tiên cao, email bí mật (được mã hoá ), người nhận thay thế nếu người nhận chính hiện không có sẵn và khả năng cho các trợ lý đọc và trả lời email của sếp của họ.

Liên kết đại lý người dùng và đại lý truyền tin nhắn là khái niệm về hộp thư và một định dạng chuẩn cho thư điện tử. Hộp thư lưu trữ thư điện tử nhận cho người dùng. Chúng được duy trì bởi máy phục vụ thư. Đại lý người dùng chỉ hiển thị cho người dùng xem nội dung của hộp thư. Để làm thế, đại lý người dùng gửi lệnh cho máy phục vụ thư để thao tác hộp thư, kiểm tra nội dung, xoá thư, v. v. Việc lấy thư là việc gửi thư cuối cùng (bước 3) trong Hình 7-9. Với kiến trúc này, một người dùng có thể dùng đại lý người dùng khác nhau trên nhiều máy tính để truy cập một hộp thư.

Thư được gửi giữa các đại lý truyền tin nhắn ở định dạng chuẩn. Định dạng ban đầu, RFC 822, đã được sửa đổi thành RFC 5322 hiện tại và mở rộng với hỗ trợ cho nội dung đa phương tiện và văn bản quốc tế. Đề án này được gọi là MIME. Mặc dù mọi người vẫn gọi email Internet là RFC 822.

Ý tưởng chủ chốt ở định dạng tin nhắn là sự khác biệt rõ ràng giữa phong bì và nội dung bên trong. Phong bì gói gọn tin nhắn. Hơn nữa, nó chứa tất cả thông tin cần thiết để vận chuyển tin nhắn, chẳng hạn như địa chỉ đích, mức độ ưu tiên và mức độ an ninh, tất cả đều khác với bản thân tin nhắn. Các đại lý vận chuyển tin nhắn sử dụng phong bì để định tuyến, giống như bưu điện.

Thông điệp bên trong phong bì gồm hai phần riêng biệt: phần đầu và thân. Phần đầu chứa thông tin điều khiển cho các đại lý người dùng. Thân

Phong bì và thông điệp được minh họa trong Hình 7-10.

![](images/aa33af8ce331bcda7f09647cbc772f870c023fc8bacbf8d589af521a23e8a0c5.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Ông. Daniel Dumkopf
18 Ngõ Liễu
White Plains, NY 10604
United Gizmo
180 Đường Chính
Boston, MA 02120
Tháng 2. Ngày 14 năm 2020
Tiêu đề: Hóa đơn 1081
Thưa ông Dumkopf,
Máy tính của chúng tôi ghi lại
chứng tỏ rằng bạn vẫn còn
chưa thanh toán hóa đơn trên
of $0.00. Please send us a
check for $0.00 promptly.
Trân trọng thật đấy
United Gizmo
(a)
Phong bì
Tên: Ông Daniel Dumkopf
Đường: 18 Ngõ Liễu
Thành Phố: Đồng Bằng Trắng
Bang: NY
Mã zip: 10604
Ưu tiên: Khẩn cấp
Mã hóa: Không có
Tiêu đề
Từ: United Gizmo
Địa chỉ: 180 Main St.
Địa điểm: Boston, MA 02120
Ngày: 14/02/2020
Tiêu đề: Hóa đơn 1081
Thân
Thưa ông Dumkopf,
Máy tính của chúng tôi ghi lại
chứng tỏ rằng bạn vẫn còn
chưa thanh toán hóa đơn trên
of $0.00. Please send us a
check for $0.00 promptly.
Trân trọng thật đấy
United Gizmo
(b)
Phong bì
Tin nhắn
</details>

Hình 7-10. Phong bì và thư. (a) Thư giấy. (b) Thư điện tử.

Chúng ta sẽ xem xét chi tiết hơn các phần của kiến trúc này bằng cách xem xét các bước liên quan đến việc gửi email từ người dùng này sang người dùng khác. Hành trình này bắt đầu với đại lý người dùng.

# 7.2.2 Tác nhân người dùng

Đại lý người dùng là một chương trình (đôi khi còn được gọi là trình đọc email) chấp nhận nhiều lệnh để soạn, nhận và trả lời thư cũng như thao tác với các hộp thư. Có rất nhiều đại lý người dùng phổ biến, bao gồm Google Gmail, Microsoft Outlook, Mozilla Thunderbird và Apple Mail. Chúng có thể khác nhau rất nhiều về hình thức. Hầu hết các đại lý người dùng đều có giao diện đồ họa theo trình đơn hoặc biểu tượng, yêu cầu chuột hoặc giao diện cảm ứng trên các thiết bị di động nhỏ hơn. Các đại lý người dùng cũ hơn như Elm, mh

Các yếu tố điển hình của giao diện người dùng đại diện được hiển thị trong Hình 7-11. Trình đọc thư của bạn có thể hào nhoáng hơn nhiều, nhưng có lẽ có chức năng tương đương. Khi một đại diện người dùng được khởi chạy, nó thường sẽ trình bày một bản tóm tắt các thư trong hộp thư của người dùng. Thường thì bản tóm tắt sẽ có một dòng cho mỗi thư theo một số thứ tự sắp xếp. Nó làm nổi bật các trường chính của thư được trích xuất từ bao thư hoặc tiêu đề thư.

![](images/8378de7d6bde7a4d3fbf60c50a4afd6bc6cad1feef26c820c443508e820b94fa.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Thư mục Thư"] --> B["Tất cả các mục"]
A --> C["Hộp thư đến"]
A --> D["Mạng"]
A --> E["Du lịch"]
A --> F["Thư Rác"]
G["Tìm kiếm"] --> H["Tìm kiếm hộp thư"]
H --> I["A.Student"]
Tôi - > J ["Giáo sư thân mến, tôi vừa hoàn thành chương trình đại học xuất sắc tại một trường đại học tuyệt vời. Tôi sẽ đến thăm ông / bà..."]
I --> K["Tóm tắt tin nhắn"]
L["Từ"] --> M["Chủ đề"] --> N["Đã nhận"]
O["trudy"] --> P["Không phải tất cả Trudy đều khó chịu"] --> Q["Hôm nay"]
R["Andy"] --> S["Tài liệu về quyền riêng tư RFID"] --> T["Hôm nay"]
U["djw"] --> V["Bạn đã thấy cái này chưa?"] --> W["Ngày 4 tháng 3"]
X ("Amy N. Wong"] - - > Y ("Đề nghị cung cấp thông tin"] - - > Z ("Mar 3"]
AA["guido"] --> AB["Re: Chấp nhận giấy"] --> AC["Mar 3"]
AD["lazowska"] --> AE["Thêm thông tin về điều đó"] --> AF["Ngày 2 tháng 3"]
AG["Olivia"] --> AH["Tôi có một ý tưởng"] --> AI["Ngày 2 tháng 3"]
AJ["..."] --> AK["..."]
AL["A. Sinh viên"] --> AM["Học cao học?"] --> AN["Ngày 1 tháng 3"]
AO["Message"] --> AP["..."]
```
</details>

Hình 7-11. Các thành phần điển hình của giao diện tác nhân người dùng.

Bảy dòng tóm tắt được hiển thị trong ví dụ của Hình 7-11. Các dòng sử dụng các trường Từ, Chủ đề và Nhận được theo thứ tự đó để hiển thị ai đã gửi tin nhắn, nội dung của tin nhắn là gì và khi nào tin nhắn được nhận. Tất cả thông tin được định dạng theo cách thân thiện với người dùng hơn là hiển thị nội dung theo nghĩa đen của các trường tin nhắn, nhưng nó dựa trên các trường tin nhắn. Do đó, những người không bao gồm trường Chủ đề thường phát hiện ra rằng phản hồi email của họ có xu hướng không được ưu tiên cao

Có thể có nhiều trường hoặc chỉ dẫn khác. Các biểu tượng bên cạnh các chủ đề tin nhắn trong Hình 7-11 có thể chỉ ra, ví dụ, thư chưa đọc (phong bì), tài liệu đính kèm (bằng kẹp giấy) và thư quan trọng, ít nhất là theo đánh giá của người gửi (cử chỉ).

Cũng có thể sắp xếp nhiều đơn hàng. Thông thường nhất là sắp xếp các thư dựa vào thời gian nhận được, gần đây nhất là lần đầu tiên, với một số dấu hiệu cho biết thư mới hay đã được đọc. Các trường trong bản tóm tắt và thứ tự sắp xếp có thể được người dùng tùy chỉnh theo sở thích của họ.

Người dùng đại lý cũng phải có khả năng hiển thị tin nhắn đến khi cần thiết để mọi người có thể đọc email của họ.Thường một xem trước ngắn của một tin nhắn được cung cấp, như trong

Hình 7-11, để giúp người dùng quyết định khi nào đọc thêm và khi nào nhấn nút SPAM. Các bản xem trước có thể sử dụng các biểu tượng nhỏ hoặc hình ảnh để mô tả nội dung của thông báo. Xử lý trình bày khác bao gồm định dạng lại thông báo để phù hợp với màn hình và dịch hoặc chuyển đổi nội dung sang định dạng thuận tiện hơn (ví dụ: số hoá lời nói thành văn bản được nhận ra).

Sau khi đọc một thư, người dùng có thể quyết định làm gì với nó. Việc này được gọi là sắp xếp thư. Tùy chọn bao gồm việc xoá thư, gửi trả lời, chuyển tiếp thư cho người dùng khác, và giữ thư để tham chiếu sau. Phần lớn bộ quản lý người dùng có thể quản lý một hộp thư cho thư đến, với nhiều thư mục đã lưu. Các thư mục cho phép người dùng lưu thư theo người gửi, chủ đề, hay hạng mục khác.

Người dùng cũng có thể tự động làm hồ sơ, thậm chí trước khi người dùng đọc tin nhắn. Một ví dụ phổ biến là các trường và nội dung của tin nhắn được kiểm tra và sử dụng cùng với phản hồi của người dùng về các tin nhắn trước đó để xác định liệu tin nhắn đó có phải là tin rác hay không. Nhiều ISP và công ty chạy phần mềm gắn nhãn thư là quan trọng hoặc tin rác để người dùng có thể gửi nó vào hộp thư tương ứng. ISP và công ty có lợi thế là nhiều người dùng có thể thấy thư và có danh sách những kẻ gửi thư rác đã biết. Nếu hàng trăm người dùng vừa nhận được tin nhắn tương tự, có lẽ đó là tin rác, dù đó có thể là tin nhắn từ CEO gửi đến tất cả nhân viên. Bằng cách sắp xếp thư đến là " có lẽ hợp pháp " và " có lẽ là tin rác ", người dùng có thể tiết kiệm cho người dùng một lượng công việc kha khá để phân loại những thứ tốt và không tốt.

Và thư rác phổ biến nhất là gì? Nó được tạo ra bởi một tập hợp các máy tính bị xâm nhập được gọi là botnet và nội dung của nó phụ thuộc vào nơi bạn sống. Bằng cấp giả rất phổ biến ở châu Á, và thuốc giá rẻ và các sản phẩm không đáng tin cậy khác rất phổ biến ở các tài khoản ngân hàng không có chủ của Mỹ ở Nigeria vẫn còn rất nhiều. Thuốc để mở rộng các bộ phận cơ thể khác nhau rất phổ biến ở khắp mọi nơi.

Người dùng có thể xây dựng các quy tắc gửi khác. Mỗi quy tắc chỉ định điều kiện và hành động. Ví dụ, quy tắc có thể nói rằng bất kỳ thư nào nhận được từ sếp sẽ được chuyển vào một thư mục để đọc ngay, còn thư nào từ danh sách gửi thư nào sẽ được chuyển vào thư mục khác để đọc sau. Một số thư mục được hiển thị trong Hình 7-11. Các thư mục quan trọng nhất là Inbox (Hộp thư đến) cho thư đến chưa được gửi đi nơi khác, và Junk Mail (Thư rác) cho thư bị cho là thư rác.

# 7.2.3 Định dạng tin nhắn

Bây giờ chúng ta chuyển từ giao diện người dùng sang định dạng của các thư điện tử. Thư do đại lý người dùng gửi phải được đặt trong một định dạng chuẩn để các đại lý truyền thư xử lý. Trước tiên chúng ta sẽ xem thư ASCII cơ bản dùng RFC 5322, là bản sửa đổi mới nhất của định dạng thư Internet gốc như đã mô tả trong RFC 822 và nhiều bản cập nhật của nó. Sau đó, chúng ta sẽ xem phần mở rộng đa phương tiện sang định dạng cơ bản.

# RFC 5322—Định dạng tin nhắn Internet

Tin nhắn bao gồm một bao thư nguyên thuỷ (mô tả như là một phần của SMTP trong RFC 5321), một số trường đầu trang, một dòng trắng, và rồi thân thư. Mỗi trường đầu trang (theo logic) bao gồm một dòng văn bản ASCII duy nhất chứa tên trường, dấu hai chấm, và, với hầu hết trường, một giá trị. RFC 822 nguyên thuỷ được thiết kế cách đây nhiều thập niên và không phân biệt rõ ràng trường bao thư với trường đầu trang. Mặc dù nó đã được sửa đổi thành RFC 5322, không thể làm lại hoàn toàn do được dùng rộng rãi. Trong cách dùng thông thường, tác vụ người dùng xây dựng một tin nhắn và chuyển nó cho tác vụ truyền tin, rồi tác vụ này dùng một số trường đầu trang để xây dựng bao thư thật, một sự pha trộn thư và bao thư hơi lỗi thời.

Các trường tiêu đề chính liên quan đến việc vận chuyển thư được liệt kê trong Hình 7-12. Trường To: ( Tới) cho địa chỉ thư điện tử của người nhận chính. Cũng cho phép có nhiều người nhận. Trường To: cho địa chỉ thư điện tử của người nhận chính.

/$Cc$
/
: cho biết địa chỉ của người nhận thứ cấp. Về mặt truyền phát, không có sự phân biệt giữa người nhận chính và người nhận thứ cấp. Đó là sự khác biệt hoàn toàn về tâm lý, có thể quan trọng với những người liên quan nhưng không quan trọng với hệ thống thư tín. Thuật ngữ " người nhận thứ cấp " (" primary ") có thể là một sự khác biệt về tâm lý, nhưng nó không quan trọng với hệ thống thư tín.

/$Cc$
/
: (Bản sao carbon) có một chút lỗi thời, vì máy tính không sử dụng giấy than, nhưng nó được thiết lập tốt. Trường Bcc: (Blind carbon copy) giống như

/$Cc$
/
: trường, trừ khi dòng này bị xoá khỏi mọi bản sao được gửi cho người nhận chính và thứ cấp. Tính năng này cho phép mọi người gửi bản sao cho bên thứ ba mà không cho người nhận chính và thứ cấp biết.

<table><tr><td>Header</td><td>Meaning</td></tr><tr><td>To:</td><td>Email address(es) of primary recipient(s)</td></tr><tr><td>Cc:</td><td>Email address(es) of secondary recipient(s)</td></tr><tr><td>Bcc:</td><td>Email address(es) for blind carbon copies</td></tr><tr><td>From:</td><td>Person or people who created the message</td></tr><tr><td>Sender:</td><td>Email address of the actual sender</td></tr><tr><td>Received:</td><td>Line added by each transfer agent along the route</td></tr><tr><td>Return-Path:</td><td>Can be used to identify a path back to the sender</td></tr></table>

Hình 7-12. Các trường phần đầu RFC 5322 liên quan đến vận chuyển tin nhắn.

Hai trường tiếp theo, From: ( Từ: ), và Sender: ( Người gửi: ), cho biết ai đã viết và thực sự gửi tin nhắn. Hai trường này không nhất thiết phải giống nhau. Ví dụ: một giám đốc điều hành có thể viết một tin nhắn, nhưng trợ lý của cô ta có thể là người thực sự gửi nó. Trong trường hợp này, giám đốc điều hành sẽ được liệt kê trong trường From: và trợ lý trong trường Sender:. Trường From: là bắt buộc, nhưng trường Sender: có thể bị bỏ qua nếu nó giống với trường From:. Các trường này là cần thiết trong trường hợp tin nhắn không thể gửi đi và phải được trả lại cho người gửi.

Một dòng chứa " Received " (Đã nhận) được thêm vào bởi mỗi tác nhân truyền tin trong suốt quá trình. Dòng chứa thông tin nhận diện tác nhân, ngày giờ nhận tin, và thông tin khác có thể dùng để gỡ lỗi hệ thống định tuyến.

Trường Return-Path: được thêm vào bởi tác nhân truyền tin nhắn cuối cùng, và được dùng để chỉ ra cách trả về cho người gửi. Về lý thuyết, thông tin này có thể được thu thập từ mọi tiêu đề Received: ( trừ tên hộp thư của người gửi) nhưng nó hiếm khi được điền như thế và thường chỉ chứa địa chỉ của người gửi.

Ngoài các trường của Fig. 7-12, các tin nhắn RFC 5322 cũng có thể chứa nhiều trường tiêu đề được sử dụng bởi các đại lý người dùng hoặc người nhận con người. Những trường phổ biến nhất được liệt kê trong Fig. 7-13. Hầu hết các trường này đều tự giải thích, vì vậy chúng tôi sẽ không đi vào chi tiết tất cả chúng.

<table><tr><td>Header</td><td>Meaning</td></tr><tr><td>Date:</td><td>The date and time the message was sent</td></tr><tr><td>Reply-To:</td><td>Email address to which replies should be sent</td></tr><tr><td>Message-Id:</td><td>Unique number for referencing this message later</td></tr><tr><td>In-Reply-To:</td><td>Message-Id of the message to which this is a reply</td></tr><tr><td>References:</td><td>Other relevant Message-Ids</td></tr><tr><td>Keywords:</td><td>User-chosen keywords</td></tr><tr><td>Subject:</td><td>Short summary of the message for the one-line display</td></tr></table>

Hình 7-13. Một số trường được dùng trong phần đầu thư RFC 5322.

Trường " Trả lời đến: " đôi khi được sử dụng khi cả người soạn tin nhắn lẫn người gửi tin nhắn đều không muốn xem phản hồi. Ví dụ: một giám đốc marketing có thể viết một email nói với khách hàng về một sản phẩm mới. Thông điệp được gửi bởi một trợ lý, nhưng trường " Trả lời đến: " sẽ liệt kê người đứng đầu bộ phận bán hàng, người có thể trả lời câu hỏi và nhận đơn đặt hàng. Trường này cũng hữu ích khi người gửi có hai tài khoản email và muốn trả lời đến tài khoản còn lại.

Message-Id: là một số được tạo tự động được sử dụng để liên kết các tin nhắn với nhau (ví dụ: khi được sử dụng trong trường In-Reply-To:) và để ngăn chặn việc gửi trùng lặp.

Tài liệu RFC 5322 nói rõ rằng người dùng được phép phát minh ra các tiêu đề tùy chọn cho việc sử dụng riêng tư của họ. Theo quy ước kể từ RFC 822, các tiêu đề này bắt đầu bằng chuỗi

/$X-$
/
. Đảm bảo rằng không có tiêu đề nào trong tương lai sẽ sử dụng tên bắt đầu bằng

/$X-$
/
Đôi khi những sinh viên đại học khôn ngoan tạo ra những lĩnh vực như

/$X$
/
-Trái cây trong ngày: hoặc

/$X$
/
-Bệnh-trong-tuần:, là hợp pháp, mặc dù không phải lúc nào cũng sáng tỏ.

Phần nội dung tin nhắn sẽ xuất hiện sau phần tiêu đề. Người dùng có thể đặt bất cứ nội dung nào họ muốn. Một số người kết thúc tin nhắn của mình bằng chữ ký tỉ mỉ, bao gồm trích dẫn từ các cơ quan chức năng lớn và nhỏ, tuyên bố chính trị và từ chối.

(Ví dụ, Tập đoàn XYZ không chịu trách nhiệm về ý kiến của tôi; trên thực tế, họ thậm chí không thể hiểu được chúng).

# MIME—Phần mở rộng thư Internet đa năng

Trong những ngày đầu của ARPANET, email chỉ bao gồm các tin nhắn văn bản được viết bằng tiếng Anh và thể hiện bằng ASCII. Đối với môi trường này, định dạng RFC 822 ban đầu đã hoàn thành công việc: chỉ định các tiêu đề nhưng để lại toàn bộ nội dung cho người dùng.Trong những năm 1990, việc sử dụng Internet trên toàn thế giới và nhu cầu gửi nội dung phong phú hơn qua hệ thống thư có nghĩa là cách tiếp cận này không còn phù hợp.Các vấn đề bao gồm gửi và nhận tin nhắn bằng các ngôn ngữ có dấu phụ (ví dụ: tiếng Pháp và tiếng Đức), bảng chữ cái không phải tiếng Latinh (ví dụ: tiếng Do Thái và tiếng Nga) hoặc không có bảng chữ cái (ví dụ: tiếng Trung và tiếng Nhật), cũng như gửi tin nhắn không chứa văn bản (ví dụ: âm thanh, hình ảnh hoặc tài liệu và chương trình nhị phân).

Giải pháp là sự phát triển của MIME (Multipurpose Internet Mail Extensions). nó được sử dụng rộng rãi cho các tin nhắn thư được gửi qua Internet, cũng như để mô tả nội dung cho các ứng dụng khác như duyệt Web.MIME được mô tả trong RFC 2045, và những người theo sau nó cũng như RFC 4288 và 4289.

Ý tưởng cơ bản của MIME là tiếp tục sử dụng định dạng RFC 822 nhưng thêm cấu trúc vào thân thư và xác định các quy tắc mã hoá cho việc truyền các tin nhắn không phải ASCII. Không chệch khỏi RFC 822 cho phép các tin nhắn MIME được gửi bằng các đại lý và giao thức truyền thư hiện có (dựa trên RFC 821 sau đó và RFC 5321 hiện tại).

MIME định nghĩa năm tiêu đề thư mới, như trong Hình 7-14. Tiêu đề đầu tiên chỉ nói với tác vụ người dùng nhận thư rằng nó đang xử lý thư MIME, và nó dùng phiên bản MIME nào. Bất kỳ thư nào không chứa tiêu đề phiên bản MIME: được giả định là thư văn bản thuần tuý tiếng Anh (hoặc ít nhất một thư chỉ dùng ký tự ASCII) và được xử lý như vậy.

<table><tr><td>Header</td><td>Meaning</td></tr><tr><td>MIME-Version:</td><td>Identifies the MIME version</td></tr><tr><td>Content-Description:</td><td>Human-readable string telling what is in the message</td></tr><tr><td>Content-Id:</td><td>Unique identifier</td></tr><tr><td>Content-Transfer-Encoding:</td><td>How the body is wrapped for transmission</td></tr><tr><td>Content-Type:</td><td>Type and format of the content</td></tr></table>

Hình 7-14. Tiêu đề tin nhắn được thêm bởi MIME.

Phần đầu Mô tả Nội dung: là chuỗi ASCII ghi rõ nội dung trong thư. Phần đầu này cần thiết để người nhận biết nó có đáng giải mã và đọc thư không. Nếu chuỗi này ghi  Ảnh con chuột của Aron  và phần đầu  Ảnh  ghi rõ nội dung của thư , thì có thể dùng nó để đọc thư.

người nhận được tin nhắn không phải là một fan hâm mộ chuột lang lớn, tin nhắn có thể sẽ bị loại bỏ thay vì giải mã thành một bức ảnh màu có độ phân giải cao.

Phần đầu  Mã số nội dung  nhận diện nội dung. Nó dùng cùng định dạng với phần đầu  Mã số thông điệp  tiêu chuẩn.

Mã hóa truyền nội dung: cho biết cách thân được bọc để truyền qua mạng. Một vấn đề chính tại thời điểm MIME được phát triển là giao thức truyền thư (SMTP) mong đợi thông điệp ASCII trong đó không có dòng vượt quá 1000 ký tự. Ký tự ASCII sử dụng 7 bit trong mỗi byte 8-bit. Dữ liệu nhị phân như chương trình thực thi và hình ảnh sử dụng tất cả 8 bit của mỗi byte, cũng như các bộ ký tự mở rộng. Không có bảo đảm dữ liệu này sẽ được truyền an toàn. Do đó, một số phương pháp mang dữ liệu nhị phân làm cho nó trông giống như một thông điệp thư ASCII thông thường là cần thiết. Phần mở rộng cho SMTP kể từ khi phát triển MIME cho phép truyền dữ liệu nhị phân 8 bit, mặc dù ngay cả ngày nay dữ liệu nhị phân có thể không phải lúc nào cũng đi qua hệ thống thư chính xác nếu không được mã hóa.

MIME cung cấp năm lược đồ mã hóa truyền, cộng với một lối thoát cho các lược đồ mới-chỉ trong trường hợp. Lược đồ đơn giản nhất chỉ là các tin nhắn văn bản ASCII. Các ký tự ASCII sử dụng 7 bit và có thể được thực hiện trực tiếp bằng giao thức email, với điều kiện không dòng nào vượt quá 1000 ký tự.

Lược đồ đơn giản tiếp theo cũng vậy, nhưng dùng ký tự 8-bit, nghĩa là mọi giá trị từ 0 đến 255 đều được phép. Thư dùng bảng mã 8-bit vẫn phải tuân theo chiều dài dòng tối đa tiêu chuẩn.

Sau đó có những thư sử dụng một mã hoá nhị phân thực sự. Đây là những tập tin nhị phân tuỳ ý không chỉ sử dụng tất cả 8 bit mà còn không tuân theo giới hạn dòng 1000 ký tự. Chương trình có thể thực thi nằm trong loại này. Ngày nay, máy chủ thư có thể thoả thuận để gửi dữ liệu trong mã hoá nhị phân (hoặc 8 bit ), trở lại ASCII nếu cả hai đầu không hỗ trợ phần mở rộng.

Bảng mã ASCII của dữ liệu nhị phân được gọi là bảng mã base64. Trong sơ đồ này, nhóm 24 bit được chia ra thành bốn đơn vị 6-bit, mỗi đơn vị được gửi như một ký tự ASCII hợp lệ. Mã hóa là  A  cho 0,  B  cho 1, v. v., theo sau là 26 chữ thường, 10 chữ số, và cuối cùng + và / cho 62 và 63, tương ứng. Dãy == và = chỉ ra nhóm cuối cùng chỉ chứa 8 hay 16 bit, tương ứng. Trả về dấu nhắc và nguồn cấp dòng bị bỏ qua, để có thể tùy ý chèn chúng vào luồng ký tự đã mã hóa để giữ cho dòng đủ ngắn. Văn bản nhị phân tùy ý có thể được gửi một cách an toàn bằng sơ đồ này, mặc dù không hiệu quả. Việc mã hóa này rất phổ biến trước khi các máy phục vụ thư có khả năng nhị phân được triển khai rộng rãi. Nó vẫn còn được thấy thường xuyên.

Tiêu đề cuối cùng được hiển thị trong Hình 7-14 thực sự là thú vị nhất. Nó chỉ định bản chất của thân thư và đã có tác động vượt ra ngoài email. Ví dụ, nội dung tải xuống từ Web được gắn nhãn với các loại MIME để trình duyệt biết cách trình bày nó. Nội dung được gửi qua phương tiện truyền phát trực tuyến và các phương tiện vận chuyển thời gian thực như thoại qua IP cũng vậy.

Ban đầu, bảy kiểu MIME được định nghĩa trong RFC 1521.Mỗi kiểu có một hoặc nhiều kiểu con có sẵn.Mẫu và kiểu con được phân cách bằng dấu gạch chéo, như trong

"Loại nội dung: video/mpeg". Kể từ đó, hơn 2700 kiểu con đã được thêm vào, cùng với hai kiểu mới (font và model ). Các mục bổ sung luôn được thêm vào khi các kiểu nội dung mới được phát triển. Danh sách các kiểu và kiểu con được chỉ định được IANA duy trì trực tuyến tại www.iana.org/assignments/media-types. Các kiểu, cùng với một số ví dụ về các kiểu con thường được sử dụng, được trình bày trong Hình 7-15.

<table><tr><td>Type</td><td>Example subtypes</td><td>Description</td></tr><tr><td>text</td><td>plain, html, xml, css</td><td>Text in various formats</td></tr><tr><td>image</td><td>gif, jpeg, tiff</td><td>Pictures</td></tr><tr><td>audio</td><td>basic, mpeg, mp4</td><td>Sounds</td></tr><tr><td>video</td><td>mpeg, mp4, quicktime</td><td>Movies</td></tr><tr><td>font</td><td>otf, ttf Fonts for typesetting</td><td></td></tr><tr><td>model</td><td>vrml</td><td>3D model</td></tr><tr><td>application</td><td>octet-stream, pdf, javascript, zip</td><td>Data produced by applications</td></tr><tr><td>message</td><td>http, RFC 822</td><td>Encapsulated message</td></tr><tr><td>multipart</td><td>mixed, alternative, parallel, digest</td><td>Combination of multiple types</td></tr></table>

Hình 7-15. Các kiểu nội dung MIME và các kiểu con mẫu.

Các kiểu MIME trong Hình 7-15 nên tự giải thích trừ có lẽ là kiểu cuối cùng. Nó cho phép một tin nhắn có nhiều tệp đính kèm, mỗi tệp có một kiểu MIME khác nhau.

# 7.2.4 Chuyển tin nhắn

Bây giờ chúng tôi đã mô tả các đại lý người dùng và thư, chúng tôi đã sẵn sàng để xem xét các đại lý chuyển tiếp thư từ người khởi tạo đến người nhận. Việc chuyển thư được thực hiện với giao thức SMTP.

Cách đơn giản nhất để di chuyển thư là thiết lập kết nối vận chuyển từ máy nguồn đến máy đích và sau đó chỉ truyền thư. Đây là cách SMTP hoạt động ban đầu. Tuy nhiên, qua nhiều năm, hai cách sử dụng SMTP khác nhau đã được phân biệt. Cách sử dụng đầu tiên là gửi thư, bước 1 trong kiến trúc email của Fig. 7-9. Đây là phương tiện mà các đại lý người dùng gửi thư vào hệ thống thư để gửi. Cách sử dụng thứ hai là truyền thư giữa các đại lý truyền thư (bước 2 trong Fig. 7-9 ). Trình tự này truyền thư từ nơi gửi đến đại lý truyền thư nhận trong một bước. Việc gửi thư cuối cùng được thực hiện với các giao thức khác nhau mà chúng ta sẽ mô tả trong phần tiếp theo.

Trong phần này, chúng tôi sẽ mô tả những điều cơ bản của giao thức SMTP và cơ chế mở rộng của nó. Sau đó chúng tôi sẽ thảo luận cách nó được sử dụng khác nhau cho việc gửi thư và truyền tin nhắn.

# SMTP (Giao thức truyền thư đơn giản) và tiện ích mở rộng

Trong Mạng, thư được phát bằng cách cho máy tính gửi thiết lập kết nối TCP tới cổng 25 của máy tính nhận. Lắng nghe cổng này là máy phục vụ thư nói SMTP (Giao thức truyền thư đơn giản ). Máy phục vụ này chấp nhận kết nối đến, tùy theo một số kiểm tra bảo mật, và chấp nhận thư để phát. Nếu không thể phát thư, báo cáo lỗi chứa phần đầu của thư không thể phát được trả lại cho người gửi.

SMTP là một giao thức ASCII đơn giản. Đây không phải là một nhược điểm mà là một tính năng. Sử dụng văn bản ASCII làm cho giao thức dễ phát triển, kiểm thử, và gỡ lỗi. Chúng có thể được kiểm thử bằng cách gửi các lệnh thủ công, và các bản ghi của các thư dễ đọc. Hầu hết các giao thức Internet cấp ứng dụng hiện nay hoạt động theo cách này (v. d. HTTP).

Chúng ta sẽ đi qua một sự truyền tin nhắn đơn giản giữa các máy phục vụ thư truyền tin. Sau khi thiết lập kết nối TCP đến cổng 25, máy gửi, hoạt động như máy khách, chờ máy nhận, hoạt động như máy phục vụ, nói chuyện trước. Máy phục vụ bắt đầu bằng cách gửi một dòng văn bản cho biết nó đã sẵn sàng nhận thư chưa. Nếu chưa, máy khách nhả kết nối và thử lại sau.

Nếu máy phục vụ sẵn sàng chấp nhận thư, trình khách thông báo thư đến từ ai và sẽ gửi đến ai. Nếu người nhận như thế tồn tại ở đích đến, máy phục vụ cho trình khách quyền gửi thư. Sau đó trình khách gửi thư, và máy phục vụ chấp nhận nó. Không cần tổng kiểm tra vì TCP cung cấp một luồng byte đáng tin. Nếu có thư khác, nó được gửi đi. Khi trao đổi mọi thư theo cả hai hướng, kết nối được phát hành. Một hộp thoại mẫu được hiển thị trong Hình 7-16. Các dòng được trình khách (người gửi) gửi được đánh dấu C:. Các dòng được trình phục vụ (người nhận) gửi được đánh dấu S:.

Lệnh đầu tiên từ máy khách thực sự có nghĩa là HELLO. Trong số các chữ viết tắt bốn ký tự khác nhau cho HELLO, cái này có nhiều ưu điểm so với đối thủ cạnh tranh lớn nhất của nó. Lý do tại sao tất cả các lệnh phải là bốn ký tự đã bị mất trong khoảng thời gian.

Trong Hình 7-16, tin nhắn được gửi đến chỉ một người nhận, vì vậy chỉ có một lệnh RCPT được sử dụng. Các lệnh như vậy được phép gửi một tin nhắn duy nhất đến nhiều người nhận. Mỗi người nhận được thừa nhận riêng hoặc bị từ chối. Ngay cả khi một số người nhận bị từ chối (vì họ không tồn tại ở đích đến), tin nhắn có thể được gửi đến những người nhận khác.

Cuối cùng, mặc dù cú pháp của các lệnh bốn ký tự từ ứng dụng khách được chỉ định một cách cứng nhắc, cú pháp của các câu trả lời ít cứng nhắc hơn. Chỉ thực sự tính mã số. Mỗi thực hiện có thể đặt bất cứ chuỗi nào nó muốn sau mã.

SMTP cơ bản hoạt động tốt, nhưng bị hạn chế trong vài khía cạnh. Nó không có xác thực. Có nghĩa là lệnh FROM trong ví dụ có thể cung cấp địa chỉ người gửi mà nó thích. Nó khá hữu ích cho việc gửi thư rác. Một hạn chế khác là SMTP chuyển thư ASCII, không phải dữ liệu nhị phân. Đây là một lỗi nghiêm trọng.

```txt
S: 220 ee.uwa.edu.au Dịch vụ SMTP đã sẵn sàng
C: HELO abcd.com
S: 250 cs.uchicago.edu gửi lời chào tới ee.uwa.edu.au
C: THƯ TỪ: <alice@cs.uchicago.edu>
S: 250 người gửi nhé
C: RCPT GỬI: <bob@ee.uwa.edu.au>
S: 250 người nhận ok
C: DỮ LIỆU
CT: 354 Gửi thư; kết thúc với "." trên một dòng riêng của nó.
C: Từ: alice@cs.uchicago.edu
C: Tới: bob@ee.uwa.edu.au
C: Phiên bản MIME: 1.0
C: Message-Id: <0704760941.AA00747@ee.uwa.edu.au>
C: Kiểu nội dung: nhiều phần/thay thế; ranh giới=qwertyuiopasdfghjklzxcvbnm
C: Chủ đề: Trái đất quay quanh mặt trời số tích phân lần
C:
C: Đây là lời mở đầu. Tác nhân người dùng bỏ qua nó. Chúc một ngày tốt lành.
C:
C: --qwertyuiopasdfghjklzxcvbnm
C: Loại nội dung: văn bản/html
C:
C: <p>Chúc mừng sinh nhật bạn
C: Chúc mừng sinh nhật bạn
C: Chúc mừng sinh nhật em yêu <bold> Bob </bold>
C: Chúc mừng sinh nhật bạn
C:
C: --qwertyuiopasdfghjklzxcvbnm
C: Loại nội dung: tin nhắn/nội dung bên ngoài;
C: access-type="anon-ftp";
C: site="bicycle.cs.uchicago.edu";
C: thư mục="pub";
C: name="birthday.snd"
C:
C: loại nội dung: âm thanh/cơ bản
C: mã hóa chuyển nội dung: base64
C: --qwertyuiopasdfghjklzxcvbnm
C: .
S: 250 tin nhắn được chấp nhận
C: BỎ
S: 221 ee.uwa.edu.au đóng kết nối 
```  
Hình 7-16. Một thông điệp từ alice cs.uchicago.edu gửi bob ee.uwa.edu.au.

tại sao cần mã hóa truyền nội dung MIME base64. Tuy nhiên, với mã hóa đó, truyền thư sử dụng băng thông không hiệu quả, đó là một vấn đề cho các tin nhắn lớn. Một hạn chế thứ ba là SMTP gửi tin nhắn rõ ràng. Nó không có mã hóa để cung cấp một biện pháp riêng tư chống lại những con mắt tò mò.

Để cho phép những vấn đề này và nhiều vấn đề khác liên quan đến xử lý tin nhắn được giải quyết, SMTP đã được sửa đổi để có một cơ chế mở rộng.

là một phần bắt buộc của chuẩn RFC 5321.Việc sử dụng SMTP với các phần mở rộng được gọi là ESMTP (Extended SMTP).

Khách hàng muốn sử dụng phần mở rộng gửi tin nhắn EHLO thay vì HELO lúc đầu. Nếu bị từ chối, máy chủ sẽ là máy chủ SMTP thông thường, và khách hàng nên tiến hành theo cách thông thường. Nếu EHLO được chấp nhận, máy chủ sẽ trả lời với phần mở rộng mà nó hỗ trợ. Khách hàng có thể sử dụng bất kỳ phần mở rộng nào trong số này. Một số phần mở rộng phổ biến được hiển thị trong Hình 7-17. Con số cho thấy từ khóa được sử dụng trong cơ chế mở rộng, cùng với mô tả chức năng mới. Chúng tôi sẽ không đi sâu vào phần mở rộng chi tiết hơn.

<table><tr><td>Keyword</td><td>Description</td></tr><tr><td>AUTH</td><td>Client authentication</td></tr><tr><td>BINARYMIME</td><td>Server accepts binary messages</td></tr><tr><td>CHUNKING</td><td>Server accepts large messages in chunks</td></tr><tr><td>SIZE</td><td>Check message size before trying to send</td></tr><tr><td>STARTTLS</td><td>Switch to secure transport (TLS; see Chap. 8)</td></tr><tr><td>UTF8SMTP</td><td>Internationalized addresses</td></tr></table>

Hình 7-17. Một số tiện ích mở rộng SMTP.

Để có được một cảm giác tốt hơn về cách SMTP và một số giao thức khác được mô tả trong chương này hoạt động, hãy thử chúng. Trong tất cả các trường hợp, đầu tiên đi đến một máy kết nối với Internet. Trên một hệ thống UNIX (hoặc Linux ), trong một trình bao, gõ

telnet mail.isp.com 25

thay thế mail.isp.com bằng tên DNS của máy phục vụ thư của ISP. Trên máy Windows, trước tiên bạn phải cài đặt chương trình telnet (hoặc tương đương) và sau đó tự khởi chạy nó. Lệnh này sẽ thiết lập một kết nối telnet (tức là TCP) tới cổng 25 trên máy đó. Cổng 25 là cổng SMTP; xem Hình 6-34 về các cổng cho các giao thức chung khác. Bạn có thể sẽ nhận được một phản hồi kiểu như sau:

Đang thử 192.30.200.66...

Đã kết nối với mail.isp.com

Ký tự thoát là ”]’.

220 mail.isp.com Smail # 74 sẵn sàng vào Thu, 25 tháng 9 năm 2019 13:26 + 0200

Ba dòng đầu tiên là từ telnet, nói cho bạn biết những gì nó đang làm. Dòng cuối cùng là từ máy chủ SMTP trên máy tính từ xa, thông báo sẵn sàng nói chuyện với bạn và chấp nhận email. Để tìm hiểu những lệnh nó chấp nhận, gõ

# GIÚP ĐỠ

Từ lúc này trở đi, một dãy lệnh như trong hình 7-16 có thể được dùng nếu máy phục vụ sẵn sàng chấp nhận thư từ bạn. Tuy nhiên, bạn có thể phải gõ nhanh, vì kết nối có thể bị trễ nếu nó không hoạt động quá lâu. Cũng có thể không phải máy phục vụ thư nào cũng chấp nhận kết nối telnet từ máy lạ.

# Gửi thư

Ban đầu, các bộ phận người dùng chạy trên cùng một máy tính với bộ phận truyền thư. Trong thiết lập này, tất cả cần thiết để gửi thư là để bộ phận người dùng nói chuyện với máy phục vụ thư cục bộ, dùng hộp thoại vừa mô tả. Tuy nhiên, thiết lập này không còn là trường hợp thông thường nữa.

Các đại lý người dùng thường chạy trên máy tính xách tay, máy tính gia đình và điện thoại di động. Chúng không phải lúc nào cũng kết nối với Internet. Các đại lý chuyển thư chạy trên máy chủ của công ty và nhà mạng. Chúng luôn kết nối với Internet. Sự khác biệt này có nghĩa là một đại lý người dùng ở Boston có thể cần liên hệ với máy chủ thư thường xuyên của mình ở Seattle để gửi thư vì người dùng đang đi du lịch.

Bản thân việc liên lạc từ xa này không gây ra vấn đề gì. Nó chính xác là những gì các giao thức TCP/IP được thiết kế để hỗ trợ. Tuy nhiên, một nhà mạng hoặc công ty thường không muốn bất kỳ người dùng từ xa nào có thể gửi tin nhắn đến máy chủ thư của họ để được gửi đến nơi khác. Nhà mạng hoặc công ty không chạy máy chủ như một dịch vụ công. Ngoài ra, loại chuyển tiếp thư mở này thu hút những kẻ gửi thư rác. Điều này là do nó cung cấp một cách rửa tin nhắn gốc và do đó khó xác định tin nhắn là thư rác hơn.

Với những cân nhắc này, SMTP thường được sử dụng để gửi thư với phần mở rộng AUTH. Phần mở rộng này cho phép máy chủ kiểm tra thông tin xác thực (tên người dùng và mật khẩu) của khách hàng để xác nhận rằng máy chủ nên cung cấp dịch vụ thư.

Có một số khác biệt khác trong cách SMTP được dùng để gửi thư. Ví dụ, cổng 587 có thể được dùng thay cho cổng 25 và máy chủ SMTP có thể kiểm tra và sửa đổi định dạng của các thư được gửi bởi đại lý người dùng. Để biết thêm thông tin về việc hạn chế sử dụng SMTP để gửi thư, xin xem RFC 4409.

# Chuyển giao vật lý

Khi tác nhân chuyển thư gửi nhận một thư từ tác nhân người dùng, nó sẽ chuyển nó cho tác nhân chuyển thư nhận dùng SMTP. Để làm điều này, người gửi dùng địa chỉ đích. Xem thư trong Hình 7-16, gửi cho bob@ee.uwa.edu.au. Thư nên được chuyển cho máy chủ thư nào?

Để xác định máy phục vụ thư thích hợp cần liên lạc, tham khảo DNS. Trong phần trước, chúng tôi đã mô tả cách DNS chứa nhiều loại bản ghi, bao gồm cả

/$MX$
/
, hoặc bộ trao đổi thư, ghi. Trong trường hợp này, một truy vấn DNS được thực hiện cho

/$MX$
/
các bản ghi của miền ee.uwa.edu.au. Câu truy vấn này trả về một danh sách thứ tự các tên và địa chỉ IP của một hoặc nhiều máy chủ thư.

Tác nhân chuyển thư gửi sau đó tạo một kết nối TCP trên cổng 25 đến địa chỉ IP của máy chủ thư để đến tác nhân chuyển thư nhận, và sử dụng SMTP để chuyển tiếp tin nhắn. Tác nhân chuyển thư nhận sau đó sẽ đặt thư cho người dùng bob trong hộp thư chính xác để Bob đọc nó vào thời gian sau. Điều này cục bộ

Bước gửi có thể liên quan đến việc di chuyển thư giữa các máy tính nếu có cơ sở hạ tầng thư lớn.

Với quá trình chuyển phát này, thư được chuyển từ đầu tiên đến đại lý chuyển phát thư cuối cùng trong một chặng. Không có máy chủ trung gian nào trong giai đoạn chuyển phát thư. Tuy nhiên, quá trình chuyển phát này có thể xảy ra nhiều lần. Một ví dụ mà chúng tôi đã mô tả là khi một đại lý chuyển phát thư thực hiện danh sách gửi thư. Trong trường hợp này, một tin nhắn được nhận cho danh sách. Sau đó, nó được mở rộng thành tin nhắn cho từng thành viên trong danh sách và được gửi đến các địa chỉ của từng thành viên.

Một ví dụ khác về chuyển tiếp, Bob có thể đã tốt nghiệp M.I.T.và có thể liên lạc với anh ta qua địa chỉ bob@alum.mit.edu. Thay vì đọc thư trên nhiều tài khoản, Bob có thể sắp xếp thư gửi đến địa chỉ này để chuyển tiếp đến bob@ee.uwa.edu. Trong trường hợp này, thư gửi đến bob@alum.mit.edu sẽ trải qua hai lần chuyển phát. Đầu tiên, nó sẽ được gửi đến máy chủ thư cho alum.mit.edu. Sau đó, nó sẽ được gửi đến máy chủ thư cho ee

# 7.2.5 Giao hàng cuối cùng

Tin nhắn thư của chúng ta gần như đã được gửi đi. Nó đã đến hộp thư của Bob. Tất cả những gì còn lại là chuyển một bản sao của tin nhắn cho bộ phận người dùng của Bob để hiển thị. Đây là bước 3 trong kiến trúc của Hình 7-9. Nhiệm vụ này rất đơn giản trong Internet thời kỳ đầu, khi bộ phận người dùng và bộ phận chuyển thư chạy trên cùng một máy như các quy trình khác nhau. Bộ phận chuyển thư chỉ đơn giản là viết tin nhắn mới vào cuối tập tin hộp thư, và bộ phận người dùng chỉ đơn giản là kiểm tra tập tin hộp thư xem có thư mới không.

Ngày nay, các đại lý người dùng trên máy tính cá nhân, máy tính xách tay hoặc di động có thể được sử dụng trên một máy khác với máy chủ thư của nhà mạng hoặc công ty và chắc chắn sẽ được sử dụng trên một máy khác đối với nhà cung cấp dịch vụ thư như Gmail. Người dùng muốn có thể truy cập thư từ xa, từ bất cứ nơi nào họ ở. Họ muốn truy cập email từ công ty, từ máy tính tại nhà, từ máy tính xách tay khi đi công tác và từ các máy tính mạng khi đi nghỉ mát. Họ cũng muốn có thể làm việc ngoại tuyến, sau đó kết nối lại để nhận thư đến và gửi thư đi. Hơn nữa, mỗi người dùng có thể chạy nhiều đại lý người dùng tùy thuộc vào máy tính thuận tiện để sử dụng tại thời điểm đó. Một số đại lý người dùng thậm chí có thể chạy cùng lúc.

Trong thiết lập này, tác vụ người dùng có nhiệm vụ hiển thị ô xem nội dung của hộp thư, và cho phép thao tác hộp thư từ xa. Có thể dùng vài giao thức khác nhau cho mục đích này, nhưng SMTP không phải là một trong số đó. SMTP là giao thức dựa vào đẩy. Nó nhận một thư và kết nối đến máy phục vụ ở xa để truyền thư. Không thể truyền cuối cùng theo cách này, vì hộp thư phải tiếp tục được cất giữ trên tác vụ truyền thư, và vì tác vụ người dùng có thể không được kết nối đến Mạng vào lúc SMTP cố chuyển tiếp thư.

# IMAP—Giao thức truy cập tin nhắn Internet

Một trong những giao thức chính được dùng cho việc gửi thư cuối cùng là IMAP (Internet Message Access Protocol ). Phiên bản 4 của giao thức được định nghĩa trong RFC 3501 và trong nhiều bản cập nhật của nó. Để dùng IMAP, máy chủ thư chạy một máy chủ IMAP lắng nghe cổng 143. Tác vụ người dùng chạy một máy khách IMAP. Máy khách kết nối với máy chủ và bắt đầu phát ra các lệnh từ những lệnh được liệt kê trong Hình 7-18.

<table><tr><td>Command</td><td>Description</td></tr><tr><td>CAPABILITY</td><td>List server capabilities</td></tr><tr><td>STARTTLS</td><td>Start secure transport (TLS; see Chap. 8)</td></tr><tr><td>LOGIN</td><td>Log on to server</td></tr><tr><td>AUTHENTICATE</td><td>Log on with other method</td></tr><tr><td>SELECT</td><td>Select a folder</td></tr><tr><td>EXAMINE</td><td>Select a read-only folder</td></tr><tr><td>CREATE</td><td>Create a folder</td></tr><tr><td>DELETE</td><td>Delete a folder</td></tr><tr><td>RENAME</td><td>Rename a folder</td></tr><tr><td>SUBSCRIBE</td><td>Add folder to active set</td></tr><tr><td>UNSUBSCRIBE</td><td>Remove folder from active set</td></tr><tr><td>LIST</td><td>List the available folders</td></tr><tr><td>LSUB</td><td>List the active folders</td></tr><tr><td>STATUS</td><td>Get the status of a folder</td></tr><tr><td>APPEND</td><td>Add a message to a folder</td></tr><tr><td>CHECK</td><td>Get a checkpoint of a folder</td></tr><tr><td>FETCH</td><td>Get messages from a folder</td></tr><tr><td>SEARCH</td><td>Find messages in a folder</td></tr><tr><td>STORE</td><td>Alter message flags</td></tr><tr><td>COPY</td><td>Make a copy of a message in a folder</td></tr><tr><td>EXPUNGE</td><td>Remove messages flagged for deletion</td></tr><tr><td>UID</td><td>Issue commands using unique identifiers</td></tr><tr><td>NOOP</td><td>Do nothing</td></tr><tr><td>CLOSE</td><td>Remove flagged messages and close folder</td></tr><tr><td>LOGOUT</td><td>Log out and close connection</td></tr></table>

Hình 7-18. Lệnh IMAP (phiên bản 4).

Đầu tiên, máy khách sẽ bắt đầu một phương tiện vận chuyển an toàn nếu một phương tiện được sử dụng (để giữ bí mật các tin nhắn và lệnh), và sau đó đăng nhập hoặc xác thực chính nó với máy chủ.Sau khi đăng nhập, có nhiều lệnh để liệt kê thư mục và tin nhắn, lấy tin nhắn hoặc thậm chí các phần của tin nhắn, đánh dấu tin nhắn

với cờ để xoá sau, và sắp xếp thư vào thư mục. Để tránh nhầm lẫn, vui lòng ghi chú rằng chúng tôi dùng thuật ngữ " thư mục " ở đây để khớp với phần còn lại của tài liệu trong phần này, trong đó người dùng có một hộp thư riêng được tạo bởi nhiều thư mục. Tuy nhiên, trong đặc tả IMAP, thuật ngữ hộp thư được dùng thay thế. Như vậy, một người dùng có nhiều hộp thư IMAP, mỗi hộp thư thường được trình bày cho người dùng dưới dạng thư mục.

IMAP còn có nhiều tính năng khác nữa. Nó có khả năng định địa chỉ thư không phải theo số thư, mà bằng cách sử dụng thuộc tính (ví dụ: gửi cho tôi thư đầu tiên từ Alice).

IMAP là một cải tiến của giao thức gửi cuối cùng trước đó, POP3 (Post Office Protocol, phiên bản 3), được ghi rõ trong RFC 1939. POP3 là giao thức đơn giản hơn nhưng hỗ trợ ít tính năng hơn và ít an toàn hơn trong cách dùng thông thường. Thư thường được tải về máy tính đại diện người dùng, thay vì còn lại trên máy chủ thư. Điều này giúp máy chủ dễ dàng hơn, nhưng khó khăn hơn cho người dùng. Không dễ đọc thư trên nhiều máy tính, thêm nữa nếu máy tính đại

Các giao thức độc quyền cũng có thể được sử dụng vì giao thức chạy giữa máy chủ thư và đại lý người dùng có thể được cung cấp bởi cùng một công ty.Microsoft Exchange là một hệ thống thư với giao thức độc quyền.

# Thư điện tử trên web

Một sự thay thế ngày càng phổ biến cho IMAP và SMTP để cung cấp dịch vụ email là sử dụng Web làm giao diện để gửi và nhận thư.Các hệ thống Webmail được sử dụng rộng rãi bao gồm Google Gmail, Microsoft Hotmail và Yahoo! Mail.Webmail là một ví dụ về phần mềm (trong trường hợp này, một đại lý người dùng thư) được cung cấp như một dịch vụ sử dụng Web.

Trong kiến trúc này, nhà cung cấp chạy các máy chủ thư như bình thường để chấp nhận tin nhắn cho người dùng với SMTP trên cổng 25. Tuy nhiên, đại lý người dùng khác. Thay vì là một chương trình độc lập, nó là một giao diện người dùng được cung cấp qua các trang Web. Điều này có nghĩa là người dùng có thể sử dụng bất kỳ trình duyệt nào họ muốn để truy cập thư của họ và gửi tin nhắn mới.

Khi người dùng truy cập vào trang web email của nhà cung cấp, ví dụ như Gmail, một biểu mẫu sẽ được hiển thị, trong đó người dùng được yêu cầu tên đăng nhập và mật khẩu. Tên đăng nhập và mật khẩu sẽ được gửi đến máy chủ, sau đó máy chủ sẽ xác nhận chúng. Nếu việc đăng nhập thành công, máy chủ sẽ tìm hộp thư của người dùng và xây dựng một trang web liệt kê nội dung của hộp thư một cách nhanh chóng. Trang web sau đó sẽ được gửi đến trình duyệt để hiển thị.

Nhiều mục trên trang hiển thị hộp thư có thể nhấp chuột, vì vậy tin nhắn có thể được đọc, xoá, v.v. Để làm cho giao diện đáp ứng, các trang web thường sẽ bao gồm các chương trình JavaScript.Các chương trình này chạy cục bộ trên máy khách để đáp ứng với các sự kiện cục bộ (ví dụ: nhấp chuột) và cũng có thể tải xuống và

Trong mô hình này, việc gửi thư diễn ra bằng các giao thức Web thông thường bằng cách gửi dữ liệu vào một URL. Máy chủ Web sẽ chăm sóc việc đưa các thư vào hệ thống gửi thư truyền thống mà chúng tôi đã mô tả. Về mặt bảo mật, các giao thức Web tiêu chuẩn cũng có thể được sử dụng. Các giao thức này liên quan đến việc mã hóa các trang Web, chứ không phải nội dung của trang Web có phải là một thư hay không.

# 7.3 TRÊN WEB THẾ GIỚI

Web, như World Wide Web được biết đến rộng rãi, là một khung kiến trúc để truy cập nội dung được liên kết trải rộng trên hàng triệu máy tính trên khắp Internet. Trong 10 năm, nó đã đi từ một cách để phối hợp thiết kế các thí nghiệm vật lý năng lượng cao ở Thụy Sĩ đến ứng dụng mà hàng triệu người nghĩ là "Internet". Sự phổ biến to lớn của nó bắt nguồn từ thực tế là nó dễ sử dụng đối với người mới bắt đầu và cung cấp quyền truy cập với giao diện đồ hoạ phong phú đến một lượng thông tin khổng lồ về hầu hết mọi

Web bắt đầu vào năm 1989 tại CERN, Trung tâm Nghiên cứu Hạt nhân châu Âu. Ý tưởng ban đầu là giúp các nhóm lớn, thường là thành viên ở hơn chục quốc gia và múi giờ, hợp tác bằng cách sử dụng bộ sưu tập liên tục thay đổi các báo cáo, bản thiết kế, bản vẽ, hình ảnh và các tài liệu khác được tạo ra bởi các thí nghiệm vật lý hạt. Đề xuất về một Web tài liệu liên kết đến từ nhà vật lý CERN Tim Berners-Lee. Nguyên mẫu đầu tiên (dựa trên văn bản) đã đi vào hoạt động 18 tháng sau đó. Một cuộc trình diễn công khai được đưa ra tại hội nghị Hypertext '91 đã thu hút sự chú ý của các nhà nghiên cứu khác, điều này đã khiến Marc Andreessen tại Đại học Illinois phát triển trình duyệt đồ họa đầu tiên. Nó có tên Mosaic và được phát hành vào tháng 2 năm 1993.

Phần còn lại, như họ nói, giờ đã là lịch sử. Mosaic phổ biến đến mức một năm sau Andreessen rời đi để thành lập một công ty, Netscape Communications Corp., với mục tiêu phát triển phần mềm web. Trong ba năm tiếp theo, Netscape Navigator và Internet Explorer của Microsoft tham gia vào "cuộc chiến trình duyệt ", mỗi công ty cố gắng chiếm thị phần lớn hơn trong thị trường mới bằng cách điên cuồng thêm nhiều tính năng (và do đó, nhiều lỗi) hơn công ty kia.

Trong suốt những năm 1990 và 2000, các trang web và trang web, như nội dung Web được gọi, đã tăng theo cấp số nhân cho đến khi có hàng triệu trang web và hàng tỷ trang web. Một số ít trang web trở nên cực kỳ phổ biến. Những trang web đó và các công ty đứng sau chúng phần lớn định nghĩa Web như cách mọi người trải nghiệm nó ngày nay. Ví dụ như: một hiệu sách (Amazon, bắt đầu từ năm 1994), một chợ trời (eBay, 1995), tìm kiếm (Google, 1998) và mạng xã hội (Facebook, 2004).

Những ý tưởng mới vẫn đang nổi bật trên Internet. Nhiều ý tưởng đến từ sinh viên. Ví dụ, Mark Zuckerberg là sinh viên Harvard khi anh ấy thành lập Facebook, và Sergey Brin và Larry Page là sinh viên Stanford khi họ thành lập Google. Có lẽ bạn sẽ nghĩ ra điều lớn lao tiếp theo.

Năm 1994, CERN và MIT đã ký một thỏa thuận thành lập W3C (World Wide Web Consortium ), một tổ chức chuyên phát triển Web, chuẩn hóa các giao thức và khuyến khích khả năng tương tác giữa các trang web. Berners-Lee trở thành giám đốc. Kể từ đó, hàng trăm trường đại học và công ty đã gia nhập liên minh này. Mặc dù hiện nay có nhiều sách về Web hơn bạn tưởng, nhưng nơi tốt nhất để cập nhật thông tin về Web (tất nhiên) là trên chính Web. Trang chủ của liên minh này là www. w3.org. Những độc giả quan tâm sẽ được giới thiệu ở đó để xem các liên kết đến các trang bao gồm tất cả các tài liệu và hoạt động của liên minh.

# 7.3.1 Tổng quan về kiến trúc

Từ quan điểm của người dùng, Web bao gồm một tập hợp nội dung rộng lớn dưới dạng các trang web trên toàn thế giới. Mỗi trang thường chứa các liên kết đến hàng trăm đối tượng khác, có thể được lưu trữ trên bất kỳ máy chủ nào trên Internet, ở bất cứ đâu trên thế giới. Những đối tượng này có thể là văn bản và hình ảnh khác, nhưng ngày nay cũng bao gồm nhiều đối tượng khác nhau, bao gồm quảng cáo và các kịch bản theo dõi. Một trang web cũng có thể liên kết đến các trang web khác; người dùng có thể theo dõi liên kết bằng cách nhấp chuột vào nó, sau đó đưa chúng đến trang được chỉ ra. Quá trình này có thể được lặp lại vô thời hạn. Ý tưởng để một trang chỉ đến một trang khác, giờ được gọi là siêu văn bản, được phát minh bởi một giáo sư kỹ thuật điện có tầm nhìn xa của MIT, Vannevar Bush, vào năm 1945 (Bush, 1945 ). Điều này xảy ra từ rất lâu trước khi Internet được phát minh. Trên thực tế, đó là trước khi máy tính thương mại xuất hiện, mặc dù một số trường đại học đã sản xuất các nguyên mẫu thô, lấp đầy các phòng lớn và có công suất tính toán thấp hơn hàng triệu lần so với đồng hồ thông minh nhưng tiêu thụ nhiều điện năng hơn so với một nhà máy nhỏ.

Các trang thường được xem bằng một chương trình được gọi là trình duyệt.Brave, Chrome, Edge, Firefox, Opera và Safari là những ví dụ về các trình duyệt phổ biến.Trình duyệt lấy trang được yêu cầu, giải thích nội dung và hiển thị trang được định dạng đúng trên màn hình.Nội dung có thể là sự kết hợp của văn bản, hình ảnh và lệnh định dạng, theo cách của tài liệu truyền thống hoặc các dạng nội dung khác như video hoặc chương trình tạo giao diện đồ hoạ cho người dùng.

Hình 7-19 cho thấy một ví dụ về trang web, trong đó chứa nhiều đối tượng. Trong trường hợp này, trang này dành cho Ủy ban Truyền thông Liên bang Hoa Kỳ. Trang này cho thấy các yếu tố văn bản và đồ họa (phần lớn quá nhỏ để đọc ở đây ). Nhiều phần của trang bao gồm các tham chiếu và liên kết đến các trang khác. Trang chỉ mục, mà trình duyệt nạp, thường chứa các hướng dẫn cho trình duyệt.

liên quan đến vị trí của các đối tượng khác để lắp ráp, cũng như làm thế nào và ở đâu để kết xuất các đối tượng đó trên trang giấy.

Một đoạn văn bản, biểu tượng, hình ảnh đồ họa, ảnh chụp hoặc yếu tố trang khác có thể được liên kết với một trang khác được gọi là siêu liên kết. Để theo dõi một liên kết, người dùng máy tính để bàn hoặc sổ tay đặt con trỏ chuột lên phần được liên kết của khu vực trang (khiến con trỏ thay đổi hình dạng) và nhấp chuột. Trên điện thoại thông minh hoặc máy tính bảng, người dùng chạm vào liên kết. Theo dõi một liên kết đơn giản là một cách để yêu cầu trình duyệt tìm một trang khác. Trong những ngày đầu của Web, các liên kết được tô đậm bằng cách gạch dưới và tô màu văn bản để chúng nổi bật. Ngày nay, người tạo ra trang web có thể sử dụng các bảng định dạng để kiểm soát sự xuất hiện của nhiều khía cạnh của trang, bao gồm cả siêu liên kết, do đó các liên kết có thể xuất hiện một cách hiệu quả theo ý muốn của nhà thiết kế trang web. Sự xuất hiện của một liên kết thậm chí có thể là động, ví dụ, nó có thể thay đổi hình dạng khi chuột di chuyển qua nó. Người tạo ra trang web có thể tạo ra các liên kết khác biệt về mặt thị giác để mang lại trải nghiệm người dùng tốt.

![](images/742149cb7837afc8d179db3aad97a35fa95e83a4f9a77e422d121b6d202beb79.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trình duyệt web"] --|Yêu cầu HTTPS| B["Đối tượng"]
A -->|Phản hồi HTTPS| C["Máy chủ Web"]
B --> D["Tài liệu"]
C --> E["Quảng cáo, Trình theo dõi, v.v. (ví dụ: google-analytics.com)"]
D -->|Cơ sở dữ liệu| B
E -->|Dữ liệu| B
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
```
</details>

Hình 7-19. Lấy và hiển thị một trang Mạng cần đến yêu cầu HTTP/HTTPS tới nhiều máy chủ.

Độc giả của trang này có thể tìm thấy một câu chuyện thú vị và nhấp chuột vào khu vực được chỉ ra, lúc đó trình duyệt sẽ tìm trang mới và hiển thị nó. Ngoài ví dụ trên, còn có hàng chục trang khác được liên kết ở trang đầu tiên. Mỗi trang khác có thể chứa nội dung trên cùng một máy tính với trang đầu tiên hoặc trên các máy tính cách nửa vòng trái đất. Người dùng không thể biết được. Trình duyệt thường tìm kiếm bất kỳ đối tượng nào người dùng chỉ cho trình duyệt thông qua một loạt các cú nhấp chuột. Do đó, việc di chuyển giữa các máy tính trong khi xem nội dung là liền mạch.

Trình duyệt đang hiển thị một trang Mạng trên máy khách. Mỗi trang được lấy bằng cách gửi yêu cầu đến một hay nhiều máy chủ, chúng sẽ trả lời nội dung của trang đó. Giao thức trả lời yêu cầu để lấy trang là một giao thức đơn giản dựa vào văn bản chạy qua TCP, cũng như trường hợp của SMTP. Nó được gọi là HTTP (Giao thức truyền siêu văn bản ). Phiên bản an toàn của giao thức này, hiện là chế độ chủ yếu để lấy nội dung trên Mạng ngày nay, được gọi là HTTPS (Giao thức truyền siêu văn bản bảo mật ). Nội dung có thể đơn giản là một tài liệu được đọc ra đĩa, hoặc kết quả của một truy vấn cơ sở dữ liệu và thực hiện chương trình. Trang là một trang tĩnh nếu nó là một tài liệu giống hệt nhau mỗi lần hiển thị. Ngược lại, nếu nó được tạo theo yêu cầu bởi một chương trình hoặc chứa một chương trình, nó là một trang động.

Một trang động có thể xuất hiện khác nhau mỗi khi được hiển thị. Ví dụ, trang đầu của một cửa hàng điện tử có thể khác nhau đối với mỗi khách truy cập. Nếu một khách hàng hiệu sách đã từng mua tiểu thuyết trinh thám, khi truy cập trang chủ của cửa hàng, khách hàng có thể thấy những câu chuyện giật gân mới được hiển thị rõ ràng, trong khi một khách hàng có đầu óc ẩm thực hơn có thể được chào đón với những cuốn sách dạy nấu ăn mới. Cách trang web theo dõi những người thích một câu chuyện sẽ được kể ngắn gọn. Nhưng ngắn gọn, câu trả lời liên quan đến cookie (ngay cả đối với những khách truy cập có tính thách thức).

Trong trình duyệt liên hệ với một số máy chủ để tải trang Web. Nội dung trên trang chỉ mục có thể được tải trực tiếp từ các tập tin được lưu trữ tại FCC.gov. Nội dung phụ trợ, như video nhúng, có thể được lưu trữ tại một máy chủ riêng, vẫn ở FCC.gov, nhưng có lẽ trên cơ sở hạ tầng chuyên lưu trữ nội dung. Trang chỉ mục cũng có thể chứa tham chiếu đến các đối tượng khác mà người dùng thậm chí không thể thấy, như kịch bản theo dõi hoặc quảng cáo được lưu trữ trên các máy chủ bên thứ ba. Trình duyệt lấy tất cả các đối tượng, kịch bản này, v. v. này rồi lắp ráp chúng thành một chế độ xem trang duy nhất cho người dùng.

Hiển thị đòi hỏi một phạm vi xử lý phụ thuộc vào loại nội dung. Bên cạnh việc kết xuất văn bản và đồ hoạ, nó có thể liên quan đến việc chơi một đoạn video hoặc chạy một văn lệnh trình bày giao diện người dùng của chính nó như là một phần của trang. Trong trường hợp này, máy chủ fcc.gov cung cấp trang chính, máy chủ fonts.gstatic.com cung cấp các đối tượng bổ sung (ví dụ các phông chữ), và máy chủ google-analytics.com không cung cấp gì mà người dùng có thể thấy ngoài việc theo dõi khách truy

# Phía khách hàng

Bây giờ chúng ta hãy xem xét chi tiết hơn về phía trình duyệt Web trong Hình 7-19. Về bản chất, trình duyệt là chương trình có thể hiển thị trang Web và bắt được yêu cầu "theo dõi" nội dung khác trên trang của người dùng. Khi một mục được chọn, trình duyệt sẽ theo siêu liên kết và lấy đối tượng mà người dùng chỉ ra (ví dụ: bằng cách nhấp chuột hoặc nhấn vào liên kết trên màn hình thiết bị di động).

Khi Web lần đầu tiên được tạo ra, rõ ràng là có một trang chỉ đến một trang Web khác đòi hỏi cơ chế đặt tên và định vị

Cụ thể, ba câu hỏi phải được trả lời trước khi một trang được chọn có thể được hiển thị:

1. Trang đó được gọi là gì?   
2. Trang này nằm ở đâu?   
3. Làm thế nào có thể truy cập trang này?

Nếu mỗi trang được gán một tên duy nhất, sẽ không có sự mơ hồ nào trong việc nhận dạng các trang. Tuy nhiên, vấn đề này sẽ không được giải quyết. Hãy xem xét sự tương đồng giữa người và trang. Ở Mỹ, hầu hết mọi người trưởng thành đều có số An sinh xã hội, một mã nhận dạng duy nhất, vì không có hai người nào có cùng một số. Tuy nhiên, nếu bạn chỉ được trang bị một số an sinh xã hội, sẽ không có cách nào để tìm ra địa chỉ của người sở hữu và chắc chắn không có cách nào để biết liệu bạn có nên viết thư cho người đó bằng tiếng Anh, tiếng Tây Ban Nha hay tiếng Trung Quốc hay không. Về cơ bản, Web cũng có những vấn đề tương tự.

Giải pháp được chọn nhận diện trang theo cách giải quyết cả ba vấn đề cùng một lúc. Mỗi trang được gán một địa chỉ URL (Uniform Resource Locator) có chức năng như tên toàn cục của trang. Các địa chỉ URL có ba phần: giao thức (còn được gọi là sơ đồ), tên DNS của máy mà trang được đặt, và đường dẫn chỉ ra trang cụ thể (tập tin để đọc hoặc chương trình để chạy trên máy).

Ví dụ, URL của trang được hiển thị trong Hình 7-19 là

https://fcc.gov/

URL này bao gồm ba phần: giao thức (https), tên DNS của máy chủ (fcc.gov) và tên đường dẫn (/, mà máy chủ Web thường coi là một số đối tượng chỉ mục mặc định).

Khi người dùng chọn một siêu liên kết, trình duyệt thực hiện một loạt các bước để lấy trang được chỉ.Hãy theo dõi các bước xảy ra khi liên kết ví dụ của chúng ta được chọn:

1. Trình duyệt xác định URL (bằng cách xem những gì đã được chọn).
2. Trình duyệt yêu cầu DNS tìm địa chỉ IP của máy chủ FCC.gov.
3. DNS trả lời bằng 23.1.55.196.   
4. Trình duyệt kết nối TCP tới địa chỉ IP đó; nếu giao thức là HTTPS, thì mặc định kết nối TCP là cổng 443 (cổng mặc định của HTTP hiện nay ít được sử dụng hơn nhiều là cổng 80).
5. Nó gửi một yêu cầu HTTPS yêu cầu trang //, mà máy chủ Web thường giả định là một số trang chỉ mục (ví dụ: index.html, index.php, hoặc tương tự, như được cấu hình bởi máy chủ Web tại fcc.gov).

6. Máy chủ gửi trang dưới dạng một đáp ứng HTTPS, ví dụ, bằng cách gửi tập tin /index.html, nếu được xác định là đối tượng chỉ mục mặc định.
7. Nếu trang có chứa các URL cần thiết để hiển thị, trình duyệt sẽ lấy các URL khác bằng cùng một quy trình. Trong trường hợp này, các URL bao gồm nhiều ảnh nhúng cũng được lấy từ máy chủ đó, các đối tượng nhúng từ gstatic.com, và một kịch bản từ google-analytics.com (cũng như một số tên miền khác không hiển thị).
8. Trình duyệt hiển thị trang /index.html như nó xuất hiện trong Hình 7-19.
9. Việc kết nối TCP được thực hiện khi không có yêu cầu khác đối với cùng một máy chủ trong thời gian ngắn.

Nhiều trình duyệt hiển thị bước mà họ đang thực hiện trong một dòng trạng thái ở dưới cùng của màn hình.Theo cách này, khi hiệu suất kém, người dùng có thể thấy nếu đó là do DNS không đáp ứng, máy chủ không đáp ứng hoặc đơn giản là truyền trang trên một mạng chậm hoặc bị tắc nghẽn.

Một cách chi tiết hơn để khám phá và hiểu hiệu suất của trang web là thông qua sơ đồ thác nước, như được trình bày trong Hình 7-20.

Con số cho thấy danh sách tất cả các đối tượng mà trình duyệt tải trong quá trình tải trang này (trong trường hợp này là 64, nhưng nhiều trang có hàng trăm đối tượng), cũng như phụ thuộc thời gian liên quan đến tải mỗi yêu cầu và các hoạt động liên quan đến mỗi trang tải (ví dụ: tra cứu DNS, kết nối TCP, tải nội dung thực tế, v.v.) Các sơ đồ thác nước này có thể cho chúng ta biết rất nhiều về hành vi của trình duyệt Web; ví dụ: chúng ta có thể tìm hiểu về số lượng kết nối song song mà trình duyệt thực hiện với bất kỳ máy chủ nào, cũng như liệu các kết nối có được sử dụng lại hay không. Chúng ta cũng có thể tìm hiểu về thời gian tương đối cho tra cứu DNS so với tải xuống đối tượng thực tế, cũng như các tắc nghẽn hiệu suất tiềm ẩn khác.

Thiết kế URL có kết thúc mở theo nghĩa là các trình duyệt sử dụng nhiều giao thức để lấy các loại tài nguyên khác nhau là dễ dàng. Trên thực tế, các URL cho nhiều giao thức khác nhau đã được xác định. Các dạng đơn giản hóa nhẹ của các dạng phổ biến được liệt kê trong Hình 7-21.

Hãy xem qua danh sách này. Giao thức http là ngôn ngữ mẹ đẻ của Web, ngôn ngữ được dùng bởi các máy chủ Web. HTTP là viết tắt của Giao thức truyền tải HyperText. Chúng ta sẽ xem xét nó chi tiết hơn trong phần này, đặc biệt tập trung vào HTTPS, phiên bản an toàn của giao thức này, hiện nay là giao thức chủ yếu được dùng để phục vụ các đối tượng trên Web.

Giao thức ftp được sử dụng để truy cập các tệp bằng FTP, giao thức truyền tệp của Internet. FTP có trước Web và đã được sử dụng trong hơn bốn thập kỷ. Web giúp dễ dàng lấy các tệp được đặt trên nhiều máy chủ FTP trên toàn thế giới bằng cách cung cấp giao diện đơn giản, có thể nhấp chuột thay vì dòng lệnh cũ hơn

Hình 7-20. Sơ đồ thác nước cho fcc.gov.

Việc cải thiện khả năng truy cập thông tin là một trong những lý do cho sự phát triển ngoạn mục của Web.

Có thể truy cập tập tin cục bộ dưới dạng trang Mạng bằng giao thức tập tin, hay đơn giản hơn, chỉ cần đặt tên nó. Cách tiếp cận này không cần có máy phục vụ. Tất nhiên, nó chỉ hoạt động với tập tin cục bộ, không phải tập tin ở xa.

Giao thức mailto không thực sự có hương vị của việc tìm kiếm các trang Web, nhưng vẫn hữu ích. Nó cho phép người dùng gửi email từ trình duyệt Web. Hầu hết các email được gửi từ trình duyệt Web đều có thể được gửi từ một trang web.

<table><tr><td>Name</td><td>Used for</td><td>Example</td></tr><tr><td>http</td><td>Hypertext (HTML)</td><td>https://www.ee.uwa.edu/~rob/ (https://w</td></tr><tr><td>https</td><td>Hypertext with security</td><td>https://www.bank.com/accounts/ (https</td></tr><tr><td>ftp</td><td>FTP</td><td>ftp://ftp.cs.vu.nl/pub/minix/README (ftp</td></tr><tr><td>file</td><td>Local file</td><td>file://usr/nathan/prog.c</td></tr><tr><td>mailto</td><td>Sending email</td><td>mailto:JohnUser@acm.org</td></tr><tr><td>rtsp</td><td>Streaming media</td><td>rtsp://youtube.com/montypython.mpg</td></tr><tr><td>sip</td><td>Multimedia calls</td><td>sip:eve@adversary.com</td></tr><tr><td>about</td><td>Browser information</td><td>about:plugins</td></tr></table>

www.ee.uwa.edu/\~rob://www.bank.com/accp://ftp.cs.vu.nl/pub/mi

Hình 7-21. Một số lược đồ URL phổ biến.

trình duyệt sẽ phản hồi khi một liên kết mailto được theo sau bằng cách bắt đầu đại lý thư của người dùng soạn một tin nhắn với trường địa chỉ đã được điền vào.

Các giao thức rtsp và sip là để thiết lập các phiên truyền phát trực tuyến và các cuộc gọi âm thanh và video.

Cuối cùng, about protocol là một quy ước cung cấp thông tin về trình duyệt.Ví dụ, theo link about: plugins sẽ làm cho hầu hết các trình duyệt hiển thị một trang liệt kê các loại MIME mà họ xử lý với các phần mở rộng trình duyệt được gọi là plug-in. Nhiều trình duyệt có thông tin rất thú vị trong about: section; một ví dụ thú vị trong trình duyệt Firefox là about:telemetry, cho thấy tất cả các hiệu suất và thông tin hoạt động của người dùng mà trình duyệt thu thập về người dùng. about: preferences hiển thị tùy chọn của người dùng, và about:config hiển thị nhiều khía cạnh thú vị của cấu hình trình duyệt, bao gồm cả việc trình duyệt có thực hiện tra cứu DNS-over-HTTPS (và các bộ giải quyết đệ quy đáng tin cậy), như mô tả trong phần trước về DNS.

Bản thân các URL này không chỉ cho phép người dùng điều hướng trên Web mà còn chạy các giao thức cũ hơn như FTP và email cũng như các giao thức mới hơn cho âm thanh và video, đồng thời cung cấp khả năng truy cập thuận tiện vào các tệp cục bộ và thông tin trình duyệt. Cách tiếp cận này khiến tất cả các chương trình giao diện người dùng chuyên biệt cho các dịch vụ khác trở nên không cần thiết và tích hợp gần như toàn bộ truy cập Internet vào một chương trình duy nhất: trình duyệt Web. Nếu không phải vì ý tưởng này được một nhà vật lý người Anh làm việc trong phòng thí nghiệm nghiên cứu đa quốc gia châu Âu ở Thụy Sĩ (CERN) nghĩ ra, thì nó có thể dễ dàng được coi là một kế hoạch do bộ phận quảng cáo của một công ty phần mềm nào đó nghĩ ra.

# Phía máy chủ

Quá nhiều cho phía máy khách. Bây giờ chúng ta hãy xem xét phía máy chủ. Như chúng ta đã thấy ở trên, khi người dùng nhập vào một URL hoặc nhấp vào một dòng siêu văn bản, trình duyệt sẽ phân tích URL và giải thích phần giữa https://và dấu gạch chéo tiếp theo như một tên DNS để tìm kiếm. Trang bị địa chỉ IP của máy chủ, trình duyệt có thể

thiết lập kết nối TCP tới cổng 443 trên máy phục vụ đó. Sau đó nó gửi một lệnh chứa phần còn lại của địa chỉ URL, là đường dẫn tới trang trên máy phục vụ đó. Máy phục vụ sau đó trả lại trang để trình duyệt hiển thị.

Để xấp xỉ đầu tiên, một máy chủ Web đơn giản tương tự như máy chủ của Fig. 6-6. Máy chủ đó được đưa ra tên của một tệp để tra cứu và trả về qua mạng. Trong cả hai trường hợp, các bước mà máy chủ thực hiện trong vòng lặp chính của nó là:

1. Chấp nhận kết nối TCP từ một khách hàng (trình duyệt).
2. Lấy đường dẫn đến trang, là tên của tập tin được yêu cầu.
3. Lấy tập tin (từ đĩa).   
4. Gửi nội dung hồ sơ cho khách hàng.
5. Giải phóng kết nối TCP.

Máy chủ Web hiện đại có nhiều tính năng hơn, nhưng về bản chất, đây là những gì máy chủ Web làm cho trường hợp đơn giản của nội dung được chứa trong một tệp.Đối với nội dung động, bước thứ ba có thể được thay thế bằng việc thực hiện một chương trình (được xác định từ đường dẫn) tạo và trả về nội dung.

Tuy nhiên, các máy chủ Web được triển khai với một thiết kế khác để phục vụ hàng trăm hoặc hàng ngàn yêu cầu mỗi giây. Một vấn đề với thiết kế đơn giản là việc truy cập các tệp thường là nút cổ chai. Việc đọc đĩa rất chậm so với việc thực hiện chương trình và các tệp tương tự có thể được đọc liên tục từ đĩa bằng cách sử dụng các cuộc gọi của hệ điều hành. Một vấn đề khác là chỉ có một yêu cầu được xử lý tại một thời điểm. Nếu tệp lớn, các yêu cầu khác sẽ bị chặn trong khi nó được truyền.

Một cải tiến rõ ràng (được dùng bởi mọi máy chủ Web) là duy trì bộ nhớ đệm trong bộ nhớ của n tập tin mới đọc nhất hoặc một số GB nội dung nhất định. Trước khi vào đĩa để lấy tập tin, máy chủ kiểm tra bộ nhớ đệm. Nếu tập tin ở đó, nó có thể được phục vụ trực tiếp từ bộ nhớ, do đó loại bỏ quyền truy cập đĩa. Mặc dù bộ nhớ đệm hiệu quả đòi hỏi một lượng lớn bộ nhớ chính và một số thời gian xử lý thêm để kiểm tra bộ nhớ đệm và quản lý nội dung của nó, nhưng việc tiết kiệm thời gian gần như luôn xứng đáng với chi phí và chi phí.

Để giải quyết vấn đề phục vụ nhiều yêu cầu cùng một lúc, một chiến lược là làm cho máy chủ đa luồng. Trong một thiết kế, máy chủ bao gồm một mô-đun giao diện điều khiển chấp nhận tất cả các yêu cầu đến và các mô-đun xử lý k, như trong Hình 7-22. Mô-đun này có thể được sử dụng để xử lý các yêu cầu đến.

/$k + 1$
/
các thread đều thuộc về cùng một tiến trình, vì vậy các mô-đun xử lý đều có quyền truy cập vào bộ nhớ đệm trong không gian địa chỉ của tiến trình. Khi có yêu cầu, giao diện điều khiển chấp nhận nó và xây dựng một bản ghi ngắn mô tả nó. Sau đó nó chuyển bản ghi cho một trong các mô-đun xử lý.

Môđun xử lý trước tiên kiểm tra bộ nhớ tạm để xem đối tượng đã yêu cầu có mặt hay không. Nếu có, nó cập nhật bản ghi để thêm một con trỏ vào tập tin trong bản ghi. Nếu không có con trỏ, môđun xử lý bắt đầu thao tác trên đĩa để đọc nó vào bộ nhớ tạm (có thể loại bỏ tập tin khác được lưu tạm để có chỗ cho nó ). Khi tập tin được gửi vào từ đĩa, nó được đưa vào bộ nhớ tạm và cũng được gửi lại cho ứng dụng khách.

![](images/ca30c6fca3eacd30de99cab4032e7bf6d8214e9e0b0e3259f2bab8a5019ea3d6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Khách hàng -->|Yêu cầu| Máy chủ
Máy chủ -->|Phản hồi| Giao diện người dùng
FrontEnd --> TreatmentModule["Xử lý mô-đun (luồng)"]
FrontEnd --> Máy chủ
Máy chủ --> Bộ nhớ đệm["Cache"]
Bộ nhớ đệm --> Đĩa["Disk"]
Máy chủ --> Máy chủ
Mô-đun xử lý -->|Phản hồi| Giao diện người dùng
Máy chủ -->|Phản hồi| Giao diện người dùng
Máy chủ -->|Phản hồi| Giao diện người dùng
Máy chủ -->|Phản hồi| Giao diện người dùng
```
</details>

Hình 7-22. Một máy chủ Web đa luồng với giao diện người dùng và các mô-đun xử lý.

Ưu điểm của cách tiếp cận này là trong khi một hoặc nhiều mô-đun xử lý bị chặn khi chờ một hoạt động trên đĩa hoặc mạng hoàn thành (và do đó không tốn thời gian CPU), các mô-đun khác có thể hoạt động tích cực theo yêu cầu khác.Với các mô-đun xử lý k, thông lượng có thể cao hơn k lần so với một máy chủ một luồng.Tất nhiên, khi đĩa hoặc mạng là yếu tố giới hạn, cần phải có nhiều đĩa hoặc mạng nhanh hơn để có bất kỳ cải tiến thực sự nào so với mô hình một luồng.

Về cơ bản, mọi kiến trúc Web hiện đại đều được thiết kế như trên, với sự phân chia giữa giao diện người dùng và giao diện người dùng phía sau.Máy chủ Web giao diện người dùng phía trước thường được gọi là proxy ngược, vì nó lấy nội dung từ các máy chủ khác (thường là giao diện người dùng phía sau) và phục vụ các đối tượng đó cho khách hàng.Proxy được gọi là proxy " ngược " vì nó hoạt động thay mặt cho các máy chủ, trái ngược với hoạt động thay mặt khách hàng.

Khi tải trang web, trước tiên, một trình khách thường sẽ được hướng (sử dụng DNS) đến proxy ngược (tức là máy chủ front end), sẽ bắt đầu trả lại các đối tượng tĩnh cho trình duyệt Web của trình khách để nó có thể bắt đầu tải một số nội dung trang nhanh nhất có thể.Trong khi các đối tượng (thường là tĩnh) đang tải, đầu cuối có thể thực hiện các hoạt động phức tạp (ví dụ: thực hiện tìm kiếm trên Web, tìm kiếm cơ sở dữ liệu hoặc tạo nội dung động), nó có thể phục vụ lại cho khách hàng thông qua proxy ngược khi các kết quả và nội dung đó trở nên có sẵn.

# 7.3.2 Đối tượng web tĩnh

Nền tảng của Web là chuyển các trang web từ máy chủ sang máy khách. Ở dạng đơn giản nhất, các đối tượng Web là tĩnh. Tuy nhiên, ngày nay, hầu hết mọi trang web mà bạn xem trên Web đều sẽ có một số nội dung động, nhưng ngay cả trên các trang Web động, một lượng đáng kể nội dung (ví dụ: logo, bảng kiểu dáng, tiêu đề và chân trang) vẫn là tĩnh. Các đối tượng tĩnh chỉ là các tệp nằm trên một số máy chủ, tự xuất hiện theo cùng một cách mỗi lần chúng được lấy và xem. Chúng có thể được lấy từ các trang web khác, nhưng không phải là các trang web khác.

thường có thể tuân theo bộ nhớ đệm, đôi khi trong một thời gian rất dài, và do đó thường được đặt trên các bộ nhớ đệm đối tượng gần với người dùng.Chỉ vì chúng tĩnh không có nghĩa là các trang bị trơ tại trình duyệt, tuy nhiên.Video là một đối tượng tĩnh, ví dụ.

Như đã đề cập trước đó, ngôn ngữ chung của Web, trong đó hầu hết các trang được viết ra, là HTML. Trang chủ của các giảng viên đại học thường là các đối tượng tĩnh; trong một số trường hợp, các công ty có thể có các trang Web động, nhưng kết quả cuối cùng của quá trình thế hệ động là một trang viết bằng HTML. HTML (Ngôn ngữ đánh dấu siêu văn bản) được giới thiệu với Web. Nó cho phép người dùng tạo ra các trang Web bao gồm văn bản, đồ họa, video, con trỏ tới các trang Web khác, và nhiều thứ khác nữa. HTML là một ngôn ngữ đánh dấu, hoặc ngôn ngữ mô tả cách định dạng tài liệu. Thuật ngữ " đánh dấu " xuất phát từ thời xa xưa khi các biên tập viên đánh dấu tài liệu để thông báo cho nhà in-ngày đó là con người-các phông chữ cần sử dụng, và nhiều thứ khác nữa. Các ngôn ngữ đánh dấu do đó chứa các lệnh rõ ràng để định dạng. Ví dụ, trong HTML, <b> có nghĩa là bắt đầu chế độ in đậm, và </b> có nghĩa là để lại chế độ in đậm. Ngoài ra, <h1> có nghĩa là bắt đầu một tiêu đề cấp 1 ở đây. LaTeX và TeX là những ví dụ khác về ngôn ngữ đánh dấu mà các tác giả học thuật đều biết đến. Ngược lại, Microsoft Word không phải là ngôn ngữ đánh dấu vì các lệnh định dạng không được nhúng trong văn bản.

Ưu điểm chính của ngôn ngữ đánh dấu so với ngôn ngữ không đánh dấu rõ ràng là nó phân tách nội dung khỏi cách trình bày. Hầu hết các trang web hiện đại sử dụng các trang kiểu để xác định kiểu chữ, màu sắc, kích thước, đệm và nhiều thuộc tính khác của văn bản, danh sách, bảng, tiêu đề, quảng cáo và các yếu tố trang khác. Các trang kiểu được viết bằng ngôn ngữ CSS (Cascading Style Sheets-Trang kiểu xếp chồng).

Khi đó, việc viết trình duyệt rất đơn giản: trình duyệt chỉ cần hiểu các lệnh đánh dấu và bảng kiểu dáng, rồi áp dụng chúng vào nội dung. Gắn tất cả các lệnh đánh dấu vào mỗi tập tin HTML và chuẩn hóa chúng, bất kỳ trình duyệt Web nào cũng có thể đọc và định dạng lại bất kỳ trang web nào. Điều này rất quan trọng vì một trang web có thể được tạo ra trong một trình duyệt khác.

/$3840 \times 2160$
/
cửa sổ có màu 24-bit trên một máy tính cao cấp nhưng có thể phải được hiển thị trong một

/$640 \times 320$
/
Nếu bạn muốn mở một cửa sổ trên điện thoại di động, việc mở rộng theo đường thẳng là một ý tưởng tồi bởi vì khi đó các chữ cái sẽ quá nhỏ đến nỗi không ai có thể đọc được.

Mặc dù chắc chắn có thể viết tài liệu như thế này với bất kỳ trình soạn thảo văn bản đơn giản nào và nhiều người đã làm như vậy, nhưng cũng có thể sử dụng trình xử lý văn bản hoặc trình biên tập HTML đặc biệt thực hiện hầu hết công việc (nhưng tương ứng cho người dùng ít kiểm soát trực tiếp hơn các chi tiết của kết quả cuối cùng). cũng có nhiều chương trình có sẵn để thiết kế trang web, chẳng hạn như Adobe Dreamweaver.

# 7.3.3 Trang web động và ứng dụng web

Các mô hình trang tĩnh chúng tôi đã sử dụng cho đến nay điều trị các trang như tài liệu (truyền thông) được liên kết thuận tiện với nhau. Nó là một mô hình tốt trở lại trong những ngày đầu của Web, như lượng lớn thông tin đã được đưa trực tuyến. Ngày nay, các tài liệu này được sử dụng để làm việc với các trang web.

Phần lớn sự phấn khích xung quanh Web là sử dụng nó cho các ứng dụng và dịch vụ.Ví dụ bao gồm mua sản phẩm trên các trang thương mại điện tử, tìm kiếm danh mục thư viện, khám phá bản đồ, đọc và gửi email và hợp tác trên tài liệu.

Những ứng dụng mới này cũng giống như phần mềm ứng dụng thông thường (ví dụ: trình đọc thư và trình xử lý văn bản).

Để hoạt động như một ứng dụng, các trang web không còn tĩnh nữa. Nội dung động là cần thiết. Ví dụ, một trang trong danh mục thư viện nên phản ánh những cuốn sách nào hiện có và những cuốn nào đã được kiểm tra và do đó không có sẵn. Tương tự, một trang thị trường chứng khoán hữu ích sẽ cho phép người dùng tương tác với trang để xem giá cổ phiếu trong các khoảng thời gian khác nhau và tính toán lãi lỗ. Như những ví dụ trên cho thấy, nội dung động có thể được tạo ra bởi các chương trình chạy trên máy chủ hoặc trình duyệt (hoặc ở cả hai nơi).

Tình huống chung như hình 7-23. Ví dụ, xem xét dịch vụ bản đồ cho phép người dùng nhập địa chỉ đường phố và trình bày bản đồ vị trí tương ứng. Khi có yêu cầu vị trí, máy chủ Web phải dùng chương trình tạo trang hiển thị bản đồ vị trí từ cơ sở dữ liệu đường phố và thông tin địa lý khác. Hành động này được hiển thị từ bước 1 đến bước 3. Yêu cầu (bước 1) khiến chương trình chạy trên máy chủ. Chương trình tham khảo cơ sở dữ liệu để tạo trang thích hợp (bước 2) và trả lại trình duyệt

![](images/e866838199d69c6480b7dd3b3005283d608cb01235bf76db0c4b301fa331c06e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Người dùng"] --> B["Trang web"]
B --> C["Chương trình"]
C --> D["DB"]
D --> E["Chương trình"]
E --> F["Chương trình"]
F --> G["Máy chủ web"]
G --> H["Cơ sở dữ liệu"]
B <--> I["Trình duyệt web"]
C <--> J["1"]
C <--> K["3"]
C <--> L["5"]
C <--> M["7"]
D <--> N["2"]
D <--> O["6"]
```
</details>

Hình 7-23. Các trang động.

Tuy nhiên, nội dung động còn có nhiều hơn. Trang được trả về có thể chứa chương trình chạy trong trình duyệt. Trong ví dụ sơ đồ của chúng ta, chương trình

Chương trình sẽ cho phép người dùng tìm đường và khám phá các khu vực gần đó ở các mức độ chi tiết khác nhau. Nó sẽ cập nhật trang, thu nhỏ hoặc thu nhỏ theo chỉ dẫn của người dùng (bước 4 ). Để xử lý một số tương tác, chương trình có thể cần thêm dữ liệu từ máy chủ. Trong trường hợp này, chương trình sẽ gửi yêu cầu đến máy chủ (bước 5) để lấy thêm thông tin từ cơ sở dữ liệu (bước 6) và trả lời (bước 7 ). Sau đó chương trình sẽ tiếp tục cập nhật trang (bước 4 ). Yêu cầu và phản hồi xảy ra trong nền; người dùng thậm chí có thể không nhận ra chúng vì URL và tiêu đề trang thường không thay đổi. Bằng cách thêm các chương trình phía máy khách, trang có thể trình bày giao diện phản hồi nhanh hơn so với chỉ với các chương trình phía máy chủ.

# Tạo trang web động phía máy chủ

Hãy xem xét ngắn gọn trường hợp tạo nội dung bên máy chủ. Khi người dùng nhấp vào liên kết dạng biểu mẫu, ví dụ để mua gì đó, một yêu cầu được gửi đến máy chủ tại địa chỉ URL được chỉ ra với biểu mẫu cùng nội dung biểu mẫu do người dùng điền. Dữ liệu này phải được đưa cho chương trình hay kịch bản để xử lý. Như vậy, địa chỉ URL xác định chương trình cần chạy; dữ liệu được cung cấp cho chương trình làm đầu vào. Trang được trả về bởi yêu cầu này phụ thuộc vào điều gì xảy ra trong quá trình xử lý. Nó không cố định như một trang tĩnh. Nếu đơn hàng thành công, trang trả về có thể đưa ra ngày giao hàng dự kiến. Nếu không thành công, trang trả về có thể nói rằng các tiện ích được yêu cầu hết hàng hoặc thẻ tín dụng không hợp lệ vì lý do nào đó.

Cách thức chính xác để máy chủ chạy một chương trình thay vì lấy một tập tin phụ thuộc vào thiết kế của máy chủ Web. Nó không được chỉ định bởi chính các giao thức Web. Điều này là do giao diện có thể là độc quyền và trình duyệt không cần biết chi tiết. Đối với trình duyệt, nó chỉ đơn giản là đưa ra yêu cầu và lấy một trang.

Tuy nhiên, các API tiêu chuẩn đã được phát triển cho các máy chủ Web để gọi chương trình. Sự tồn tại của các giao diện này giúp các nhà phát triển dễ dàng mở rộng các máy chủ khác nhau với các ứng dụng Web. Chúng tôi sẽ xem xét ngắn gọn hai API để cho bạn biết chúng đòi hỏi những gì.

API đầu tiên là phương pháp xử lý yêu cầu trang động, sẵn sàng từ khi Web ra đời. Nó được gọi là CGI (giao diện cổng thông thường) và được định nghĩa trong RFC 3875. CGI cung cấp một giao diện cho phép các máy chủ Web nói chuyện với các chương trình và tập lệnh hậu phương có thể chấp nhận đầu vào (ví dụ, từ biểu mẫu) và tạo các trang HTML để đáp ứng. Những chương trình này có thể được viết bằng bất kỳ ngôn ngữ nào thuận tiện cho nhà phát triển, thường là ngôn ngữ kịch bản để dễ phát triển. Chọn Python, Ruby, Perl hoặc ngôn ngữ ưa thích của bạn.

Theo quy ước, chương trình được gọi qua CGI sống trong một thư mục tên là cgi-bin, có thể nhìn thấy trong địa chỉ URL. Máy phục vụ ánh xạ một yêu cầu đến thư mục này đến một tên chương trình, và thực hiện chương trình đó như một tiến trình riêng. Nó cung cấp bất kỳ dữ liệu nào được gửi với yêu cầu làm đầu vào cho chương trình. Đầu ra của chương trình cho một trang Mạng được trả về trình duyệt.

API thứ hai khá khác biệt. Cách tiếp cận ở đây là nhúng các tập lệnh nhỏ vào trang HTML và để máy phục vụ thực thi chúng để tạo ra trang. Một ngôn ngữ phổ biến để viết các tập lệnh này là PHP (PHP: Bộ tiền xử lý siêu văn bản ). Để sử dụng nó, máy phục vụ phải hiểu PHP, cũng như trình duyệt phải hiểu CSS để giải thích trang web bằng các bảng kiểu dáng. Thông thường, máy phục vụ nhận diện trang web chứa PHP từ phần mở rộng tập tin php thay vì html hoặc htm. PHP dễ sử dụng hơn CGI và được sử dụng rộng rãi.

Mặc dù PHP dễ sử dụng, nó thực sự là một ngôn ngữ lập trình mạnh mẽ để giao tiếp với Web và cơ sở dữ liệu máy chủ. Nó có các biến, chuỗi, mảng, và hầu hết các cấu trúc điều khiển được tìm thấy trong C, nhưng I/O mạnh hơn nhiều so với chỉ printf. PHP là mã nguồn mở, có sẵn miễn phí và được sử dụng rộng rãi. Nó được thiết kế đặc biệt để hoạt động tốt với Apache, cũng là mã nguồn mở và là máy chủ Web được sử dụng rộng rãi nhất thế giới.

# Tạo trang web động phía máy khách

Tập lệnh PHP và CGI giải quyết vấn đề xử lý dữ liệu nhập và tương tác với cơ sở dữ liệu trên máy phục vụ. Chúng đều có thể chấp nhận thông tin đến từ biểu mẫu, tra cứu thông tin trong một hay nhiều cơ sở dữ liệu, và tạo trang HTML với kết quả. Không có tập lệnh nào có thể đáp ứng chuyển động của chuột hay tương tác trực tiếp với người dùng. Vì mục đích này, cần có tập lệnh nhúng vào trang HTML, được thực hiện trên máy khách hơn là máy phục vụ. Bắt đầu với HTML 4.0, tập lệnh như thế được phép dùng thẻ <văn lệnh>. Chuẩn HTML hiện thời thường được gọi là HTML5. HTML5 có nhiều tính năng cú pháp mới để kết hợp đa phương tiện và nội dung đồ họa, gồm thẻ <video>, <audio>, và <canvas>. Đáng chú ý là phần tử canvas tạo điều kiện cho việc vẽ động các hình dạng hai chiều và ảnh mảng ảnh. Thú vị là phần tử canvas cũng có nhiều điều cần cân nhắc về tính riêng tư, vì thuộc tính canvas HTML thường là duy nhất trên các thiết bị khác nhau. Sự quan tâm về tính riêng tư là quan trọng, vì tính riêng của các mảng trên thiết bị người dùng riêng lẻ cho phép nhà khai thác Web theo dõi người dùng, ngay cả khi người dùng xoá mọi cookie theo dõi và tập lệnh theo dõi khối.

Ngôn ngữ kịch bản phổ biến nhất cho phía máy khách là JavaScript, vì vậy bây giờ chúng ta sẽ xem xét nhanh chóng. Nhiều cuốn sách đã được viết về nó (ví dụ: Coding, 2019; và Atencio, 2020). mặc dù có sự giống nhau về tên, JavaScript gần như không liên quan gì đến ngôn ngữ lập trình Java. Giống như các ngôn ngữ kịch bản khác, nó là ngôn ngữ cấp cao. Ví dụ, trong một dòng JavaScript, có thể bật một hộp thoại, chờ nhập văn bản và lưu trữ chuỗi kết quả trong một biến. Các tính năng cấp cao như thế này khiến JavaScript trở nên lý tưởng để thiết kế các trang web tương tác. Mặt khác, thực tế là nó biến đổi nhanh hơn một con ruồi giấm bị mắc kẹt trong máy X-quang khiến việc viết các chương trình JavaScript hoạt động trên tất cả các nền tảng trở nên khó khăn, nhưng có thể một ngày nào đó nó sẽ ổn định.

Cần hiểu rằng mặc dù PHP và JavaScript trông giống nhau ở chỗ chúng nhúng mã vào tập tin HTML, nhưng chúng được xử lý hoàn toàn khác nhau. Với PHP, sau khi người dùng nhấn nút gửi đi, trình duyệt thu thập thông tin thành một chuỗi dài và gửi nó đến máy chủ như một yêu cầu cho trang PHP. Máy chủ tải tập tin PHP và thực thi kịch bản PHP được nhúng để tạo ra một trang HTML mới. Trang đó được gửi trở lại trình duyệt để hiển thị. Trình duyệt thậm chí không thể chắc chắn rằng nó được tạo bởi một chương trình. Quá trình xử lý này được hiển thị từ bước 1 đến bước 4 trong Hình 7-24 (a).

![](images/047fe9373aefc07ecaa8ae3ab79b7a6c5f2113921be0cb0d0aceb00c9fcd6198.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Người dùng -->|1| Trình duyệt
Trình duyệt -->|2| Máy chủ
Máy chủ -->|3| mô-đun PHP
Mô-đun PHP --|4| người dùng
```
</details>

![](images/72e3fd1aeb6468812a2f117756b7a805028e7a1d21b52fd9d814ca9efb8145a6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Người dùng"] --> B["JavaScript"]
B --> C["1"]
B --> D["2"]
C --> E["Trình duyệt"]
D --> E
```
</details>

![](images/0a6d3c5d0031e60ea3016dbdb31207f5481839884cc982c53733c107031e8066.jpg)  
Hình 7-24. (a) Viết kịch bản phía máy chủ với PHP. (b) Viết kịch bản phía khách với JavaScript.

Với JavaScript, khi nhấn nút gửi đi, trình duyệt giải thích một hàm JavaScript có trên trang. Mọi việc được làm cục bộ, bên trong trình duyệt. Không có liên lạc với máy phục vụ. Xử lý này được hiển thị như bước 1 và 2 trong Hình 7-24 (b ). Kết quả được hiển thị gần như ngay lập tức, còn với PHP có thể trễ vài giây trước khi HTML được tạo ra đến máy khách.

Sự khác biệt này không có nghĩa là JavaScript tốt hơn PHP. Việc sử dụng chúng hoàn toàn khác nhau. PHP được sử dụng khi cần tương tác với cơ sở dữ liệu trên máy chủ. JavaScript (và các ngôn ngữ khác phía máy khách) được sử dụng khi tương tác với người dùng tại máy khách. Chắc chắn có thể kết hợp chúng, như chúng ta sẽ thấy trong phần sau.

# 7.3.4 HTTP và HTTPS

Giờ đây, khi đã hiểu về nội dung và ứng dụng Web, đã đến lúc xem xét giao thức được dùng để vận chuyển tất cả thông tin này giữa máy chủ và máy khách Web. Đó là HTTP (Giao thức truyền siêu văn bản) như được nêu trong RFC 2616. Trước khi đi vào quá nhiều chi tiết, cần lưu ý một số điểm khác biệt giữa HTTP và bản sao an toàn của nó, HTTPS (Giao thức truyền siêu văn bản bảo mật ). Cả hai giao thức về cơ bản đều truy xuất đối tượng theo cùng một cách, và chuẩn HTTP để truy xuất đối tượng Web đang phát triển độc lập về cơ bản với bản sao an toàn của nó, vốn sử dụng giao thức HTTP trên một giao thức vận chuyển an toàn gọi là TLS (Bảo mật lớp vận chuyển ). Trong chương này, chúng ta sẽ tập trung vào chi tiết giao thức của HTTP và cách nó phát triển từ khi còn là một phần của hệ thống Web.

Chương 8 sẽ nói chi tiết hơn về TLS, một giao thức vận chuyển HTTP, tạo thành cái mà chúng ta gọi là HTTPS. Trong phần còn lại của phần này, chúng ta sẽ nói về HTTP; bạn có thể nghĩ về HTTPS đơn giản như HTTP được vận chuyển qua TLS.

# Tổng quan

HTTP là giao thức đáp ứng yêu cầu đơn giản; các phiên bản HTTP thông thường thường chạy qua TCP, mặc dù phiên bản HTTP hiện đại nhất, HTTP/3, bây giờ cũng thường chạy qua UDP. Nó chỉ định những thông điệp nào khách hàng có thể gửi đến máy chủ và những phản hồi nào họ nhận lại. Tiêu đề yêu cầu và phản hồi được đưa ra theo ASCII, giống như trong SMTP. Nội dung được đưa ra theo định dạng giống MIME, cũng giống như trong SMTP. Mô hình đơn giản này chịu trách nhiệm một phần cho sự thành công ban đầu của Web, vì nó làm cho việc phát triển và triển khai dễ dàng.

Trong phần này chúng ta sẽ xem xét các thuộc tính quan trọng hơn của HTTP như nó được dùng ngày nay. Trước khi đi vào chi tiết, chúng ta sẽ lưu ý rằng cách nó được dùng trong Internet đang phát triển. HTTP là một giao thức lớp ứng dụng vì nó chạy trên TCP và có liên hệ chặt chẽ với Web. Đó là lí do tại sao chúng ta sẽ đề cập đến nó trong chương này. Theo một nghĩa khác, HTTP đang trở nên giống giao thức vận chuyển hơn, cung cấp một cách cho các tiến trình giao tiếp nội dung qua ranh giới của các mạng khác nhau. Các tiến trình này không nhất thiết phải là trình duyệt Web và máy chủ Web. Một trình phát đa phương tiện có thể dùng HTTP để nói chuyện với máy chủ và yêu cầu thông tin album. Phần mềm diệt vi-rút có thể dùng HTTP để tải các bản cập nhật mới nhất. Các nhà phát triển có thể dùng HTTP để lấy các tập tin dự án. Các sản phẩm điện tử tiêu dùng như khung ảnh số thường dùng máy chủ HTTP nhúng làm giao diện với thế giới bên ngoài. Giao tiếp giữa máy móc với máy móc ngày càng chạy qua HTTP. Ví dụ, máy chủ hãng hàng không có thể liên lạc với máy chủ cho thuê xe và đặt xe, tất cả như một phần của gói du lịch hãng hàng không đang cung cấp.

# Phương thức

Mặc dù HTTP được thiết kế để sử dụng trong Web, nó đã được cố ý thực hiện tổng quát hơn mức cần thiết với một con mắt cho các mục đích sử dụng hướng đối tượng trong tương lai. Vì lý do này, các hoạt động, được gọi là phương pháp, ngoài việc chỉ yêu cầu một trang Web được hỗ trợ.

Mỗi yêu cầu bao gồm một hay nhiều dòng văn bản ASCII, với từ đầu tiên trên dòng đầu là tên của phương pháp được yêu cầu. Các phương pháp dựng sẵn được liệt kê trong Hình 7-25. Tên nhạy với chữ hoa/thường, nên GET được cho phép nhưng không nhận được.

Phương pháp GET yêu cầu máy chủ gửi trang. (Khi chúng ta nói "trang", chúng ta có nghĩa là "đối tượng" trong trường hợp tổng quát nhất, nhưng nghĩ về trang như nội dung của tệp là đủ để hiểu các khái niệm.) Trang được mã hoá phù hợp trong

<table><tr><td>Method</td><td>Description</td></tr><tr><td>GET</td><td>Read a Web page</td></tr><tr><td>HEAD</td><td>Read a Web page&#x27;s header</td></tr><tr><td>POST</td><td>Append to a Web page</td></tr><tr><td>PUT</td><td>Store a Web page</td></tr><tr><td>DELETE</td><td>Remove the Web page</td></tr><tr><td>TRACE</td><td>Echo the incoming request</td></tr><tr><td>CONNECT</td><td>Connect through a proxy</td></tr><tr><td>OPTIONS</td><td>Query options for a page</td></tr></table>

Hình 7-25. Các phương thức yêu cầu HTTP tích hợp.

MIME. Phần lớn các yêu cầu cho máy phục vụ Mạng là GET và cú pháp rất đơn giản. Dạng GET thông thường là

GET tên tệp HTTP/1.1

trong đó tên tập tin đặt tên trang cần lấy và 1.1 là phiên bản giao thức.

Phương pháp HEAD chỉ yêu cầu phần đầu thư, không có trang thật. Phương pháp này có thể được dùng để thu thập thông tin cho mục đích lập chỉ mục, hoặc chỉ để kiểm tra URL có hợp lệ hay không.

Phương pháp POST được dùng khi gửi biểu mẫu. Giống GET, nó có một địa chỉ URL, nhưng thay vì chỉ lấy một trang, nó tải dữ liệu lên máy chủ (tức là nội dung của biểu mẫu hay tham số). sau đó máy chủ làm gì đó với dữ liệu phụ thuộc vào địa chỉ URL, gắn dữ liệu vào đối tượng theo khái niệm. Ảnh hưởng có thể là mua một mục, ví dụ, hoặc gọi một thủ tục. Cuối cùng, phương pháp trả về một trang chỉ ra kết quả.

Những phương pháp còn lại không được dùng nhiều để duyệt Mạng. Phương pháp PUT ngược với GET: thay vào đọc trang, nó ghi trang. Phương pháp này có thể xây dựng một tập hợp các trang Mạng trên máy phục vụ từ xa. Phần thân của yêu cầu chứa trang. Nó có thể được mã hóa bằng MIME, trong trường hợp đó, những dòng theo sau PUT có thể chứa phần đầu xác thực, để chứng minh rằng người gọi thật sự có quyền thực hiện thao tác đã yêu cầu.

DELETE làm điều bạn có thể mong đợi: nó gỡ bỏ trang, hoặc ít nhất nó ngụ ý rằng máy phục vụ Mạng đã đồng ý gỡ bỏ trang. Cũng như PUT, xác thực và quyền hạn đóng vai trò chính ở đây.

Phương pháp TRACE dùng để gỡ lỗi. Nó chỉ thị máy phục vụ gửi lại yêu cầu. Phương pháp này có ích khi yêu cầu không được xử lý đúng, và ứng dụng khách muốn biết yêu cầu nào mà máy phục vụ đã nhận.

Phương pháp CONNECT cho phép người dùng kết nối với máy chủ Web thông qua một thiết bị trung gian, chẳng hạn như bộ đệm Web.

Phương pháp OPTIONS cung cấp một cách để ứng dụng khách truy vấn máy chủ cho một trang và có được các phương pháp và tiêu đề có thể được sử dụng với trang đó.

Mỗi yêu cầu đều nhận được phản hồi bao gồm dòng trạng thái và có thể cả thông tin bổ sung (ví dụ: toàn bộ hoặc một phần trang web).

<table><tr><td>Code</td><td>Meaning</td><td>Examples</td></tr><tr><td>1xx</td><td>Information</td><td>100 = server agrees to handle client&#x27;s request</td></tr><tr><td>2xx</td><td>Success</td><td>200 = request succeeded; 204 = no content present</td></tr><tr><td>3xx</td><td>Redirection</td><td>301 = page moved; 304 = cached page still valid</td></tr><tr><td>4xx</td><td>Client error</td><td>403 = forbidden page; 404 = page not found</td></tr><tr><td>5xx</td><td>Server error</td><td>500 = internal server error; 503 = try again later</td></tr></table>

Hình 7-26. Các nhóm phản hồi mã trạng thái.

Mã 1xx hiếm khi được dùng trong thực tế. Mã 2xx có nghĩa là yêu cầu đã được xử lý thành công và nội dung (nếu có) đang được trả về. Mã 3xx bảo khách hàng tìm kiếm ở nơi khác, hoặc dùng một địa chỉ Mạng khác, hoặc trong bộ nhớ tạm của nó (sẽ thảo luận sau ). Mã 4xx có nghĩa là yêu cầu bị lỗi do lỗi khách hàng, như yêu cầu không hợp lệ, hoặc trang không tồn tại. Cuối cùng, lỗi 5xx có nghĩa là máy phục vụ có vấn đề nội bộ, hoặc do lỗi trong mã hoặc do quá tải tạm thời.

# Tiêu đề thư

Dòng yêu cầu (ví dụ: dòng theo phương pháp GET) có thể được theo sau bởi những dòng bổ sung với nhiều thông tin hơn. Chúng được gọi là tiêu đề yêu cầu. Thông tin này có thể được so sánh với tham số của một cuộc gọi thủ tục. Các phản hồi cũng có thể có tiêu đề phản hồi. Một số tiêu đề có thể được sử dụng theo cả hai hướng. Một lựa chọn quan trọng hơn được đưa ra trong Hình 7-27. Danh sách này không ngắn, vì vậy, bạn có thể tưởng tượng rằng thường có nhiều tiêu đề cho mỗi yêu cầu và phản hồi.

Tiêu đề User-Agent cho phép ứng dụng khách thông báo cho máy chủ về việc triển khai trình duyệt của nó (ví dụ: Mozilla/5.0 và Chrome/74.0.3729.169). thông tin này rất hữu ích để cho máy chủ điều chỉnh phản hồi của họ cho trình duyệt, vì các trình duyệt khác nhau có thể có khả năng và hành vi khác nhau.

Bốn tiêu đề Chấp nhận cho máy phục vụ biết những gì khách hàng sẵn sàng chấp nhận trong trường hợp nó có một danh mục giới hạn những gì được chấp nhận. Tiêu đề đầu tiên chỉ định kiểu MIME được chào đón (v. d. văn bản/html).

<table><tr><td>Header</td><td>Type</td><td>Contents</td></tr><tr><td>User-Agent</td><td>Request</td><td>Information about the browser and its platform</td></tr><tr><td>Accept</td><td>Request</td><td>The type of pages the client can handle</td></tr><tr><td>Accept-Charset</td><td>Request</td><td>The character sets that are acceptable to the client</td></tr><tr><td>Accept-Encoding</td><td>Request</td><td>The page encodings the client can handle</td></tr><tr><td>Accept-Language</td><td>Request</td><td>The natural languages the client can handle</td></tr><tr><td>If-Modified-Since</td><td>Request</td><td>Time and date to check freshness</td></tr><tr><td>If-None-Match</td><td>Request</td><td>Previously sent tags to check freshness</td></tr><tr><td>Host</td><td>Request</td><td>The server&#x27;s DNS name</td></tr><tr><td>Authorization</td><td>Request</td><td>A list of the client&#x27;s credentials</td></tr><tr><td>Referrer</td><td>Request</td><td>The previous URL from which the request came</td></tr><tr><td>Cookie</td><td>Request</td><td>Previously set cookie sent back to the server</td></tr><tr><td>Set-Cookie</td><td>Response</td><td>Cookie for the client to store</td></tr><tr><td>Server</td><td>Response</td><td>Information about the server</td></tr><tr><td>Content-Encoding</td><td>Response</td><td>How the content is encoded (e.g., gzip)</td></tr><tr><td>Content-Language</td><td>Response</td><td>The natural language used in the page</td></tr><tr><td>Content-Length</td><td>Response</td><td>The page&#x27;s length in bytes</td></tr><tr><td>Content-Type</td><td>Response</td><td>The page&#x27;s MIME type</td></tr><tr><td>Content-Range</td><td>Response</td><td>Identifies a portion of the page&#x27;s content</td></tr><tr><td>Last-Modified</td><td>Response</td><td>Time and date the page was last changed</td></tr><tr><td>Expires</td><td>Response</td><td>Time and date when the page stops being valid</td></tr><tr><td>Location</td><td>Response</td><td>Tells the client where to send its request</td></tr><tr><td>Accept-Ranges</td><td>Response</td><td>Indicates the server will accept byte range requests</td></tr><tr><td>Date</td><td>Both</td><td>Date and time the message was sent</td></tr><tr><td>Range</td><td>Both</td><td>Identifies a portion of a page</td></tr><tr><td>Cache-Control</td><td>Both</td><td>Directives for how to treat caches</td></tr><tr><td>ETag</td><td>Both</td><td>Tag for the contents of the page</td></tr><tr><td>Upgrade</td><td>Both</td><td>The protocol the sender wants to switch to</td></tr></table>

Hình 7-27. Một số tiêu đề tin nhắn HTTP.

Các tiêu đề If-Modified-Since và If-None-Match được dùng với bộ nhớ tạm. Chúng cho phép ứng dụng khách yêu cầu gửi một trang chỉ nếu bản sao được lưu tạm không còn hợp lệ. Chúng tôi sẽ mô tả bộ nhớ tạm trong thời gian ngắn.

Phần đầu của máy là tên máy phục vụ. Nó được lấy từ địa chỉ URL. Phần đầu này là bắt buộc. Nó được dùng vì một số địa chỉ IP có thể phục vụ nhiều tên DNS, và máy phục vụ cần một số cách để xác định máy nào cần gởi yêu cầu.

Phần đầu Xác thực cần thiết cho những trang được bảo vệ. Trong trường hợp này, ứng dụng khách có lẽ phải chứng minh nó có quyền xem trang đã yêu cầu. Phần đầu này được dùng trong trường hợp đó.

Ứng dụng khách dùng tiêu đề Referer [sic] (bị viết sai chính tả) để đưa ra địa chỉ Mạng đã tham chiếu đến địa chỉ Mạng đã yêu cầu. Thường thì đây là địa chỉ Mạng của trang trước. Tiêu đề này đặc biệt hữu ích để theo dõi trình duyệt Mạng, vì nó cho máy phục vụ biết cách ứng dụng khách đến trang.

Cookie là tập tin nhỏ mà máy chủ đặt trên máy khách để ghi nhớ thông tin sau này. Một ví dụ điển hình là trang web thương mại điện tử sử dụng cookie phía máy khách để theo dõi những gì khách hàng đã đặt hàng cho đến nay. Mỗi lần khách hàng thêm một mặt hàng vào giỏ hàng của mình, cookie sẽ được cập nhật để phản ánh mặt hàng mới được đặt hàng. Mặc dù cookie được xử lý theo RFC 2109 thay vì RFC 2616, nhưng chúng cũng có tiêu đề. Tiêu đề Set-Cookie là cách máy chủ gửi cookie cho khách hàng. Khách hàng dự kiến sẽ lưu cookie và trả lại nó khi có yêu cầu tiếp theo cho máy chủ bằng cách sử dụng tiêu đề Cookie. (Lưu ý rằng có đặc tả mới hơn cho cookie với tiêu đề mới hơn, RFC 2965, nhưng điều này phần lớn đã bị ngành công nghiệp từ chối và không được triển khai rộng rãi. )

Nhiều tiêu đề khác được sử dụng trong các phản hồi. Tiêu đề Server cho phép máy chủ xác định phần mềm xây dựng của nó nếu muốn. Năm tiêu đề tiếp theo, tất cả bắt đầu với Content-, cho phép máy chủ mô tả các thuộc tính của trang mà nó đang gửi.

Tiêu đề Last-Modified cho biết lần cuối trang được sửa đổi là khi nào, còn tiêu đề Expiration cho biết thời gian trang vẫn còn hiệu lực. Cả hai tiêu đề này đều đóng vai trò quan trọng trong bộ nhớ đệm trang.

Phần đầu Địa điểm được máy phục vụ dùng để thông báo cho khách hàng rằng nó nên thử một địa chỉ URL khác. Có thể dùng nếu trang đã di chuyển hoặc cho phép nhiều địa chỉ URL tham chiếu đến cùng một trang (có thể trên các máy phục vụ khác nhau ). Nó cũng được dùng cho các công ty có một trang Web chính trong miền com nhưng chuyển hướng khách hàng đến một trang quốc gia hoặc khu vực dựa vào địa chỉ IP hoặc ngôn ngữ ưa thích của họ.

Nếu một trang có kích cỡ lớn, một máy khách nhỏ có lẽ không muốn tất cả cùng một lúc. Một số máy phục vụ sẽ chấp nhận yêu cầu về phạm vi byte, để lấy trang theo nhiều đơn vị nhỏ. Phần đầu Chấp nhận-Các phạm vị thông báo máy phục vụ sẵn sàng xử lý việc này.

Bây giờ chúng ta đến với tiêu đề có thể được sử dụng theo cách nào. Tiêu đề Ngày có thể được sử dụng theo cả hai hướng và chứa thời gian và ngày tháng mà tin nhắn đã được gửi đi, trong khi tiêu đề Phạm vi cho biết phạm vi byte của trang được cung cấp bởi phản hồi.

Phần đầu ETag đưa ra một thẻ ngắn làm tên cho nội dung của trang. Nó được dùng để lưu tạm. Phần đầu Cache-Control đưa ra những chỉ dẫn rõ ràng khác về cách lưu tạm (hay thường hơn là cách không lưu tạm) các trang.

Cuối cùng, tiêu đề Upgrade được sử dụng để chuyển sang giao thức liên lạc mới, chẳng hạn như giao thức HTTP trong tương lai hoặc giao thức vận chuyển an toàn.Nó cho phép khách hàng thông báo những gì họ có thể hỗ trợ và máy chủ xác nhận những gì họ đang sử dụng.

# Bộ nhớ đệm

Mọi người thường quay trở lại các trang web mà họ đã xem trước đó và các trang web liên quan thường có cùng tài nguyên nhúng.Một số ví dụ là hình ảnh được sử dụng để điều hướng trên trang web, cũng như các bảng kiểu dáng phổ biến

Sẽ rất lãng phí nếu lấy tất cả các tài nguyên cho các trang này mỗi khi chúng được hiển thị bởi vì trình duyệt đã có một bản sao.

Việc quét các trang được lấy để dùng sau được gọi là bộ nhớ đệm. Ưu điểm là khi một trang được lưu trữ có thể được dùng lại, không cần phải truyền lại. HTTP có hỗ trợ tích hợp để giúp khách hàng nhận ra khi nào họ có thể dùng lại trang một cách an toàn. Hỗ trợ này cải thiện hiệu suất bằng cách giảm lưu lượng mạng và độ trễ. Sự cân bằng là trình duyệt phải lưu trữ các trang, nhưng gần như luôn luôn là một sự cân bằng đáng giá, vì bộ nhớ cục bộ không tốn kém. Các trang thường được giữ trên đĩa để có thể dùng khi trình duyệt chạy sau.

Vấn đề khó khăn với bộ nhớ tạm HTTP là làm thế nào để xác định rằng bản sao của trang đã lưu tạm trước đó giống trang đó nếu nó được lấy lại. Việc xác định này không thể được thực hiện chỉ từ địa chỉ URL. Lấy thí dụ, địa chỉ URL có thể cung cấp một trang hiển thị mục tin tức mới nhất. Nội dung của trang này sẽ được cập nhật thường xuyên, mặc dù địa chỉ URL vẫn còn. Ngoài ra, nội dung của trang có thể là danh sách các vị thần trong thần thoại Hy Lạp và La Mã. Trang này nên thay đổi ít nhanh hơn.

HTTP sử dụng hai chiến lược để giải quyết vấn đề này. Chúng được hiển thị trong Hình 7-28 dưới dạng xử lý giữa yêu cầu (bước 1) và phản hồi (bước 5 ). Chiến lược đầu tiên là xác nhận trang (bước 2 ). Bộ nhớ đệm được tham vấn, và nếu nó có bản sao của một trang cho URL đã yêu cầu mà được biết là mới (tức là vẫn còn hợp lệ) thì không cần lấy lại nó từ máy chủ. Thay vào đó, trang lưu trữ có thể được trả lại trực tiếp. Tiêu đề

![](images/f5868d02f354da4f7c7a9b846e518506344c0d2311d4294267677b12f61b9cc2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["1: Yêu cầu"] --> B["2: Kiểm tra thời hạn sử dụng"]
B --> C["3: GET có điều kiện"]
C --> D["4a: Chưa sửa đổi"]
D --> E["5: Phản hồi"]
E --> F["6: Phản hồi"]
F --> G["7: Chương trình"]
G --> H["8: Phản hồi"]
H --> I["9: Phản hồi"]
Tôi --> J["10: Phản hồi"]
J --> K["11: Phản hồi"]
K --> L["12: Phản hồi"]
L --> M["13: Phản hồi"]
M --> N["14: Phản hồi"]
N --> O["15: Phản hồi"]
O --> P["16: Phản hồi"]
P --> Q["17: Phản hồi"]
Q --> R["18: Phản hồi"]
R --> S["19: Phản hồi"]
S --> T["20: Phản hồi"]
T --> U["21: Phản hồi"]
U --> V["22: Phản hồi"]
V --> W["23: Phản hồi"]
W --> X["24: Phản hồi"]
X --> Y["25: Phản hồi"]
Y --> Z["26: Phản hồi"]
Z --> AA["27: Phản hồi"]
AA --> AB["28: Phản hồi"]
AB --> AC["29: Phản hồi"]
AC --> AD["30: Phản hồi"]
AD --> AE["31: Phản hồi"]
AE --> AF["32: Phản hồi"]
AF --> AG["33: Phản hồi"]
AG --> AH["34: Phản hồi"]
AH --> AI["35: Phản hồi"]
AI --> AJ["36: Phản hồi"]
AJ --> AK["37: Phản hồi"]
AK --> AL["38: Phản hồi"]
AL --> AM["39: Phản hồi"]
AM --> AN["40: Phản hồi"]
AN --> AO["41: Phản hồi"]
AO --> AP["42: Phản hồi"]
AP --> AQ["43: Phản hồi"]
AQ --> AR["44: Phản hồi"]
AR --> AS["45: Phản hồi"]
NHƯ --> AT["46: Phản hồi"]
AT --> AU["47: Phản hồi"]
AU --> AV["48: Phản hồi"]
AV --> AW["49: Phản hồi"]
AW --> AX["50: Phản hồi"]
```
</details>

Hình 7-28. Bộ nhớ đệm HTTP.

Tuy nhiên, không phải tất cả các trang đều đi kèm tiêu đề Hạn dùng (Waste Expiration) thuận tiện, cho biết khi nào trang cần được lấy lại. Suy cho cùng, việc dự đoán rất khó khăn-đặc biệt là về tương lai. Trong trường hợp này, trình duyệt có thể sử dụng phương pháp phỏng đoán. Ví dụ, nếu trang chưa được sửa đổi trong năm qua (như tiêu đề Last-Modified) thì có thể đặt cược khá an toàn rằng nó sẽ không thay đổi trong một giờ tới. Tuy nhiên, không có gì đảm bảo, và đây có thể là một lựa chọn tồi. Ví dụ, thị trường chứng khoán có thể đóng cửa trong ngày để trang sẽ không thay đổi trong nhiều giờ, nhưng nó sẽ thay đổi nhanh chóng khi phiên giao dịch tiếp theo bắt đầu. Do đó, khả năng lưu trữ của một trang có thể sẽ bị ảnh hưởng bởi sự thay đổi thời gian lưu trữ.

Vì lý do này, phương pháp phỏng đoán nên được sử dụng cẩn thận, mặc dù chúng thường có hiệu quả trong thực tế.

Tìm trang chưa hết hạn dùng bộ nhớ đệm có ích nhất, vì nó có nghĩa là máy phục vụ không cần liên lạc gì. Tiếc là không phải lúc nào cũng hoạt động được. Máy phục vụ phải dùng phần đầu Hạn dùng một cách thận trọng, vì có lẽ họ không chắc khi nào thì cập nhật trang. Như thế, bản sao bộ nhớ đệm có thể còn mới, còn khách hàng không biết.

Chiến lược thứ hai được dùng trong trường hợp này. Nó yêu cầu trình phục vụ xem bản sao lưu tạm còn hợp lệ không. Yêu cầu này là một điều kiện GET, và nó được hiển thị trong hình 7-28 như là bước 3. Nếu trình phục vụ biết bản sao lưu tạm còn hợp lệ, nó có thể gửi một trả lời ngắn để nói như vậy (bước 4a ). Nếu không, nó phải gửi trả lời đầy đủ (bước 4b).

Nhiều trường đầu trang được dùng để cho máy phục vụ kiểm tra xem bản sao lưu tạm còn hợp lệ không. Ứng dụng khách có thời gian một trang lưu tạm được cập nhật gần đây nhất từ đầu trang Last-Modified. Nó có thể gửi lần này đến máy phục vụ bằng đầu trang If-Modified-Since để hỏi trang đó nếu và chỉ nếu nó đã được thay đổi trong lúc đó. Có nhiều điều để nói về bộ nhớ tạm vì nó có ảnh hưởng lớn đến hiệu suất, nhưng đây không phải là nơi để nói. Không ngạc nhiên, có nhiều hướng dẫn trên Mạng mà bạn có thể tìm dễ dàng bằng cách tìm "bộ nhớ tạm Web ".

# HTTP/1 và HTTP/1.1

Cách thông thường để trình duyệt liên lạc với máy phục vụ là thiết lập kết nối TCP đến cổng 443 cho HTTPS (hoặc cổng 80 cho HTTP) trên máy phục vụ, mặc dù thủ tục này không cần thiết chính thức. Giá trị của việc sử dụng TCP là trình duyệt hay máy phục vụ không cần phải lo lắng về cách xử lý thư dài, độ tin cậy, hay kiểm soát tắc nghẽn. Tất cả những vấn đề này được xử lý bằng cách thực hiện TCP.

Trong thời kỳ đầu của Web, với HTTP/1.0, sau khi kết nối được thiết lập, một yêu cầu duy nhất được gửi đi và một phản hồi duy nhất được gửi lại. Sau đó, kết nối TCP được phát hành. Trong một thế giới mà trang web điển hình chỉ bao gồm toàn văn bản HTML, phương pháp này là phù hợp. Rất nhanh, trang web trung bình đã phát triển chứa một lượng lớn các liên kết nhúng cho nội dung như biểu tượng và các hình ảnh hấp dẫn khác. Việc thiết lập một kết nối TCP riêng biệt để vận chuyển từng biểu tượng trở thành một cách vận hành rất tốn kém.

Quan sát này dẫn đến HTTP/1.1, hỗ trợ kết nối liên tục. Với chúng, có thể thiết lập kết nối TCP, gửi yêu cầu và nhận phản hồi, sau đó gửi yêu cầu bổ sung và nhận phản hồi bổ sung. Chiến lược này còn được gọi là tái sử dụng kết nối. Bằng cách phân bổ thiết lập TCP, khởi động và giải phóng chi phí qua nhiều yêu cầu, chi phí tương đối do TCP giảm trên mỗi yêu cầu. Cũng có thể gửi yêu cầu đường ống, nghĩa là gửi yêu cầu 2 trước khi nhận được phản hồi cho yêu cầu 1.

Sự khác biệt về hiệu suất giữa ba trường hợp này được thể hiện trong Hình 7-29. Phần (a) cho thấy ba yêu cầu, một sau khi khác và mỗi trong một kết nối riêng biệt.

Giả sử rằng điều này đại diện cho một trang web với hai hình ảnh nhúng trên cùng một máy chủ. URL của hình ảnh được xác định là trang chính được lấy ra, vì vậy chúng được lấy ra sau trang chính. Ngày nay, một trang điển hình có khoảng 40 đối tượng khác phải được lấy ra để trình bày nó, nhưng điều đó sẽ làm cho con số của chúng ta quá lớn, vì vậy chúng ta sẽ chỉ sử dụng hai đối tượng nhúng.

![](images/8b8e485b50d0945463ba1d9fbbd3b5edc9e73b3667eb85da5320fa94fa65b953.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Thời gian"] --> B["Thiết lập kết nối"]
B --> C["Yêu cầu HTTP"]
B --> D["Phản hồi HTTP"]
B --> E["Thiết lập kết nối"]
E --> F["Thời gian"]
B --> G["Thiết lập kết nối"]
G --> H["Thời gian"]
```
</details>

(a)

![](images/5798c8641d7ac69ced6ad567a827112142ed0b286b5f0ede4fdb32243c6bc4c9.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Dòng đầu vào 1"] --> B["Vùng bóng mờ"]
C["Dòng đầu vào 2"] --> B
D["Dòng đầu vào 3"] --> B
E["Dòng đầu vào 4"] --> B
F["Dòng đầu vào 5"] --> B
G["Dòng đầu vào 6"] --> B
H["Dòng đầu vào 7"] --> B
I["Dòng đầu vào 8"] --> B
J["Dòng đầu vào 9"] --> B
K["Dòng đầu vào 10"] --> B
L["Dòng đầu ra 1"] --> M["Đầu ra"]
N["Dòng đầu ra 2"] --> M
O["Dòng đầu ra 3"] --> M
P["Dòng đầu ra 4"] --> M
Q["Dòng đầu ra 5"] --> M
R["Dòng đầu ra 6"] --> M
S["Dòng đầu ra 7"] --> M
T["Dòng đầu ra 8"] --> M
```
</details>

(b)

![](images/468ba611a90a8c2db59f5c2781e0ae939098c1e0cbb17609d864e5f748face54.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Yêu cầu theo đường dẫn"] --> B["Thiết lập kết nối"]
B --> C["Đầu ra"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cff,đột quỵ:#333
```
</details>

(c)   
Hình 7-29. HTTP với (a) nhiều kết nối và các yêu cầu tuần tự. (b) Một kết nối liên tục và các yêu cầu tuần tự. (c) Một kết nối liên tục và các yêu cầu được truyền dẫn.

Trong hình 7-29 (b ), trang được lấy với một kết nối bền bỉ. Tức là, kết nối TCP được mở đầu tiên, rồi gửi cùng ba yêu cầu, lần lượt như trước, và chỉ khi đó kết nối được đóng. Quan sát thấy việc lấy hoàn thành nhanh hơn. Có hai lý do cho việc tăng tốc độ. Thứ nhất, không phí thời gian thiết lập thêm kết nối. Mỗi kết nối TCP cần ít nhất một thời gian khứ hồi để thiết lập. Thứ hai, việc truyền cùng một ảnh tiến hành nhanh hơn. Tại sao? Vì sự kiểm soát tắc nghẽn TCP. Khi bắt đầu kết nối, TCP dùng thủ tục khởi chạy chậm để tăng thông lượng cho đến khi nó biết hành vi của đường dẫn mạng. Hệ quả của giai đoạn khởi động này là nhiều kết nối TCP ngắn mất nhiều thời gian hơn để truyền thông tin so với một kết nối TCP dài hơn.

Cuối cùng, trong Hình 7-29 (c), có một kết nối liên tục và các yêu cầu được truyền qua đường ống. Đặc biệt, yêu cầu thứ hai và thứ ba được gửi liên tiếp nhanh chóng ngay khi trang chính được lấy đủ để xác định rằng phải lấy hình ảnh. Cuối cùng, các phản hồi cho các yêu cầu này sẽ theo sau. Phương pháp này giảm thời gian máy chủ không hoạt động, do đó nó cải thiện hiệu suất hơn nữa.

Tuy nhiên, kết nối liên tục không miễn phí. Một vấn đề mới nảy sinh khi đóng kết nối. Kết nối đến máy phục vụ nên mở trong khi trang tải. Sau đó thì sao? Có khả năng cao người dùng sẽ nhấp vào liên kết yêu cầu một trang khác từ máy phục vụ. Nếu kết nối vẫn mở, yêu cầu tiếp theo có thể được gửi ngay lập tức. Tuy nhiên, không có gì đảm bảo rằng khách hàng sẽ yêu cầu thêm một lần nữa từ máy phục vụ trong thời gian tới. Trong thực tế, khách hàng và máy phục vụ thường mở liên tục kết nối cho đến khi chúng không chạy trong một thời gian ngắn (ví dụ 60 giây) hoặc chúng có số lượng lớn kết nối đang mở và cần đóng một số.

Bạn đọc quan sát có thể nhận thấy rằng có một tổ hợp mà chúng ta đã bỏ qua cho đến nay. Có thể gửi một yêu cầu cho mỗi kết nối TCP, nhưng chạy nhiều kết nối TCP song song. Phương pháp kết nối song song này được các trình duyệt sử dụng rộng rãi trước khi có kết nối liên tục. Nó có cùng bất lợi như kết nối tuần tự-chi phí cao hơn-nhưng hiệu suất tốt hơn nhiều. Đó là do việc thiết lập và tăng cường kết nối song song sẽ giảm bớt độ trễ. Trong ví dụ của chúng ta, các kết nối cho cả hai hình ảnh nhúng có thể được thiết lập cùng lúc. Tuy nhiên, việc chạy nhiều kết nối TCP đến cùng một máy chủ không được khuyến khích. Lý do là TCP thực hiện kiểm soát tắc nghẽn cho mỗi kết nối một cách độc lập. Kết quả là, các kết nối cạnh tranh với nhau, gây ra mất gói tin thêm, và tổng hợp lại, người dùng mạng tích cực hơn một kết nối riêng lẻ. Các kết nối liên tục vượt trội hơn và được sử dụng ưu tiên hơn các kết nối song song vì chúng tránh được chi phí và không gặp phải vấn đề tắc nghẽn.

# HTTP/2

HTTP/1.0 xuất hiện từ khi Web ra đời và HTTP/1.1 được viết vào năm 2007. Đến năm 2012, nó đã trở nên dài hơn một chút, vì vậy IETF đã thành lập một nhóm làm việc để tạo ra cái sau này trở thành HTTP/2. Điểm khởi đầu là một giao thức mà Google đã nghĩ ra trước đó, được gọi là SPDY. Sản phẩm cuối cùng được xuất bản với tên RFC 7540 vào tháng 5 năm 2015.

Nhóm làm việc đã cố gắng đạt được một số mục tiêu, bao gồm:

1. Cho phép khách hàng và máy chủ lựa chọn phiên bản HTTP để sử dụng.
2. Duy trì khả năng tương thích với HTTP/1.1 nhiều nhất có thể.   
3. Cải thiện hiệu suất với ghép kênh, đường ống, nén, v.v.   
4. Hỗ trợ các thông lệ hiện hành được sử dụng trong các trình duyệt, máy chủ, proxy, mạng chuyển phát...

Một ý tưởng quan trọng là duy trì khả năng tương thích ngược. Các ứng dụng hiện có phải làm việc với HTTP/2, nhưng những ứng dụng mới có thể tận dụng các tính năng mới để cải thiện hiệu suất. Vì lý do này, các tiêu đề, URL và ngữ nghĩa chung

Trong HTTP/1.1, một máy khách mở một kết nối TCP tới một máy chủ, gửi một yêu cầu dưới dạng văn bản, chờ phản hồi, và trong nhiều trường hợp đóng kết nối. Việc này được lặp lại thường xuyên nếu cần để lấy toàn bộ một trang Web. Trong HTTP/2, một kết nối TCP được thiết lập và nhiều yêu cầu có thể được gửi qua, dưới dạng nhị phân, có thể ưu tiên, và máy chủ có thể trả lời chúng theo bất kỳ thứ tự nào nó muốn. Chỉ sau khi tất cả các yêu cầu được trả lời thì kết nối TCP mới bị gỡ bỏ.

Thông qua một cơ chế gọi là Server đẩy, HTTP/2 cho phép server đẩy các tập tin mà nó biết sẽ cần thiết nhưng khách hàng có thể không biết ngay từ đầu. Ví dụ: nếu khách hàng yêu cầu một trang web và server thấy rằng nó sử dụng bảng định dạng và tập tin JavaScript, server có thể gửi qua bảng định dạng và JavaScript trước khi chúng được yêu cầu. Điều này giúp loại bỏ một số sự chậm trễ. Một ví dụ về việc nhận được cùng một thông tin (trang web, bảng định dạng và hai hình ảnh) trong HTTP/1.1 và HTTP/2 được hiển thị trong Hình 7-30.

![](images/a590f7d11db23675b186e37a133e956b25860933b742b67a54f2a67934ed6678.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Server"] -->|Trang yêu cầu| B["Người dùng"]
B -->|Đây là trang| A
Một -->|Biểu định kiểu yêu cầu| C["Người dùng"]
C -->|Đây là bảng định kiểu| A
A -->|Yêu cầu hình 1| D["Người dùng"]
D -->|Đây là hình 1| A
A -->|Yêu cầu hình 2| E["Người dùng"]
E -->|Đây là hình 2| A
```
</details>

(a)

![](images/45d65833b415bc924ee90775540949fe1458dd3fdd946bb169232b67dea6317f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Server 1"] -->|Trang yêu cầu + biểu định kiểu| B["Máy chủ 2"]
B -->|Yêu cầu hình 1| C["Máy chủ 3"]
C -->|Yêu cầu hình 2| D["Máy chủ 4"]
D -->|Đây là hình 1| E["Máy chủ 5"]
E -->|Đây là hình 2| F["Máy chủ 6"]
F -->|Trang yêu cầu + biểu định kiểu| A
kiểu A điền:#f9f,đột quỵ:#333
tô màu kiểu B:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
tô màu kiểu D:#f9f,đột quỵ:#333
tô màu kiểu E:#f9f,đột quỵ:#333
tô màu kiểu F:#f9f,đột quỵ:#333
```
</details>

(b)   
Hình 7-30. (a) Tìm trang Mạng trong HTTP/1.1. (b) Tìm trang tương tự trong HTTP/2.

Chú ý rằng Hình 7-30 (a) là trường hợp tốt nhất cho HTTP/1.1, nơi nhiều yêu cầu có thể được gửi liên tiếp qua cùng một kết nối TCP, nhưng quy tắc là chúng phải được xử lý theo thứ tự và kết quả được gửi lại theo thứ tự. Trong HTTP/2 [Hình 7-30 (b)], các phản hồi có thể trở lại theo bất kỳ thứ tự nào. Ví dụ, nếu hình ảnh 1 rất lớn, máy chủ có thể quay lại hình ảnh 2 trước để trình duyệt

có thể bắt đầu hiển thị trang với ảnh 2 ngay cả trước khi có sẵn ảnh 1. Điều này không được phép trong HTTP/1.1. Cũng lưu ý rằng trong Hình 7-30 (b) máy chủ đã gửi bảng định dạng mà không có trình duyệt yêu cầu.

Ngoài việc truyền và ghép các yêu cầu trên cùng một kết nối TCP, HTTP/2 nén các tiêu đề và gửi chúng theo nhị phân để giảm việc sử dụng băng thông và độ trễ. Một phiên HTTP/2 bao gồm một chuỗi các khung, mỗi khung có một định danh riêng. Các phản hồi có thể quay lại theo thứ tự khác với các yêu cầu, như trong Hình 7-30 (b), nhưng vì mỗi phản hồi mang định danh của yêu cầu, trình duyệt có thể xác định yêu cầu nào tương ứng với mỗi phản hồi.

Mã hoá là một điểm nhức nhối trong quá trình phát triển HTTP/2. Một số người rất muốn nó, và những người khác cũng phản đối nó không kém. Sự phản đối chủ yếu liên quan đến các ứng dụng Internet-of-Things, trong đó "thing" không có nhiều sức mạnh tính toán. Cuối cùng, tiêu chuẩn không yêu cầu mã hoá, nhưng tất cả các trình duyệt đều yêu cầu mã hoá, vì vậy trên thực tế, nó vẫn tồn tại, ít nhất là cho việc duyệt Web.

# HTTP/3

HTTP/3 hay đơn giản là H3 là phiên bản thứ ba của HTTP, được thiết kế như là một sự kế thừa cho HTTP/2. Sự khác biệt chính cho HTTP/3 là giao thức vận chuyển mà nó sử dụng để hỗ trợ các tin nhắn HTTP: thay vì dựa vào TCP, nó dựa vào một phiên bản tăng cường của UDP được gọi là QUIC, dựa vào kiểm soát tắc nghẽn không gian người dùng chạy trên đầu UDP. HTTP/3 bắt đầu đơn giản là HTTP-over-QUIC và đã trở thành phiên bản mới nhất được đề xuất chính cho giao thức. Nhiều thư viện mã nguồn mở hỗ trợ logic máy khách và máy chủ cho QUIC và HTTP/3 có sẵn, trong các ngôn ngữ bao gồm C, C + +, Python, Rust và Go. Máy chủ Web phổ biến bao gồm nginx cũng hiện đang hỗ trợ HTTP/3 thông qua các bản vá.

Giao thức vận chuyển QUIC hỗ trợ đa kênh luồng và điều khiển luồng mỗi luồng, tương tự như được cung cấp trong HTTP/2. Độ tin cậy cấp luồng và kiểm soát tắc nghẽn toàn kết nối có thể cải thiện đáng kể hiệu suất của HTTP, vì thông tin tắc nghẽn có thể được chia sẻ qua các phiên, và độ tin cậy có thể được phân bổ qua nhiều kết nối tìm kiếm đối tượng song song. Khi một kết nối tồn tại đến điểm cuối máy chủ, HTTP/3 cho phép khách hàng tái sử dụng cùng một kết nối với

HTTP/3, chạy HTTP qua QUIC, hứa hẹn nhiều cải tiến hiệu suất có thể có hơn HTTP/2, chủ yếu vì những lợi ích mà QUIC cung cấp cho HTTP so với TCP. Theo một số cách, QUIC có thể được xem như là thế hệ tiếp theo của TCP. Nó cung cấp thiết lập kết nối mà không cần thêm chuyến khứ hồi giữa máy khách và máy chủ; trong trường hợp một kết nối trước đó đã được thiết lập giữa máy khách và máy chủ, có

cung cấp mọi sự bảo đảm về byte trên luồng QUIC khác. QUIC cho phép phân phối ngoài đơn hàng trong luồng, còn HTTP/3 không dùng tính năng này. HTTP/3 trên QUIC sẽ được thực hiện riêng bằng HTTPS; yêu cầu cho URL HTTP (ngày càng bị phản đối) sẽ không được nâng cấp để dùng HTTP/3. Để tìm chi tiết hơn về HTTP/3, xem https://http3.net.

# 7.3.5 Quyền riêng tư trên web

Một trong những mối quan tâm lớn nhất trong những năm gần đây là quyền riêng tư khi duyệt Web. Các trang web, ứng dụng Web và các bên thứ ba khác thường sử dụng cơ chế HTTP để theo dõi hành vi người dùng, cả trong bối cảnh của một trang web hoặc ứng dụng duy nhất, hoặc trên toàn Internet. Ngoài ra, kẻ tấn công có thể khai thác nhiều kênh bên thông tin trong trình duyệt hoặc thiết bị để theo dõi người dùng. Phần này mô tả một số cơ chế được sử dụng để theo dõi người dùng và lấy dấu vân tay của từng người dùng và thiết bị

# Cookie

Một cách thông thường để thực hiện theo dõi là đặt cookie (một lượng nhỏ dữ liệu có hiệu quả) trên thiết bị khách, sau đó khách hàng có thể gửi lại khi truy cập các trang web khác nhau.Khi người dùng yêu cầu một đối tượng Web (ví dụ: trang web), máy chủ Web có thể đặt một phần trạng thái cố định, được gọi là cookie, trên thiết bị của người dùng, sử dụng chỉ thị "set-cookie" trong HTTP.Dữ liệu được truyền đến thiết bị của khách hàng bằng chỉ thị này sau đó được lưu trữ cục bộ trên thiết bị.Khi thiết bị truy cập miền web đó trong tương lai, yêu cầu HTTP sẽ chuyển cookie, ngoài yêu cầu.

Các cookie HTTP "bên thứ nhất" (nghĩa là cookie được đặt bởi miền của trang web mà người dùng dự định truy cập, chẳng hạn như trang web mua sắm hoặc tin tức) rất hữu ích để cải thiện trải nghiệm người dùng trên nhiều trang web. Ví dụ: cookie thường được sử dụng để bảo tồn trạng thái trong "buổi" Web. Chúng cho phép trang web theo dõi thông tin hữu ích về hành vi đang diễn ra của người dùng trên trang web, chẳng hạn như liệu họ có đăng nhập vào trang web gần đây hay những mục nào họ đã đặt trong giỏ hàng.

Cookie do một miền đặt thường chỉ hiển thị được trên cùng miền đặt cookie. Ví dụ: một mạng quảng cáo có thể đặt cookie trên thiết bị người dùng, nhưng không bên thứ ba nào khác có thể thấy cookie đã đặt. Chính sách bảo mật Web này, được gọi là chính sách cùng nguồn gốc, ngăn một bên đọc cookie do bên khác đặt, và theo một nghĩa nào đó có thể hạn chế cách chia sẻ thông tin về người dùng cá nhân.

Mặc dù cookie của bên thứ nhất thường được dùng để cải thiện trải nghiệm người dùng, nhưng các bên thứ ba, như nhà quảng cáo và công ty theo dõi cũng có thể đặt cookie trên thiết bị khách, cho phép các bên thứ ba đó theo dõi các trang web người dùng truy cập

khi họ điều hướng các trang web khác nhau trên toàn bộ Internet.

1. Khi người dùng truy cập vào trang thông tin điện tử, ngoài nội dung người dùng yêu cầu trực tiếp, thiết bị có thể tải nội dung từ trang thông tin điện tử của bên thứ ba, bao gồm cả từ các miền của mạng quảng cáo. Việc tải quảng cáo hoặc kịch bản từ bên thứ ba cho phép bên thứ ba cài đặt cookie duy nhất trên thiết bị của người dùng.
2. Người sử dụng đó có thể truy cập các trang web khác nhau trên Internet để tải các đối tượng web từ cùng một bên thứ ba nhưng đặt thông tin theo dõi trên một trang web khác.

Một ví dụ phổ biến về thực tiễn này có thể là hai trang web khác nhau sử dụng cùng một mạng quảng cáo để phục vụ quảng cáo. Trong trường hợp này, mạng quảng cáo sẽ thấy: (1) thiết bị của người dùng trả lại cookie mà nó đặt trên một trang web khác; (2) tiêu đề yêu cầu HTTP đi kèm với yêu cầu tải đối tượng từ nhà quảng cáo, cho biết trang web gốc mà thiết bị của người dùng đang truy cập. Thực tiễn này thường được gọi là theo dõi chéo trang web.

Siêu cookie và các định danh theo dõi được lưu trữ cục bộ khác mà người dùng không thể kiểm soát như cookie thông thường, có thể cho phép bên trung gian theo dõi người dùng trên các trang web theo thời gian. Các định danh duy nhất có thể bao gồm những thứ như định danh theo dõi của bên thứ ba được mã hoá trong HTTP (cụ thể là các tiêu đề HSTS (Bảo mật vận chuyển nghiêm ngặt HTTP) không được xoá khi người dùng xóa cookie và thẻ của họ mà bên thứ ba trung gian như nhà mạng di động có thể chèn vào lưu lượng web không được mã hoá đi qua một đoạn mạng. Điều này cho phép các bên thứ ba, chẳng hạn như nhà quảng cáo, xây dựng hồ sơ duyệt của người dùng trên một tập hợp các trang web, tương tự như cookie theo dõi web được sử dụng bởi các mạng quảng cáo và nhà cung cấp ứng dụng.

# Trình theo dõi của bên thứ ba

Các cookie web có nguồn gốc từ tên miền bên thứ ba được sử dụng trên nhiều trang web có thể cho phép mạng quảng cáo hoặc bên thứ ba khác theo dõi thói quen duyệt web của người dùng trên bất kỳ trang web nào có cài đặt phần mềm theo dõi đó (nghĩa là bất kỳ trang web nào có quảng cáo, nút chia sẻ hoặc mã nhúng khác).

Các trang web có thể cho phép các mạng quảng cáo và các công cụ theo dõi bên thứ ba khác hoạt động trên trang web của họ, cho phép họ thu thập dữ liệu phân tích, quảng cáo trên các trang web khác (được gọi là tái định vị) hoặc kiếm tiền từ không gian quảng cáo có sẵn của trang web thông qua việc đặt quảng cáo được nhắm mục tiêu cẩn thận.Các nhà quảng cáo thu thập dữ liệu về các trang web này.

Người dùng bằng cách sử dụng các cơ chế theo dõi khác nhau, chẳng hạn như cookie HTTP, đối tượng HTML5, JavaScript, lấy vân tay thiết bị, lấy vân tay trình duyệt và các công nghệ Web phổ biến khác.Khi người dùng truy cập nhiều trang web tận dụng cùng một mạng quảng cáo, mạng quảng cáo đó nhận ra thiết bị của người dùng, cho phép họ theo dõi hành vi Web của người dùng theo thời gian.

Sử dụng phần mềm theo dõi như vậy, bên thứ ba hoặc mạng quảng cáo có thể khám phá các tương tác của người dùng, mạng xã hội và liên hệ, thích, sở thích, mua hàng, v.v. Thông tin này có thể cho phép theo dõi chính xác liệu quảng cáo có dẫn đến mua hàng hay không, lập bản đồ mối quan hệ giữa mọi người, tạo hồ sơ theo dõi người dùng chi tiết, thực hiện quảng cáo được nhắm mục tiêu cao và nhiều hơn nữa do bề rộng và phạm vi theo dõi.

Ngay cả trong trường hợp ai đó không phải là người dùng đã đăng ký của một dịch vụ cụ thể (ví dụ: trang truyền thông xã hội, công cụ tìm kiếm), đã ngừng sử dụng dịch vụ đó hoặc đã đăng xuất khỏi dịch vụ đó, họ thường vẫn được theo dõi duy nhất bằng cách sử dụng các trình theo dõi của bên thứ ba (và bên thứ nhất ). Trình theo dõi của bên thứ ba đang ngày càng trở nên tập trung với một vài nhà cung cấp lớn.

Ngoài việc theo dõi bên thứ ba bằng cookie, cùng một nhà quảng cáo và công cụ theo dõi bên thứ ba có thể theo dõi hành vi duyệt của người dùng bằng các kỹ thuật như lấy dấu vân tay canvas (một loại lấy dấu vân tay trình duyệt), phát lại phiên (theo đó bên thứ ba có thể xem phát lại mọi tương tác của người dùng với một trang web cụ thể) và thậm chí khai thác tính năng " tự điền " của trình duyệt hoặc trình quản lý mật khẩu để gửi dữ liệu từ biểu mẫu Web, thường ngay cả trước khi người dùng điền vào biểu mẫu. Các công nghệ phức tạp hơn này có thể cung cấp thông tin chi tiết về hành vi và dữ liệu của người dùng, bao gồm các chi tiết tinh tế như cuộn và nhấp chuột của người dùng và thậm chí trong một số trường hợp tên người dùng và mật khẩu của người dùng cho một trang web nhất định (có thể là cố ý của người dùng hoặc vô tình của trang web).

Một nghiên cứu gần đây cho thấy các trường hợp cụ thể của phần mềm theo dõi bên thứ ba rất phổ biến. Nghiên cứu tương tự cũng phát hiện ra rằng các trang web tin tức có số lượng bên theo dõi lớn nhất trên bất kỳ trang web nào của bên thứ nhất; các danh mục phổ biến khác để theo dõi bao gồm các trang web nghệ thuật, thể thao và mua sắm. Theo dõi thiết bị chéo đề cập đến việc liên kết các hoạt động của một người dùng trên nhiều thiết bị (ví dụ: điện thoại thông minh, máy tính bảng, máy tính để bàn, các "thiết bị

Một số khía cạnh của theo dõi thiết bị chéo có thể cải thiện trải nghiệm người dùng. Ví dụ: như với cookie trên một thiết bị hoặc trình duyệt, theo dõi thiết bị chéo có thể cho phép người dùng duy trì trải nghiệm liền mạch khi chuyển từ thiết bị này sang thiết bị tiếp theo (ví dụ: tiếp tục đọc sách hoặc xem phim từ nơi người dùng đã tắt). theo dõi thiết bị chéo cũng có thể hữu ích để ngăn chặn gian lận; ví dụ: nhà cung cấp dịch vụ có thể nhận thấy người dùng đã đăng nhập từ một thiết bị không quen thuộc ở một vị trí hoàn toàn mới. Khi người dùng cố gắng đăng nhập từ một thiết bị không được nhận ra, nhà cung cấp dịch vụ có thể thực hiện các bước bổ sung để xác thực người dùng (ví dụ: xác thực hai yếu tố).

Theo dõi thiết bị chéo phổ biến nhất bởi các dịch vụ bên thứ nhất, chẳng hạn như nhà cung cấp dịch vụ email, nhà cung cấp nội dung (ví dụ: dịch vụ video phát trực tuyến) và các trang web thương mại, nhưng các bên thứ ba cũng ngày càng trở nên thành thạo trong việc theo dõi người dùng trên các thiết bị.

1. Theo dõi thiết bị chéo có thể mang tính xác định, dựa trên một định danh cố định như đăng nhập được gắn với một người dùng cụ thể.

Theo dõi thiết bị chéo cũng có thể mang tính xác suất; địa chỉ IP là một ví dụ về định danh xác suất có thể được sử dụng để thực hiện theo dõi thiết bị chéo. Ví dụ, các công nghệ như dịch địa chỉ mạng có thể khiến nhiều thiết bị trên mạng có cùng một địa chỉ IP công cộng. Giả sử một người dùng truy cập một trang web từ một thiết bị di động (ví dụ: điện thoại thông minh) và sử dụng thiết bị đó ở cả nhà và nơi làm việc. Bên thứ ba có thể đặt thông tin địa chỉ IP trong cookie của thiết bị. Người dùng đó sau đó có thể xuất hiện từ hai địa chỉ IP công cộng, một ở nơi làm việc và một ở nhà, và hai địa chỉ IP này có thể được liên kết bởi cùng một cookie của bên thứ ba; nếu người dùng sau đó truy cập bên thứ ba đó từ các thiết bị khác nhau có chung một trong hai địa chỉ IP đó, thì các thiết bị bổ sung đó có thể được liên kết với cùng một người dùng với độ tin cậy cao.

Theo dõi thiết bị chéo thường sử dụng kết hợp các kỹ thuật xác định và xác suất; nhiều kỹ thuật trong số này không yêu cầu người dùng phải đăng nhập vào bất kỳ trang web nào để kích hoạt kiểu theo dõi này. Ví dụ: một số bên cung cấp dịch vụ "phân tích", khi được nhúng trên nhiều trang web của bên thứ nhất, cho phép bên thứ ba theo dõi người dùng trên các trang web và thiết bị. Các bên thứ ba thường làm việc cùng nhau để theo dõi người dùng trên các thiết bị và dịch vụ bằng cách sử dụng một thực hành gọi là đồng bộ hóa

Theo dõi thiết bị chéo cho phép suy luận tinh vi hơn về các hoạt động của người dùng cấp cao hơn, vì dữ liệu từ các thiết bị khác nhau có thể được kết hợp để xây dựng một bức tranh toàn diện hơn về hoạt động của người dùng cá nhân.Ví dụ: dữ liệu về vị trí của người dùng (được thu thập từ thiết bị di động) có thể được kết hợp với lịch sử tìm kiếm của người dùng, hoạt động mạng xã hội (chẳng hạn như "thích") để xác định ví dụ liệu người dùng đã ghé thăm một cửa hàng sau khi tìm kiếm trực tuyến hoặc tiếp xúc với quảng cáo trực tuyến.

# Lấy dấu vân tay của thiết bị và trình duyệt

Ngay cả khi người dùng vô hiệu hoá các cơ chế theo dõi phổ biến như cookie của bên thứ ba, các trang web và bên thứ ba vẫn có thể theo dõi người dùng dựa trên thông tin môi trường, ngữ cảnh và thiết bị mà thiết bị trả về máy chủ.Dựa trên một tập hợp thông tin này, bên thứ ba có thể xác định duy nhất hoặc "dấu vân tay", một người dùng trên các trang web khác nhau và theo thời gian.

Một phương pháp lấy dấu vân tay nổi tiếng là kỹ thuật lấy dấu vân tay vải, dùng vải HTML để nhận dạng thiết bị. Vải HTML cho phép ứng dụng Web vẽ đồ họa theo thời gian thực. Sự khác biệt trong vẽ phông chữ, làm mịn, kích thước và một số tính năng khác có thể khiến mỗi thiết bị vẽ hình ảnh khác nhau, và điểm ảnh thu được có thể đóng vai trò là dấu vân tay thiết bị. Kỹ thuật này được phát hiện lần đầu tiên vào năm 2012, nhưng không được công chúng chú ý cho đến năm 2014. Mặc dù có phản ứng dữ dội vào thời điểm đó, nhiều trình theo dõi vẫn tiếp tục lấy dấu vân tay vải và các kỹ thuật liên quan như lấy dấu vân tay phông chữ vải, xác định thiết bị dựa trên danh sách phông chữ của trình duyệt; một nghiên cứu gần đây cho thấy các kỹ thuật này vẫn có mặt trên hàng nghìn trang web. Các trang web cũng có thể sử dụng API của trình duyệt để lấy thông tin khác cho thiết bị theo dõi, bao gồm thông tin trạng thái pin, có thể được sử dụng để theo dõi người dùng dựa trên mức sạc và thời gian xả pin. Các báo cáo khác mô tả cách biết trạng thái pin của thiết bị có thể được sử dụng để theo dõi thiết bị và kết nối thiết bị với người dùng (Olejnik et al., 2015)

# Đồng bộ hóa cookie

Khi các trình theo dõi bên thứ ba khác nhau chia sẻ thông tin với nhau, các bên này có thể theo dõi một người dùng riêng lẻ ngay cả khi họ truy cập các trang web có cài đặt cơ chế theo dõi khác nhau. Đồng bộ hóa cookie rất khó phát hiện và cũng tạo điều kiện cho việc hợp nhất các bộ dữ liệu về người dùng riêng lẻ giữa các bên thứ ba khác nhau, tạo ra mối quan tâm riêng tư đáng kể. Một nghiên cứu gần đây cho thấy việc đồng bộ hóa cookie phổ biến ở các trình theo dõi bên thứ ba.

# 7.4 TRUYỀN ÂM THANH VÀ VIDEO

Email và các ứng dụng Web không phải là những ứng dụng chính duy nhất của mạng. Đối với nhiều người, âm thanh và video là chén thánh của mạng lưới. Khi từ " đa phương tiện " được đề cập, cả đầu cánh quạt và bộ quần áo bắt đầu chảy nước dãi như thể theo gợi ý. Các ứng dụng trước đây nhìn thấy những thách thức kỹ thuật to lớn trong việc cung cấp giọng nói chất lượng tốt qua IP và video 8K theo yêu cầu cho mọi máy tính. Các ứng dụng sau nhìn thấy lợi nhuận khổng lồ như nhau trong đó.

Dù ý tưởng gửi âm thanh và video qua Internet đã xuất hiện ít nhất từ những năm 1970, nhưng chỉ đến khoảng năm 2000, lưu lượng âm thanh và video thời gian thực mới tăng lên đáng kể. Lưu lượng thời gian thực khác với lưu lượng Web ở chỗ phải được phát ở một tốc độ nhất định để có ích. Xét cho cùng, xem video với tốc độ chậm với các đoạn vừa và bắt đầu không phải là ý tưởng thú vị của hầu hết mọi người. Ngược lại, Web có thể bị gián đoạn ngắn, và việc tải trang có thể mất nhiều hoặc ít thời gian hơn, trong giới hạn, mà không phải là vấn đề lớn.

Có hai điều đã xảy ra để thúc đẩy sự phát triển này. Thứ nhất, máy tính đã trở nên mạnh mẽ hơn nhiều và được trang bị micro và camera để chúng có thể nhập, xử lý và xuất dữ liệu âm thanh và video một cách dễ dàng. Thứ hai, một cơn lũ dữ liệu âm thanh và video đã tràn ngập khắp nơi.

Băng thông Internet đã trở nên sẵn có. Các đường truyền đường dài ở lõi Internet chạy ở nhiều gigabit/giây, băng thông rộng và không dây 802.11ac đến được với người dùng ở rìa Internet. Những phát triển này cho phép các ISP mang lượng truy cập khổng lồ qua xương sống của họ, và có nghĩa là người dùng bình thường có thể kết nối Internet nhanh hơn 100-1000 lần so với modem điện thoại 56kbps.

Dòng chảy băng thông khiến lưu lượng âm thanh và video tăng lên, nhưng vì những lý do khác nhau. Các cuộc gọi điện thoại chiếm khá ít băng thông (về nguyên tắc là 64 kb/g nhưng khi nén lại thì ít hơn ), nhưng dịch vụ điện thoại vốn dĩ rất đắt đỏ. Các công ty nhìn thấy cơ hội để lưu lượng thoại qua Internet bằng băng thông hiện có để giảm chi phí điện thoại. Các công ty khởi nghiệp như Skype nhìn thấy cách để khách hàng gọi điện miễn phí bằng kết nối Internet. Các công ty điện thoại mới thành lập nhìn thấy cách rẻ tiền để thực hiện các cuộc gọi thoại truyền thống bằng thiết bị mạng IP. Kết quả là sự bùng nổ dữ liệu thoại trên Internet, gọi điện thoại Internet và thảo luận trong mục 7.4.4.

Không giống như âm thanh, video chiếm một lượng lớn băng thông. Video Internet chất lượng hợp lý được mã hóa bằng nén dẫn đến một luồng khoảng 8 Mbps cho 4K (7 GB cho một bộ phim dài 2 giờ ). Trước khi Internet băng thông rộng truy cập, gửi phim qua mạng là điều cấm kỵ. Không còn như vậy nữa. Với sự lan rộng của băng thông rộng, lần đầu tiên người dùng có thể xem video trực tuyến tại nhà. Mọi người thích làm điều đó. Khoảng 1/4 người dùng Internet trong một ngày được ước tính sẽ truy cập YouTube, trang chia sẻ video phổ biến. Ngành kinh doanh cho thuê phim đã chuyển sang tải trực tuyến. Và kích thước tuyệt đối của video đã thay đổi tổng thể lưu lượng truy cập Internet. Phần lớn lưu lượng Internet đã là video, và người ta ước tính rằng video sẽ được tải về từ Internet.

/$90\%$
/
của lưu lượng Internet sẽ là video trong vòng vài năm.

Vì có đủ băng thông để truyền tải âm thanh và video, vấn đề chính để thiết kế các ứng dụng truyền phát và hội nghị là độ trễ mạng. Âm thanh và video cần được trình bày theo thời gian thực, nghĩa là chúng phải được phát ở một tốc độ xác định trước để có ích. Độ trễ dài có nghĩa là các cuộc gọi tương tác không còn hữu ích. Vấn đề này rất rõ ràng nếu bạn đã từng nói chuyện trên điện thoại vệ tinh, nơi độ trễ lên đến nửa giây khá mất tập trung. Đối với việc phát nhạc và phim qua mạng, độ trễ tuyệt đối không quan trọng, bởi vì nó chỉ ảnh hưởng đến khi phương tiện truyền thông bắt đầu phát. Nhưng sự thay đổi độ trễ, được gọi là jitter, vẫn quan trọng. Nó phải được che đậy bởi người chơi hoặc âm thanh sẽ nghe không hiểu và video sẽ trông giật gân.

Một bên, thuật ngữ đa phương tiện thường được sử dụng trong bối cảnh của Internet để có nghĩa là video và âm thanh. Nghĩa đen, đa phương tiện chỉ là hai hoặc nhiều phương tiện. Định nghĩa đó làm cho cuốn sách này một bài thuyết trình đa phương tiện, vì nó chứa văn bản và đồ họa (các con số ). Tuy nhiên, đó có lẽ không phải là những gì bạn đã nghĩ trong đầu, vì vậy chúng tôi sử dụng thuật ngữ " đa phương tiện " để ngụ ý hai hoặc nhiều phương tiện liên tục, đó là, phương tiện phải được phát trong một khoảng thời gian xác định rõ. Hai phương tiện thường là video với âm thanh, đó là, chuyển hình ảnh với âm thanh. Âm thanh và mùi có thể mất một thời gian. Nhiều người cũng đề cập đến âm thanh thuần túy, chẳng hạn như điện thoại Internet hoặc

radio Internet, cũng như đa phương tiện, mà rõ ràng là không. Thật ra, một thuật ngữ tốt hơn cho tất cả các trường hợp này là truyền thông trực tuyến. Tuy nhiên, chúng ta sẽ theo dõi và xem xét âm thanh thời gian thực cũng là đa phương tiện.

# 7.4.1 Âm thanh kỹ thuật số

Sóng âm thanh (âm thanh) là sóng âm (áp suất) một chiều. Khi sóng âm đi vào tai, màng nhĩ rung động, khiến các xương nhỏ của tai trong rung cùng với nó, gửi các xung thần kinh đến não. Những xung này được người nghe cảm nhận như âm thanh. Tương tự, khi sóng âm đập vào micro, micro tạo ra tín hiệu điện, biểu thị biên độ âm thanh như một hàm của thời gian.

Dải tần của tai người dao động từ

/$20\mathrm{Hz}$
/
đến

/$20,000\mathrm{Hz}$
/
. Một số loài động vật, đặc biệt là chó, có thể nghe được tần số cao hơn. Tai nghe được độ lớn theo lô-ga-rít, do đó tỷ lệ của hai âm thanh với công suất

/$A$
/
và

/$B$
/
được biểu thị theo quy ước bằng dB (decibel) là đại lượng

/$10\log_{10}(A / B)$
/
. Nếu chúng ta xác định giới hạn dưới của âm thanh (áp suất âm thanh khoảng

/$20~\mu \mathrm{Pascals}$
/
) cho một sóng sin 1 kHz là 0 dB, một cuộc hội thoại thông thường là khoảng 50 dB và ngưỡng đau là khoảng 120 dB. Dải động là hệ số hơn 1 triệu.

Tai nhạy cảm một cách đáng ngạc nhiên với các biến thể âm thanh chỉ kéo dài vài mili giây. Ngược lại, mắt không nhận thấy những thay đổi về mức ánh sáng chỉ kéo dài vài mili giây. Kết quả của quan sát này là sự dao động chỉ vài mili giây trong quá trình phát đa phương tiện ảnh hưởng đến chất lượng âm thanh cảm nhận nhiều hơn nhiều so với ảnh hưởng đến chất lượng hình ảnh cảm nhận.

Âm thanh số là một biểu diễn số của sóng âm có thể được sử dụng để tái tạo sóng âm đó. Sóng âm thanh có thể được chuyển đổi sang dạng số bằng ADC (Analog-to-Digital Converter-Chuyển đổi tương tự sang kỹ thuật số ). ADC lấy điện áp làm đầu vào và tạo ra một số nhị phân làm đầu ra. Trong Hình 7-31 (a) chúng ta thấy một ví dụ về sóng sin. Để biểu diễn tín hiệu này bằng kỹ thuật số, chúng ta có thể lấy mẫu nó mọi lúc.

/$\Delta T$
/
Nếu sóng âm không phải là sóng sin thuần túy mà là sự chồng chập tuyến tính của sóng sin trong đó thành phần tần số cao nhất hiện tại là

/$f$
/
, định lý Nyquist (xem Chương 2) nói rằng đủ để tạo ra các mẫu ở tần số

/$2f$
/
. Lấy mẫu thường xuyên hơn không có giá trị vì không có tần số cao hơn mà việc lấy mẫu có thể phát hiện được.

Quá trình ngược lại lấy các giá trị kỹ thuật số và tạo ra điện áp tương tự. Nó được thực hiện bởi Bộ chuyển đổi DAC (Digital-to-Analog Converter-Bộ chuyển đổi kỹ thuật số sang analog ). Sau đó, loa có thể chuyển đổi điện áp analog thành sóng âm để mọi người có thể nghe thấy âm thanh.

# Nén âm thanh

Âm thanh thường được nén để giảm nhu cầu băng thông và thời gian truyền, mặc dù tốc độ dữ liệu âm thanh thấp hơn nhiều so với tốc độ dữ liệu video.Tất cả các hệ thống nén yêu cầu hai thuật toán: một được sử dụng để nén dữ liệu tại nguồn,

![](images/7f005f124a8f0875ab6ea07a170974ee780d6a9c2216ec45aeee6c59e641f525.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| x | y |
| ------- | ----- |
| 0 | 0,00 |
| 1/2 T | 0,95 |
| T | 0,00 |
</details>

![](images/47753de906e794372b2d2cf3b612d1bd3c1b6966e1aea46caae02531bce79729.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| x | y |
|-------|-------|
| 0 | 0 |
| 1/2 | 1/2 |
| T | 1/2 |
| T | 0 |
</details>

![](images/8a6b8a81b37d3d40dc610d71752f50126033bdc972cb38a9573600ed36c758d5.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Danh mục | Giá trị |
| -------- | ----- |
| 1/2 | 1 |
| T | 0 |
</details>

Hình 7-31. (a) Sóng hình sin. (b) Lấy mẫu sóng hình sin. (c) Định lượng mẫu thành 4 bit.

Trong các tài liệu, các thuật toán này được gọi là các thuật toán mã hóa và giải mã. Chúng tôi cũng sẽ sử dụng thuật ngữ này.

Các thuật toán nén thể hiện một số bất đối xứng cần hiểu. Mặc dù chúng ta xem xét âm thanh trước, những bất đối xứng này cũng đúng với video. Bất đối xứng đầu tiên áp dụng cho việc mã hóa tài liệu nguồn. Đối với nhiều ứng dụng, một tài liệu đa phương tiện sẽ chỉ được mã hóa một lần (khi nó được lưu trữ trên máy chủ đa phương tiện) nhưng sẽ được giải mã hàng nghìn lần (khi khách hàng phát lại).

Sự bất đối xứng thứ hai là quá trình mã hóa/giải mã không cần phải khả nghịch. Tức là, khi nén một tập tin dữ liệu, truyền nó đi, và sau đó giải nén nó, người dùng mong đợi sẽ lấy lại được bản gốc, chính xác đến bit cuối cùng. Với đa phương tiện, yêu cầu này không tồn tại. Thường chấp nhận được việc có tín hiệu âm thanh (hay hình ảnh) sau khi mã hóa và sau đó giải mã hơi khác với bản gốc miễn là nó nghe (hoặc nhìn) giống nhau. Khi đầu ra được giải mã không hoàn toàn bằng đầu vào ban đầu, hệ thống được cho là tổn thất. Nếu đầu vào và đầu ra giống hệt nhau, hệ thống sẽ không tổn hao. Các hệ thống tổn thất rất quan trọng vì chấp nhận một lượng nhỏ thông tin bị mất thường có nghĩa là một phần thưởng lớn về tỷ lệ nén có thể có.

Nhiều thuật toán nén âm thanh đã được phát triển. Có lẽ các định dạng phổ biến nhất là MP3 (MPEG âm thanh lớp 3) và AAC (Advanced Audio Coding) như được thực hiện trong các tập tin MP4 (MPEG-4 ). Để tránh nhầm lẫn, lưu ý rằng MPEG cung cấp nén âm thanh và video. MP3 đề cập đến phần nén âm thanh (phần 3) của MPEG-1 tiêu chuẩn, không phải là phiên bản thứ ba của MPEG, đã được thay thế bởi MPEG-4. AAC là kế thừa của MP3 và mã hóa âm thanh mặc định được sử dụng trong MPEG-4. MPEG-2 cho phép cả âm thanh MP3 và AAC. Đã rõ chưa? Điều tốt đẹp về tiêu chuẩn là có rất nhiều để lựa chọn. Và nếu bạn không thích bất kỳ trong số chúng, chỉ cần chờ một hoặc hai năm.

Nén âm thanh có thể được thực hiện theo hai cách. Trong mã hóa dạng sóng, tín hiệu được chuyển đổi toán học bằng một biến đổi Fourier thành các thành phần tần số của nó. Trong Chương 2, chúng tôi đã cho thấy một hàm ví dụ về thời gian và biên độ Fourier của nó trong Hình 2-12 (a ). Biên độ của mỗi thành phần sau đó được mã hóa theo cách tối thiểu. Mục tiêu là tái tạo dạng sóng khá chính xác ở đầu kia trong càng ít bit càng tốt.

Mặt khác, mã hóa nhận thức khai thác một số sai sót nhất định trong hệ thống thính giác của con người để mã hóa một tín hiệu theo cách mà nó phát ra âm thanh giống nhau đối với người nghe, ngay cả khi nó trông khá khác nhau trên máy đo dao động. Mã hóa nhận thức dựa trên khoa học về âm học tâm lý-cách mọi người cảm nhận âm thanh. Cả MP3 và AAC đều dựa trên mã hóa nhận thức.

Mã hóa nhận thức thống trị các hệ thống đa phương tiện hiện đại, vì vậy hãy xem xét nó. Một đặc tính quan trọng là một số âm thanh có thể che giấu các âm thanh khác. Ví dụ, tưởng tượng rằng bạn đang phát sóng một buổi hòa nhạc sáo trực tiếp vào ngày hè ấm áp. Sau đó, đột nhiên, một nhóm công nhân xuất hiện với những chiếc máy nghe nhạc và bắt đầu phá phách trên đường phố để thay thế nó. Không ai có thể nghe sáo nữa, vì vậy bạn chỉ có thể truyền tần số của máy nghe nhạc và người nghe sẽ có được trải nghiệm âm nhạc giống như nếu bạn cũng đã phát sóng sáo, và bạn có thể tiết kiệm băng thông để khởi động. Điều này được gọi là che giấu tần số.

Khi máy khoan dừng lại, bạn không cần phải bắt đầu phát tần số sáo trong một khoảng thời gian nhỏ bởi vì tai sẽ giảm độ lợi khi nghe một âm thanh lớn và phải mất một chút thời gian để thiết lập lại nó. Việc truyền âm thanh có biên độ thấp trong thời gian phục hồi này là vô nghĩa và bỏ qua chúng có thể tiết kiệm băng thông. Điều này được gọi là che giấu thời gian. Mã hóa nhận thức phụ thuộc rất nhiều vào việc không mã hóa hoặc truyền âm thanh mà người nghe sẽ không nhận thức được.

# 7.4.2 Video kỹ thuật số

Giờ chúng ta đã biết tất cả về tai, giờ là lúc chuyển sang mắt. (Không, phần này không được theo sau bởi phần trên mũi ). Mắt người có đặc tính là khi một hình ảnh xuất hiện trên võng mạc, hình ảnh được giữ lại trong một vài mili giây trước khi phân rã. Nếu một chuỗi hình ảnh được vẽ ở tốc độ 50 hình/giây, mắt không nhận ra rằng nó đang nhìn vào những hình ảnh rời rạc. Tất cả các hệ thống video kể từ khi anh em nhà Lumière phát minh ra máy chiếu phim vào năm 1895 đều khai thác nguyên tắc này để tạo ra hình ảnh chuyển động.

Biểu diễn video kỹ thuật số đơn giản nhất là một chuỗi các khung hình, mỗi khung hình bao gồm một lưới hình chữ nhật gồm các yếu tố hình ảnh, hoặc pixel.Kích thước phổ biến cho màn hình từ

/$1280 \times 720$
/
(được gọi là 720p),

/$1920 \times 1080$
/
(được gọi là video 1080p hoặc HD),

/$3840 \times 2160$
/
(gọi là 4K) và

/$7680 \times 4320$
/
(gọi là 8K).

Hầu hết các hệ thống sử dụng 24 bit mỗi pixel, với 8 bit cho các thành phần màu đỏ, xanh lam và xanh lục (RGB). đỏ, xanh lam và xanh lục là các màu phụ gia chính và mọi màu khác có thể được tạo ra từ việc chồng lên chúng ở cường độ thích hợp.

Tỷ lệ khung hình cũ hơn thay đổi từ 24 khung hình/giây, mà phim truyền thống dựa trên phim sử dụng, thông qua 25,00 khung hình/giây (hệ thống PAL được sử dụng trong hầu hết các thế giới), đến 30 khung hình/giây (hệ thống NTSC của Mỹ ). Trên thực tế, nếu bạn muốn kén chọn, NTSC sử dụng 29,97 khung hình/giây thay vì 30 do một sự xâm nhập các kỹ sư giới thiệu trong quá trình chuyển đổi từ truyền hình đen trắng sang màu sắc. Một chút băng thông cần thiết cho một phần quản lý màu sắc vì vậy họ đã lấy nó bằng cách giảm tỷ lệ khung hình 0,03 khung hình/giây. PAL sử dụng màu sắc từ khi thành lập, vì vậy tỷ lệ thực sự là chính xác 25,00 khung hình/giây. Ở Pháp, một hệ thống hơi khác, được gọi là SECAM, được phát triển một phần, để bảo vệ các công ty Pháp khỏi các nhà sản xuất truyền hình Đức. Nó cũng chạy ở chính xác 25,00 khung hình/giây. Trong những năm 1950, các nước Cộng sản Đông Âu đã áp dụng SECAM để ngăn chặn người dân của họ xem truyền hình Tây Đức (PAL) và nhận được những ý tưởng tồi.

Để giảm lượng băng thông cần thiết để phát tín hiệu truyền hình qua không khí, các đài truyền hình đã áp dụng một sơ đồ trong đó các khung hình được chia thành hai trường, một với các hàng số lẻ và một với các hàng số chẵn, được phát xen kẽ. Điều này có nghĩa là 25 khung hình/giây thực sự là 50 trường/giây. Sơ đồ này được gọi là đan xen, và cho ít nhấp nháy hơn phát toàn bộ các khung hình lần lượt. Video hiện đại không sử dụng đan xen và chỉ gửi toàn bộ các khung hình theo trình tự, thường là ở 50 khung hình/giây (PAL) hoặc 59,94 khung hình/giây (NTSC).

# Nén video

Từ cuộc thảo luận của chúng ta về video kỹ thuật số, chúng ta có thể thấy rõ rằng nén là rất quan trọng trong việc gửi video qua Internet. Thậm chí video 720p PAL tuần hoàn đòi hỏi 553 Mbps băng thông và HD, 4K, và 8K đòi hỏi nhiều hơn thế. Để tạo ra một chuẩn nén video có thể được sử dụng trên tất cả các nền tảng và bởi tất cả các nhà sản xuất, các ủy ban tiêu chuẩn đã tạo ra một nhóm gọi là MPEG (Motion Picture Experts Group) để đưa ra một chuẩn toàn cầu. Rất ngắn gọn, các chuẩn nó đưa ra, được gọi là MPEG-1, MPEG-2, và MPEG-4, hoạt động như thế này. Cứ vài giây một khung hình hoàn chỉnh được truyền đi. Khung hình được nén bằng một thuật toán JPEG quen thuộc được sử dụng cho các bức ảnh tĩnh kỹ thuật số. Sau đó, trong vài giây tiếp theo, thay vì gửi toàn bộ khung hình, máy phát sẽ gửi ra sự khác biệt giữa khung hình hiện tại và khung nền (đầy đủ) mà nó mới gửi đi gần đây nhất.

Trước hết, chúng ta hãy xem xét ngắn gọn thuật toán JPEG (Joint Photographic Experts Group-Tập đoàn chuyên gia nhiếp ảnh chung) để nén một ảnh tĩnh. Thay vì làm việc với các thành phần RGB, nó chuyển đổi ảnh thành các thành phần độ sáng (độ sáng) và độ sắc (màu sắc) vì mắt nhạy cảm với độ sáng hơn nhiều so với độ sắc, cho phép sử dụng ít bit hơn để mã hóa độ sắc mà không làm mất chất lượng ảnh. Ảnh sau đó được chia thành các khối thường là màu trắng, màu đen, màu trắng

/$8 \times 8$
/
hoặc

/$10 \times 10$
/
pixel, mỗi pixel được xử lý riêng biệt. Riêng biệt,

Độ chói và độ sắc được chạy qua một loại biến đổi Fourier (về mặt kỹ thuật là một biến đổi cosin rời rạc) để có được quang phổ. Biên độ tần số cao sau đó có thể bị loại bỏ. Biên độ càng bị loại bỏ, ảnh càng mờ và ảnh bị nén càng nhỏ. Sau đó các kỹ thuật nén không mất gì tiêu chuẩn như mã hóa độ dài chạy và mã hóa Huffman được áp dụng cho các biên độ còn lại. Nếu điều này nghe có vẻ phức tạp, thì đúng là phức tạp, nhưng máy tính khá giỏi trong việc thực hiện các thuật toán phức tạp.

Bây giờ đến phần MPEG, được mô tả dưới đây một cách đơn giản. Khung theo sau một khung JPEG đầy đủ (cơ sở) có thể rất giống với khung JPEG, vì vậy thay vì mã hóa khung đầy đủ, chỉ những khối khác với khung cơ sở được truyền đi. Một khối chứa, nói, một mảnh trời xanh có thể giống như nó đã được 20 msec trước đó, vì vậy không cần phải truyền lại. Chỉ những khối đã thay đổi cần được truyền lại.

Ví dụ, hãy xem xét tình huống một máy ảnh được gắn chắc chắn trên một giá ba chân với một diễn viên đi bộ về phía một cái cây và ngôi nhà tĩnh lặng. Ba khung hình đầu tiên được trình bày trong Hình 7-32. Việc mã hóa khung hình thứ hai chỉ gửi các khối đã thay đổi. Về mặt khái niệm, người nhận bắt đầu tạo ra khung hình thứ hai bằng cách sao chép khung hình đầu tiên vào bộ đệm và sau đó áp dụng các thay đổi. Sau đó, nó lưu trữ khung hình thứ hai chưa được nén để hiển thị. Nó cũng sử dụng khung hình thứ hai làm cơ sở để áp dụng các thay đổi mô tả sự khác biệt giữa khung hình thứ ba và thứ hai.

![](images/211cc5608b39c7fcab01948f960330c90b6e5addda1e178dee3dd6ecb64a106b.jpg)

<chi tiết>
<tóm tắt>hình_ảnh tự nhiên</tóm tắt>

Bản vẽ đơn giản của một ngôi nhà với một cái cây và một người đứng gần đó trên nền lưới (không có chữ hoặc ký hiệu)
</details>

![](images/b0b530e55b6c3f61ed87c5316670d960652001696bb0bd31167ec9aa08498374.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Bản vẽ đơn giản của một ngôi nhà với một cái cây và một người đứng gần nó trên nền lưới (không có chữ hoặc ký hiệu)
</details>

![](images/664219f14651464b63d0861571796689596c99e4a79426f1c5bc0789c34b7b43.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Bản vẽ đơn giản của một ngôi nhà, cây và người đứng trên nền lưới (không có chữ hoặc ký hiệu)
</details>

Hình 7-32. Ba khung hình liên tiếp

Nó phức tạp hơn một chút so với điều này, mặc dù.Nếu một khối (giả sử, các diễn viên) là hiện diện trong khung thứ hai nhưng đã di chuyển, MPEG cho phép bộ mã hóa để nói, trong thực tế, "khối 29 từ khung trước đó là hiện diện trong khung mới bù đắp bởi một khoảng cách

/$(\Delta x, \Delta y)$
/
và hơn nữa, điểm ảnh thứ sáu đã thay đổi thành abc và điểm ảnh thứ 24 bây giờ là xyz. "Điều này cho phép nén nhiều hơn nữa.

Chúng tôi đã đề cập đến đối xứng giữa mã hóa và giải mã trước đây. Ở đây chúng ta thấy một. Bộ mã hóa có thể dành nhiều thời gian như nó muốn tìm kiếm các khối đã di chuyển và các khối đã thay đổi một chút để xác định xem nó là tốt hơn để gửi một danh sách cập nhật cho khung trước hoặc một khung JPEG hoàn chỉnh mới Tìm kiếm một khối đã di chuyển là rất nhiều công việc hơn chỉ đơn giản là sao chép một khối từ hình ảnh trước và dán nó vào một khối mới tại một đã biết

/$(\Delta x, \Delta y)$
/
bù đắp.

Để hoàn chỉnh hơn một chút, MPEG thực sự có ba loại khung hình khác nhau, không chỉ hai:

1. I (Intracoded) là các ảnh tĩnh đã nén khép kín.
2. P (P dự đoán) các khung có sự khác biệt so với khung trước đó.
3. Các khung B (hai chiều) có mã khác với khung I tiếp theo.

Khung B yêu cầu bộ nhận dừng xử lý cho đến khung I tiếp theo đến và sau đó làm việc ngược lại từ nó. Đôi khi điều này cho phép nén nhiều hơn, nhưng bộ mã hóa liên tục kiểm tra xem sự khác biệt với khung trước hay sự khác biệt với bất kỳ một trong 30, 50, hay 80 khung tiếp theo cho kết quả nhỏ nhất là tốn thời gian ở phía mã hóa, nhưng không tốn thời gian ở phía giải mã. Sự bất đối xứng này được khai thác tối đa để cho tập tin nhỏ nhất có thể được mã hóa. Các tiêu chuẩn MPEG không xác định cách tìm kiếm, cách tìm kiếm, hay sự kết hợp tốt như thế nào để gửi sự khác biệt hay một khối mới hoàn chỉnh. Điều này tùy thuộc vào mỗi lần thực hiện.

Âm thanh và video được mã hóa riêng biệt như chúng ta đã mô tả. Tệp cuối cùng được mã hóa MPEG bao gồm các khối chứa một số hình ảnh nén và âm thanh nén tương ứng sẽ được phát trong khi các khung trong khối đó được hiển thị. Bằng cách này, video và âm thanh được giữ đồng bộ.

Lưu ý rằng đây là một mô tả khá đơn giản. Trong thực tế, nhiều thủ thuật được sử dụng để có được nén tốt hơn, nhưng những ý tưởng cơ bản được đưa ra trên đây về cơ bản là chính xác. Định dạng gần đây nhất là MPEG-4, còn được gọi là MP4. Nó được định nghĩa chính thức trong một tiêu chuẩn được gọi là H.264. Nó kế nhiệm (được xác định cho độ phân giải lên đến 8K) là H.265. H.264 là định dạng mà hầu hết máy ảnh video của người tiêu dùng sản xuất. Bởi vì máy ảnh phải ghi lại video trên thẻ SD hoặc phương tiện khác trong thời gian thực, nó có rất ít thời gian để săn tìm các khối đã di chuyển một chút. Do đó, nén không tốt như một studio Hollywood có thể làm khi nó tự động phân bổ 10.000 máy tính tại một máy chủ đám mây để mã hóa sản phẩm mới nhất của nó. Đây là mã hóa/giải mã sự bất đối xứng trong hành động.

# 7.4.3 Truyền phát phương tiện được lưu trữ

Bây giờ chúng ta hãy chuyển sang các ứng dụng mạng. Trường hợp đầu tiên của chúng ta là phát trực tuyến một video đã được lưu trữ trên máy chủ ở đâu đó, ví dụ: xem video trên YouTube hoặc Netflix. Ví dụ phổ biến nhất là xem video qua Internet. Đây là một dạng VoD (Video theo yêu cầu).

Internet đầy các trang web âm nhạc và video phát các tập tin đa phương tiện được lưu trữ. Thật ra, cách dễ nhất để xử lý phương tiện được lưu trữ là không phát trực tiếp. Cách đơn giản để làm cho video (hoặc bản nhạc) có sẵn chỉ là xử lý các tập tin được lưu trữ.

Bạn có thể tải tập tin video (hoặc âm thanh) được mã hóa sẵn dưới dạng một trang web rất lớn và để trình duyệt tải xuống. Trình tự bốn bước được hiển thị trong Hình 7-33.

![](images/f57a067d32e2ddfe666ef5eb0b9ab457a533c3004779bc54c590b442df80baa1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Client"] --|4: Phát phương tiện| B["Trình phát đa phương tiện"]
A -->|3: Lưu phương tiện| C["Trình duyệt"]
C -->|1: Yêu cầu phương tiện (HTTP)| D["Máy chủ"]
C -->|2: Phản hồi phương tiện (HTTP)| D
D --> E["Máy chủ web"]
D --> F["Đĩa"]
```
</details>

Hình 7-33. Phát phương tiện qua Web thông qua việc tải xuống đơn giản.

Trình duyệt sẽ hoạt động khi người dùng nhấp vào một bộ phim. Trong bước 1, nó gửi một yêu cầu HTTP cho bộ phim đến máy chủ Web mà bộ phim được liên kết. Trong bước 2, máy chủ lấy bộ phim (chỉ là một tập tin ở định dạng MP4 hoặc một số định dạng khác) và gửi nó trở lại trình duyệt. Sử dụng loại MIME, trình duyệt tìm cách hiển thị tập tin. Trình duyệt sau đó lưu toàn bộ bộ phim vào một tập tin scratch trên đĩa trong bước 3. Sau đó nó bắt đầu trình phát media, chuyển cho nó tên của tập tin scratch. Cuối cùng, trong bước 4, trình phát media bắt đầu đọc tập tin và phát bộ phim. Về mặt khái niệm, điều này không khác gì lấy và hiển thị một trang web tĩnh, ngoại trừ tập tin tải xuống được "hiển thị" bằng cách sử dụng trình phát media thay vì chỉ ghi điểm ảnh lên màn hình.

Về nguyên tắc, cách tiếp cận này hoàn toàn đúng. Nó sẽ phát phim. Không có vấn đề về mạng thời gian thực nào cần giải quyết, vì tải xuống chỉ đơn giản là tải tập tin. Vấn đề duy nhất là toàn bộ video phải được truyền qua mạng trước khi phim bắt đầu. Hầu hết khách hàng không muốn đợi một giờ để " video theo yêu cầu " bắt đầu, vì vậy cần một cái gì đó tốt hơn.

Cần thiết một trình phát đa phương tiện được thiết kế để phát trực tuyến. Nó có thể là một phần của trình duyệt Web hoặc một chương trình bên ngoài được gọi bởi trình duyệt khi cần phát video. Các trình duyệt hiện đại hỗ trợ HTML5 thường có trình phát đa phương tiện tích hợp.

Một media player có 5 công việc chính phải làm:

1. Quản lý giao diện người dùng.   
2. Xử lý lỗi đường truyền.   
3. Giải nén nội dung.   
4. Loại bỏ sự bồn chồn.   
5. Giải mã tập tin.

Hầu hết các máy phát phương tiện ngày nay đều có giao diện người dùng lấp lánh, đôi khi mô phỏng một đơn vị âm thanh nổi, với các nút, nút bấm, thanh trượt và màn hình hiển thị sáng bóng.

Các bảng mặt trước có thể hoán đổi cho nhau, được gọi là skins, mà người dùng có thể thả vào trình phát. Trình phát phương tiện phải quản lý tất cả điều này và tương tác với người dùng.

Ba bước kế tiếp có liên quan và phụ thuộc vào giao thức mạng. Chúng ta sẽ lần lượt đi qua từng bước, bắt đầu với xử lý lỗi truyền. Xử lý lỗi phụ thuộc vào việc vận chuyển dựa vào TCP như HTTP được dùng để vận chuyển phương tiện, hay vận chuyển dựa vào UDP như RTP (Giao thức thời gian thực ). Nếu vận chuyển dựa vào TCP được dùng, thì trình phát phương tiện không có lỗi nào để sửa, vì TCP đã cung cấp độ tin cậy bằng cách sử dụng truyền lại. Đây là một cách dễ dàng để xử lý lỗi, ít nhất là cho trình phát phương tiện, nhưng nó làm phức tạp việc gỡ bỏ jitter trong bước sau, vì việc định giờ và yêu cầu truyền lại gây ra sự trễ không chắc chắn và biến thiên trong phim.

Hoặc, một phương tiện vận chuyển dựa vào UDP như RTP có thể được dùng để di chuyển dữ liệu. Với giao thức này, không có truyền lại. Như vậy, mất gói tin do tắc nghẽn hoặc lỗi truyền dẫn có nghĩa là một số phương tiện không đến. Tùy thuộc vào trình phát phương tiện để xử lý vấn đề này. Một cách là bỏ qua vấn đề và chỉ có vài bit âm thanh và hình ảnh sai. Nếu lỗi không thường xuyên, cách này hoạt động tốt và hầu như không ai nhận ra. Một khả năng khác là sử dụng sửa lỗi chuyển tiếp, như mã hóa tập tin video với một số dư thừa, như mã Hamming hay mã Reed-Solomon. Sau đó trình phát phương tiện sẽ có đủ thông tin để tự sửa lỗi, không cần yêu cầu truyền lại hay bỏ qua các bit phim bị hỏng.

Nhược điểm ở đây là thêm sự dư thừa vào tập tin làm cho nó lớn hơn. Một cách tiếp cận khác liên quan đến việc dùng truyền lại có chọn lọc các phần của luồng video quan trọng nhất để phát lại nội dung. Chẳng hạn, trong một chuỗi video đã nén, một tổn thất gói tin trong khung I có hậu quả nhiều hơn, vì các lỗi giải mã do tổn thất có thể truyền đi khắp nhóm ảnh. Mặt khác, tổn thất trong các khung phái sinh, bao gồm khung P và khung B, dễ phục hồi hơn. Tương tự, giá trị của truyền lại cũng phụ thuộc vào việc truyền lại nội dung có đến đúng lúc để phát lại hay không. Kết quả là, một số truyền lại có thể có giá trị hơn nhiều so với những truyền khác, và truyền lại có chọn lọc một số gói tin nào đó (v. d., những gói trong khung I sẽ đến trước khi phát lại) là một chiến lược khả dĩ. Các giao thức đã được xây dựng trên RTP và QUIC để cung cấp bảo vệ tổn thất không đồng đều khi video được phát qua UDP (Feamster et al. , 2000; và Palmer et al. , 2018).

Công việc thứ ba của trình phát đa phương tiện là giải nén nội dung. Mặc dù công việc này đòi hỏi tính toán cao, nó khá đơn giản. Vấn đề gai góc là làm thế nào để giải mã phương tiện nếu giao thức mạng bên dưới không sửa lỗi truyền tải. Trong nhiều lược đồ nén, dữ liệu sau không thể được giải nén cho đến khi dữ liệu trước đó được giải nén, vì dữ liệu sau được mã hóa tương đối với dữ liệu trước đó. Hãy nhớ rằng khung P dựa trên khung I gần đây nhất (và các khung I khác theo sau nó ). Nếu khung I bị hỏng và không thể giải mã, tất cả khung P tiếp theo đều vô dụng. Trình phát đa phương tiện sẽ bị buộc phải đợi khung I tiếp theo và bỏ qua vài giây video.

Thực tế này buộc bộ mã hóa phải đưa ra quyết định. Nếu các khung I được đặt cách nhau gần nhau, ví dụ, một trên giây, khoảng cách khi xảy ra lỗi sẽ khá nhỏ, nhưng video sẽ lớn hơn vì các khung I lớn hơn nhiều so với khung P hoặc B. Nếu các khung I cách nhau, ví dụ, 5 giây, file video sẽ nhỏ hơn nhiều nhưng sẽ có khoảng cách 5 giây nếu khung I bị hỏng và khoảng cách nhỏ hơn nếu khung P bị hỏng. Vì lý do này, khi giao thức cơ bản là TCP, các khung I có thể được đặt cách xa nhau hơn nhiều so với khi RTP được sử dụng. Do đó, nhiều trang web truyền video sử dụng TCP để cho phép một file được mã hóa nhỏ hơn với các khung I cách xa nhau và ít băng thông cần thiết để phát lại trơn tru.

Công việc thứ tư là loại bỏ jitter, tác nhân gây hại cho mọi hệ thống thời gian thực. Sử dụng TCP khiến tình trạng này tồi tệ hơn nhiều, vì nó tạo ra những trễ ngẫu nhiên bất cứ khi nào cần truyền lại. Giải pháp chung mà mọi hệ thống truyền phát sử dụng là bộ đệm phát lại. Trước khi bắt đầu phát video, hệ thống thu thập các phương tiện có giá trị 5-30 giây, như trong Hình 7-34. Phát thường xuyên rút phương tiện khỏi bộ đệm để âm thanh rõ ràng và video mượt mà. Độ trễ khởi động cho bộ đệm cơ hội lấp đầy đến mức nước thấp. Ý tưởng là dữ liệu sẽ đến thường xuyên đến mức bộ đệm không bao giờ hoàn toàn trống rỗng. Nếu điều đó xảy ra, việc phát lại phương tiện sẽ bị trì hoãn.

![](images/e3fd81795261bbf19106ab0465c26de38f3db490a8f6019e58aeba4c01083f6a.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
đồ thị con Máy khách
A["Trình phát đa phương tiện"] --> B["Bộ đệm"]
B --> C["Dấu nước thấp"]
B --> D["Dấu nước cao"]
kết thúc
Máy chủ đồ thị con
E["Máy chủ đa phương tiện"] --> B
kết thúc
B --> A
```
</details>

Hình 7-34. Trình phát đa phương tiện chuyển đổi dữ liệu nhập từ máy chủ đa phương tiện và phát từ bộ đệm thay vì trực tiếp từ mạng.

Việc đệm gây ra một biến chứng mới. Trình phát đa phương tiện cần giữ bộ đệm đầy một phần, lý tưởng là giữa điểm nước thấp và nước cao. Có nghĩa là khi bộ đệm vượt qua điểm nước cao, trình phát cần phải bảo nguồn ngừng gửi, để không mất dữ liệu vì thiếu chỗ để đặt nó. Điểm nước cao phải nằm trước khi kết thúc bộ đệm, vì dữ liệu sẽ tiếp tục truyền vào cho đến khi yêu cầu Dừng đến trình phục vụ đa phương tiện. Khi trình phục vụ ngừng gửi và đường ống rỗng, bộ đệm sẽ bắt đầu rút. Khi nó chạm điểm nước thấp, trình phát gửi lệnh Bắt đầu đến trình phục vụ để bắt đầu truyền lại.

Bằng cách sử dụng một giao thức trong đó trình phát media có thể ra lệnh cho máy chủ dừng và khởi động, trình phát media có thể giữ đủ, nhưng không quá nhiều, phương tiện trong bộ đệm để đảm bảo phát mượt mà.Vì RAM khá rẻ trong thời đại này, một trình phát media, ngay cả trên điện thoại thông minh, có thể phân bổ đủ không gian bộ đệm để giữ một phút hoặc nhiều phương tiện hơn, nếu cần thiết.

Cơ chế start-stop có một tính năng thú vị khác. Nó tách rời tốc độ truyền tải của máy chủ với tốc độ phát. Ví dụ, giả sử người chơi phải phát video với 8 Mbps. Khi bộ đệm giảm xuống điểm nước thấp, người chơi sẽ yêu cầu máy chủ truyền tải nhiều dữ liệu hơn. Nếu máy chủ có khả năng truyền tải nó với 100 Mbps, thì không có vấn đề gì. Nó chỉ đi vào và được lưu trữ trong bộ đệm. Khi đạt đến điểm nước cao, người chơi sẽ yêu cầu máy chủ dừng lại. Bằng cách này, tốc độ truyền tải của máy chủ và tốc độ phát đều được tách rời hoàn toàn. Những gì bắt đầu với một hệ thống thời gian thực đã trở thành một hệ thống truyền tải tập tin phi thời gian thực đơn giản. Loại bỏ tất cả các yêu cầu truyền tải thời gian thực là một lý do khác khiến YouTube, Netflix, Hulu, và các máy chủ truyền phát khác sử dụng TCP. Nó làm cho toàn bộ thiết kế hệ thống trở nên đơn giản hơn nhiều.

Xác định kích cỡ của bộ đệm hơi khó khăn. Nếu có nhiều RAM, thoạt nhìn có vẻ như có một bộ đệm lớn và cho phép máy chủ giữ nó gần đầy, phòng khi mạng bị nghẽn sau này. Tuy nhiên, người dùng đôi khi rất khó khăn. Nếu người dùng thấy một cảnh nhàm chán và dùng các nút trên giao diện trình phát đa phương tiện để nhảy tới, điều đó có thể làm cho hầu hết hoặc toàn bộ bộ đệm trở nên vô dụng. Trong bất kỳ trường hợp nào, nhảy tới (hoặc lùi lại) tới một thời điểm cụ thể khó có thể hoạt động trừ khi khung đó là khung I. Nếu không, trình phát phải tìm khung I gần đó. Nếu điểm phát mới nằm ngoài bộ đệm, toàn bộ bộ đệm phải được xóa và nạp lại. Trên thực tế, người dùng nhảy cóc nhiều (và có rất nhiều người nhảy cóc) sẽ lãng phí băng thông mạng bằng cách vô hiệu hóa dữ liệu quý giá trong bộ đệm của họ. Trên toàn hệ thống, sự tồn tại của người dùng nhảy cóc nhiều lập luận cho việc giới hạn kích cỡ bộ đệm, ngay cả khi có nhiều RAM sẵn có. Lý tưởng nhất, trình phát đa phương tiện có thể quan sát hành vi của người dùng và chọn kích cỡ bộ đệm phù hợp với kiểu xem của người dùng.

Tất cả các video thương mại được mã hóa để ngăn chặn vi phạm bản quyền, vì vậy các trình phát phương tiện phải có khả năng giải mã chúng khi chúng đến. Đó là nhiệm vụ thứ năm trong danh sách trên.

# DASH và HLS

Rất nhiều thiết bị để xem phương tiện truyền thông giới thiệu một số phức tạp chúng ta cần phải xem xét ngay bây giờ. Ai đó mua một màn hình 8K sáng, sáng bóng và rất đắt tiền sẽ muốn phim được phân phối trong

/$7680 \times 4320$
/
Nhưng nếu đang giữa chừng một bộ phim thú vị, cô ấy phải đến bác sĩ và muốn xem nó trong phòng chờ trên một

/$1280 \times 720$
/
Từ quan điểm của trang web phát trực tuyến, điều này đặt ra câu hỏi về độ phân giải và tốc độ khung hình nào nên được mã hóa cho phim.

Câu trả lời dễ dàng là sử dụng mọi tổ hợp có thể.Nó lãng phí không gian đĩa để mã hoá mọi bộ phim ở bảy độ phân giải màn hình (ví dụ: smartphone, NTSC, PAL, 720p, HD, 4K và 8K) và sáu tỷ lệ khung hình (ví dụ: 25, 30, 50, 60, 100 và 120), cho tổng cộng 42 biến thể, nhưng không gian đĩa không quá đắt.Một lớn hơn, nhưng không phải là một bộ nhớ đệm.

Vấn đề liên quan. là những gì xảy ra khi người xem ngồi tại nhà với màn hình lớn, sáng bóng của mình, nhưng do tắc nghẽn mạng, băng thông giữa cô ấy và máy chủ đang thay đổi dữ dội và không phải lúc nào cũng hỗ trợ độ phân giải đầy đủ.

May mắn thay, một số giải pháp đã được thực hiện. Một giải pháp là DASH (Dynamic Adaptive Streaming over HTTP ). Ý tưởng cơ bản rất đơn giản và nó tương thích với HTTP (và HTTPS), vì vậy nó có thể được phát trực tuyến trên một trang web. Máy chủ phát trực tuyến đầu tiên mã hoá các bộ phim của nó ở nhiều độ phân giải và tốc độ khung hình và được lưu trữ trong trang trại đĩa của nó. Mỗi phiên bản không được lưu trữ dưới dạng một tệp duy nhất, mà là nhiều tệp, mỗi tệp lưu trữ, ví dụ, 10 giây video và âm thanh. Điều này có nghĩa là một bộ phim 90 phút với bảy độ phân giải màn hình và sáu tốc độ khung hình (42 biến thể) sẽ yêu cầu một bộ phim có độ phân giải cao hơn.

/$42 \times 540 = 22,680$
/
Một bộ phim được tạo ra bởi một tập tin riêng biệt, mỗi tập tin chứa nội dung dài 10 giây. Nói cách khác, mỗi tập tin chứa một phân đoạn của bộ phim ở một độ phân giải và tốc độ khung hình cụ thể. Liên kết với bộ phim là một bản thể hiện, được gọi chính thức là MPD (Media Presentation Description), liệt kê tên của tất cả các tập tin này và thuộc tính của chúng, bao gồm độ phân giải, tốc độ khung hình và số khung hình trong bộ phim.

Để làm cho phương pháp này hoạt động, cả trình phát và máy chủ đều phải sử dụng giao thức DASH.Phía người dùng có thể là chính trình duyệt, một trình phát được chuyển đến trình duyệt dưới dạng chương trình JavaScript hoặc một ứng dụng tuỳ chỉnh (ví dụ: cho thiết bị di động hoặc hộp đầu phát trực tuyến). điều đầu tiên nó làm khi bắt đầu xem phim là lấy danh sách cho phim, đó chỉ là một tập tin nhỏ, vì vậy một yêu cầu HTTPS GET bình thường là tất cả những gì cần thiết.

Người chơi sau đó thẩm vấn thiết bị mà nó đang chạy để khám phá độ phân giải tối đa của nó và có thể các đặc điểm khác, chẳng hạn như định dạng âm thanh nào nó có thể xử lý và có bao nhiêu loa. Sau đó, nó bắt đầu chạy một số thử nghiệm bằng cách gửi tin nhắn thử nghiệm đến máy chủ để cố gắng ước tính có bao nhiêu băng thông. Một khi nó đã tìm ra độ phân giải màn hình có và bao nhiêu băng thông có sẵn, người chơi tham khảo danh sách để tìm ra 10 giây đầu tiên của bộ phim mang lại chất lượng tốt nhất cho màn hình và băng thông có sẵn.

Nhưng đó chưa phải là kết thúc của câu chuyện. Khi phim được phát, người chơi tiếp tục chạy các kiểm tra băng thông. Mỗi khi cần thêm nội dung, nghĩa là khi lượng phương tiện trong bộ đệm đạt đến mức thấp nhất, nó lại hỏi danh sách và đặt hàng tập tin thích hợp tùy thuộc vào vị trí của nó trong phim và độ phân giải và tốc độ khung hình mà nó muốn. Nếu băng thông thay đổi dữ dội trong quá trình phát, bộ phim có thể thay đổi từ 8K ở 100 khung hình/giây sang HD ở 25 khung hình/giây và quay lại vài lần một phút. Bằng cách này, hệ thống sẽ thích nghi nhanh chóng với điều kiện mạng thay đổi và cho phép trải nghiệm xem tốt nhất phù hợp với nguồn lực sẵn có. Các công ty như Netflix đã công bố thông tin về cách họ điều chỉnh tốc độ bit của luồng video dựa trên sự chiếm dụng bộ đệm phát lại (Huang và cộng sự, 2014).

Trong Hình 7-35, khi băng thông giảm, người chơi quyết định yêu cầu các phiên bản có độ phân giải ngày càng thấp. Tuy nhiên, nó cũng có thể bị tổn hại theo những cách khác. Ví dụ, gửi 300 khung hình cho một playout 10 giây đòi hỏi ít hơn

![](images/64606cd9b856cf78a512d572475f15225ce81af61fc5b00220efc866887c9bd8.jpg)

<chi tiết>
<summary>text_image</summary>

Máy chủ
Chọn phim
OK Casablanca
Nhận bảng kê khai
Đây là bảng kê khai
Đo băng thông
Nó là 100 Mbps
Cho tôi đoạn 0 trong 8K
Đây là đoạn 0 trong 8K
Đo băng thông
Nó là 40 Mbps
Cho em đoạn 1 4K
Đây là đoạn 1 ở 4K
Đo băng thông
Đó là 10 Mbps
Cho em đoạn 2 HD
Đây là đoạn 2 ở chế độ HD
Người dùng
Thời gian
Phim phát ở chất lượng 8K
Phim phát ở 4K
HD
</details>

Hình 7-35. DASH được dùng để thay đổi định dạng trong khi xem phim.

băng thông hơn gửi ra 600 hoặc 1200 khung hình cho một 10 giây playout, ngay cả với nén tốt. Trong một pinch thực sự, nó cũng có thể yêu cầu cho một 10 khung hình/giây phiên bản tại

/$480 \times 320$
/
DASH cho phép trình phát thích ứng với các tình huống thay đổi để cung cấp cho người dùng trải nghiệm tốt nhất có thể cho tình huống hiện tại. Hành vi của trình phát và cách nó yêu cầu phân đoạn thay đổi tùy thuộc vào bản chất của dịch vụ phát lại và thiết bị. Dịch vụ có mục đích tránh sự kiện trả đũa có thể yêu cầu một số lượng lớn phân đoạn trước khi phát lại video và yêu cầu phân đoạn theo từng đợt; dịch vụ khác có mục đích tương tác có thể lấy phân đoạn DASH với tốc độ ổn định và nhất quán hơn.

DASH vẫn đang phát triển. Ví dụ, công việc đang tiếp tục giảm độ trễ (Le Feuvre et al., 2015), cải thiện sự mạnh mẽ (Wang và Ren, 2019), công bằng (Altamini, S., và Shirmohammadi, S, 2019), hỗ trợ thực tế ảo (Ribezzo et al., 2018) và xử lý video 4K tốt (Quinlan và Sreenan, 2018).

DASH là phương thức phổ biến nhất để phát video ngày nay, mặc dù có một số lựa chọn thay thế đáng thảo luận. HLS của Apple (HTTP Live Streaming) cũng hoạt động trong trình duyệt sử dụng HTTP. Nó là phương thức được ưa thích để xem video bằng Safari trên iPhone, iPad, MacBook và tất cả các thiết bị Apple. Nó cũng được sử dụng rộng rãi bởi các trình duyệt như Microsoft Edge, Firefox và Chrome, trên nền tảng Windows, Linux và Android. Nó cũng được hỗ trợ bởi nhiều máy chơi game console, TV thông minh và các thiết bị khác có thể phát nội dung đa phương tiện.

Giống như DASH, HLS yêu cầu máy chủ mã hoá bộ phim ở nhiều độ phân giải và tốc độ khung hình, với mỗi phân đoạn chỉ bao gồm một vài giây video để cung cấp cho thích ứng nhanh chóng với các điều kiện thay đổi.HLS cũng có các tính năng khác, bao gồm tua nhanh, tua ngược nhanh, phụ đề trong nhiều ngôn ngữ, và nhiều hơn nữa.Nó được mô tả trong RFC 8216.

Mặc dù các nguyên tắc cơ bản là giống nhau, DASH và HLS khác nhau theo một số cách. DASH là bất khả tri codec, có nghĩa là hoạt động với video bằng cách sử dụng bất kỳ thuật toán mã hóa nào. HLS chỉ hoạt động với các thuật toán mà Apple hỗ trợ, nhưng vì chúng bao gồm H.264 và H.265, sự khác biệt này là nhỏ vì hầu hết các video sử dụng một trong số này. DASH cho phép bên thứ ba dễ dàng chèn quảng cáo vào luồng video, mà HLS không làm. DASH có thể xử lý các lược đồ quản lý quyền kỹ thuật số tùy ý, trong khi HLS chỉ hỗ trợ hệ thống riêng của Apple.

DASH là một tiêu chuẩn chính thức mở, trong khi HLS là một sản phẩm độc quyền. Nhưng điều đó cắt giảm cả hai cách. Bởi vì HLS có một nhà tài trợ mạnh mẽ đằng sau nó, nó có sẵn trên nhiều nền tảng hơn DASH và việc triển khai là cực kỳ ổn định. Mặt khác, YouTube và Netflix đều sử dụng DASH. Tuy nhiên, DASH không được hỗ trợ trên các thiết bị iOS. Rất có thể hai giao thức sẽ tiếp tục tồn tại trong nhiều năm tới.

Phát trực tuyến video là một lực lượng chính thúc đẩy Internet trong nhiều thập kỷ. Để xem lại, xem Li et al. (2013).

Một thách thức đang diễn ra với video phát trực tuyến là đánh giá QoE (Chất lượng trải nghiệm) của người dùng, một cách không chính thức, là mức độ hạnh phúc của người dùng với hiệu suất của ứng dụng phát trực tuyến video. Rõ ràng, đo lường QoE trực tiếp là một thách thức (nó đòi hỏi người dùng phải hỏi về trải nghiệm của họ), nhưng các nhà khai thác mạng ngày càng nhắm đến việc xác định khi nào các ứng dụng phát trực tuyến trải nghiệm các điều kiện có thể ảnh hưởng đến trải nghiệm của người dùng. Nói chung, các tham

# 7.4.4 Truyền phát theo thời gian thực

Không chỉ các video được ghi lại trở nên cực kỳ phổ biến trên Web mà các chương trình phát trực tuyến thời gian thực cũng rất phổ biến. Khi có thể phát trực tuyến âm thanh và video qua Internet, các đài phát thanh và truyền hình thương mại đã có ý tưởng phát nội dung của họ qua Internet cũng như trên không. Không lâu sau đó, các đài đại học bắt đầu phát tín hiệu của họ trên Internet. Sau đó, sinh viên đại học bắt đầu phát sóng trên Internet của riêng họ.

Ngày nay, mọi người và các công ty với mọi kích cỡ đều có thể xem trực tiếp âm thanh và video. Khu vực này là một lò sáng tạo khi các công nghệ và tiêu chuẩn phát triển.

Tôi đã nói với bạn rằng, tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không thể làm gì để thay đổi điều này. Tôi không

Một cách tiếp cận để phát trực tiếp là ghi chương trình vào đĩa. Người xem có thể kết nối với kho lưu trữ của máy chủ, kéo lên bất kỳ chương trình nào và tải xuống để nghe. Một podcast là một tập được lấy theo cách này.

Phát trực tiếp các sự kiện làm tăng thêm các phức tạp cho sự kết hợp, ít nhất là đôi khi. Đối với thể thao, tin tức, và chính trị gia phát biểu dài chán ngắt, phương pháp của Fig. 7-34 vẫn hiệu quả. Khi người dùng đăng nhập vào trang web đăng tin về sự kiện trực tiếp, không có video nào được hiển thị trong vài giây đầu tiên trong khi bộ đệm được lấp đầy. Sau đó, nó giống như xem phim. Người chơi lấy dữ liệu ra khỏi bộ đệm, liên tục được lấp đầy bởi nguồn cấp dữ liệu từ sự kiện trực tiếp. Sự khác biệt thực sự duy nhất là khi phát trực tiếp phim từ máy chủ, máy chủ có thể tải phim có giá trị 10 giây trong một giây nếu kết nối đủ nhanh. Với sự kiện trực tiếp, điều đó là không thể.

# Thoại qua IP

Một ví dụ điển hình về truyền phát thời gian thực, nơi không thể đệm là việc sử dụng Internet để truyền các cuộc gọi điện thoại (có thể bằng video như Skype, FaceTime và nhiều dịch vụ khác).

Kết quả của sự phát triển này là mạng điện thoại đã bị lật ngược. Lưu lượng thoại hiện nay được truyền tải bằng công nghệ Internet và chỉ chiếm một phần rất nhỏ băng thông mạng. Công nghệ đột phá này được gọi là thoại qua IP, và cũng được gọi là điện thoại Internet. (Ngoài ra, "Telephony" được phát âm là "te-LEF-only.") Nó cũng được gọi là khi các cuộc gọi bao gồm video hoặc hội nghị truyền hình.

Sự khác biệt lớn nhất giữa việc phát phim qua Internet và điện thoại Internet là độ trễ thấp. Mạng điện thoại cho phép độ trễ một chiều lên tới 150 msec khi sử dụng, sau đó độ trễ bắt đầu được những người tham gia cảm thấy khó chịu. (Cuộc gọi quốc tế có thể có độ trễ lên tới 400 msec, tại thời điểm đó, trải nghiệm người dùng không tích cực lắm.)

Độ trễ thấp này rất khó đạt được. Chắc chắn, việc đệm 5-10 giây phương tiện truyền thông sẽ không hoạt động (như khi phát sóng một sự kiện thể thao trực tiếp).

Tuy nhiên, một số dạng trễ không thể giảm, ngay cả với UDP. Lấy thí dụ, khoảng cách giữa Seatle và Amsterdam là gần 8000km. Độ trễ lan truyền tốc độ ánh sáng cho khoảng cách này trong sợi quang là 40msec. Chúc bạn thắng được. Trong thực tế, độ trễ lan truyền qua mạng sẽ dài hơn, vì nó sẽ bao quát một khoảng cách lớn hơn (các bit không đi theo một đường tròn lớn) và có độ trễ truyền khi mỗi bộ định tuyến IP cất giữ và chuyển tiếp một gói tin. Độ trễ cố định này ăn vào ngân sách độ trễ chấp nhận được.

Một nguồn khác của độ trễ là liên quan đến kích thước gói tin. Thông thường, gói tin lớn là cách tốt nhất để sử dụng băng thông mạng vì chúng hiệu quả hơn. Tuy nhiên, với tốc độ lấy mẫu âm thanh là 64 kb/g, gói tin 1-KB sẽ mất 125 msec để điền (và thậm chí lâu hơn nếu các mẫu được nén).

Thay vào đó, hệ thống IP giọng nói sử dụng các gói ngắn để giảm độ trễ với chi phí hiệu quả băng thông. Chúng tạo hàng loạt các mẫu âm thanh với đơn vị nhỏ hơn, thường là 20 msec. Với tốc độ 64 kb/g, đây là 160 byte dữ liệu, ít hơn khi nén. Tuy nhiên, theo định nghĩa, độ trễ từ gói tin hóa này sẽ là 20 msec. Độ trễ truyền cũng sẽ nhỏ hơn vì gói tin ngắn hơn. Trong ví dụ của chúng ta, nó sẽ giảm xuống khoảng 1 msec. Bằng cách sử

Chúng ta chưa nói đến chi phí phần mềm, nhưng nó cũng sẽ ăn một số ngân sách chậm trễ. Điều này đặc biệt đúng với video, vì nén thường cần thiết để vừa video vào băng thông có sẵn. Không giống như truyền phát từ một tập tin được lưu trữ, không có thời gian để có một bộ mã hóa chuyên dụng cho mức độ nén cao. Bộ mã hóa và bộ giải mã phải chạy nhanh.

Vẫn còn cần thiết bộ đệm để phát các mẫu phương tiện đúng giờ (để tránh âm thanh khó hiểu hay video giật), nhưng số lượng bộ đệm phải được giữ rất ít, vì thời gian còn lại trong ngân sách trễ được tính bằng mili giây. Khi gói tin mất quá lâu để đến, trình phát sẽ bỏ qua các mẫu còn thiếu, có lẽ chơi nhiễu xung quanh hay lặp lại một khung để che giấu sự mất mát cho người dùng. Có một sự đánh đổi giữa kích cỡ của bộ đệm được dùng để xử lý jitter và số lượng phương tiện bị mất. Một bộ đệm nhỏ hơn làm giảm độ trễ nhưng dẫn đến mất mát nhiều hơn do jitter. Cuối cùng, khi kích cỡ của bộ đệm thu nhỏ, sự mất mát sẽ trở nên đáng chú ý đối với người dùng.

Những độc giả có quan sát có thể nhận thấy rằng cho đến nay chúng ta chưa nói gì về các giao thức lớp mạng trong phần này. Mạng có thể giảm độ trễ, hay ít nhất là jitter, bằng cách sử dụng các cơ chế chất lượng dịch vụ. Lý do vấn đề này chưa từng xuất hiện trước đây là truyền phát có thể hoạt động với độ trễ đáng kể, ngay cả trong trường hợp truyền phát trực tiếp. Nếu độ trễ không phải là mối quan tâm lớn, một bộ đệm ở máy chủ cuối cùng là đủ để giải quyết vấn đề jitter. Tuy nhiên, đối với hội nghị thời gian thực, điều quan trọng là phải có mạng giảm độ trễ và jitter để đáp ứng ngân sách cho độ trễ. Thời điểm duy nhất không quan trọng là khi có quá nhiều băng thông mạng đến nỗi mọi người đều nhận được dịch vụ tốt.

Ở Chương 5, chúng tôi đã mô tả hai cơ chế chất lượng dịch vụ hỗ trợ mục tiêu này. Một là DS (Dịch vụ phân biệt ), trong đó gói tin được đánh dấu thuộc các lớp khác nhau và nhận được cách xử lý khác nhau trong mạng. Điểm đánh dấu thích hợp cho gói tin IP qua giọng nói là độ trễ thấp. Trong thực tế, hệ thống đặt điểm mã hóa DS thành giá trị nổi tiếng cho lớp Chuyển tiếp Nhanh với độ trễ thấp. Điều này đặc biệt hữu ích khi truy cập qua đường truyền băng thông rộng, vì các đường truyền này có xu hướng bị tắc nghẽn khi lưu lượng Web hoặc lưu lượng khác cạnh tranh để sử dụng liên kết. Với đường dẫn mạng ổn định, độ trễ và jitter sẽ tăng do tắc nghẽn. Mỗi gói 1KB mất 8 msec để gửi qua liên kết 1Mbps, và gói tin IP qua giọng nói sẽ bị trì hoãn nếu nó đang ở trong hàng đợi đằng sau lưu lượng Web. Tuy nhiên, với độ trễ thấp, gói tin IP qua giọng nói sẽ nhảy lên đầu hàng đợi, bỏ qua gói tin Web và giảm độ trễ.

Cơ chế thứ hai có thể giảm độ trễ là đảm bảo rằng có đủ băng thông.Nếu băng thông có sẵn thay đổi hoặc tốc độ truyền dao động (như với video nén) và đôi khi không đủ băng thông, hàng đợi sẽ tăng lên và thêm vào độ trễ.Điều này sẽ xảy ra ngay cả với DS.Để đảm bảo đủ băng thông, có thể đặt chỗ với mạng. Khả năng này được cung cấp bởi các dịch vụ tích hợp.

Tiếc là nó không được triển khai rộng rãi. Thay vào đó, mạng được thiết kế cho một mức lưu lượng dự kiến, hoặc khách hàng mạng được cung cấp thỏa thuận cấp dịch vụ cho một mức lưu lượng nhất định. Ứng dụng phải hoạt động dưới mức này để tránh gây tắc nghẽn và trì hoãn không cần thiết. Đối với hội nghị video thông thường tại nhà, người dùng có thể chọn chất lượng video làm proxy cho băng thông cần thiết, hoặc phần mềm có thể tự động kiểm tra đường dẫn mạng và chọn chất lượng thích hợp.

Bất kỳ yếu tố nào trên đây đều có thể khiến độ trễ trở nên không thể chấp nhận được, vì vậy hội nghị thời gian thực đòi hỏi phải chú ý đến tất cả chúng. Để có cái nhìn tổng quan về giọng nói trên IP và phân tích các yếu tố này, xem Sun và cộng sự (2015).

Giờ đây, khi đã thảo luận về vấn đề độ trễ trong đường truyền phát trực tuyến, chúng ta sẽ chuyển sang vấn đề chính khác mà hệ thống hội nghị phải giải quyết. Vấn đề này là làm thế nào để thiết lập và hủy các cuộc gọi. Chúng ta sẽ xem xét hai giao thức được sử dụng rộng rãi cho mục đích này, H.323 và SIP. Skype và Face-Time là những hệ thống quan trọng khác, nhưng hoạt động bên trong của chúng là độc quyền.

#H.323

Trước khi các cuộc gọi thoại và video được thực hiện qua Internet, mọi người đều biết rõ rằng nếu mỗi nhà cung cấp thiết kế một ngăn xếp giao thức riêng, hệ thống sẽ không bao giờ hoạt động. Để tránh vấn đề này, một số bên liên quan đã tập hợp dưới sự bảo trợ của ITU để đưa ra các tiêu chuẩn. Năm 1996, ITU đưa ra khuyến nghị H. 323, mang tên "Hệ thống điện thoại trực quan và thiết bị cho mạng cục bộ cung cấp chất lượng dịch vụ không được đảm bảo." Chỉ ngành điện thoại mới nghĩ ra cái tên đó. Sau một số chỉ trích, nó được đổi thành "Hệ thống truyền thông đa phương tiện dựa trên gói" trong bản sửa đổi năm 1998. H. 323 là nền tảng cho hệ thống hội nghị Internet rộng rãi đầu tiên và vẫn được sử dụng rộng rãi.

H.323 là một khái quát tổng quan về kiến trúc của điện thoại Internet hơn là một giao thức cụ thể. Nó tham khảo một số lượng lớn các giao thức cụ thể để mã hóa giọng nói, thiết lập cuộc gọi, tín hiệu, truyền dữ liệu và các lĩnh vực khác thay vì chỉ định những thứ này. Mô hình chung được mô tả trong Hình 7-36. Ở trung tâm là một cổng kết nối Internet với mạng điện thoại. Nó nói các giao thức H.323 ở phía Internet và các giao thức PSTN ở phía điện thoại. Các thiết bị giao

![](images/8fa4aa767e572a47723ad919f72d0496b825a4b07fcb9d227842593ddde6c60e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
đồ thị con "Vùng"
A["Máy tính"] --> B["Internet"]
C["Người gác cổng"] --> B
D["Terminal"] --> B
B --> E["Cổng"]
E --> F["Mạng điện thoại"]
kết thúc
sơ đồ con "Thiết bị đầu cuối"
G["Máy tính"] --> H["Internet"]
Tôi["Người gác cổng"] --> H
J["Máy tính"] --> H
K["Máy tính"] --> H
L["Máy tính"] --> H
M["Máy tính"] --> H
N["Máy tính"] --> H
O["Máy tính"] --> H
P["Máy tính"] --> H
Q["Máy tính"] --> H
R["Máy tính"] --> H
S["Máy tính"] --> H
T["Máy tính"] --> H
U["Máy tính"] --> H
kết thúc
sơ đồ con "Thiết bị đầu cuối"
V["Máy tính"] --> W["Internet"]
X["Người gác cổng"] --> W
Y["Máy tính"] --> W
Z["Máy tính"] --> W
AA["Máy tính"] --> W
AB["Máy tính"] --> W
AC["Máy tính"] --> W
AD["Máy tính"] --> W
AE["Máy tính"] --> W
AF["Máy tính"] --> W
AG["Máy tính"] --> W
AH["Máy tính"] --> W
AI["Máy tính"] --> W
kết thúc
sơ đồ con "Thiết bị đầu cuối"
AJ["Máy tính"] --> AK["Internet"]
AL["Người gác cổng"] --> AK
AM["Máy tính"] --> AK
AN["Máy tính"] --> AK
AO["Máy tính"] --> AK
AP["Máy tính"] --> AK
AQ["Máy tính"] --> AK
AR["Máy tính"] --> AK
AS["Máy tính"] --> AK
AT["Máy tính"] --> AK
AU["Máy tính"] --> AK
AV["Máy tính"] --> AK
AW["Máy tính"] --> AK
AX["Máy tính"] --> AK
AY["Cổng"] --> AZ["Mạng điện thoại"]
kết thúc
```
</details>

Hình 7-36. Mô hình kiến ​​trúc H.323 cho điện thoại Internet.

Mạng điện thoại cần một số giao thức. Đầu tiên, có một giao thức mã hóa và giải mã âm thanh và video. Các biểu diễn điện thoại tiêu chuẩn của một kênh thoại đơn bằng 64 kb/g âm thanh số (8000 mẫu 8 bit/giây) được xác định theo khuyến nghị của ITU là G.711. Tất cả các hệ thống H.323 đều phải hỗ trợ G.711. Các mã hóa khác có thể nén giọng nói được cho phép, nhưng không bắt buộc. Chúng sử dụng các thuật toán nén khác nhau và có

Vì nhiều thuật toán nén được cho phép, cần có một giao thức để cho phép các thiết bị đầu cuối thương lượng với nhau xem họ sẽ sử dụng cái nào. Giao thức này được gọi là H. 245. Nó cũng thương lượng các khía cạnh khác của kết nối như tốc độ bit.

RTCP cần thiết để điều khiển các kênh RTP. Cũng cần thiết một giao thức để thiết lập và phát hành kết nối, cung cấp âm quay số, tạo âm chuông, và phần còn lại của điện thoại tiêu chuẩn. ITU Q.931 được dùng ở đây. Thiết bị cuối cũng cần một giao thức để nói chuyện với người gác cổng (nếu có ). Cho mục đích này, H.225 được dùng. Kênh từ máy tính đến người gác cổng nó quản lý được gọi là kênh RAS (Đăng nhập/Được gửi/Trạng thái ). Kênh này cho phép thiết bị cuối tham gia và rời vùng, yêu cầu và trả lại băng thông, và cung cấp cập nhật trạng thái, cùng những thứ khác. Cuối cùng, cần một giao thức để truyền dữ liệu thực tế. RTP qua UDP được dùng cho mục đích này. Nó được quản lý bởi RTCP, như thường lệ. Vị trí của mọi giao thức này được hiển thị trong Hình 7-37.

<table><tr><td>Audio</td><td>Video</td><td colspan="4">Control</td></tr><tr><td>G.7xx</td><td>H.26x</td><td rowspan="2">RTCP</td><td rowspan="2">H.225 (RAS)</td><td rowspan="2">Q.931 (Signaling)</td><td rowspan="2">H.245 (Call Control)</td></tr><tr><td colspan="2">RTP</td></tr><tr><td colspan="4">UDP</td><td colspan="2">TCP</td></tr><tr><td colspan="6">IP</td></tr><tr><td colspan="6">Link layer protocol</td></tr><tr><td colspan="6">Physical layer protocol</td></tr></table>

Hình 7-37. Ngăn xếp giao thức H.323.

Để xem các giao thức này khớp với nhau như thế nào, hãy xem xét trường hợp một thiết bị đầu cuối PC trên mạng LAN (có người gác cổng) gọi một điện thoại từ xa. Trước tiên PC phải tìm ra người gác cổng, nên nó phát gói tin tìm ra người gác cổng UDP đến cổng 1718. Khi người gác cổng trả lời, PC sẽ biết địa chỉ IP của người gác cổng. Bây giờ PC đăng ký với người gác cổng bằng cách gửi cho nó một thông điệp RAS trong gói UDP. Sau khi được chấp nhận, PC gửi cho người gác cổng một thông điệp nhập học RAS yêu cầu băng thông. Chỉ sau khi băng thông được cấp mới có thể bắt đầu thiết lập cuộc gọi. Ý tưởng yêu cầu băng thông trước là cho phép người gác cổng giới hạn số cuộc gọi. Sau đó nó có thể tránh đăng ký quá mức đường dây đi để giúp cung cấp chất lượng dịch vụ cần thiết.

Một bên là hệ thống điện thoại cũng làm điều tương tự. Khi bạn nhấc máy, tín hiệu được gửi đến văn phòng đầu cuối địa phương. Nếu văn phòng có đủ chỗ cho một cuộc gọi khác, nó sẽ phát ra tiếng quay số. Nếu không, bạn sẽ không nghe thấy gì. Ngày nay, hệ thống này quá cồng kềnh đến nỗi tiếng quay số gần như luôn ngay lập tức, nhưng trong những ngày đầu của điện thoại, nó thường chỉ mất vài giây. Vì vậy, nếu cháu của bạn hỏi bạn "Tại sao lại có tiếng quay số?", bây giờ bạn đã biết. Ngoại trừ lúc đó, có lẽ điện thoại sẽ không còn tồn tại nữa.

Máy tính cá nhân bây giờ thiết lập một kết nối TCP đến người gác cổng để bắt đầu thiết lập cuộc gọi.Thiết lập cuộc gọi sử dụng các giao thức mạng điện thoại hiện có, mà là định hướng kết nối, vì vậy TCP là cần thiết.Ngược lại, hệ thống điện thoại không có gì giống như RAS để cho phép điện thoại thông báo sự hiện diện của họ, vì vậy các nhà thiết kế H.323 được tự do sử dụng UDP hoặc TCP cho RAS, và họ đã chọn UDP trên thấp hơn.

Bây giờ nó đã được cấp phát băng thông, máy tính có thể gửi một thông điệp Q. 931 TẬP TRUNG qua kết nối TCP. Thông điệp này xác định số điện thoại được gọi (hoặc địa chỉ IP và cổng, nếu máy tính được gọi) Người gác cổng trả lời một thông điệp Q. 931 GỌI QUANG để xác nhận đã nhận yêu cầu đúng. Người gác cổng sau đó chuyển tiếp thông điệp TẬP TRUNG đến cổng.

Cổng kết nối, là một nửa máy tính, một nửa công tắc điện thoại, sau đó thực hiện một cuộc gọi điện thoại thông thường đến điện thoại (thông thường) mong muốn. Văn phòng cuối cùng mà điện thoại được gắn vào sẽ quay số điện thoại được gọi và cũng gửi lại một tin nhắn Q. 931 ALERT để báo cho máy tính đang gọi rằng việc đổ chuông đã bắt đầu. Khi người ở đầu bên kia nhấc điện thoại lên, văn phòng cuối cùng sẽ gửi lại một tin nhắn Q. 931 CONNECT để báo hiệu cho máy tính rằng nó có kết nối.

Khi kết nối đã được thiết lập, người gác cổng không còn trong vòng lặp, mặc dù cổng ra, tất nhiên. Gói tin tiếp theo bỏ qua người gác cổng và đi trực tiếp đến địa chỉ IP của cổng ra. Tại thời điểm này, chúng tôi chỉ có một ống trần chạy giữa hai bên. Đây chỉ là một kết nối lớp vật lý cho các bit di chuyển, không có gì hơn. Không bên nào biết bất cứ điều gì về bên kia.

Giao thức H.245 được dùng để đàm phán các tham số của cuộc gọi. Nó dùng kênh điều khiển H.245 luôn luôn mở. Mỗi bên bắt đầu bằng cách thông báo khả năng của mình, ví dụ, nó có thể xử lý video (H.323 có thể xử lý video) hay cuộc gọi hội nghị, nó hỗ trợ codec nào, v. v. Một khi mỗi bên biết bên kia có thể xử lý cái gì, hai kênh dữ liệu một chiều được thiết lập và một codec cùng các tham số khác được gán cho mỗi kênh. Vì mỗi bên có thể có thiết bị khác nhau, hoàn toàn có thể các codec trên các kênh chuyển tiếp và ngược lại là khác nhau. Sau khi mọi cuộc đàm phán hoàn tất, dòng dữ liệu có thể bắt đầu sử dụng RTP. Nó được quản lý bằng RTCP, đóng vai trò trong việc kiểm soát tắc nghẽn. Nếu có video, RTCP xử lý đồng bộ hóa âm thanh/video. Các kênh khác nhau được hiển thị trong Hình 7-38. Khi một bên cúp máy, kênh tín hiệu cuộc gọi Q.931 được dùng để phá hủy kết nối sau khi cuộc gọi hoàn tất để giải phóng tài nguyên không cần thiết nữa.

Khi cuộc gọi bị chấm dứt, máy tính đang gọi liên lạc với người gác cổng một lần nữa bằng một tin nhắn RAS để giải phóng băng thông đã được chỉ định. Ngoài ra, nó có thể thực hiện cuộc gọi khác.

Chúng tôi chưa nói gì về chất lượng dịch vụ cho H.323, mặc dù chúng tôi đã nói nó là một phần quan trọng để hội nghị thời gian thực thành công. Lý do là QoS nằm ngoài phạm vi của H.323. Nếu mạng cơ bản có khả năng tạo kết nối ổn định, không jitter từ máy tính đang gọi đến cổng, QoS trên cuộc gọi sẽ tốt; nếu không, nó sẽ không tốt. Tuy nhiên, bất kỳ kết nối nào cũng có thể được tạo ra bởi H.323.

![](images/693ad02d0e6bb453530f30d7abbcc8e7ed6ae043ce3dfb60138ad9246d096e90.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Người gọi"] --> B["Kênh báo hiệu cuộc gọi (Q.931)"]
A --> C["Kênh điều khiển cuộc gọi (H.245)"]
A --> D["Chuyển tiếp kênh dữ liệu (RTP)"]
A --> E["Kênh dữ liệu đảo ngược (RTP)"]
A --> F["Kênh điều khiển dữ liệu (RTCP)"]
G["Callee"] --> B
G --> C
G --> D
G --> E
G --> F
```
</details>

Hình 7-38. Các kênh logic giữa người gọi và callee trong một cuộc gọi.

phần cuộc gọi ở phía điện thoại sẽ không bị jitter-free, bởi vì đó là cách mạng điện thoại được thiết kế.

# SIP—Giao thức khởi tạo phiên

H.323 được ITU thiết kế. Nhiều người trong cộng đồng Internet xem nó là một sản phẩm telco điển hình: lớn, phức tạp và linh hoạt. Do đó, IETF đã thành lập một ủy ban để thiết kế một cách đơn giản và mô đun hơn để thực hiện thoại qua IP. Kết quả chủ yếu cho đến nay là SIP (Session Initiation Protocol-Giao thức khởi tạo phiên ). Nó được mô tả trong RFC 3261, với nhiều bản cập nhật kể từ đó. Giao thức này mô tả cách thiết lập các cuộc gọi điện thoại, hội thảo video và các kết nối đa phương tiện khác trên Internet. Không giống H.323, một bộ giao thức hoàn chỉnh, SIP là một mô đun duy nhất, nhưng nó được thiết kế để tương thích tốt với các ứng dụng Internet hiện có. Ví dụ, nó định nghĩa số điện thoại là URL, để các trang web có thể chứa chúng, cho phép nhấp chuột vào liên kết để bắt đầu cuộc gọi (giống như cách chương trình mailto cho phép nhấp chuột vào liên kết để mở chương trình gửi email).

SIP có thể thiết lập các phiên hai bên (các cuộc gọi điện thoại thông thường), các phiên đa bên (nơi mọi người có thể nghe và nói), và các phiên đa trung (một người gửi, nhiều người nhận). các phiên có thể chứa âm thanh, video, hoặc dữ liệu, sau này là hữu ích cho nhiều người chơi trò chơi thời gian thực, ví dụ. SIP chỉ xử lý thiết lập, quản lý và kết thúc các phiên. Các giao thức khác, chẳng hạn như RTP/RTCP, cũng được sử dụng để vận chuyển dữ liệu. SIP là một giao thức lớp ứng dụng và có thể chạy qua UDP hoặc TCP, theo yêu cầu.

SIP hỗ trợ nhiều dịch vụ khác nhau, bao gồm xác định vị trí callee (có thể không ở máy tính tại nhà) và xác định khả năng của callee, cũng như xử lý cơ chế thiết lập và kết thúc cuộc gọi. Trong trường hợp đơn giản nhất, SIP thiết lập một phiên từ máy tính của người gọi đến máy tính của callee, vì vậy chúng ta sẽ xem xét trường hợp đó trước.

Số điện thoại trong SIP được biểu diễn dưới dạng URL bằng cách sử dụng lược đồ sip, ví dụ: sip:ilse@cs.university.edu cho một người dùng tên Ilse tại máy chủ được chỉ định bởi

Tên DNS cs.university.edu. URL SIP cũng có thể chứa địa chỉ IPv4, địa chỉ IPv6 hoặc số điện thoại thực tế.

Giao thức SIP là một giao thức dựa trên văn bản được mô hình hóa trên HTTP. Một bên gửi một tin nhắn bằng văn bản ASCII bao gồm tên phương thức trên dòng đầu tiên, tiếp theo là các dòng bổ sung chứa các tiêu đề cho các tham số truyền qua. Nhiều tiêu đề được lấy từ MIME để cho phép SIP tương tác với các ứng dụng Internet hiện có. Sáu phương thức được xác định bởi đặc điểm kỹ thuật cốt lõi được liệt kê trong Hình 7-39.

<table><tr><td>Method</td><td>Description</td></tr><tr><td>INVITE</td><td>Request initiation of a session</td></tr><tr><td>ACK</td><td>Confirm that a session has been initiated</td></tr><tr><td>BYE</td><td>Request termination of a session</td></tr><tr><td>OPTIONS</td><td>Query a host about its capabilities</td></tr><tr><td>CANCEL</td><td>Cancel a pending request</td></tr><tr><td>REGISTER</td><td>Inform a redirection server about the user’s current location</td></tr></table>

Hình 7-39. các phương pháp SIP

Để thiết lập một phiên chạy, người gọi tạo một kết nối TCP với callee và gởi một thông điệp INVITE qua nó, hoặc gởi thông điệp INVITE trong gói UDP. Trong cả hai trường hợp, các tiêu đề trên dòng thứ hai và tiếp theo mô tả cấu trúc của thân thông điệp, chứa khả năng, kiểu phương tiện và định dạng của người gọi. Nếu callee chấp nhận cuộc gọi, nó trả lời bằng mã trả lời kiểu HTTP (số ba chữ số dùng nhóm của Fig. 7-26,

Kết nối được thực hiện bằng cách sử dụng một bắt tay ba chiều, vì vậy người gọi trả lời bằng một tin nhắn ACK để hoàn thành giao thức và xác nhận nhận được tin nhắn 200.

Một trong hai bên có thể yêu cầu kết thúc phiên chạy bằng cách gửi một thông điệp theo phương pháp BYE. Khi bên kia thừa nhận, phiên chạy bị chấm dứt.

Phương pháp TÙY-CHỌN được dùng để truy vấn một máy về khả năng riêng của nó. Nó thường được dùng trước khi bắt đầu một phiên chạy để tìm ra liệu máy đó có khả năng nói qua IP hay bất cứ kiểu phiên chạy nào đang được tính đến hay không.

Phương pháp ĐĂNG KÝ liên quan đến khả năng của SIP để theo dõi và kết nối với người dùng ở xa nhà. Thông điệp này được gởi đến một máy phục vụ địa điểm SIP, nó theo dõi ai ở đâu. Máy phục vụ này sau đó có thể được thẩm tra để tìm địa điểm hiện thời của người dùng. Hoạt động chuyển hướng được minh hoạ trong Hình 7-40. Ở đây, người gọi gửi thông điệp VIẾT ĐỊNH đến một máy phục vụ ủy nhiệm để ẩn chuyển hướng có thể. Máy phục vụ ủy nhiệm sau đó tìm nơi người dùng ở và gởi thông điệp VIẾT ĐỊNH ở đó. Nó sau đó hoạt động như một sự chuyển tiếp cho các thông điệp tiếp theo trong quan hệ ba chiều. Thông điệp LOOKUP và REPLY không phải là một phần của SIP; có thể dùng giao thức thuận tiện nào, phụ thuộc vào kiểu máy phục vụ địa điểm nào được dùng.

![](images/2fb4a3761a6bd38533c0d952bd315afe58c463f9be538f6e898621083b5bc987.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Người gọi -->|1 MỜI 6 OK 7 ACK| Dữ liệu["9 Dữ liệu"]
Dữ liệu -->|2 TÌM KIẾM 3 TRẢ LỜI| ủy nhiệm
Proxy -->|4 MỜI 5 OK 8 ACK| Callee
Callee --> Máy chủ định vị
Máy chủ định vị --> Proxy
Dữ liệu -->|9 Dữ liệu| Callee
```
</details>

Hình 7-40. Sử dụng một máy phục vụ ủy nhiệm và chuyển hướng bằng SIP.

SIP có nhiều tính năng khác mà chúng tôi sẽ không mô tả ở đây, bao gồm chờ cuộc gọi, sàng lọc cuộc gọi, mã hóa và xác thực. Nó cũng có khả năng đặt cuộc gọi từ máy tính sang điện thoại thông thường, nếu có cổng phù hợp giữa Internet và hệ thống điện thoại.

# So sánh H.323 và SIP

Cả H.323 và SIP đều cho phép các cuộc gọi hai bên và đa bên sử dụng cả máy tính và điện thoại làm điểm kết thúc. Cả hai đều hỗ trợ đàm phán tham số, mã hóa và giao thức RTP/RTCP. Một bản tóm tắt về sự tương đồng và khác biệt của chúng được đưa ra trong Hình 7-41.

Mặc dù các bộ tính năng tương tự nhau, hai giao thức này khác nhau rất nhiều về triết lý. H.323 là một tiêu chuẩn điển hình, nặng nề, trong ngành điện thoại, chỉ định ngăn xếp giao thức hoàn chỉnh và xác định chính xác những gì được phép và những gì bị cấm. Cách tiếp cận này dẫn đến các giao thức được xác định rất rõ trong mỗi lớp, giảm bớt nhiệm vụ tương tác. Giá phải trả là một tiêu chuẩn lớn, phức tạp và cứng nhắc, rất khó thích ứng với các ứng dụng trong tương lai.

Ngược lại, SIP là một giao thức Internet điển hình, hoạt động bằng cách trao đổi các dòng văn bản ASCII ngắn. Nó là một mô-đun nhẹ, có thể tương tác tốt với các giao thức Internet khác nhưng kém hiệu quả hơn với các giao thức truyền tín hiệu hệ thống điện thoại hiện có. Vì mô hình IETF của giọng nói qua IP có tính mô-đun cao, nó rất linh hoạt và có thể dễ dàng thích nghi với các ứng dụng mới. Nhược điểm là người dùng gặp phải các vấn đề về khả năng tương tác khi cố gắng giải thích ý nghĩa của tiêu chuẩn.

# 7.5 GIAO HÀNG NỘI DUNG

Internet từng là nơi giao tiếp điểm-điểm, giống như mạng điện thoại. Ban đầu, các học giả sẽ giao tiếp với máy tính từ xa, đăng nhập vào mạng để thực hiện các nhiệm vụ. Mọi người đã sử dụng email để gửi tin nhắn, gửi email cho các học giả, và gửi email cho các học giả.

<table><tr><td>Item</td><td>H.323</td><td>SIP</td></tr><tr><td>Designed by</td><td>ITU</td><td>IETF</td></tr><tr><td>Compatibility with PSTN</td><td>Yes</td><td>Largely</td></tr><tr><td>Compatibility with Internet</td><td>Yes, over time</td><td>Yes</td></tr><tr><td>Architecture</td><td>Monolithic</td><td>Modular</td></tr><tr><td>Completeness</td><td>Full protocol stack</td><td>SIP just handles setup</td></tr><tr><td>Parameter negotiation</td><td>Yes</td><td>Yes</td></tr><tr><td>Call signaling</td><td>Q.931 over TCP</td><td>SIP over TCP or UDP</td></tr><tr><td>Message format</td><td>Binary</td><td>ASCII</td></tr><tr><td>Media transport</td><td>RTP/RTCP</td><td>RTP/RTCP</td></tr><tr><td>Multiparty calls</td><td>Yes</td><td>Yes</td></tr><tr><td>Multimedia conferences</td><td>Yes</td><td>No</td></tr><tr><td>Addressing</td><td>URL or phone number</td><td>URL</td></tr><tr><td>Call termination</td><td>Explicit or TCP release</td><td>Explicit or timeout</td></tr><tr><td>Instant messaging</td><td>No</td><td>Yes</td></tr><tr><td>Encryption</td><td>Yes</td><td>Yes</td></tr><tr><td>Size of standards</td><td>1400 pages</td><td>250 pages</td></tr><tr><td>Implementation</td><td>Large and complex</td><td>Moderate, but issues</td></tr><tr><td>Status</td><td>Widespread, esp. video</td><td>Alternative, esp. voice</td></tr></table>

Hình 7-41. So sánh H.323 và SIP.

Trong một thời gian dài, Internet đã sử dụng video và giọng nói qua IP. Tuy nhiên, kể từ khi Web phát triển, Internet đã trở nên tập trung vào nội dung hơn là giao tiếp. Nhiều người sử dụng Web để tìm kiếm thông tin và tải về rất nhiều nhạc, video và các tài liệu khác. Sự chuyển đổi sang nội dung đã được thể hiện rõ ràng đến mức phần lớn băng thông Internet hiện được sử dụng để cung cấp video được lưu trữ.

Bởi nhiệm vụ phân phối nội dung khác với giao tiếp điểm-điểm, nên nó đặt ra những yêu cầu khác nhau cho mạng lưới. Ví dụ, nếu Sally muốn nói chuyện với John, cô ấy có thể thực hiện cuộc gọi thoại qua IP đến điện thoại di động của anh. Việc liên lạc phải được thực hiện với một máy tính cụ thể; sẽ không có ích gì nếu gọi đến máy tính của Paul. Nhưng nếu John muốn xem trận cricket mới nhất của đội mình, anh sẽ rất vui khi xem video từ bất kỳ máy tính nào có thể cung cấp dịch vụ. Anh không quan tâm máy tính đó là của Sally hay Paul, hay nhiều khả năng là một máy chủ không xác định trên Internet. Nghĩa là, vị trí không quan trọng đối với nội dung, ngoại trừ việc nó ảnh hưởng đến hiệu suất (và tính hợp pháp).

Một khác biệt nữa là một số trang web cung cấp nội dung đã trở nên cực kỳ phổ biến. YouTube là một ví dụ điển hình. Nó cho phép người dùng chia sẻ video do chính họ tạo ra về mọi chủ đề có thể tưởng tượng được. Nhiều người muốn làm điều này. Những người còn lại trong chúng ta muốn xem. Lưu lượng truy cập Internet ngày nay lên tới 70% lượt xem trực tuyến.

video, với phần lớn lưu lượng video trực tuyến đó được phân phối bởi một số ít nhà cung cấp nội dung.

Không có một máy chủ nào đủ mạnh và đáng tin cậy để đáp ứng nhu cầu lớn như vậy. Thay vào đó, YouTube, Netflix và các nhà cung cấp nội dung lớn khác xây dựng các mạng phân phối nội dung của riêng họ. Các mạng này sử dụng các trung tâm dữ liệu trên toàn thế giới để phục vụ nội dung cho một số lượng lớn khách hàng với hiệu suất và tính sẵn có tốt.

Các kỹ thuật phân phối nội dung đã được phát triển theo thời gian. Trong giai đoạn đầu phát triển của Web, sự phổ biến của nó gần như đã bị hủy hoại. Nhu cầu về nội dung ngày càng tăng dẫn đến các máy chủ và mạng lưới thường xuyên bị quá tải. Nhiều người bắt đầu gọi WWW là World Wide Wait (Trình chờ Toàn cầu ). Để giảm sự chậm trễ không ngừng, các nhà nghiên cứu đã phát triển các kiến trúc khác nhau để sử dụng băng thông phân phối nội dung.

Một kiến trúc phổ biến để phân phối kiến trúc nội dung là CDN (Content Delivery Network), đôi khi còn được gọi là Mạng phân phối nội dung.CDN là một bộ bộ nhớ đệm phân phối rất lớn, thường phục vụ nội dung trực tiếp cho khách hàng.CDN từng chỉ dành riêng cho các nhà cung cấp nội dung lớn; một nhà cung cấp nội dung có nội dung phổ biến có thể trả tiền cho một CDN như vậy để yêu cầu Akamai phân phối nội dung của họ, chuẩn bị sẵn bộ nhớ đệm của họ với nội dung cần phân phối.Ngày nay, nhiều nhà cung cấp nội dung lớn, bao gồm Netflix, Google và thậm chí nhiều nhà mạng lưu trữ nội dung của riêng họ (ví dụ, Comcast) hiện đang vận hành CDN của riêng họ.

Một cách khác để phân phối nội dung là thông qua mạng P2P (Peer-to-Peer ), theo đó các máy tính phục vụ nội dung cho nhau, thường không có máy chủ cung cấp riêng biệt hoặc bất kỳ điểm kiểm soát trung tâm nào. Ý tưởng này đã thu hút trí tưởng tượng của mọi người bởi vì, bằng cách hoạt động cùng nhau, nhiều người chơi nhỏ có thể đóng gói một cú đấm khổng lồ.

# 7.5.1 Nội dung và lưu lượng truy cập Internet

Để thiết kế và thiết kế mạng lưới hoạt động tốt, chúng ta cần hiểu lưu lượng truy cập mà chúng phải mang theo. Ví dụ, với sự chuyển đổi sang nội dung, các máy chủ đã được chuyển từ văn phòng công ty sang trung tâm dữ liệu Internet, cung cấp số lượng lớn máy móc có kết nối mạng tuyệt vời. Để chạy một máy chủ nhỏ ngày nay, việc thuê một máy chủ ảo được lưu trữ trong trung tâm dữ liệu Internet dễ dàng hơn và rẻ hơn so với việc vận hành một máy thật ở nhà hoặc văn phòng có kết nối băng thông rộng với Internet.

Lưu lượng truy cập Internet rất lệch lạc. Nhiều thuộc tính mà chúng ta quen thuộc được tập trung quanh mức trung bình. Ví dụ, hầu hết người trưởng thành đều có chiều cao gần với mức trung bình. Có một số người cao và một số người thấp, nhưng rất ít người rất cao hoặc rất thấp. Tương tự, hầu hết các tiểu thuyết đều có vài trăm trang; rất ít tiểu thuyết có 20 trang hoặc 10.000 trang. Đối với các thuộc tính này, có thể thiết kế cho một phạm vi không lớn lắm nhưng vẫn nắm bắt được phần lớn dân số.

Lưu lượng truy cập Internet không giống như thế này.Trong một thời gian dài, người ta đã biết rằng có một số lượng nhỏ các trang web có lưu lượng truy cập lớn (ví dụ: Google, YouTube và Facebook) và một số lượng lớn các trang web có lưu lượng truy cập nhỏ hơn nhiều.

Kinh nghiệm với các cửa hàng cho thuê video, thư viện công cộng và các tổ chức khác cho thấy không phải tất cả các mặt hàng đều phổ biến như nhau. Qua thực nghiệm, khi có N bộ phim, tỷ lệ của tất cả các yêu cầu cho bộ phim phổ biến thứ k là xấp xỉ C/k. Ở đây, C được tính toán để bình thường hóa tổng thành 1, cụ thể là, 100% các yêu cầu cho thuê video.

$$C = 1 / (1 + 1 / 2 + 1 / 3 + 1 / 4 + 1 / 5 + \dots + 1 / N)$$

Do đó, bộ phim được ưa thích nhất sẽ được ưa chuộng gấp 7 lần so với bộ phim thứ 7. Kết quả này được gọi là định luật Zipf (Zipf, 1949 ). Định luật này được đặt theo tên của George Zipf, giáo sư ngôn ngữ học tại Đại học Harvard, người đã lưu ý rằng tần suất sử dụng một từ trong một khối văn bản lớn tỷ lệ nghịch với thứ hạng của nó. Ví dụ, từ phổ biến thứ 40 được sử dụng nhiều gấp 2 lần từ phổ biến thứ 80 và gấp 3 lần từ phổ biến thứ 120.

Một phân phối Zipf được trình bày trong Hình 7-42 (a ). Nó nắm bắt được quan điểm rằng có một số lượng nhỏ các mục phổ biến và một số lượng lớn các mục không phổ biến. Để nhận ra các phân phối dạng này, sẽ thuận tiện hơn nếu vẽ dữ liệu theo thang log trên cả hai trục, như trong Hình 7-42 (b ). Kết quả nên là một đường thẳng.

![](images/566996d90643c4d351d5ff0bd4472369726424468b198c40d8c0e778c3b59f3f.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Xếp hạng | Tần số tương đối |
| ---- | ------------------ |
| 1 | 1.0 |
| 2 | 0,6 |
| 3 | 0,4 |
| 4 | 0,3 |
| 5 | 0,25 |
| 6 | 0,2 |
| 7 | 0,18 |
| 8 | 0,16 |
| 9 | 0,15 |
| 10 | 0,14 |
| 11 | 0,13 |
| 12 | 0,12 |
| 13 | 0,11 |
| 14 | 0,1 |
| 15 | 0,09 |
| 16 | 0,08 |
| 17 | 0,07 |
| 18 | 0,06 |
| 19 | 0,05 |
| 20 | 0,04 |
</details>

(a)

![](images/ec8da279e1b0d3900ce81ab300ae9caaa18682f0c6babcad53d89dc3180bfa87.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Xếp hạng | Tần số tương đối |
| ---- | ------------------ |
| 1 | 1.0 |
| 2 | 0,5 |
| 3 | 0,3 |
| 4 | 0,2 |
| 5 | 0,15 |
| 6 | 0,1 |
| 7 | 0,08 |
| 8 | 0,06 |
| 9 | 0,05 |
| 10 | 0,04 |
| 20 | 0,02 |
| 30 | 0,01 |
| 40 | 0,008 |
| 50 | 0,006 |
| 60 | 0,005 |
| 70 | 0,004 |
| 80 | 0,003 |
| 90 | 0,002 |
| 100 | 0,001 |
</details>

(b)   
Hình 7-42. Phân phối Zipf (a) Trên thang tuyến tính. (b) Trên thang log-log.

Khi người ta lần đầu tiên nhìn vào sự phổ biến của các trang web, hóa ra họ cũng gần như tuân theo định luật Zipf (Breslau et al., 1999 ). Phân phối Zipf là một ví dụ trong một nhóm phân phối được gọi là định luật quyền lực. Các định luật quyền lực thể hiện rõ trong nhiều hiện tượng của con người, chẳng hạn như phân phối dân cư thành phố và sự giàu có. Chúng có xu hướng mô tả một vài người chơi lớn và rất nhiều người chơi nhỏ, và chúng cũng xuất hiện như một đường thẳng trên biểu đồ log-log. Người ta sớm phát hiện ra rằng cấu trúc liên kết của Internet có thể được mô tả gần như bằng các định luật quyền lực (Siganos et al., 2003 ). Tiếp theo, các nhà nghiên cứu bắt đầu vẽ biểu đồ mọi thứ, từ những thứ nhỏ nhất đến những thứ lớn nhất.

tài sản Internet có thể tưởng tượng được trên một thước đo log, quan sát một đường thẳng và hét lên: "Luật quyền lực!"

Tuy nhiên, điều quan trọng hơn một đường thẳng trên biểu đồ log-log là ý nghĩa của các phân phối này đối với việc thiết kế và sử dụng mạng lưới. Với nhiều dạng nội dung có phân phối Zipf hay luật lũy thừa, có vẻ như điều cơ bản là các trang web trên Internet phổ biến giống Zipf. Điều này có nghĩa là một trang web trung bình không phải là một đại diện hữu ích. Các trang web được mô tả tốt hơn là phổ biến hoặc không phổ biến. Cả hai loại trang web đều quan trọng. Các trang web phổ biến rõ ràng là quan trọng, vì một vài trang web phổ biến có thể chịu trách nhiệm cho hầu hết lưu lượng truy cập trên Internet. Có lẽ đáng ngạc nhiên là các trang web không phổ biến cũng có thể quan trọng. Điều này là do tổng lưu lượng truy cập đến các trang web không phổ biến có thể chiếm một phần lớn lưu lượng tổng thể. Lý do là có quá nhiều trang web không phổ biến. Quan điểm cho rằng nhiều lựa chọn không phổ biến có thể quan trọng đã được phổ biến trong các cuốn sách như The Long Tail (Anderson, 2008a).

Để hoạt động hiệu quả trong thế giới lệch lạc này, chúng ta phải có khả năng xây dựng cả hai loại trang web. Những trang web không phổ biến thì dễ xử lý. Bằng cách sử dụng DNS, nhiều trang web khác nhau có thể chỉ đến cùng một máy tính trên Internet đang chạy tất cả các trang web. Mặt khác, những trang web phổ biến lại khó xử lý. Không có một máy tính nào đủ mạnh, và chỉ sử dụng một máy tính duy nhất cũng có thể khiến hàng triệu người dùng không thể truy cập trang web đó nếu nó không hoạt động. Để xử lý những trang web này, chúng ta phải xây dựng các hệ thống phân phối nội dung. Chúng ta sẽ bắt đầu với nhiệm vụ đó ngay sau đây.

# 7.5.2 Cụm máy chủ và proxy web

Các thiết kế web mà chúng ta đã thấy cho đến nay đều có một máy chủ duy nhất liên lạc với nhiều máy khách. Để xây dựng các trang web lớn hoạt động tốt, chúng ta có thể tăng tốc độ xử lý ở phía máy chủ hoặc máy khách. Ở phía máy chủ, các máy chủ Web mạnh hơn có thể được xây dựng với một trang trại máy chủ, trong đó một nhóm máy tính hoạt động như một máy chủ duy nhất. Ở phía máy khách, hiệu suất tốt hơn có thể đạt được bằng các kỹ thuật bộ nhớ đệm tốt hơn. Đặc biệt, bộ nhớ đệm proxy cung cấp bộ nhớ đệm chia sẻ lớn cho một nhóm khách hàng.

Chúng tôi sẽ lần lượt mô tả từng kỹ thuật này. Tuy nhiên, hãy lưu ý rằng không kỹ thuật nào đủ để xây dựng trang web lớn nhất. Những trang web phổ biến đó đòi hỏi các phương pháp phân phối nội dung mà chúng tôi sẽ mô tả trong phần sau, trong đó kết hợp các máy tính tại nhiều địa điểm khác nhau.

# Trang trại máy chủ

Dù máy tính có dung lượng và băng thông bao nhiêu, nó cũng chỉ có thể phục vụ được nhiều yêu cầu Web trước khi tải quá lớn. Giải pháp trong trường hợp này là sử dụng nhiều máy tính để tạo ra máy chủ Web. Điều này dẫn đến mô hình trang trại máy chủ của Fig. 7-43.

![](images/0569324b18e51cb408a066be31c68123843673db96f74f7c097e74f9bca7dd1d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Client"] -->|Truy cập Internet| B["Giao diện người dùng"]
C["Client"] -->|Truy cập Internet| B
D["Client"] -->|Truy cập Internet| B
B --> E["Trang trại máy chủ"]
B --> F["Server"]
B --> G["Server"]
B --> H["Server"]
B --> I["Server"]
B --> J["Server"]
B --> K["Server"]
B --> L["Server"]
B --> M["Server"]
B --> N["Server"]
B --> O["Server"]
B --> P["Server"]
B --> Q["Server"]
B --> R["Server"]
B --> S["Server"]
B --> T["Server"]
B --> U["Server"]
B --> V["Server"]
B --> W["Server"]
B --> X["Server"]
B --> Y["Server"]
B --> Z["Server"]
B --> AA["Server"]
B --> AB["Server"]
B --> AC["Server"]
B --> AD["Server"]
B --> AE["Server"]
B --> AF["Server"]
B --> AG["Server"]
B --> AH["Server"]
B --> AI["Server"]
B --> AJ["Server"]
B --> AK["Server"]
B --> AL["Server"]
B --> AM["Server"]
B --> AN["Server"]
B --> AO["Server"]
B --> AP["Server"]
B --> AQ["Server"]
B --> AR["Server"]
B --> AS["Server"]
B --> AT["Server"]
B --> AU["Server"]
B --> AV["Server"]
B --> AW["Server"]
B --> AX["Server"]
B --> AY["Server"]
B --> AZ["Server"]
B --> BA["Server"]
B --> BB["Server"]
B --> BC["Server"]
B --> BD["Server"]
B --> BE["Server"]
B --> BF["Server"]
B --> BG["Server"]
B --> BH["Server"]
B --> BI["Server"]
B --> BJ["Server"]
B --> BK["Server"]
B --> BL["Server"]
B --> BM["Server"]
B --> BN["Server"]
B --> BO["Server"]
B --> BP["Server"]
B --> BQ["Server"]
B --> BR["Máy chủ"]
B --> BS["Server"]
B --> BT["Server"]
B --> BU["Server"]
B --> BV["Server"]
B --> BW["Server"]
B --> BX["Server"]
B --> BY["Server"]
B --> Z
B --> AA
B --> AB
B --> AC
B --> AD
B --> AE
B --> AF
B --> AG
B --> AH
B --> AI
B --> AJ
B --> AK
B --> AL
B --> AM
B --> AN
B --> AO
B --> AP
B --> AQ
B --> AR
B --> NHƯ
B --> AT
B --> AU
B --> AV
B --> AW
```
</details>

Hình 7-43. Một trang trại máy chủ.

Khó khăn của mô hình tưởng chừng đơn giản này là tập hợp các máy tính tạo nên trang web máy chủ phải trông giống như một trang web logic duy nhất đối với khách hàng. Nếu không, chúng tôi chỉ cần thiết lập các trang web khác nhau chạy song song.

Có vài giải pháp có thể làm cho tập hợp các máy phục vụ có vẻ là một Web site. Tất cả các giải pháp giả định rằng bất kỳ máy phục vụ nào cũng có thể xử lý yêu cầu từ bất kỳ máy khách nào. Để làm điều này, mỗi máy phục vụ phải có một bản sao của Web site. Các máy phục vụ được hiển thị như là kết nối với một cơ sở dữ liệu back-end chung bằng một đường gạch gạch cho mục đích này.

Có lẽ giải pháp phổ biến nhất là sử dụng DNS để phân tán yêu cầu trên các máy chủ trong trang trại máy chủ. Khi một yêu cầu DNS được thực hiện cho miền DNS trong địa chỉ URL Web tương ứng, máy chủ DNS trả về một phản hồi DNS để chuyển hướng máy khách đến một dịch vụ CDN (thường bằng cách giới thiệu một hồ sơ NS đến một máy chủ tên có thẩm quyền cho miền đó), từ đó nhằm trả lại một địa chỉ IP cho máy khách tương ứng với một bản sao máy chủ gần với máy khách. Nếu nhiều địa chỉ IP được trả về trong phản hồi, máy khách thường cố gắng kết nối với địa chỉ IP đầu tiên trong tập hợp phản hồi được cung cấp. Hiệu ứng là các máy khách khác nhau liên hệ với các máy chủ khác nhau để truy cập cùng một trang web, đúng như dự định, hy vọng là một trang web gần với máy khách. Lưu ý rằng quá trình này, đôi khi được gọi là ánh xạ máy khách, dựa vào máy chủ tên có thẩm quyền để biết vị trí tôpô hoặc địa lý cho máy khách. Chúng ta sẽ thảo luận chi tiết hơn về ánh xạ máy khách dựa trên DNS khi mô tả các máy chủ CDN.

Một cách tiếp cận phổ biến khác để cân bằng tải ngày nay là sử dụng IP anycast. Nói ngắn gọn, IP anycast là quá trình quảng cáo một địa chỉ IP từ nhiều điểm kết nối mạng khác nhau (ví dụ: mạng ở châu Âu và mạng ở Mỹ).

Một số CDN lớn như Cloudflare sử dụng IP anycast kết hợp với ánh xạ máy khách dựa trên DNS.

Các giải pháp ít phổ biến khác dựa vào giao diện người dùng (frontend) phân phối các yêu cầu gửi đến trên các máy chủ trong trang web máy chủ. Điều này xảy ra ngay cả khi khách hàng liên hệ trang web máy chủ bằng một địa chỉ IP đích duy nhất. Giao diện người dùng thường là một công tắc lớp liên kết hoặc một bộ định tuyến IP, nghĩa là một thiết bị xử lý khung hoặc gói tin. Tất cả các giải pháp đều dựa trên nó (hoặc các máy chủ) nhìn trộm các tiêu đề lớp mạng, vận chuyển hoặc ứng dụng và sử dụng chúng theo những cách không chuẩn mực. Một yêu cầu và phản hồi Web được thực hiện như một kết nối TCP. Để hoạt động chính xác, giao diện người dùng phải phân phối tất cả các gói tin cho một yêu cầu đến cùng một máy chủ.

Một thiết kế đơn giản cho giao diện điều khiển để phát tất cả các yêu cầu đến cho tất cả các máy chủ. Mỗi máy chủ chỉ trả lời một phần nhỏ yêu cầu theo thoả thuận trước. Ví dụ, 16 máy chủ có thể xem địa chỉ IP nguồn và trả lời yêu cầu chỉ nếu 4 bit cuối cùng của địa chỉ IP nguồn khớp với bộ chọn được cấu hình của chúng. Gói khác bị loại bỏ. Mặc dù điều này là lãng phí băng thông đến, thường các đáp ứng dài hơn nhiều so với yêu cầu, vì vậy nó không phải là gần như không hiệu quả như nó nghe.

Trong một thiết kế tổng quát hơn, giao diện người dùng có thể kiểm tra các tiêu đề IP, TCP, và HTTP của gói tin và tùy ý ánh xạ chúng đến một máy chủ. Ánh xạ được gọi là chính sách cân bằng tải vì mục đích là cân bằng khối lượng công việc trên các máy chủ. Chính sách có thể đơn giản hoặc phức tạp. Một chính sách đơn giản có thể là sử dụng các máy chủ lần lượt, hoặc vòng-robin. Với cách tiếp cận này, giao diện người dùng phải nhớ ánh xạ cho mỗi yêu cầu để các gói tin tiếp theo là một phần của cùng một yêu cầu sẽ được gửi đến cùng một máy chủ. Ngoài ra, để làm cho trang web đáng tin cậy hơn một máy chủ, giao diện người dùng nên nhận ra khi các máy chủ đã thất bại và ngừng gửi yêu cầu cho chúng.

# Proxy web

Bộ nhớ đệm cải thiện hiệu suất bằng cách rút ngắn thời gian đáp ứng và giảm tải mạng. Nếu trình duyệt có thể xác định rằng một trang được lưu tạm là mới, trang đó có thể được lấy ra từ bộ nhớ tạm ngay lập tức, không có lưu lượng mạng nào cả. Tuy nhiên, ngay cả khi trình duyệt phải hỏi máy phục vụ để xác nhận rằng trang đó vẫn còn mới, thời gian đáp ứng được rút ngắn và tải mạng được giảm, đặc biệt là đối với trang lớn, vì chỉ cần gửi một thông điệp nhỏ.

Tuy nhiên, cách tốt nhất mà trình duyệt có thể làm là lưu trữ tất cả các trang web mà người dùng đã truy cập trước đó. Từ phần thảo luận về mức độ phổ biến, bạn có thể nhớ rằng, ngoài một vài trang web phổ biến mà nhiều người truy cập liên tục, còn có rất nhiều trang web không phổ biến. Trên thực tế, điều này hạn chế hiệu quả của bộ nhớ đệm trình duyệt vì có rất nhiều trang web được người dùng truy cập chỉ một lần. Những trang này luôn phải được lấy từ máy chủ.

Một chiến lược để làm cho bộ nhớ đệm hiệu quả hơn là chia sẻ bộ nhớ đệm giữa nhiều người dùng. Bằng cách đó, một trang đã được lấy cho một người dùng có thể được trả lại cho người dùng khác

người dùng khi người dùng đó yêu cầu cùng một trang một lần nữa.Không có bộ nhớ đệm trình duyệt, cả hai người dùng sẽ cần lấy trang từ máy chủ.Tất nhiên, việc chia sẻ này không thể được thực hiện đối với lưu lượng được mã hoá, các trang yêu cầu xác thực và các trang không thể lưu trữ (ví dụ: giá cổ phiếu hiện tại) được trả về bởi chương trình.Đặc biệt, các trang động do chương trình tạo ra là một trường hợp ngày càng tăng mà bộ nhớ đệm không hiệu quả.Tuy nhiên, có rất nhiều trang Web có thể hiển thị cho nhiều người dùng và trông giống nhau bất kể người dùng nào yêu cầu (ví dụ: hình ảnh).

Uỷ nhiệm Mạng dùng để chia sẻ bộ nhớ tạm giữa những người dùng. Uỷ nhiệm là một đại lý hoạt động thay mặt người khác, như người dùng. Có nhiều kiểu ủy nhiệm. Lấy thí dụ, một ủy nhiệm ARP trả lời các yêu cầu ARP thay mặt người dùng ở nơi khác (không thể trả lời cho chính mình ). Một ủy nhiệm Mạng lấy yêu cầu Mạng thay mặt người dùng. Nó thường cung cấp bộ nhớ tạm của các đáp ứng Mạng, và vì nó được chia sẻ giữa những người dùng, nó có bộ nhớ tạm lớn hơn nhiều so với trình duyệt.

Khi dùng proxy, thiết lập điển hình là để một tổ chức vận hành một proxy Web cho tất cả người dùng. Tổ chức đó có thể là công ty hoặc ISP. Cả hai đều có lợi nhờ tăng tốc độ yêu cầu Web cho người dùng và giảm nhu cầu băng thông. Mặc dù người dùng gia đình thường trả giá cố định, không phụ thuộc vào cách sử dụng, nhưng hầu hết các công ty và ISP đều tính phí theo băng thông họ dùng.

Thiết lập này được hiển thị trong Hình 7-44. Để dùng ủy nhiệm, mỗi trình duyệt được cấu hình để gởi yêu cầu trang cho ủy nhiệm, thay vào cho máy phục vụ thật của trang đó. Nếu ủy nhiệm có trang đó, nó trả lại trang ngay lập tức. Nếu không, nó lấy trang đó từ máy phục vụ, thêm nó vào bộ nhớ tạm để dùng sau, và trả lại cho ứng dụng khách đã yêu cầu nó.

![](images/f50e68a9be80d97a5f4cb5f47c16ccfe3bebfd102f120d9c3aa3a8c709a28ae1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Client 1"] -->|Bộ đệm của trình duyệt| B["Bộ đệm proxy"]
C["Client 2"] -->|Bộ đệm của trình duyệt| B
D["Client 3"] -->|Bộ đệm của trình duyệt| B
E["Client 4"] -->|Bộ đệm của trình duyệt| B
F["Khách hàng"] --> B
B --> G["Tổ chức"]
B --> H["Internet"]
G --> I["Server 1"]
G --> J["Server 2"]
G --> K["Server 3"]
H --> L["Server 4"]
```
</details>

Hình 7-44. Một bộ nhớ tạm ủy nhiệm giữa trình duyệt Web và máy chủ Web.

Cũng như gởi yêu cầu Mạng cho ủy nhiệm thay vào máy phục vụ thật, ứng dụng khách thực hiện bộ nhớ đệm riêng của họ bằng bộ nhớ tạm trình duyệt. Proxy chỉ được tham vấn sau khi trình duyệt đã cố đáp ứng yêu cầu từ bộ nhớ tạm riêng của nó. Tức là, proxy cung cấp bộ nhớ tạm cấp hai.

Có thể thêm các ủy nhiệm khác để cung cấp bộ nhớ đệm thêm. Mỗi ủy nhiệm (hay trình duyệt) gởi yêu cầu qua ủy nhiệm ngược. Mỗi ủy nhiệm ngược

Bộ nhớ đệm cho các proxy hạ nguồn (hay trình duyệt ). Do đó, trình duyệt trong một công ty có thể sử dụng một proxy của công ty, một proxy của ISP, liên hệ trực tiếp với các máy chủ Web. Tuy nhiên, trên thực tế, bộ nhớ đệm proxy đơn lẻ mà chúng ta đã chỉ ra trong Hình 7-44 thường đủ để đạt được hầu hết các lợi ích tiềm năng. Vấn đề là độ phổ biến kéo dài. Các nghiên cứu về lưu lượng truy cập Web đã chỉ ra rằng bộ nhớ đệm chia sẻ đặc biệt có lợi cho đến khi số lượng người dùng đạt đến quy mô của một công ty nhỏ (chẳng hạn 100 người ). Khi số lượng người dùng tăng lên, lợi ích của việc chia sẻ bộ nhớ đệm trở nên không đáng kể do các yêu cầu không phổ biến không thể lưu trữ do thiếu không gian lưu trữ.

Uỷ nhiệm Mạng cung cấp thêm lợi ích, thường là một yếu tố trong quyết định triển khai chúng. Một lợi ích là lọc nội dung. Quản trị viên có thể cấu hình ủy nhiệm để liệt kê các nơi Mạng vào danh sách đen, hoặc lọc các yêu cầu nó thực hiện. Lấy thí dụ, nhiều quản trị viên không hài lòng khi nhân viên xem video trên YouTube (hoặc tệ hơn, nội dung khiêu dâm) vào giờ làm việc của công ty, và đặt bộ lọc của họ cho phù hợp. Một lợi ích khác của việc có ủy nhiệm là sự riêng tư hay ẩn danh, khi ủy nhiệm che dấu danh tính người dùng khỏi máy phục vụ.

# 7.5.3 Mạng phân phối nội dung

Trang trại máy chủ và proxy giúp xây dựng các trang web lớn và cải thiện hiệu suất Web, nhưng chúng không đủ cho các trang web thực sự phổ biến phải phục vụ nội dung trên quy mô toàn cầu. Đối với các trang web này, cần có một cách tiếp cận khác.

CDN (Nguồn phân phối nội dung) đã thay đổi ý tưởng về bộ nhớ đệm Web truyền thống.Thay vào đó, để khách hàng tìm kiếm một bản sao của trang được yêu cầu trong bộ nhớ cache gần đó, nhà cung cấp đặt một bản sao của trang trong một tập hợp các nút ở các vị trí khác nhau và chỉ đạo khách hàng sử dụng một nút gần đó làm máy chủ.

Kỹ thuật sử dụng DNS để phân phối nội dung được Akamai tiên phong bắt đầu từ năm 1998, khi Web đang rên rỉ dưới sức nặng của sự phát triển ban đầu. Akamai là CDN lớn đầu tiên và nhanh chóng trở thành công ty dẫn đầu. Có lẽ còn thông minh hơn ý tưởng sử dụng DNS để kết nối khách hàng với các nút mạng gần đó, đó là mô hình và cơ cấu khuyến khích kinh doanh của Akamai. Các công ty trả tiền cho Akamai để cung cấp nội dung cho khách hàng, để họ có các trang web phản hồi nhanh mà khách hàng muốn sử dụng. Các nút mạng CDN phải được đặt tại các vị trí có kết nối tốt, nghĩa là bên trong mạng ISP. Trên thực tế, nút mạng CDN bao gồm một giá thiết bị tiêu chuẩn 19 inch chứa một máy tính và rất nhiều đĩa, với một sợi quang đi ra để kết nối với mạng LAN nội bộ của ISP.

Đối với các ISP, có nút CDN trong mạng có lợi, đó là giảm lượng băng thông mạng ngược dòng mà họ cần (và phải trả tiền).

Như đã đề cập, nhiều nhà cung cấp nội dung lớn như YouTube, Facebook và Netflix vận hành CDN của riêng họ.

Các CDN lớn nhất có hàng trăm nghìn máy chủ được triển khai ở các quốc gia trên toàn thế giới. Dung lượng lớn này cũng có thể giúp các trang web phòng thủ chống lại các cuộc tấn công DDoS. Nếu kẻ tấn công gửi hàng trăm hoặc hàng nghìn yêu cầu mỗi giây đến một trang web sử dụng CDN, có khả năng CDN sẽ có thể trả lời tất cả. Bằng cách này, trang web bị tấn công sẽ có thể tồn tại sau cơn lũ yêu cầu. Nghĩa là CDN có thể nhanh chóng mở rộng dung lượng phục vụ của trang web. Một số CDN thậm chí còn quảng cáo khả năng xử lý các cuộc tấn công DDoS quy mô lớn như một điểm bán hàng để thu hút các nhà cung cấp nội dung.

Các nút CDN trong ví dụ của chúng ta thường là các cụm máy. Chuyển hướng DNS được thực hiện với hai cấp độ: một để ánh xạ các máy khách đến vị trí mạng gần đúng, và một để phân tán tải qua các nút ở vị trí đó. Cả độ tin cậy và hiệu suất đều là mối quan tâm. Để có thể chuyển một máy khách từ máy trong cụm sang máy khác, đáp ứng DNS ở cấp độ thứ hai được đưa ra với các TTL ngắn để máy khách sẽ lặp lại độ phân giải sau một thời gian ngắn. Cuối cùng, trong khi chúng ta đã tập trung vào phân phối các đối tượng tĩnh như hình ảnh và video, CDN cũng có thể hỗ trợ tạo trang động, truyền phát phương tiện, và nhiều hơn nữa. CDN cũng thường được sử dụng để phân phối video.

# Điền các nút bộ đệm CDN

Một ví dụ về đường dẫn dữ liệu đi theo khi được phân phối bởi CDN được trình bày trong Hình 7-45. Đó là một cây. Trình phục vụ nguồn gốc trong CDN phân phối một bản sao nội dung cho các nút khác trong CDN, ở Sydney, Boston và Amsterdam trong ví dụ này. Điều này được thể hiện bằng các đường gạch ngang. Sau đó, khách hàng lấy các trang từ nút "gần nhất" trong CDN. Điều này được thể hiện bằng các đường thẳng. Bằng cách này, khách hàng ở Sydney đều lấy bản sao trang được lưu trữ ở

Sử dụng cấu trúc cây có ba ưu điểm. Thứ nhất, phân phối nội dung có thể được mở rộng đến nhiều khách hàng nhất có thể bằng cách sử dụng nhiều nút trong CDN, và nhiều mức độ hơn trong cây khi phân phối giữa các nút CDN trở thành nút cổ chai. Dù có bao nhiêu khách hàng, cấu trúc cây vẫn hiệu quả. Máy chủ nguồn gốc không quá tải vì nó liên lạc với nhiều khách hàng thông qua cây nút CDN; nó không phải tự trả lời mỗi yêu cầu về một trang. Thứ hai, mỗi khách hàng có hiệu suất tốt bằng cách lấy các trang từ máy chủ gần đó thay vì máy chủ ở xa. Điều này là do thời gian khứ hồi để thiết lập kết nối ngắn hơn, TCP khởi động chậm tăng tốc nhanh hơn vì thời gian khứ hồi ngắn hơn, và đường dẫn mạng ngắn hơn ít có khả năng đi qua các vùng bị nghẽn trong Internet. Cuối cùng, tổng tải được đặt trên mạng cũng được giữ ở mức tối thiểu. Nếu các nút CDN được đặt đúng vị trí, lưu lượng cho một trang nhất định chỉ nên đi qua mỗi phần của mạng một lần. Điều này rất quan trọng vì cuối cùng ai đó cũng phải trả tiền cho băng thông mạng.

![](images/ee31c4de28ff1b16e5d102c81a620f4160a978efb3d3435d56ece80d494f3e9b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy chủ gốc CDN"] -->|Nút CDN| B["Sydney"]
A -->|Phân phối tới các nút CDN| C["Boston"]
A -->|Phân phối tới các nút CDN| D["Amsterdam"]
B --> E["Máy tính"]
B --> F["Máy tính"]
C --> G["Máy tính"]
C --> H["Máy tính"]
D --> I["Máy tính"]
D --> J["Máy tính"]
kiểu A điền:#ccc,đột quỵ:#333
kiểu B điền:#ccc,đột quỵ:#333
kiểu C điền:#ccc,đột quỵ:#333
kiểu D điền:#ccc,đột quỵ:#333
kiểu E điền:#ccc,đột quỵ:#333
kiểu F điền:#ccc,đột quỵ:#333
kiểu G điền:#ccc,đột quỵ:#333
kiểu H điền:#ccc,đột quỵ:#333
kiểu tôi điền:#ccc,đột quỵ:#333
kiểu J điền:#ccc,đột quỵ:#333
kiểu K điền:#ccc,đột quỵ:#333
```
</details>

Hình 7-45. Cây phân phối CDN.

Với sự phát triển của mã hóa trên Web, đặc biệt là sự gia tăng của HTTPS trong việc phân phối nội dung Web, việc phục vụ nội dung từ CDN ngày càng trở nên phức tạp hơn. Ví dụ, giả sử bạn muốn truy xuất https://nytimes.com/. Một trình tìm kiếm DNS cho miền này có thể cho bạn một giới thiệu đến một máy chủ tên tại Dyn, chẳng hạn ns1.p24.dynect.net, máy chủ này sẽ chuyển hướng bạn đến một địa chỉ IP được lưu trữ trên CDN Dyn. Nhưng, giờ đây máy chủ đó phải cung cấp nội dung cho bạn đã được xác thực bởi New York Times. Để làm được điều đó, nó có thể cần các khóa bí mật cho New York Times hoặc khả năng phục vụ chứng nhận cho nytimes.com (hoặc cả hai ). Kết quả là, CDN sẽ cần được tin tưởng với thông tin nhạy cảm từ nhà cung cấp nội dung và máy chủ phải được cấu hình để hoạt động hiệu quả như một đại diện của nytimes.com. Một giải pháp thay thế là hướng tất cả các yêu cầu của khách hàng trở lại máy chủ nguồn gốc, có thể phục vụ chứng nhận và nội dung HTTPS, nhưng làm như vậy sẽ phủ nhận tất cả lợi ích hoạt động của CDN. Giải pháp điển hình thường bao gồm một phần của nền tảng trung gian, nơi CDN tạo chứng nhận thay mặt cho nhà cung cấp nội dung và phục vụ nội dung từ CDN bằng chứng nhận đó, đóng vai trò là tổ chức. Điều này đạt được mục tiêu mong muốn phổ biến nhất là mã hóa nội dung giữa CDN và người dùng và xác thực nội dung cho người dùng. Các tùy chọn phức tạp hơn, đòi hỏi phải triển khai chứng nhận tại máy chủ nguồn gốc, có thể cho phép nội dung được mã hóa giữa nguồn gốc và các nút bộ nhớ đệm. Cloudflare có một bản tóm tắt các tùy chọn này trên trang web https://cloudflare.com/ssl/.

# Chuyển hướng DNS và ánh xạ ứng dụng khách

Ý tưởng sử dụng cây phân phối rất đơn giản. Cái ít đơn giản hơn là làm thế nào ánh xạ khách hàng đến nút bộ nhớ đệm thích hợp trong cây này. Lấy thí dụ, máy phục vụ ủy nhiệm có vẻ sẽ cung cấp giải pháp. Xem Hình 7-45, nếu mỗi khách hàng là một bộ nhớ đệm thích hợp, thì có thể dùng cây phân phối.

được cấu hình để sử dụng nút CDN Sydney, Boston, hoặc Amsterdam như một proxy bộ nhớ đệm Web, bản phân phối sẽ theo cây.

Cách phổ biến nhất để ánh xạ hoặc chỉ dẫn ứng dụng khách tới các nút bộ nhớ đệm CDN gần đó, như đã thảo luận ngắn trước, là dùng chuyển hướng DNS. Giờ chúng ta mô tả cách tiếp cận này chi tiết. Giả sử ứng dụng khách muốn lấy một trang với địa chỉ URL https://www.cdn.com/page.html. (http://www.cdn.com/page/rwste) sẽ dùng DNS để giải quyết www.cdn.com thành địa chỉ IP. Việc tra cứu DNS này tiến hành theo cách thông thường. Bằng cách dùng giao thức DNS, trình duyệt sẽ tìm địa chỉ IP của máy chủ tên cho cdn.com, rồi liên hệ với máy chủ tên để yêu cầu nó giải quyết www.cdn.com. Tuy nhiên, vào lúc này, vì máy chủ tên được chạy bởi CDN, thay vì trả về cùng địa chỉ IP cho mỗi yêu cầu, nó sẽ xem địa chỉ IP của ứng dụng khách đang yêu cầu và trả về các câu trả lời khác nhau tùy thuộc vào vị trí của ứng dụng khách. Câu trả lời sẽ là địa chỉ IP của nút CDN gần nhất với ứng dụng khách. Tức là, nếu một ứng dụng khách ở Sydney yêu cầu máy chủ tên CDN giải quyết www.cdn.com, máy chủ tên sẽ trả về địa chỉ IP của nút CDN Sydney, nhưng nếu một ứng dụng khách ở Amsterdam cũng yêu cầu tương tự, máy chủ tên sẽ trả về địa chỉ IP của nút Amsterdam.

Theo ngữ nghĩa của DNS, chiến lược này hoàn toàn thích hợp. Trước đây chúng ta đã thấy rằng máy chủ tên có thể trả lại danh sách thay đổi địa chỉ IP. Sau khi giải quyết tên, máy khách Sydney sẽ lấy trang trực tiếp từ nút CDN Sydney. Các trang khác trên cùng "máy chủ " sẽ được lấy trực tiếp từ nút CDN Sydney cũng vì bộ nhớ đệm DNS. Trình tự tổng thể các bước được hiển thị trong Hình 7-46.

![](images/66ca39867581f94f515013b6f42268f34c8168f4ea98d06410dd587c99bab905.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút CDN Sydney"] --|1: Phân phối nội dung| B["Máy chủ gốc CDN"]
B --> C["Nút CDN Amsterdam"]
A -->|4: Tìm nạp trang| D["Khách hàng ở Sydney"]
D -->|2: Truy vấn DNS| E["Máy chủ DNS CDN"]
E -->|3: "Liên hệ Sydney"| F["Khách hàng Amsterdam"]
F -->|"Liên hệ với Amsterdam"| G["Khách hàng Amsterdam"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
kiểu G điền:#fcc,đột quỵ:#333
```
</details>

Hình 7-46. Chỉ đạo các khách hàng tới các nút CDN gần đó bằng cách sử dụng DNS.

Một câu hỏi phức tạp trong tiến trình trên là tìm nút CDN gần nhất có nghĩa gì, và làm thế nào để tìm nó (đây là vấn đề ánh xạ khách hàng mà chúng ta đã thảo luận trước đây ). Có ít nhất hai yếu tố cần xem xét khi ánh xạ một khách hàng đến nút CDN. Một yếu tố là khoảng cách mạng. Khách hàng phải có một đường dẫn mạng ngắn và dung lượng cao đến nút CDN. Tình trạng này sẽ tạo ra một cách nhanh chóng và dễ dàng để tìm ra nút CDN gần nhất.

Tải về. Các CDN sử dụng một ánh xạ mà chúng đã tính trước đây để dịch giữa địa chỉ IP của một máy khách và vị trí mạng của nó. Nút CDN được chọn có thể là nút có khoảng cách ngắn nhất theo đường bay của con quạ, hoặc không. Điều quan trọng là một sự kết hợp nào đó của độ dài đường dẫn mạng và bất kỳ giới hạn dung lượng nào đi theo nó.

Yếu tố thứ hai là tải trọng đã được nút CDN mang theo. Nếu các nút CDN quá tải, chúng sẽ gửi phản hồi chậm, giống như máy chủ Web quá tải mà chúng ta đã tìm cách tránh ngay từ đầu. Vì vậy, có thể cần cân bằng tải trọng trên các nút CDN, ánh xạ một số máy khách đến các nút cách xa hơn một chút nhưng tải nhẹ hơn.

Khả năng của máy chủ DNS có thẩm quyền của CDN để ánh xạ một khách hàng đến một nút bộ nhớ cache gần đó phụ thuộc vào khả năng xác định vị trí của khách hàng. Như đã thảo luận trước đây trong phần DNS, các tiện ích mở rộng hiện đại cho DNS, chẳng hạn như EDNS0 Client Subnet, giúp máy chủ tên có thẩm quyền có thể xem địa chỉ IP của khách hàng. Việc chuyển sang DNS-over-HTTPS cũng có thể đưa ra những thách thức mới, vì địa chỉ IP của bộ giải quyết đệ quy cục bộ có thể không ở gần khách hàng; nếu bộ giải quyết đệ quy cục bộ DNS không chuyển địa chỉ IP của khách hàng (thông thường, với mục đích là bảo vệ quyền riêng tư của khách hàng), thì các CDN không giải quyết DNS cho khách hàng của họ có thể gặp khó khăn lớn hơn trong việc thực hiện ánh xạ khách hàng. Mặt khác, các CDN cũng vận hành bộ giải quyết DoH (như Cloudflare và Google hiện đang làm) có thể thu được lợi ích đáng kể, vì họ sẽ có kiến thức trực tiếp về địa chỉ IP của khách hàng đang truy vấn DNS, thường là cho nội dung trên CDN của chính họ! Việc tập trung DNS thực sự sẵn sàng để định hình lại phân phối nội dung một lần nữa trong vài năm tới.

Phần này trình bày một mô tả đơn giản về cách thức hoạt động của CDN. Có nhiều chi tiết khác có ý nghĩa trong thực tế. Ví dụ, đĩa của các nút CDN cuối cùng sẽ đầy nên chúng phải được thanh lọc thường xuyên. Nhiều công việc đã được thực hiện để xác định nên loại bỏ tập tin nào và khi nào, ví dụ Basu et al. (2018).

# 7.5.4 Mạng ngang hàng

Không phải ai cũng có thể thiết lập một mạng CDN 1.000 node tại các địa điểm trên khắp thế giới để phân phối nội dung. (Thực tế, không khó để thuê 1.000 máy ảo trên toàn cầu vì ngành công nghiệp lưu trữ cạnh tranh và phát triển. Tuy nhiên, việc thiết lập một CDN chỉ bắt đầu từ việc có được các node.) May mắn thay, có một giải pháp thay thế cho phần còn lại của chúng ta, rất dễ sử dụng và có thể phân phối lượng lớn nội dung. Đó là mạng P2P (Peer-to-Peer).

Mạng P2P bùng nổ vào năm 1999. Ứng dụng phổ biến đầu tiên là tội phạm hàng loạt: 50 triệu người dùng Napster đã trao đổi các bài hát có bản quyền mà không được sự cho phép của chủ sở hữu bản quyền cho đến khi Napster bị tòa án đóng cửa trong bối cảnh tranh cãi lớn. Tuy nhiên, công nghệ ngang hàng có nhiều ứng dụng thú vị và hợp pháp. Các hệ thống khác tiếp tục phát triển, với các ứng dụng khác như " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò chơi điện tử ", " trò

Ngày nay, BitTorrent vẫn là giao thức P2P phổ biến nhất.Nó được sử dụng rộng rãi để chia sẻ video (có giấy phép và tên miền công cộng), cũng như các nội dung lớn khác (ví dụ: hình ảnh đĩa hệ điều hành), mặc dù video vẫn chiếm một phần đáng kể trong lưu lượng truy cập Internet.Chúng ta sẽ xem xét nó sau trong phần này.

# Tổng quan

Ý tưởng cơ bản của mạng chia sẻ tập tin P2P (Peer-to-Peer) là nhiều máy tính tập hợp lại và tập hợp nguồn lực để tạo thành một hệ thống phân phối nội dung. Máy tính thường chỉ là máy tính gia đình. Chúng không cần phải là máy móc trong trung tâm dữ liệu Internet. Các máy tính được gọi là peers vì mỗi máy tính có thể luân phiên hoạt động như một máy khách với một máy ngang hàng khác, lấy nội dung của nó, và như một máy chủ, cung cấp nội dung cho các máy ngang hàng khác. Điều khiến các hệ thống

Nhiều người rất hào hứng với công nghệ P2P bởi nó được xem như là một công cụ trao quyền cho những người nhỏ bé. Lý do không chỉ là một công ty lớn mới có thể vận hành một CDN, trong khi bất cứ ai có máy tính đều có thể tham gia vào mạng P2P. Đó là vì các mạng P2P có khả năng phân phối nội dung đáng gờm, có thể tương thích với các trang web lớn nhất.

# Mạng ngang hàng đầu tiên: Napster

Như đã thảo luận trước đây, các mạng ngang hàng ban đầu như Napster dựa trên dịch vụ thư mục tập trung.Người dùng cài đặt phần mềm khách hàng quét bộ nhớ cục bộ để tìm tệp chia sẻ và sau khi kiểm tra nội dung, tải lên thông tin siêu dữ liệu về tệp được chia sẻ (ví dụ: tên tệp, kích thước, danh tính của người dùng chia sẻ nội dung) cho dịch vụ thư mục tập trung.Người dùng muốn lấy tệp từ mạng Napster sau đó sẽ tìm kiếm máy chủ thư mục tập trung và có thể tìm hiểu về những người dùng khác có tệp đó.Máy chủ sẽ thông báo cho người dùng đang tìm kiếm nội dung về địa chỉ IP của một người ngang hàng đang chia sẻ tệp mà người dùng đang tìm kiếm, tại thời điểm đó, phần mềm khách hàng của người dùng có thể liên hệ trực tiếp với máy chủ đó và tải xuống tệp được đề cập.

Một tác dụng phụ của máy chủ thư mục tập trung của Napster là nó giúp người khác tìm kiếm mạng tương đối dễ dàng và xác định rõ ai đang chia sẻ tệp nào, thu thập toàn bộ mạng lưới một cách hiệu quả. Rõ ràng là một phần đáng kể nội dung trên Napster là tài liệu có bản quyền, cuối cùng dẫn đến lệnh đóng dịch vụ. Một tác dụng phụ khác của dịch vụ thư mục tập trung trở nên rõ ràng là để vô hiệu hóa dịch vụ, người ta chỉ cần vô hiệu hóa máy chủ thư mục. Không có nó, Napster trở nên vô dụng. Đáp lại, các nhà thiết kế máy chủ ngang hàng mới của Napster đã đưa ra một giải pháp là sử dụng máy chủ thư mục tập trung để truy cập vào trang web.

Các mạng bắt đầu thiết kế các hệ thống có thể mạnh hơn để chống tắt máy hoặc thất bại. Cách tiếp cận chung để làm như vậy là phân quyền cho thư mục hoặc quá trình tìm kiếm. Các hệ thống ngang hàng thế hệ tiếp theo, chẳng hạn như Gnutella, đã áp dụng cách tiếp cận này.

# Phân cấp thư mục: Gnutella

Gnutella được phát hành năm 2000; nó cố gắng giải quyết một số vấn đề mà dịch vụ thư mục tập trung Napster gặp phải, bằng cách thực hiện chức năng tìm kiếm phân tán hoàn toàn. Trong Gnutella, một người ngang hàng gia nhập mạng sẽ cố gắng khám phá các đồng nghiệp được kết nối khác thông qua một quá trình khám phá ad-hoc; người ngang hàng sẽ bắt đầu bằng cách liên hệ với một vài đồng nghiệp Gnutella nổi tiếng mà nó phải khám phá thông qua một số quá trình khởi động. Một cách để làm như vậy là gửi một số tập hợp địa chỉ IP của các đồng nghiệp Gnutella bằng chính phần mềm. Khi phát hiện ra một tập hợp đồng nghiệp, người ngang hàng Gnutella có thể đưa ra truy vấn tìm kiếm cho các đồng nghiệp lân cận này, những người này sau đó sẽ chuyển truy vấn cho các đồng nghiệp lân cận, v. v. Cách tiếp cận chung này để tìm kiếm một mạng ngang hàng thường được gọi là tin đồn.

Mặc dù phương pháp gossip giải quyết một số vấn đề mà các dịch vụ bán tập trung như Napster gặp phải, nó nhanh chóng gặp phải các vấn đề khác. Một vấn đề là trong mạng Gnutella, các peers liên tục gia nhập và rời khỏi mạng; các peers chỉ đơn giản là máy tính của người dùng khác, và do đó họ liên tục vào và rời khỏi mạng. Đặc biệt, người dùng không có lý do đặc biệt nào để ở lại mạng sau khi lấy các tập tin họ quan tâm, và do đó cái gọi là hành vi truy cập tự do rất phổ biến, với 70% người dùng không đóng góp nội dung nào (Adar và Huberman, 2000 ). Thứ hai, dựa trên ngập lụt. Cụ thể, phương pháp gossip có quy mô rất thấp, đặc biệt khi Gnutella trở nên phổ biến. Cụ thể, số lượng các tin nhắn gossip tăng theo cấp số nhân với số người tham gia trong mạng. Giao thức do đó quy mô đặc biệt thấp. Người dùng có dung lượng mạng hạn chế về cơ bản thấy mạng hoàn toàn không sử dụng được. Việc Gnutella giới thiệu cái gọi là siêu peer đã giảm bớt phần nào những thách thức về quy mô này, nhưng nói chung Gnutella khá lãng phí tài nguyên mạng sẵn có. Việc thiếu khả năng mở rộng trong quá trình tra cứu của Gnutella đã tạo ra DHT (Distributed Hash Tables ), theo đó tra cứu được định tuyến đến một mạng ngang hàng thích hợp dựa trên giá trị băm tương ứng của tra cứu; mỗi nút trong mạng ngang hàng chỉ chịu trách nhiệm duy trì thông tin về một số tập hợp con của không gian tra cứu tổng thể, và DHT chịu trách nhiệm định tuyến truy vấn đến một đối tượng ngang hàng thích hợp có thể giải quyết tra cứu. DHT được sử dụng trong nhiều mạng ngang hàng hiện đại, bao gồm eDonkey (sử dụng DHT để tra cứu) và BitTorrent (sử dụng DHT để mở rộng quy mô theo dõi các peers trong mạng, như chúng ta sẽ mô tả trong phần tiếp theo).

Cuối cùng, Gnutella đã không tự động xác minh nội dung file mà người dùng đang tải xuống, dẫn đến một lượng nội dung giả đáng kể trên mạng. Tại sao một mạng ngang hàng lại có nhiều nội dung giả mạo đến vậy, bạn có thể tự hỏi.

Có rất nhiều lý do có thể xảy ra. Một lý do đơn giản là, cũng giống như bất kỳ dịch vụ Internet nào cũng có thể bị tấn công từ chối dịch vụ, bản thân Gnutella cũng trở thành mục tiêu, và một trong những cách dễ nhất để tiến hành tấn công từ chối dịch vụ trên mạng là tổ chức cái gọi là các cuộc tấn công ô nhiễm, làm tràn ngập mạng với nội dung giả mạo. Một nhóm đặc biệt quan tâm đến việc khiến các mạng này trở nên vô dụng là ngành công nghiệp ghi âm (đáng chú ý là Hiệp hội Công nghiệp ghi âm Hoa Kỳ), người bị phát hiện đang gây ô nhiễm các mạng ngang hàng như Gnutella với một lượng lớn nội dung giả mạo để ngăn cản mọi người sử dụng mạng để trao đổi nội dung có bản quyền.

Do đó, các mạng ngang hàng đã phải đối mặt với một số thách thức: mở rộng quy mô, thuyết phục người dùng ở lại sau khi tải xuống nội dung mà họ đang tìm kiếm và xác minh nội dung mà họ đã tải xuống. Thiết kế của BitTorrent giải quyết cả ba thách thức, như chúng ta sẽ thảo luận tiếp theo.

# Xử lý việc mở rộng quy mô, khuyến khích và xác minh: BitTorrent

Giao thức BitTorrent được phát triển bởi Bram Cohen vào năm 2001 để cho phép một tập hợp các đồng nghiệp chia sẻ tệp một cách nhanh chóng và dễ dàng.Có hàng chục khách hàng có sẵn miễn phí nói giao thức này, cũng như có nhiều trình duyệt nói giao thức HTTP với máy chủ Web.Chương trình có sẵn dưới dạng một tiêu chuẩn mở tại bittorrent.org.

Trong một hệ thống ngang hàng điển hình, như được hình thành với BitTorrent, mỗi người dùng có một số thông tin có thể được người dùng khác quan tâm. Thông tin này có thể là phần mềm miễn phí, âm nhạc, video, hình ảnh, v. v. Có ba vấn đề cần được giải quyết để chia sẻ nội dung trong cài đặt này:

1. Làm thế nào để một người ngang hàng tìm được những người ngang hàng khác có nội dung mà họ muốn tải về?
2. Nội dung được nhân rộng bởi đồng nghiệp như thế nào để cung cấp tải xuống tốc độ cao cho mọi người?
3. Làm thế nào để các đồng nghiệp khuyến khích nhau đăng tải nội dung cho người khác cũng như tải nội dung cho chính họ?

Vấn đề đầu tiên tồn tại bởi vì không phải tất cả các đồng đẳng đều có tất cả nội dung. Cách tiếp cận được thực hiện trong BitTorrent là để mỗi nhà cung cấp nội dung tạo ra một mô tả nội dung được gọi là torrent. Torrent nhỏ hơn nhiều so với nội dung và được sử dụng bởi một đồng đẳng để xác minh tính toàn vẹn của dữ liệu mà nó tải xuống từ các đồng đẳng khác. Những người dùng khác muốn tải xuống nội dung trước tiên phải có được torrent, ví dụ, bằng cách tìm thấy nó trên một trang web quảng cáo nội dung.

Torrent chỉ là một tập tin có định dạng xác định chứa hai loại thông tin chính. Một loại là tên của một trình theo dõi, là một máy chủ dẫn các người dùng tìm đến nội dung của torrent. Loại thông tin còn lại là một danh sách các thông tin có kích cỡ bằng nhau.

Trong các phiên bản đầu của BitTorrent, trình theo dõi là một máy chủ tập trung; như với Napster, việc tập trung trình theo dõi dẫn đến một điểm thất bại duy nhất cho mạng BitTorrent. Kết quả là, các phiên bản hiện đại của BitTorrent thường phân cấp chức năng theo dõi bằng DHT. Kích thước chunk khác nhau có thể được sử dụng cho các torrent khác nhau; chúng thường nằm trong khoảng từ 64 KB đến 512 KB. Tập tin torrent chứa tên của mỗi chunk, được đưa ra dưới dạng băm SHA-1 160 bit của chunk. Chúng tôi sẽ bao gồm băm mật mã như SHA-1 trong Chap. 8. Bây giờ, bạn có thể nghĩ về băm như một tổng kiểm tra dài hơn và an toàn hơn. Với kích thước của các khối và băm, tập tin torrent nhỏ hơn nội dung ít nhất ba bậc, vì vậy nó có thể được truyền nhanh chóng.

Để tải nội dung được mô tả trong một torrent, một người ngang hàng đầu tiên liên lạc với bộ theo dõi để tải torrent. Bộ theo dõi là một máy chủ (hay nhóm máy chủ, được tổ chức bởi một DHT) duy trì danh sách tất cả các đồng nghiệp khác đang tải xuống và tải lên nội dung. Tập hợp các đồng nghiệp này được gọi là một bầy. Các thành viên của bầy liên lạc với bộ theo dõi thường xuyên để báo cáo rằng họ vẫn còn hoạt động, cũng như khi rời khỏi bầy. Khi một đồng nghiệp ngang hàng mới liên lạc với bộ theo dõi để gia nhập bầy, bộ theo dõi sẽ thông báo cho nó về các đồng nghiệp khác trong bầy. Lấy torrent và liên lạc với bộ theo dõi là hai bước đầu tiên để tải nội dung, như được hiển thị trong Hình 7-47.

![](images/5bb5627ab76c7ee8afce8c090f9c061ccd27aabf5bb80ccaf920a27533386cc1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1: Lấy siêu tập tin torrent"] --> B["Torrent"]
C["2: Nhận các đồng nghiệp từ trình theo dõi"] --> D["Tracker"]
B --> E["Peer"]
D --> E
E --> F["3: Trao đổi khối với các đồng nghiệp"]
F --> G["Hạt giống ngang hàng"]
G --> H["Unchoked ngang hàng"]
H --> I["Unchoked ngang hàng"]
Tôi --> G
G --> J["Nguồn nội dung"]
F --> K["Unchoked ngang hàng"]
K --> L["Unchoked ngang hàng"]
L --> G
```
</details>

Hình 7-47. BitTorrent.

Vấn đề thứ hai là làm thế nào để chia sẻ nội dung theo cách giúp tải xuống nhanh chóng. Khi một nhóm được hình thành, một số đồng nghiệp phải có tất cả các khối tạo nên nội dung. Những đồng nghiệp này được gọi là seeders. Các đồng nghiệp khác tham gia vào nhóm sẽ không có khối; họ là những đồng nghiệp đang tải nội dung.

Trong khi một người ngang hàng tham gia vào một nhóm, nó đồng thời tải xuống các khối mà nó thiếu từ các đồng nghiệp khác và tải lên các khối mà nó có cho các đồng nghiệp khác, những người cần chúng. Giao dịch này được thể hiện như bước cuối cùng của phân phối nội dung trong Hình 7-47. Theo thời gian, người ngang hàng tập hợp nhiều khối hơn cho đến khi nó tải xuống tất cả các nội dung. Người ngang hàng có thể rời khỏi nhóm (và trở lại) bất cứ lúc nào. Thông thường, một người ngang hàng sẽ không thể tìm thấy các khối đó.

peer sẽ ở lại trong một thời gian ngắn sau khi hoàn thành tải về của riêng mình. Với các peer đến và đi, tỷ lệ khuấy trong một bầy có thể khá cao.

Để phương pháp trên có hiệu quả, mỗi đoạn nên có sẵn ở nhiều người ngang hàng. Nếu mọi người đều có được các đoạn theo cùng thứ tự, nhiều người ngang hàng sẽ phụ thuộc vào người gieo hạt cho đoạn tiếp theo. Điều này sẽ tạo ra một cái cổ chai. Thay vào đó, các người ngang hàng trao đổi danh sách các đoạn họ có với nhau. Sau đó họ ưu tiên chọn các đoạn hiếm khó tìm để tải về. Ý tưởng là tải về một đoạn hiếm sẽ tạo ra một bản sao của nó, điều này sẽ làm cho đoạn dễ tìm và tải về hơn cho các người ngang hàng khác. Nếu tất cả các người ngang hàng làm điều này, sau một thời gian ngắn, tất cả các đoạn sẽ được phổ biến rộng rãi.

Vấn đề thứ ba liên quan đến động cơ. Các nút CDN được thiết lập chỉ để cung cấp nội dung cho người dùng. Các nút P2P thì không. Chúng là máy tính của người dùng, và người dùng có thể quan tâm đến việc lấy phim hơn là giúp đỡ người dùng khác tải xuống; nói cách khác, đôi khi có thể có động cơ để người dùng gian lận hệ thống. Các nút lấy tài nguyên từ hệ thống mà không đóng góp gì được gọi là các nút dẫn đường hoặc dẫn đường tự do. Nếu có quá nhiều nút, hệ thống sẽ không hoạt động tốt. Trước đó, hệ thống P2P đã được biết là lưu trữ chúng (Saroiu et al. , 2003) nên BitTorrent đã tìm cách giảm thiểu chúng.

BitTorrent cố gắng giải quyết vấn đề này bằng cách thưởng cho các đồng nghiệp có hành vi tải lên tốt. Mỗi đồng nghiệp ngẫu nhiên lấy mẫu các đồng nghiệp khác, lấy các khối từ họ trong khi tải các khối lên. Đồng nghiệp tiếp tục trao đổi các khối với chỉ một số ít đồng nghiệp cung cấp hiệu suất tải xuống cao nhất, đồng thời thử ngẫu nhiên các đồng nghiệp khác để tìm đối tác tốt. Thử ngẫu nhiên các đồng nghiệp cũng cho phép người mới có được các khối ban đầu mà họ có thể trao đổi với các đồng nghiệp khác. Các đồng nghiệp mà một nút đang trao đổi các khối được cho là không được gợi lên.

Theo thời gian, thuật toán này nhằm mục đích kết hợp các đồng nghiệp với tỷ lệ tải lên và tải xuống tương đương với nhau. Người đồng cấp càng đóng góp nhiều cho các đồng nghiệp khác, họ càng có thể mong đợi được đáp lại nhiều hơn. Sử dụng một tập hợp các đồng nghiệp cũng giúp bão hòa băng thông tải xuống của người đồng cấp để đạt hiệu suất cao. Ngược lại, nếu một người đồng cấp không tải lên các khối cho các đồng nghiệp khác, hoặc làm như vậy rất chậm, nó sẽ bị cắt hoặc bị bóp nghẹt, sớm hay muộn. Chiến lược này không khuyến khích hành vi đối nghịch trong đó các đồng nghiệp tự do truy cập vào nhóm.

Thuật toán gây nghẹn đôi khi được mô tả là thực hiện chiến lược ăn miếng trả miếng khuyến khích hợp tác trong các tương tác lặp đi lặp lại; lý thuyết đằng sau các động lực hợp tác bắt nguồn từ trò chơi ăn miếng trả miếng nổi tiếng trong lý thuyết trò chơi, theo đó người chơi có động lực để gian lận trừ khi (1) họ liên tục chơi trò chơi với nhau (như trường hợp trong BitTorrent, nơi các đồng nghiệp phải liên tục trao đổi các khối) và (2) các đồng nghiệp bị trừng phạt vì không hợp tác (như trường hợp gây nghẹn). mặc dù thiết kế này, trong thực tế BitTorrent không ngăn khách hàng chơi hệ thống theo nhiều cách khác nhau (Piatek et al., 2007). ví dụ, thuật toán BitTorrent theo đó khách hàng ủng hộ việc chọn các mảnh hiếm có thể tạo động lực cho một đồng nghiệp nói dối về khối nào của tệp mà họ có (ví dụ: tuyên bố rằng nó có thể làm hỏng tệp).

Phần mềm cũng tồn tại, theo đó khách hàng có thể nói dối với trình theo dõi về tỷ lệ tải lên so với tải xuống, nói một cách hiệu quả rằng nó thực hiện các tải lên mà nó không thực hiện. Vì những lý do này, điều quan trọng là đối với một đồng đẳng để xác minh từng đoạn mà họ tải xuống từ các đồng đẳng khác. Nó có thể làm như vậy bằng cách so sánh giá trị băm SHA-1 của từng đoạn có trong file torrent với giá trị băm SHA-1 tương ứng mà họ có thể tính cho từng đoạn tương ứng mà nó tải xuống.

Một thách thức khác liên quan đến việc tạo ra động lực cho các đồng nghiệp ở lại trong nhóm BitTorrent như những người gieo mầm, ngay cả sau khi họ đã tải xuống toàn bộ tập tin. Nếu họ không làm vậy, thì có khả năng không ai trong nhóm có toàn bộ tập tin, và (tệ hơn) một nhóm có thể thiếu từng phần của toàn bộ tập tin, do đó khiến bất kỳ ai cũng không thể tải xuống toàn bộ tập tin. Vấn đề này đặc biệt nghiêm trọng đối với các tập tin ít phổ biến hơn (Menasche et al., 20

Như bạn có thể thấy từ cuộc thảo luận của chúng tôi, BitTorrent có một vốn từ vựng phong phú. Có torrent, swarm, leechers, seeders, và trackers, cũng như snubbing, nghẹn, ẩn nấp, và nhiều hơn nữa. Để biết thêm thông tin xem bài viết ngắn về BitTorrent (Cohen, 2003).

# 7.5.5 Sự phát triển của Internet

Như chúng ta đã mô tả ở Chương 1, Internet có một lịch sử kỳ lạ, bắt đầu từ một dự án nghiên cứu hàn lâm cho vài chục trường đại học Mỹ với hợp đồng với ARPA. Thậm chí, rất khó xác định thời điểm nó bắt đầu. Có phải đó là ngày 21 tháng 11 năm 1969, khi hai nút của ARPANET, UCLA và SRI, được kết nối? Có phải đó là ngày 17 tháng 12 năm 1972, khi AlohaNet của Hawaii kết nối với ARPANET để tạo thành một mạng internet? Có phải đó là ngày 1 tháng 1 năm 1983, khi ARPA chính thức áp dụng TCP/IP làm giao thức? Có phải đó là năm 1989, khi Tim Berners-Lee đề xuất cái mà ngày nay là World Wide Web? Khó mà nói được. Tuy nhiên, điều dễ nói là một lượng lớn đã thay đổi kể từ những ngày đầu của ARPANET và Internet non trẻ, phần lớn là do việc áp dụng rộng rãi CDN và điện toán đám mây. Dưới đây chúng ta sẽ xem qua một chút.

Mô hình cơ bản đằng sau ARPANET và Internet thời kỳ đầu được thể hiện trong Hình 7-48. Nó bao gồm ba thành phần:

1. Chủ máy (các máy tính đã thực hiện công việc cho người sử dụng).
2. Các bộ định tuyến (trong mạng ARPANET gọi là IMP) có chức năng chuyển đổi các gói tin.
3. Đường truyền (ban đầu là đường dây điện thoại thuê 56 kbps).

Mỗi bộ định tuyến được kết nối với một hoặc nhiều máy tính.

Mô hình khái niệm của kiến trúc Internet ban đầu bị chi phối bởi ý tưởng cơ bản về truyền thông điểm-điểm. Các máy tính chủ đều được xem là

![](images/26e75ec40d817cf32a9b4409cbb8194fee95afcb8522893b32c80382c8505253.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy chủ"] --> B["Bộ định tuyến"]
C["Server 1"] --> B
D["Server 2"] --> B
E["Server 3"] --> B
F["Server 4"] --> B
G["Server 5"] --> B
H["Server 6"] --> B
I["Server 7"] --> B
J["Server 8"] --> B
K["Server 9"] --> B
L["Server 10"] --> B
M["Server 11"] --> B
N["Server 12"] --> B
O["Server 13"] --> B
P["Server 14"] --> B
Q["Server 15"] --> B
R["Server 16"] --> B
S["Server 17"] --> B
T["Server 18"] --> B
U["Server 19"] --> B
V["Server 20"] --> B
W["Server 21"] --> B
X["Server 22"] --> B
Y["Server 23"] --> B
Z["Server 24"] --> B
AA["Server 25"] --> B
AB["Server 26"] --> B
AC["Server 27"] --> B
AD["Server 28"] --> B
AE["Server 29"] --> B
AF["Server 30"] --> B
AG["Server 31"] --> B
AH["Server 32"] --> B
AI["Server 33"] --> B
AJ["Server 34"] --> B
AK["Server 35"] --> B
AL["Server 36"] --> B
AM["Server 37"] --> B
AN["Server 38"] --> B
AO["Server 39"] --> B
AP["Server 40"] --> B
AQ["Server 41"] --> B
AR["Server 42"] --> B
AS["Server 43"] --> B
AT["Server 44"] --> B
AU["Server 45"] --> B
AV["Server 46"] --> B
AW["Server 47"] --> B
AX["Server 48"] --> B
AY["Máy chủ"] --> AZ["Bộ định tuyến"]
AZ --> BA["Đường truyền"]
```
</details>

Hình 7-48. Internet thời kỳ đầu chủ yếu liên quan đến truyền thông điểm-điểm

Với sự ra đời của TCP/IP, tất cả đều là 32 bit, mà vào thời điểm đó dường như là một phép tính gần đúng tuyệt vời tới vô cùng. Giờ nó có vẻ gần 0 hơn là vô cùng. Mô hình truyền dẫn là một hệ thống không trạng thái, hệ thống dữ liệuagram đơn giản, với mỗi gói tin chứa địa chỉ đích. Một khi gói tin đi qua bộ định tuyến, nó hoàn toàn bị lãng quên. Định tuyến được thực hiện theo từng bước một. Mỗi gói tin được định tuyến dựa trên địa chỉ đích của nó và thông tin trong bảng của bộ định tuyến về đường truyền dùng cho đích của gói tin.

Mọi thứ bắt đầu thay đổi khi Internet phát triển vượt ra khỏi giới hạn học thuật và chuyển sang thương mại. Điều này dẫn đến sự phát triển của mạng trục, sử dụng các đường truyền tốc độ cao và được điều hành bởi các công ty viễn thông lớn như A T&T và Verizon. Mỗi công ty đều có trục riêng, nhưng các công ty này kết nối với nhau thông qua các sàn giao dịch. Các nhà cung cấp dịch vụ Internet bắt đầu kết nối gia đình và doanh nghiệp với Internet và các mạng khu vực kết nối các ISP với trục. Tình huống này được minh họa trong Hình 1-17. Bước tiếp theo là giới thiệu các ISP và CDN quốc gia, như trong Hình 1-18.

Điện toán đám mây và các CDN lớn một lần nữa lại phá vỡ cấu trúc của Internet, như chúng ta đã mô tả trong Chương 1. Các trung tâm dữ liệu đám mây hiện đại, như của Amazon và Microsoft, có hàng trăm nghìn máy tính trong cùng một tòa nhà, cho phép người dùng (thường là các công ty lớn) phân bổ 100 hoặc 1000 hoặc 10.000 máy trong vòng vài giây. Khi Walmart có một thương vụ lớn trên mạng, họ sẽ phải mua lại các máy tính này.

Thứ Hai (Thứ Hai sau Lễ Tạ ơn), nếu cần 10.000 máy để xử lý, họ chỉ cần yêu cầu chúng tự động từ nhà cung cấp dịch vụ đám mây nếu cần và chúng sẽ có sẵn trong vài giây. Vào Thứ Ba Bình thường, họ có thể trả lại tất cả. Hầu hết các công ty lớn xử lý hàng triệu người tiêu dùng sử dụng dịch vụ đám mây để có thể mở rộng hoặc thu hẹp dung lượng tính toán gần như ngay lập tức, khi cần thiết. Như đã đề cập ở trên, như một lợi ích phụ, các đám mây cũng cung cấp sự bảo vệ khá tốt chống lại các cuộc tấn công DDoS vì đám mây lớn đến nỗi nó có thể hấp thụ hàng nghìn yêu cầu/giây, trả lời tất cả và tiếp tục hoạt động, do đó đánh bại mục đích của cuộc tấn công DDoS.

CDN có thứ bậc, với một trang chủ (có thể sao chép hai hoặc ba lần để tăng độ tin cậy) và nhiều bộ nhớ đệm trên toàn thế giới để đẩy nội dung. Khi người dùng yêu cầu nội dung, nó được phục vụ từ bộ nhớ đệm gần nhất. Điều này giảm độ trễ và phân tán khối lượng công việc. Akamai, CDN thương mại lớn đầu tiên, có hơn 200.000 nút nhớ đệm trong hơn 1500 mạng ở hơn 120 quốc gia. Tương tự, Cloudflare hiện có các nút nhớ đệm ở hơn 90 quốc gia. Trong nhiều trường hợp, các nút nhớ đệm CDN được đặt cùng với văn phòng ISP, vì vậy dữ liệu có thể di chuyển từ CDN đến ISP qua một sợi quang rất nhanh có lẽ chỉ dài 5 mét. Thế giới mới này đã dẫn đến kiến trúc Internet được hiển thị trong Hình 7-49, nơi phần lớn lưu lượng Internet được truyền giữa các mạng truy cập (ví dụ, khu vực) và cơ sở hạ tầng đám mây phân tán (chẳng hạn CDN hoặc dịch vụ đám mây).

Người dùng gửi yêu cầu đến các máy chủ lớn để làm điều gì đó và máy chủ thực hiện điều đó và tạo một trang web hiển thị những gì nó đã làm.Ví dụ về các yêu cầu là:

1. Mua một sản phẩm tại một cửa hàng thương mại điện tử.   
2. Lấy thư email từ nhà cung cấp email.   
3. Phát hành lệnh thanh toán cho ngân hàng.   
4. Yêu cầu phát trực tuyến bài hát, phim trên thiết bị của người sử dụng.
5. Cập nhật một trang Facebook.   
6. Yêu cầu một tờ báo trực tuyến hiển thị một bài viết.

Gần như tất cả lưu lượng Internet ngày nay đều theo mô hình này. Sự phát triển của dịch vụ đám mây và CDN đã thay đổi mô hình lưu lượng Internet thông thường giữa máy khách và máy chủ, theo đó, khách hàng có thể truy xuất hoặc trao đổi nội dung với một máy chủ duy nhất. Ngày nay, phần lớn nội dung và thông tin liên lạc đều hoạt động trên các dịch vụ đám mây phân tán; nhiều ISP truy cập gửi phần lớn lưu lượng đến các dịch vụ đám mây phân tán. Ở hầu hết các khu vực phát triển, người dùng không cần truy cập nhiều nội dung thông qua cơ sở hạ tầng vận tải đường dài: các CDN thường đặt phần lớn nội dung phổ biến gần người dùng, thường gần với địa lý và kết nối trực tiếp với ISP truy cập. Do đó, ngày càng nhiều nội dung được gửi qua các CDN được thiết kế để phục vụ cho mục đích truyền thông.

![](images/7e81299952b5ecf24dbd39738e97832e4e8f6bf19994cdef5f0e6a8cde62b1af.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trao đổi ngang hàng"] --> B["AT&T"]
A --> C["Comcast"]
A --> D["Deutsche Telekom"]
A --> E["Mây và CDN"]
A --> F["Đến các sàn giao dịch khác"]
A --> G["Kết nối riêng"]
B -.-> E
C -.-> F
D -.-> G
E -.-> F
G -.-> F
```
</details>

Hình 7-49. Hầu hết lưu lượng Internet ngày nay là từ các đám mây và CDN, với một lượng lưu lượng đáng kể được trao đổi giữa các mạng truy cập và các nhà cung cấp dịch vụ Internet qua kết nối riêng tư.

được lưu trữ trực tiếp qua kết nối riêng tư để truy cập mạng, hoặc thậm chí trên CDN, nơi các nút cache được đặt trong chính mạng truy cập.

Mạng Backbone cho phép nhiều đám mây và CDN kết nối thông qua các sàn giao dịch tầm nhìn cho những trường hợp không có kết nối chuyên dụng riêng. Sàn giao dịch DE-CIX ở Frankfurt kết nối khoảng 2000 mạng. Sàn giao dịch AMS-IX ở Amsterdam và sàn giao dịch LINX ở London mỗi sàn kết nối khoảng 1.000 mạng. Các sàn giao dịch lớn hơn ở Hoa Kỳ mỗi sàn kết nối hàng trăm mạng. Bản thân các sàn giao dịch này được kết nối với một hoặc nhiều cáp OC-192 và/hoặc OC-768 với tốc độ 9,6 Gbps và 38,5 Gbps. Các sàn giao dịch tầm nhìn và các mạng truyền dẫn lớn hơn gặp nhau tạo thành xương sống Internet mà hầu hết các đám mây và CDN kết nối trực tiếp.

Các nhà cung cấp nội dung và đám mây đang kết nối trực tiếp với các ISP thông qua kết nối riêng tư để đưa nội dung đến gần người dùng hơn; trong một số trường hợp, họ thậm chí còn đặt nội dung trên các máy chủ trực tiếp trong mạng ISP. Một ví dụ là Akamai, có hơn 200.000 máy chủ, hầu hết nằm trong mạng ISP, như đã đề cập ở trên. Xu hướng này sẽ tiếp tục định hình lại Internet trong những năm tới. Các CDN khác, như Cloudflare, cũng đang ngày càng phổ biến. Cuối cùng, các nhà cung cấp nội dung và dịch vụ cũng đang triển khai CDN; Netflix đã triển khai CDN của riêng mình, gọi là Open Connect, trong đó nội dung Netflix được triển khai trên các nút nhớ tạm ở IXP hoặc trực tiếp bên trong ISP.

Mức độ đường dẫn Internet đi qua một mạng trục chính riêng biệt hoặc IXP (Internet Exchange Point) phụ thuộc vào nhiều yếu tố, bao gồm chi phí, khả năng kết nối khả dụng trong khu vực và tính kinh tế theo quy mô. IXP cực kỳ phổ biến ở châu Âu và các nơi khác trên thế giới; ngược lại, ở Hoa Kỳ, kết nối trực tiếp qua kết nối riêng tư có xu hướng phổ biến hơn và phổ biến hơn.

# 7.6 TÓM TẮT

Việc đặt tên trong ARPANET bắt đầu bằng một cách rất đơn giản: một tập tin văn bản ASCII liệt kê tên của tất cả các máy chủ và địa chỉ IP tương ứng của chúng. Mỗi đêm, tất cả các máy đều tải tập tin này về. Nhưng khi ARPANET biến thành Internet và bùng nổ về kích thước, một sơ đồ đặt tên phức tạp và năng động hơn nhiều đã được yêu cầu. Sơ đồ được sử dụng hiện nay là một cách tiếp cận phân cấp gọi là Hệ thống Tên miền. Nó tổ chức tất cả các máy trên Internet thành một tập hợp các cây. Ở cấp cao nhất là các tên miền chung nổi tiếng, bao gồm com và edu, cũng như khoảng 200 tên miền quốc gia. DNS được triển khai như một cơ sở dữ liệu phân tán với các máy chủ trên toàn thế giới. Bằng cách truy vấn một máy chủ DNS, một quá trình có thể ánh xạ một tên miền Internet vào địa chỉ IP được dùng để giao tiếp với máy tính cho tên miền đó. DNS được sử dụng cho nhiều mục đích khác nhau; những phát triển gần đây đã tạo ra những lo ngại về tính riêng tư xung quanh DNS, dẫn đến một động thái mã hóa DNS bằng TLS hoặc HTTPS. Kết quả tiềm năng của việc tập trung DNS sẵn sàng thay đổi các khía cạnh cơ bản của kiến trúc Internet.

Email là ứng dụng sát thủ ban đầu của Internet. Nó vẫn được mọi người sử dụng rộng rãi, từ trẻ em đến ông bà. Hầu hết các hệ thống email trên thế giới sử dụng hệ thống thư được định nghĩa trong RFC 5321 và RFC 5322. Tin nhắn có tiêu đề ASCII đơn giản, có thể gửi nhiều loại nội dung bằng MIME. Thư được nhiều đại lý người dùng, bao gồm cả các ứng dụng Web, gửi đến các đại lý truyền tin để giao và lấy từ đó để trình bày. Thư trình được phân

Web là ứng dụng mà hầu hết mọi người đều nghĩ đến như Internet. Ban đầu, nó là một hệ thống liên kết trơn tru các trang siêu văn bản (được viết bằng HTML) qua các máy tính. Các trang được tải xuống bằng cách kết nối TCP từ trình duyệt đến máy chủ và sử dụng HTTP. Ngày nay, phần lớn nội dung trên Web được tạo ra một cách động, hoặc tại máy chủ (ví dụ: PHP) hoặc trong trình duyệt (ví dụ: JavaScript).

Mặc dù có nhiều cách để chặn một số loại cơ chế theo dõi nhất định như cookie, nhưng đôi khi việc này có thể cản trở chức năng của trang web và một số cơ chế theo dõi (ví dụ: lấy vân tay trên vải) cực kỳ khó chặn.

Âm thanh và video kỹ thuật số là những công cụ chủ chốt của Internet từ năm 2000. Phần lớn lưu lượng truy cập Internet ngày nay là video. Phần lớn được phát trực tiếp từ các trang web thông qua các giao thức kết hợp mặc dù TCP cũng được sử dụng rộng rãi. Phương tiện truyền thông trực tiếp được phát trực tiếp cho nhiều người tiêu dùng. Nó bao gồm các đài phát thanh và truyền hình Internet phát các loại sự kiện. Âm thanh và video cũng được sử dụng cho hội nghị thời gian thực. Nhiều cuộc gọi sử dụng giọng nói qua IP, thay vì mạng

Có một số lượng nhỏ các trang web rất phổ biến, cũng như một số lượng rất lớn các trang web ít phổ biến hơn. Để phục vụ các trang web phổ biến, các mạng phân phối nội dung đã được triển khai. Các CDN sử dụng DNS để hướng khách hàng đến một máy chủ gần đó; các máy chủ được đặt trong các trung tâm dữ liệu trên toàn thế giới. Ngoài ra, các mạng P2P cho phép một tập hợp các máy chia sẻ nội dung như phim ảnh với nhau. Chúng cung cấp khả năng phân phối nội dung theo quy mô số lượng máy trong mạng P2P và có thể cạnh tranh với các trang web lớn nhất.

# VẤN ĐỀ

1. Nhiều máy tính doanh nghiệp có ba định danh duy nhất và riêng biệt trên toàn thế giới. Chúng là gì?
Hình 7-5, không có chu kỳ sau khi phun laser. Tại sao không?
3. Hãy đưa ra một ví dụ tương tự như ví dụ trong Hình 7-6 về một bộ giải mã tìm kiếm tên miền courses.cs.vu.nl theo hai bước. Tình huống này sẽ xảy ra trong thực tế như thế nào?
4. Mục lục DNS nào xác thực khóa được dùng để ký vào mục lục DNS cho một máy chủ tên có thẩm quyền?
5. Hồ sơ DNS nào xác thực chữ ký của các hồ sơ DNS đối với một máy chủ tên có thẩm quyền?
6. Mô tả quy trình lập bản đồ khách hàng, theo đó một phần hạ tầng DNS sẽ xác định được một máy chủ nội dung gần với khách hàng đã đưa ra truy vấn DNS. Giải thích các giả định liên quan đến việc xác định vị trí của khách hàng.
7. Hãy xem xét một tình huống trong đó một kẻ khủng bố mạng làm cho tất cả các máy chủ DNS trên thế giới cùng một lúc bị sập. Làm thế nào điều này làm thay đổi khả năng sử dụng Internet của một người?
8. Giải trình ưu nhược điểm khi sử dụng TCP thay cho UDP cho các truy vấn và trả lời DNS.
9. Giả sử rằng hành vi bộ nhớ đệm cho tra cứu DNS là bình thường và DNS không phải là encryp-
