đợi một khoảng thời gian ngẫu nhiên và bắt đầu lại từ đầu. Giao thức được gọi là 1-persistent bởi vì trạm truyền với xác suất 1 khi nó tìm thấy kênh đang nhàn rỗi.

Bạn có thể mong đợi rằng chương trình này tránh được các va chạm ngoại trừ trường hợp hiếm hoi của truyền đồng thời, nhưng thực tế nó không. Nó tệ hơn nhiều. Nếu hai trạm đã sẵn sàng ở giữa đường truyền của trạm thứ ba, cả hai sẽ lịch sự chờ đợi cho đến khi đường truyền kết thúc, và sau đó cả hai sẽ bắt đầu truyền chính xác cùng một lúc, dẫn đến một vụ va chạm. Nếu họ không quá nôn nóng, sẽ có ít vụ va chạm hơn.

Tinh tế hơn, độ trễ truyền dẫn có một ảnh hưởng rất quan trọng đến va chạm. Có một khả năng ngay sau khi một trạm bắt đầu gửi, một trạm khác sẽ sẵn sàng gửi và cảm nhận kênh. Nếu tín hiệu của trạm đầu tiên chưa đến trạm thứ hai, trạm thứ hai sẽ cảm nhận một kênh nhàn rỗi và cũng sẽ bắt đầu gửi, dẫn đến một va chạm. Cơ hội này phụ thuộc vào số lượng khung hình phù hợp trên kênh, hoặc sản phẩm trễ băng thông của kênh. Nếu chỉ một phần nhỏ của một khung hình phù hợp trên kênh, đó là trường hợp trong hầu hết các mạng LAN vì độ trễ truyền dẫn là nhỏ, cơ hội xảy ra va chạm là nhỏ. Sản phẩm trễ băng thông càng lớn, hiệu ứng này càng trở nên quan trọng, và hiệu suất của giao thức càng kém.

Mặc dù vậy, giao thức này có hiệu suất tốt hơn so với ALOHA thuần túy vì cả hai trạm đều có thể ngăn chặn sự can thiệp vào khung của trạm thứ ba, vì vậy nó có thể đi qua mà không bị hư hại.

Giao thức cảm nhận sóng mang thứ hai là CSMA không nhất quán. Trong giao thức này, một nỗ lực có ý thức được thực hiện để bớt tham lam hơn so với giao thức trước. Như trước, một trạm cảm nhận kênh khi nó muốn gửi một khung, và nếu không ai khác đang gửi, trạm sẽ bắt đầu làm điều đó ngay lập tức. Tuy nhiên, nếu kênh đã được sử dụng, trạm không liên tục cảm nhận nó với mục đích nắm bắt nó ngay lập tức khi phát hiện sự kết thúc của lần truyền trước đó. Thay vào đó, nó chờ đợi một khoảng thời gian ngẫu nhiên rồi lặp lại thuật toán. Do đó, thuật toán này dẫn đến ít va chạm hơn và sử dụng kênh tốt hơn nhưng độ trễ dài hơn CSMA 1-nhất quán.

Giao thức cuối cùng là CSMA p-persistent. Nó áp dụng cho các kênh có rãnh và hoạt động như sau. Khi một trạm sẵn sàng gửi, nó cảm nhận được kênh. Nếu nó không hoạt động, nó truyền với xác suất p. Với xác suất q = 1 - p, nó chuyển tiếp cho đến khe tiếp theo. Nếu khe đó cũng không hoạt động, nó truyền hoặc chuyển tiếp lần nữa, với xác suất p và q. Quá trình này lặp lại cho đến khi khung đã được truyền hoặc trạm khác bắt đầu truyền. Trong trường hợp sau, trạm không may mắn hoạt động như thể có một vụ va chạm bằng cách chờ đợi một thời gian ngẫu nhiên và nhìn chằm chằm một lần nữa. Nếu trạm cảm nhận được kênh đang bận, nó chờ đến khe tiếp theo, và áp dụng thuật toán IEEE 802.1 trên, sử dụng một sự tinh chỉnh của CSMA p-persistent mà chúng ta sẽ thảo luận trong Mục 4.4.

Hình 4-4 cho thấy thông lượng tính toán so với lưu lượng được cung cấp cho cả ba giao thức, cũng như cho ALOHA thuần túy và có rãnh.

![](images/d1b6bf5775cb6583212b48ea6e643201bffb473aeb725c28e7f180184da88855.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| G (tần suất cho mỗi thời gian gói) | 0.01-CSMA bền bỉ | CSMA không bền bỉ | 0.1-CSMA bền bỉ | 0.5-CSMA bền bỉ | ALOHA được đẩy nhanh | ALOHA thuần tuý | 1-CSMA bền bỉ |
| ---------------------------- | -------------------- | ----------------- | ------------------- | ------------------- | ------------- | ---------- | ----------------- |
| 0                            | 0.0                  | 0.0               | 0.0                 | 0.0                 | 0.0           | 0.0        | 0.0               |
| 1                            | ~0.9                 | ~0.8              | ~0.7                | ~0.6                | ~0.4          | ~0.2       | ~0.3              |
| 2                            | ~0.95                | ~0.85             | ~0.75               | ~0.65               | ~0.45         | ~0.25      | ~0.35             |
| 3                            | ~0.98                | ~0.88             | ~0.8                | ~0.7                | ~0.5          | ~0.3       | ~0.4              |
| 4                            | ~0.99                | ~0.9              | ~0.85               | ~0.75               | ~0.55         | ~0.35      | ~0.45             |
| 5                            | ~0.995               | ~0.92             | ~0.88               | ~0.8                | ~0.6          | ~0.4       | ~0.5              |
| 6                            | ~0.998               | ~0.93             | ~0.9                | ~0.85               | ~0.65         | ~0.45      | ~0.55             |
| 7                            | ~0.999               | ~0.94             | ~0.92               | ~0.9                | ~0.7          | ~0.5       | ~0.6              |
| 8                            | ~1.0                 | ~0.95             | ~0.93               | ~0.92               | ~0.75         | ~0.55      | ~0.65             |
| 9                            | ~1.0                 | ~0.96             | ~0.94               | ~0.93               | ~0.8          | ~0.6       | ~0.7              |
</details>

Hình 4-4. So sánh việc sử dụng kênh so với tải cho các giao thức truy cập ngẫu nhiên khác nhau.

# CSMA với tính năng Phát hiện va chạm

Các giao thức CSMA liên tục và không liên tục chắc chắn là một cải tiến so với ALOHA bởi vì chúng đảm bảo rằng không có trạm nào bắt đầu truyền trong khi kênh đang bận. Tuy nhiên, nếu hai trạm cảm thấy kênh không hoạt động và bắt đầu truyền đồng thời, tín hiệu của chúng sẽ vẫn va chạm. Một cải tiến khác là các trạm nhanh chóng phát hiện sự va chạm và đột ngột ngừng truyền, (thay vì hoàn thành chúng) vì đằng nào chúng cũng bị cắt xén không thể phục hồi. Chiến lược này tiết kiệm thời gian và băng thông.

Giao thức này, được gọi là CSMA/CD (CSMA với Collision Detection), là cơ sở của mạng LAN Ethernet cổ điển, nên đáng để dành thời gian xem xét nó chi tiết. Điều quan trọng là phải nhận ra rằng phát hiện va chạm là một quá trình tương tự. Phần cứng của trạm phải lắng nghe kênh trong khi nó đang truyền. Nếu tín hiệu nó đọc lại khác với tín hiệu nó phát ra, nó biết rằng một va chạm đang xảy ra. Ý nghĩa là tín hiệu nhận phải không được nhỏ bé so với tín hiệu truyền đi (điều này khó đối với mạng không dây, vì tín hiệu nhận được có thể yếu hơn 1.000.000 lần so với tín hiệu truyền đi) và điều chế phải được chọn để cho phép phát hiện va chạm (chẳng hạn, một va chạm của hai tín hiệu 0 vôn có thể rất khó phát hiện).

CSMA/CD, cũng như nhiều giao thức LAN khác, sử dụng mô hình khái niệm của Hình 4-5. Tại điểm đánh dấu

/$t_{0}$
/
Nếu một trạm phát hiện một vụ va chạm, nó sẽ hủy việc truyền, chờ một khoảng thời gian ngẫu nhiên, và sau đó cố gắng lại (giả sử không có trạm nào khác bắt đầu truyền trong lúc đó ). Vì vậy, mô hình đơn giản của chúng tôi cho CSMA/CD sẽ bao gồm luân phiên phát lại và phát lại.

thời gian tranh chấp và truyền tải, với thời gian nhàn rỗi xảy ra khi tất cả các trạm đều yên tĩnh (ví dụ: thiếu công việc).

![](images/2c4e29f238e5cf87c107fda90fda56e69ab313d33db688e51329dd9da2a06ded.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Khung"] --> B["Thời gian truyền"]
B --> C["Giai đoạn tranh chấp"]
C --> D["Khung"]
D --> E["Vị trí tranh chấp"]
E --> F["Khung"]
F --> G["Giai đoạn nhàn rỗi"]
G --> H["Khung"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
note1["t₀"]
note2["Thời gian"]
note3["Giai đoạn tranh chấp"]
```
</details>

Hình 4-5. CSMA/CD có thể đang trong trạng thái truyền tải, tranh chấp hoặc nhàn rỗi.

Bây giờ chúng ta hãy xem xét chi tiết của thuật toán tranh chấp. Giả sử rằng hai trạm đều bắt đầu truyền tại thời điểm chính xác

/$t_{0}$
/
Phải mất bao lâu để họ nhận ra rằng họ đã va chạm? Câu trả lời rất quan trọng để xác định độ dài của thời gian tranh chấp và do đó độ trễ và thông lượng sẽ là gì.

Thời gian tối thiểu để phát hiện va chạm chỉ là thời gian truyền tín hiệu từ trạm này sang trạm khác. Dựa trên thông tin này, bạn có thể nghĩ rằng một trạm chưa nghe thấy va chạm trong một thời gian bằng thời gian truyền cáp đầy đủ sau khi bắt đầu truyền có thể chắc chắn rằng nó đã nắm bắt cáp. Bằng cách "bị kích hoạt", chúng tôi có nghĩa là tất cả các trạm khác biết nó đang truyền và sẽ không can thiệp. Kết luận này là sai.

Hãy xem xét trường hợp xấu nhất sau đây. Hãy để thời gian cho một tín hiệu truyền đi giữa hai trạm xa nhất là

/$\tau$
/
. Tại

/$t_{0}$
/
, một trạm bắt đầu truyền. Tại

/$t_{0} + \tau - \varepsilon$
/
, một thời điểm trước khi tín hiệu đến trạm xa nhất, trạm đó cũng bắt đầu truyền. Tất nhiên, nó phát hiện va chạm gần như ngay lập tức và dừng lại, nhưng tiếng ồn nhỏ gây ra bởi vụ va chạm không trở lại trạm ban đầu cho đến thời gian

/$2\tau - \varepsilon$
/
. Nói cách khác, trong trường hợp xấu nhất, đài không thể chắc chắn rằng mình đã chiếm giữ được luồng cho đến khi truyền được tín hiệu.

/$2\tau$
/
không nghe thấy tiếng va chạm.

Bắt đầu với sự hiểu biết này, chúng ta có thể nghĩ về CSMA/CD tranh chấp như một hệ thống ALOHA có rãnh với độ rộng rãnh là

/$2\tau$
/
. Trên cáp đồng trục dài 1 km,

/$\tau \approx 5 \mu sec$
/
. Sự khác biệt đối với CSMA/CD so với ALOHA có rãnh là các rãnh trong đó chỉ có một trạm truyền (tức là kênh bị thu giữ) được theo sau bởi phần còn lại của khung. Sự khác biệt này sẽ cải thiện đáng kể hiệu suất nếu thời gian khung dài hơn nhiều so với thời gian lan truyền.

# 4.2.3 Giao thức không va chạm

Mặc dù va chạm không xảy ra với CSMA/CD một khi một trạm đã bắt được kênh rõ ràng, chúng vẫn có thể xảy ra trong thời gian tranh chấp. Những va chạm này ảnh hưởng xấu đến hiệu suất hệ thống, đặc biệt là khi các trạm đã bắt được kênh.

băng thông-sản phẩm hoãn là lớn, chẳng hạn như khi cáp là dài (tức là, lớn

/$\tau$
/
) và các frame ngắn. Không chỉ các va chạm làm giảm băng thông, mà chúng làm cho thời gian để gửi một biến frame, mà không phải là một phù hợp tốt cho lưu lượng thời gian thực như voice over IP. CSMA/CD cũng không phải là phổ biến áp dụng.

Trong phần này, chúng ta sẽ kiểm tra một số giao thức giải quyết tranh chấp cho kênh mà không có bất kì va chạm nào, ngay cả trong thời gian tranh chấp. Hầu hết các giao thức này hiện không được dùng trong các hệ thống lớn, nhưng trong một lĩnh vực thay đổi nhanh chóng, có một số giao thức với các thuộc tính tuyệt vời sẵn có cho các hệ thống trong tương lai thường là một điều tốt.

Trong các giao thức được mô tả, chúng ta giả định rằng có chính xác N trạm, mỗi trạm được lập trình với một địa chỉ duy nhất từ 0 đến N-1. Một số trạm có thể không hoạt động trong một phần thời gian không quan trọng. Chúng ta cũng giả định rằng độ trễ lan truyền là không đáng kể. Câu hỏi cơ bản vẫn còn đó: trạm nào sẽ nhận được kênh sau khi truyền thành công? Chúng ta tiếp tục sử dụng mô hình của Hình 4-5 với các khe tranh cãi rời rạc của nó.

# Giao thức bản đồ bit

Trong giao thức không va chạm đầu tiên của chúng ta, phương pháp mảng ảnh bit cơ bản, mỗi khoảng thời gian tranh chấp bao gồm chính xác N khe. Nếu trạm 0 có một khung để gửi, nó truyền 1 bit trong khe 0. Không trạm nào khác được phép truyền trong khe này. Bất kể trạm 0 làm gì, trạm 1 có cơ hội truyền 1 bit trong khe 1, nhưng chỉ khi nó có một khung xếp hàng. Nói chung, trạm j có thể thông báo rằng nó có một khung để gửi bằng cách chèn 1 bit vào khe j. Sau khi tất cả N khe đã đi qua, mỗi trạm đều biết hoàn toàn trạm nào muốn truyền. Lúc đó, chúng bắt đầu truyền các khung theo thứ tự số (xem Hình 4-6).

![](images/d9ab8b92425c1ce8d4658ebe4a6d15607a4a7e414daba9c025a8b15542a1c7da.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["8 vị trí tranh chấp"] --> B["Khung"]
B --> C["8 ô tranh chấp"]
C --> D["1"]
C --> E["5"]
D --> F["2"]
E --> G["7"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
kiểu G điền:#cfc,đột quỵ:#333
```
</details>

Hình 4-6. Giao thức bản đồ bit cơ bản.

Vì mọi người đều đồng ý ai sẽ đi tiếp, sẽ không bao giờ có bất kỳ cuộc va chạm nào. Sau khi trạm cuối cùng sẵn sàng truyền hình ảnh, một sự kiện mà tất cả các trạm có thể dễ dàng theo dõi, một thời kỳ tranh chấp N-bit khác sẽ bắt đầu. Nếu một trạm sẵn sàng ngay sau khi slot bit của nó đã đi qua, nó không may mắn và phải giữ im lặng cho đến khi mọi trạm có cơ hội và bản đồ bit đã quay trở lại.

Các giao thức như thế này trong đó mong muốn truyền được phát sóng trước khi truyền thực tế được gọi là giao thức bảo lưu bởi vì họ bảo lưu quyền sở hữu kênh trước và ngăn chặn va chạm. Hãy phân tích ngắn gọn hiệu suất của

giao thức này. Để thuận tiện, chúng ta sẽ đo thời gian theo đơn vị của khe bit xung đột, với các khung dữ liệu gồm d đơn vị thời gian.

Trong điều kiện tải thấp, ánh xạ bit sẽ được lặp đi lặp lại, vì thiếu khung dữ liệu. Hãy xem xét tình huống từ quan điểm của một trạm có số đếm thấp, như 0 hay 1. Thông thường, khi nó sẵn sàng gửi, khe "current " sẽ nằm đâu đó giữa ánh xạ bit. Trung bình, trạm sẽ phải đợi khe N/2 để quét hiện thời xong và khe N đầy đủ khác để quét tiếp theo chạy xong trước khi nó có thể bắt đầu truyền.

Triển vọng cho các trạm số cao sáng hơn. Nói chung, chúng sẽ chỉ phải đợi nửa lần quét (khoảng N/2 bit) trước khi bắt đầu truyền. Các trạm số cao hiếm khi phải đợi lần quét tiếp theo. Vì các trạm số thấp phải đợi trung bình 1,5 N khe cắm và các trạm số cao phải đợi trung bình 0,5 N khe cắm, nên trung bình cho tất cả các trạm là N khe cắm.

Hiệu suất kênh ở tải thấp rất dễ tính toán. Chi phí trên mỗi khung là N bit và lượng dữ liệu là d bit, cho hiệu suất của

/$\mathrm{d}/(\mathrm{d} + \mathrm{N})$
/
.

Ở tải cao, khi tất cả các trạm có cái gì đó để gửi mọi lúc, thời gian tranh chấp N bit được tính tỷ lệ trên N khung hình, mang lại một chi phí chỉ 1 bit mỗi khung hình, hoặc hiệu quả của

/$d/(d + 1)$
/
. Độ trễ trung bình cho một khung hình bằng tổng thời gian nó xếp hàng bên trong trạm của nó, cộng thêm một khoảng thời gian

/$(N - 1)d + N$
/
Khoảng thời gian này là thời gian chờ đợi để tất cả các trạm khác đến lượt gửi một khung và một bitmap khác.

# Chuyển mã thông báo

Bản chất của giao thức mảng ảnh bit là nó cho phép mỗi trạm lần lượt truyền một khung theo một thứ tự xác định trước. Một cách khác để thực hiện điều tương tự là truyền một thông điệp nhỏ gọi là thẻ bài từ trạm này sang trạm khác theo cùng một thứ tự xác định trước. Thẻ bài đại diện cho quyền gửi. Nếu trạm có khung xếp hàng để truyền khi nhận thẻ bài, nó có thể gửi khung đó trước khi nó chuyển thẻ bài sang trạm kế tiếp. Nếu nó không có khung xếp hàng, nó chỉ đơn giản chuyển thẻ bài.

Trong giao thức vòng token, tô pô của mạng được dùng để xác định thứ tự các trạm gửi. Các trạm được nối với trạm kế tiếp trong một vòng duy nhất. Chuyển token sang trạm kế tiếp thì chỉ đơn giản nhận token từ một hướng và gửi nó ra theo hướng khác, như đã thấy trong Hình 4-7. Các frame cũng được truyền theo hướng của token. Bằng cách này chúng sẽ lưu thông quanh vòng và đến trạm nào là đích đến. Tuy nhiên, để ngăn chặn frame lưu thông vô thời hạn (như token), một trạm cần gỡ nó khỏi vòng. Trạm này có thể là trạm ban đầu gửi frame, sau khi nó đã đi qua một chu kỳ hoàn chỉnh, hoặc là trạm dự định nhận frame.

Lưu ý rằng chúng ta không cần một vòng vật lý để thực hiện chuyển token. Tất cả những gì cần thiết là một vòng logic, nơi mỗi trạm biết trạm trước và trạm kế tiếp của nó. Kênh kết nối các trạm thay vào đó có thể là một bus dài (cáp).

![](images/2f18be234c99df108c1b0a9f35b5516735a125b2232324c4ad4ba2dd9b27b4e1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trạm"] --> B["Mã thông báo"]
B --> C["Hướng truyền"]
C --> A
```
</details>

Hình 4-7. Nhẫn dấu hiệu.

Mỗi trạm sau đó sử dụng bus để gửi hiệu bài tới trạm kế tiếp trong chuỗi đã định nghĩa trước. Sở hữu hiệu bài cho phép một trạm sử dụng bus để gửi một khung. Giao thức này được gọi là bus hiệu bài. Nó được định nghĩa trong IEEE 802.4, một tiêu chuẩn đã thất bại nặng đến nỗi IEEE đã thu hồi nó. Tiêu chuẩn không phải lúc nào cũng mãi mãi.

Hiệu suất truyền hiệu bài tương tự như giao thức bitmap, mặc dù các khe cắm và khung của một chu kỳ hiện nay được trộn lẫn vào nhau.Sau khi gửi một khung, mỗi trạm phải đợi tất cả N trạm (bao gồm cả chính nó) gửi hiệu bài cho các trạm lân cận và các trạm N-1 khác gửi một khung, nếu chúng có một. Một sự khác biệt tinh tế là, vì tất cả các vị trí trong chu kỳ là tương đương, không có sự thiên vị cho các trạm có số thấp hoặc cao.Đối với vòng hiệu bài, mỗi trạm cũng chỉ gửi hiệu bài đến trạm lân cận của nó trước khi giao thức thực hiện bước tiếp theo.Mỗi hiệu bài không cần truyền đến tất cả các trạm trước khi giao thức tiến tới bước tiếp theo.

Các vòng Token đã được tạo thành các giao thức MAC với một số tính nhất quán. Một giao thức vòng token đầu tiên (được gọi là "Token Ring" và được chuẩn hóa thành IEEE 802.5) đã phổ biến vào những năm 1980 như một sự thay thế cho Ethernet cổ điển. Vào những năm 1990, một vòng token nhanh hơn nhiều gọi là FDDI (giao diện dữ liệu phân tán sợi) đã bị đánh bại bởi Ethernet chuyển mạch. Vào những năm 2000, một vòng token gọi là RPR

# Đếm ngược nhị phân

Một vấn đề với giao thức mảng bit cơ bản, và bằng cách chuyển mã thông báo mở rộng, là chi phí là 1 bit trên mỗi trạm, vì vậy nó không mở rộng tốt cho mạng có hàng trăm hoặc hàng ngàn trạm. Chúng ta có thể làm tốt hơn thế bằng cách sử dụng địa chỉ trạm nhị phân với một kênh kết hợp truyền theo một cách nào đó. Một trạm muốn sử dụng kênh bây giờ phát địa chỉ của nó như một chuỗi bit nhị phân, bắt đầu với bit thứ tự cao. Tất cả các địa chỉ được giả định là cùng số bit. Các bit ở mỗi vị trí địa chỉ từ các trạm khác nhau được HOẶC HOẶC được kết hợp với nhau bởi kênh khi chúng được gửi cùng lúc. Chúng ta sẽ gọi

đồng hồ đếm ngược nhị phân giao thức này. Nó được dùng trong Datakit (Fraser, 1983 ). Nó ngầm giả định rằng sự trễ truyền là không đáng kể, để mọi trạm thấy các bit xác nhận về cơ bản là ngay lập tức.

Để tránh xung đột, cần áp dụng quy tắc trọng tài: ngay khi một đài thấy vị trí bit bậc cao là 0 trong địa chỉ của nó bị ghi đè bằng 1, đài đó sẽ bỏ cuộc. Ví dụ, nếu các đài 0010, 0100, 1001, và 1010 đều đang cố gắng lấy kênh, thì trong lần bit đầu tiên các đài sẽ truyền 0,0,1, và 1 tương ứng. Chúng được HOẶC THÀNH THẬP thành 1. Các đài 0010 và 0100 thấy số 1 và biết rằng một đài có số đếm cao hơn đang cạnh tranh kênh, nên họ bỏ cuộc cho vòng hiện tại. Các đài 1001 và 1010 tiếp tục.

Bit tiếp theo là 0, và cả hai trạm tiếp tục. Bit tiếp theo là 1, nên trạm 1001 bỏ cuộc. Người chiến thắng là trạm 1010 vì nó có địa chỉ cao nhất. Sau khi thắng cuộc đấu thầu, nó có thể truyền một khung hình, sau đó một chu kỳ đấu thầu khác bắt đầu. Giao thức được minh hoạ trong Hình 4-8. Nó có đặc tính là các trạm có số thứ tự cao hơn có ưu tiên cao hơn các trạm có số thứ tự thấp hơn, có thể tốt hoặc xấu, tùy thuộc vào bối cảnh.

![](images/195693bc92b2067a8003beea2ac79ecfbebed1f9fccfe8f2e9f01d0b921f3e86.jpg)

<chi tiết>
<summary>text_image</summary>

Bit thời gian
0 1 2 3
0 0 1 0 0 -- --
0 1 0 0 0 -- --
1 0 0 1 1 0 0 --
1 0 1 0 1 0 1 0
Kết quả 1 0 1 0
Trạm 0010
và 0100 thấy cái này
1 và bỏ cuộc
Trạm 1001
thấy cái này 1
và bỏ cuộc
</details>

Hình 4-8. Giao thức đếm ngược nhị phân. Một dấu gạch ngang cho biết sự im lặng.

Hiệu suất kênh của phương pháp này là

/$\mathrm{d} / (\mathrm{d} + \log_2\mathrm{N})$
/
. Tuy nhiên, nếu định dạng khung đã được chọn một cách thông minh sao cho địa chỉ của người gửi là trường đầu tiên trong khung, thậm chí những trường này cũng có thể được chọn.

/$\log_2\mathrm{N}$
/
bit không bị lãng phí và hiệu quả là

/$100\%$
/
.

Đếm ngược nhị phân là một ví dụ về một giao thức đơn giản, thanh lịch và hiệu quả đang chờ được khám phá lại. Hy vọng, nó sẽ tìm thấy một ngôi nhà mới một ngày nào đó.

# 4.2.4 Giao thức tranh chấp giới hạn

Bây giờ chúng ta đã xem xét hai chiến lược cơ bản để mua lại kênh trong một mạng lưới phát sóng: tranh chấp, như trong CSMA, và giao thức không va chạm. Mỗi chiến lược có thể được đánh giá như thế nào tốt nó làm đối với hai quan trọng

Trong các điều kiện tải nhẹ, sự tranh chấp (tức là ALOHA thuần khiết hoặc có rãnh) được ưa chuộng hơn do độ trễ thấp (vì va chạm rất hiếm).

Rõ ràng, sẽ rất tốt nếu chúng ta có thể kết hợp các tính chất tốt nhất của các giao thức không va chạm và các giao thức không va chạm, đến một giao thức mới sử dụng các giao thức ở tải thấp để cung cấp độ trễ thấp, nhưng sử dụng một kỹ thuật không va chạm ở tải cao để cung cấp hiệu quả kênh tốt. Các giao thức như vậy, mà chúng tôi sẽ gọi là các giao thức có giới hạn, thực tế tồn tại, và sẽ kết thúc nghiên cứu của chúng tôi về mạng cảm giác sóng mang.

Cho đến nay, giao thức tranh luận duy nhất mà chúng tôi đã nghiên cứu là đối xứng. Đó là, mỗi trạm cố gắng để có được kênh với một xác suất, p, với tất cả các trạm sử dụng cùng một p. Thú vị là, hiệu suất tổng thể của hệ thống đôi khi có thể được cải thiện bằng cách sử dụng một giao thức gán các xác suất khác nhau cho các trạm khác nhau.

Trước khi xem xét các giao thức bất đối xứng, chúng ta hãy xem xét nhanh hiệu suất của trường hợp đối xứng. Giả sử rằng các trạm k đang tranh giành quyền truy cập kênh. Mỗi trạm có một xác suất p truyền trong mỗi khe. Xác suất một trạm nào đó thu được kênh thành công trong một khe cho trước là xác suất mà bất kỳ một trạm nào truyền, với xác suất p, và tất cả các trạm k-1 khác trì hoãn, mỗi trạm với xác suất 1 - p. Giá trị này là một số p truyền thành công trong một khe cho trước.

/$\mathrm{kp}(1 - \mathrm{p})^{\mathrm{k} - 1}$
/
. Để tìm giá trị tối ưu của p, chúng ta lấy vi phân đối với p, đặt kết quả bằng 0 và giải tìm p. Làm như vậy, chúng ta thấy rằng giá trị tốt nhất của p là 1/k. Thay p = 1/k, chúng ta có

$$\operatorname * {P r} [ \text { success   with   optimal } p ] = \left(\frac {k - 1}{k}\right) ^ {k - 1}$$

Xác suất này được vẽ trong Hình 4-9. Với số lượng trạm nhỏ, cơ hội thành công là rất cao, nhưng ngay khi số trạm đến 5, xác suất đã giảm xuống gần với giá trị tiệm cận 1/e.

Từ Hình 4-9, khá rõ ràng là xác suất một trạm nào đó giành được kênh chỉ có thể tăng lên bằng cách giảm bớt sự cạnh tranh. Các giao thức tranh chấp hạn chế làm chính xác điều đó. Đầu tiên, chúng chia các trạm thành các nhóm (không nhất thiết phải tách rời nhau ). Chỉ các thành viên của nhóm 0 mới được phép cạnh tranh giành khe 0. Nếu một trong số họ thành công, nó sẽ giành được kênh và truyền đi khung của nó. Nếu khe nằm hoang hoặc nếu có va chạm, các thành viên của nhóm 1 sẽ cạnh tranh giành khe 1, v

![](images/bc1bd0fe1c7067eb620de5c9b4516e14ddd80eaf4804cfd0ea98eea1edac42e8.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Số trạm sẵn sàng | Xác suất thành công |
| ------------------------ | ---------------------- |
| 0 | 1.0 |
| 5 | 0,4 |
| 10 | 0,38 |
| 15 | 0,37 |
| 20 | 0,36 |
| 25 | 0,35 |
</details>

Hình 4-9. Xác suất thu được đối với kênh tranh chấp đối xứng.

Bí quyết ở đây là làm thế nào để chỉ định các trạm cho các khe cắm. Trước khi xem xét trường hợp tổng quát, chúng ta hãy xem xét một số trường hợp đặc biệt. Ở một thái cực, mỗi nhóm chỉ có một thành viên. Việc chỉ định như vậy đảm bảo rằng sẽ không bao giờ có sự va chạm vì nhiều nhất một trạm sẽ tranh giành một khe cắm nào đó. Chúng ta đã từng thấy những giao thức như vậy (ví dụ như đếm ngược nhị phân).

/$p^{2}$
/
Với một p nhỏ thì không đáng kể. Khi càng nhiều trạm được đặt vào cùng một khe, xác suất va chạm càng tăng, nhưng độ dài quét bitmap cần thiết để cho mọi người cơ hội giảm đi. Trường hợp giới hạn là một nhóm duy nhất chứa tất cả các trạm (tức là ALOHA được đặt vào khe ). Điều chúng ta cần là một cách để đặt các trạm vào các khe một cách động, với nhiều trạm trên mỗi khe khi tải thấp và ít (hoặc thậm chí chỉ một) trạm trên mỗi khe khi tải cao.

# Giao thức đi bộ trên cây thích ứng

Một cách đặc biệt đơn giản để thực hiện nhiệm vụ cần thiết là sử dụng thuật toán do Quân đội Hoa Kỳ nghĩ ra để kiểm tra giang mai ở binh sĩ trong Thế chiến II (Dorfman, 1943 ). Nói tóm lại, Quân đội đã lấy mẫu máu từ N binh sĩ. Một phần của mỗi mẫu được đổ vào một ống nghiệm duy nhất. Mẫu hỗn hợp này sau đó được kiểm tra kháng thể. Nếu không tìm thấy kháng thể, tất cả binh sĩ trong nhóm được tuyên bố khỏe mạnh. Nếu có kháng thể, hai mẫu hỗn hợp mới được chuẩn bị, một từ

Đối với phiên bản máy tính hóa của thuật toán này (Capetanakis, 1979), thuận tiện khi nghĩ các trạm như lá của cây nhị phân, như minh họa trong Hình 4-10. Trong khe tranh chấp đầu tiên sau khi truyền hình thành công, khe 0, tất cả các trạm được phép cố gắng để có được kênh. Nếu một trong số chúng làm được, thì các trạm sẽ cố gắng để có được kênh.

Nếu có va chạm, thì trong slot 1 chỉ những trạm nằm dưới nút 2 trên cây mới có thể cạnh tranh. Nếu một trong số chúng có kênh, thì khe theo khung được dành cho những trạm nằm dưới nút 3. Nếu, mặt khác, hai hoặc nhiều trạm nằm dưới nút 2 muốn truyền, sẽ có va chạm trong slot 1, trong trường hợp đó là lượt của nút 4 trong slot 2.

![](images/9fee72805f9b6cc950b7a0fa1a04d4b1e71316640aea9aa7a571d560cebc9a95.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["2"]
A --> C["3"]
B --> D["4"]
B --> E["5"]
C --> F["6"]
C --> G["7"]
D --> H["A"]
D --> I["B"]
E --> J["C"]
E --> K["D"]
F --> L["E"]
F --> M["F"]
G --> N["G"]
G --> O["H"]
O --> P["Trạm"]
```
</details>

Hình 4-10. Cây cho tám trạm.

Về bản chất, nếu một va chạm xảy ra trong khe 0, toàn bộ cây được tìm kiếm, trước hết là chiều sâu, để định vị tất cả các trạm sẵn sàng. Mỗi khe bit được liên kết với một nút cụ thể nào đó trong cây. Nếu một va chạm xảy ra, tìm kiếm tiếp tục đệ quy với con bên trái và bên phải của nút. Nếu một khe bit không hoạt động hoặc nếu chỉ một trạm truyền trong nó, tìm kiếm nút của nó có thể dừng lại vì tất cả các trạm sẵn sàng đã được định vị. (Nếu có nhiều hơn một trạm, sẽ có một va chạm.)

Khi tải trọng trên hệ thống lớn, khó có thể nỗ lực để dành khe 0 cho nút 1, vì điều đó chỉ hợp lý trong trường hợp không chắc rằng một trạm có khung để gửi. Tương tự, người ta có thể lập luận rằng nút 2 và 3 cũng nên bị bỏ qua vì lý do tương tự. Nói một cách tổng quát hơn, tìm kiếm nên bắt đầu ở mức nào trong cây? Rõ ràng, tải càng lớn, tìm kiếm sẽ càng đi xuống cây xa hơn. Chúng ta sẽ giả định rằng mỗi trạm có ước tính tốt về số trạm sẵn sàng, ví dụ như q, từ việc theo dõi lưu lượng gần đây.

Để tiếp tục, chúng ta hãy đánh số các cấp của cây từ trên xuống, với nút 1 trong Hình 4-10 ở cấp 0, nút 2 và 3 ở cấp 1, v. v. Lưu ý rằng mỗi nút ở cấp i có một phân số.

/$2^{-i}$
/
của các trạm bên dưới nó. Nếu các trạm sẵn sàng q được phân phối đồng đều, số lượng dự kiến của chúng bên dưới một nút cụ thể ở cấp độ i chỉ là

/$2^{-i}q$
/
. Một cách trực quan, chúng ta sẽ mong đợi mức tối ưu để bắt đầu tìm kiếm cây là mức mà tại đó số trạm tranh chấp trung bình trên mỗi khe là 1, nghĩa là, mức mà tại đó

/$2^{-i}q = 1$
/
. Giải phương trình này, ta tìm được

/$i = \log_2 q$
/
.

Nhiều cải tiến cho thuật toán cơ bản đã được phát hiện và được thảo luận chi tiết bởi Bertsekas và Gallager (1992).

Ví dụ, xem xét trường hợp của các trạm G và H là những trạm duy nhất muốn truyền. Tại nút 1 một va chạm sẽ xảy ra, vì vậy 2 sẽ được thử và phát hiện nhàn rỗi. Việc thăm dò nút 3 là vô ích vì nó được đảm bảo sẽ có một va chạm (chúng ta biết rằng hai hoặc nhiều trạm dưới 1 đã sẵn sàng và không có trạm nào dưới 2, vì vậy tất cả chúng phải dưới 3).

# 4.2.5 Giao thức mạng LAN không dây

Hệ thống máy tính xách tay giao tiếp bằng sóng vô tuyến có thể được xem là mạng LAN không dây như đã trình bày ở Mục 1.4.3. Mạng LAN là một ví dụ về kênh phát sóng. Nó cũng có các đặc tính khác với mạng LAN có dây, dẫn đến các giao thức MAC khác nhau. Trong phần này, chúng ta sẽ xem xét một số giao thức này. Trong Mục 4.4, chúng ta sẽ xem xét chi tiết 802.11 (WiFi).

Cấu hình phổ biến của mạng LAN không dây là một tòa nhà văn phòng với các điểm truy cập (AP) được đặt ở vị trí chiến lược xung quanh tòa nhà. Các AP được kết nối với nhau bằng đồng hoặc sợi quang và cung cấp kết nối cho các trạm liên lạc với chúng. Nếu công suất truyền tải của AP và laptop được điều chỉnh để có phạm vi hàng chục mét, các phòng gần đó sẽ trở thành một tế bào đơn lẻ và toàn bộ tòa nhà sẽ giống như hệ thống điện thoại di động mà chúng ta đã nghiên cứu trong Chap. 2, ngoại trừ việc mỗi tế bào chỉ có một kênh. Kênh này được chia sẻ bởi tất cả các trạm trong tế bào, bao gồm cả AP. Nó thường cung cấp băng thông megabit/giây hoặc thậm chí gigabit/giây. Về mặt lý thuyết, IEEE 802.11ac có thể chạy ở mức 7 Gbps, nhưng trên thực tế, nó chậm hơn nhiều.

Chúng ta đã nhận xét rằng các hệ thống không dây thường không thể phát hiện được một vụ va chạm trong khi nó đang xảy ra. Tín hiệu nhận được tại một trạm có thể nhỏ hơn, có lẽ một triệu lần mờ hơn tín hiệu đang được truyền đi. Tìm ra nó giống như tìm kiếm một gợn sóng trên đại dương. Thay vào đó, sự thừa nhận được sử dụng để phát hiện các vụ va chạm và các lỗi khác sau khi sự việc xảy ra.

Có một sự khác biệt quan trọng hơn giữa mạng LAN không dây và mạng LAN có dây. Một trạm trên mạng LAN không dây có thể không thể truyền khung hình đến hoặc nhận khung hình từ tất cả các trạm khác vì phạm vi vô tuyến hạn chế của các trạm. Trong mạng LAN có dây, khi một trạm gửi khung hình, tất cả các trạm khác đều nhận nó. Sự vắng mặt của tính chất này trong mạng LAN không dây gây ra nhiều biến chứng.

Chúng ta sẽ đơn giản hóa giả định rằng mỗi máy phát vô tuyến có một phạm vi cố định, được biểu thị bằng một vùng phủ sóng tròn, trong đó một trạm khác có thể cảm nhận và nhận được sự truyền dẫn của trạm đó. Điều quan trọng cần nhận ra là trong thực tế, các vùng phủ sóng gần như không đều đặn như vậy, vì sự lan truyền tín hiệu vô tuyến phụ thuộc vào môi trường. Những bức tường và những trở ngại khác làm suy yếu và phản xạ tín hiệu có thể khiến phạm vi khác nhau rõ rệt theo các hướng khác nhau. Nhưng một mô hình tròn đơn giản

Một cách tiếp cận ngây thơ để sử dụng mạng LAN không dây có thể là thử CSMA: chỉ lắng nghe các truyền tải khác và chỉ truyền nếu không có ai khác làm như vậy.

Giao thức này không phải là một cách tốt để nghĩ về không dây bởi vì những gì quan trọng đối với việc nhận là sự can thiệp tại người nhận, không phải tại người gửi. Để xem bản chất của vấn đề, hãy xem Hình 4-11, trong đó có bốn đài không dây được minh họa. Đối với mục đích của chúng ta, không quan trọng ai là AP và ai là laptop. Phạm vi radio sao cho A và B nằm trong phạm vi của nhau và có khả năng can thiệp lẫn nhau. C cũng có khả năng can thiệp vào cả B và D, nhưng không phải với A.

![](images/9c492105a804a43b46e5f6868cc88e5b899239477f5ba90edb012c0756f06f3f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] --> B["B"]
B <--> C["C"]
C <--> D["D"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
nốt bên phải của dải C Radio
```
</details>

(a)

![](images/93d4a2474991ef2b815d3ac1c7c920d9dfa16d1df0f9eca752cf3eec78f6e403.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["A"] <--> B["B"]
B --> C["C"]
C --> D["D"]
D -.-> C
C --> B
B --> A
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
nốt bên phải của dải A Radio
```
</details>

(b)   
Hình 4-11. Một mạng LAN không dây. (a) A và C là các đầu cuối ẩn khi truyền đến B. (b) B và C là các đầu cuối lộ ra khi truyền đến A và D.

Trước hết, hãy xem xét điều gì sẽ xảy ra khi A và C truyền đến B, như mô tả trong Hình 4-11 (a ). Nếu A gửi và sau đó C ngay lập tức cảm nhận môi trường, nó sẽ không nghe thấy A vì A nằm ngoài phạm vi của nó. Như vậy, C sẽ kết luận sai rằng nó có thể truyền đến B. Nếu C bắt đầu truyền, nó sẽ can thiệp vào B, làm hỏng khung hình khỏi A. (Ở đây chúng ta giả định rằng không có sơ đồ kiểu CDMA nào được sử dụng để cung cấp nhiều kênh,

Bây giờ chúng ta hãy xem xét một tình huống khác: B truyền đến A cùng lúc với C muốn truyền đến D, như trong Hình 4-11 (b ). Nếu C cảm nhận được môi trường, nó sẽ nghe thấy một tín hiệu truyền và kết luận sai rằng nó có thể không truyền đến D (được thể hiện dưới dạng đường đứt đoạn ). Trên thực tế, một tín hiệu truyền như vậy sẽ chỉ gây ra sự tiếp nhận kém trong vùng giữa B và C, nơi không có máy thu nào được đặt. Chúng ta muốn một giao thức MAC ngăn chặn kiểu trì hoãn này xảy ra vì nó lãng phí băng thông. Vấn đề này được gọi là vấn đề đầu cuối lộ ra.

Khó khăn là trước khi bắt đầu truyền, một đài thực sự muốn biết liệu có hoạt động vô tuyến xung quanh thiết bị thu hay không. CSMA chỉ đơn thuần nói với nó liệu có hoạt động nào gần thiết bị thu hay không bằng cách cảm nhận sóng mang. Với một dây dẫn, tất cả các tín hiệu truyền đến tất cả các đài, vì vậy sự phân biệt này không tồn tại. Tuy nhiên, chỉ một lần truyền có thể xảy ra cùng lúc ở bất cứ đâu trong hệ thống. Trong một hệ thống dựa trên sóng vô tuyến tầm ngắn, nhiều lần truyền có thể xảy ra cùng một lúc nếu tất cả chúng đều có các điểm đến khác nhau và các điểm đến này nằm ngoài phạm vi của nhau. Chúng ta muốn sự đồng bộ này xảy ra khi tế bào ngày càng lớn hơn, trong trường hợp này là khi sóng vô tuyến có thể truyền đi khắp nơi.

Tương tự như cách mọi người trong một bữa tiệc không nên chờ cho mọi người trong phòng im lặng trước khi họ nói chuyện; nhiều cuộc trò chuyện có thể diễn ra cùng một lúc trong một căn phòng lớn miễn là chúng không được hướng đến cùng một vị trí.

Một giao thức ban đầu khá có ảnh hưởng giải quyết những vấn đề này cho mạng LAN không dây là MACA (Multiple Access with Collision Avoidance-Truy cập đa điểm tránh va chạm) ( Karn, 1990; và Garcia-Luna-Aceves, 2017 ). Ý tưởng cơ bản đằng sau nó là để người gửi kích thích người nhận xuất ra một khung hình ngắn, để các trạm gần đó có thể phát hiện sự truyền tải này và tránh truyền trong thời gian của khung dữ liệu (lớn) sắp tới. Kỹ

MACA được minh hoạ trong Hình 4-12. Hãy xem A gửi một khung cho B như thế nào. A bắt đầu bằng cách gửi một khung RTS (Request To Send) cho B, như trong Hình 4-12 (a ). Khung ngắn này (30 byte) chứa chiều dài của khung dữ liệu mà cuối cùng sẽ theo sau. Sau đó B trả lời bằng một khung CTS (Clear To Send ), như trong Hình 4-12 (b ). Khung CTS chứa chiều dài dữ liệu (sao chép từ khung R

![](images/c055c69ae0fa4601f02631390f0c65f66c068952ef3e0bd36fe4815978c99797.jpg)

<chi tiết>
<summary>text_image</summary>

Phạm vi phát của A
C
A RTS B
D
E
</details>

(a)

![](images/3de74322716eff52e553cdc75f9e21b4e7960962f744a6b493bbfba9da030132.jpg)

<chi tiết>
<summary>text_image</summary>

Phạm vi phát của B
C
A CTS B
D
E
</details>

(b)   
Hình 4-12. Giao thức MACA. (a) A gửi RTS đến B. (b) B trả lời bằng CTS đến A.

Bây giờ chúng ta hãy xem các trạm nghe lén một trong hai khung hình phản ứng như thế nào. Bất kỳ trạm nghe RTS rõ ràng là gần A và phải giữ im lặng đủ lâu để CTS được truyền trở lại A mà không xung đột. Bất kỳ trạm nghe CTS rõ ràng là gần B và phải giữ im lặng trong quá trình truyền dữ liệu sắp tới, có độ dài có thể nói bằng cách kiểm tra khung CTS.

Trong Hình 4-12, C nằm trong phạm vi của A nhưng không nằm trong phạm vi của B. Do đó, nó nghe RTS từ A nhưng không nghe CTS từ B. Miễn là nó không can thiệp vào CTS, nó được tự do truyền trong khi khung dữ liệu đang được gửi. Ngược lại, D nằm trong phạm vi của B nhưng không phải A. Nó không nghe RTS nhưng nghe CTS. Nghe CTS mách bảo nó rằng nó đang ở gần một trạm sắp nhận một khung, vì vậy nó từ chối gửi bất cứ điều gì cho đến

Mặc dù có những biện pháp phòng ngừa này, va chạm vẫn có thể xảy ra.Ví dụ, B và C có thể gửi cả hai khung RTS đến A cùng một lúc.Những cái này sẽ va chạm và bị mất.Trong trường hợp va chạm, một máy phát không thành công (tức là, một máy không nghe thấy CTS trong khoảng thời gian dự kiến) chờ đợi một khoảng thời gian ngẫu nhiên và cố gắng lại sau đó.

# 4.3 ETHERNET

Bây giờ chúng ta đã thảo luận xong về các giao thức phân bổ kênh trong phần tóm tắt, vì vậy đã đến lúc xem các nguyên tắc này áp dụng như thế nào vào các hệ thống thực tế. Nhiều thiết kế mạng cá nhân, địa phương và khu vực đô thị đã được tiêu chuẩn hóa dưới tên IEEE 802. Một số thiết kế đã tồn tại nhưng nhiều thiết kế khác thì không, như chúng ta đã thấy trong Hình 1-38. Một số người tin vào sự đầu thai nghĩ rằng Charles Darwin đã trở lại với tư cách là thành viên của Hiệp hội Tiêu chuẩn I

Chúng ta sẽ bắt đầu nghiên cứu các hệ thống thực sự với Ethernet, có lẽ là loại mạng máy tính phổ biến nhất trên thế giới. Có hai loại Ethernet tồn tại: Ethernet cổ điển, giải quyết vấn đề truy cập đa điểm bằng các kỹ thuật chúng ta đã nghiên cứu trong chương này; và Ethernet chuyển mạch, trong đó các thiết bị gọi là thiết bị chuyển mạch được dùng để kết nối các máy tính khác nhau. Điều quan trọng cần lưu ý là, dù cả hai đều được gọi là Ethernet, nhưng chúng khá khác nhau. Ethernet cổ điển là dạng ban đầu và chạy ở tốc độ từ 3 đến 10 Mbps. Ethernet chuyển mạch là cái mà Ethernet đã trở thành và chạy ở tốc độ 100,1000,10.000,40.000, hay 100.000 Mbps, dưới các dạng gọi là Ethernet nhanh, gigabit Ethernet, 10-gigabit Ethernet, 40-gigabit Ethernet, hay 100-gigabit Ethernet. Trên thực tế, ngày nay chỉ có Ethernet chuyển mạch được dùng.

Chúng ta sẽ thảo luận về các dạng lịch sử này của Ethernet theo thứ tự thời gian, cho thấy chúng phát triển như thế nào. Vì Ethernet và IEEE 802.3 giống hệt nhau ngoại trừ một khác biệt nhỏ (mà chúng ta sẽ thảo luận ngắn) nên nhiều người dùng các thuật ngữ "Ethernet" và "IEEE 802.3" thay thế cho nhau. Chúng ta cũng sẽ làm như thế. Để biết thêm thông tin về Ethernet, xem Spurgeon và Zimmerman (2014).

# 4.3.1 Lớp vật lý Ethernet cổ điển

Câu chuyện về Ethernet bắt đầu cùng thời điểm với câu chuyện về ALOHA, khi một sinh viên tên Bob Metcalfe lấy bằng cử nhân tại M.I.T.và sau đó chuyển lên bờ sông để lấy bằng tiến sĩ tại Harvard. Trong thời gian học tại đó, anh được tiếp xúc với công trình của Abramson về ALOHA. Anh trở nên quan tâm đến nó đến mức sau khi tốt nghiệp Harvard, anh quyết định dành cả mùa hè ở Hawaii để làm việc với Abramson trước khi bắt đầu làm việc tại Xerox PARC (Trung tâm Nghiên cứu Palo Alto ). Khi anh đến được đó, anh đã có một cuộc trò chuyện rất thú vị với Abramson.

PARC, ông thấy rằng các nhà nghiên cứu ở đó đã thiết kế và xây dựng cái mà sau này được gọi là máy tính cá nhân. Nhưng những chiếc máy này đã bị cô lập. Sử dụng kiến thức về công việc của Abramson, ông cùng với đồng nghiệp David Boggs đã thiết kế và triển khai mạng cục bộ địa phương đầu tiên (Metcalfe và Boggs, 1976).

Họ gọi hệ thống Ethernet là ête sáng chói, qua đó bức xạ điện từ từng được cho là truyền đi. (Khi nhà vật lý người Anh thế kỷ 19 James Clerk Maxwell phát hiện ra rằng bức xạ điện từ có thể được mô tả bằng phương trình sóng, các nhà khoa học cho rằng không gian phải được lấp đầy bởi một môi trường siêu thanh nào đó trong đó bức xạ truyền đi. Chỉ sau thí nghiệm Michelson-Morley nổi tiếng năm 1887 các nhà vật lý mới phát hiện ra rằng bức xạ điện từ có thể truyền đi trong chân không.)

Xerox Ethernet thành công đến nỗi năm 1978 DEC, Intel và Xerox đã xây dựng một tiêu chuẩn cho Ethernet 10-Mbps, gọi là tiêu chuẩn DIX. Chỉ với một thay đổi nhỏ, tiêu chuẩn DIX đã trở thành tiêu chuẩn IEEE 802.3 năm 1983. Thật không may cho Xerox, họ đã có một lịch sử sáng chế ra những phát minh có ảnh hưởng sâu rộng (như máy tính cá nhân) nhưng không thương mại hóa được chúng, một câu chuyện được kể trong cuốn Fumbling the Future (Smith and Alexander, 1988 ). Khi Xerox không tỏ ra hứng thú với việc làm gì khác ngoài việc giúp chuẩn hóa Ethernet, Metcalfe đã thành lập công ty riêng của mình, 3Com, để bán thẻ Ethernet cho PC. Công ty đã bán được hàng triệu thẻ như vậy.

Ethernet cổ điển chạy vòng quanh tòa nhà như một sợi cáp dài duy nhất để gắn tất cả các máy tính vào đó. Kiến trúc này được minh họa trong Hình 4-13. Kiểu đầu tiên, thường được gọi là Ethernet dày, trông giống như một ống nước màu vàng, với các dấu cách nhau 2,5 mét để chỉ nơi gắn máy tính. (Tiêu chuẩn 802.3 không thực sự yêu cầu cáp phải màu vàng, nhưng nó gợi ý như vậy ). Nó được kế thừa bởi Ethernet mỏng, có thể uốn cong dễ dàng hơn và kết nối bằng các đầu nối BNC theo tiêu chuẩn công nghiệp. Ethernet mỏng rẻ hơn nhiều và dễ lắp đặt hơn, nhưng nó chỉ có thể chạy được 185 mét trên một đoạn (thay vì 500 mét với Ethernet dày), mỗi đoạn chỉ có thể xử lý 30 máy (thay vì 100).

![](images/b1a2d7fd8c466fe0c618ae312955bb368d140452b0ad39f599be581ccfa7b063.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Màn hình máy tính"] --> B["Bộ thu phát"]
B --> C["Cáp giao diện"]
C --> D["Màn hình máy tính"]
D --> E["Bộ thu phát"]
E --> F["Cáp giao diện"]
F --> G["Màn hình máy tính"]
G --> H["Bộ thu phát"]
H --> I["Cáp giao diện"]
I --> J["Màn hình máy tính"]
J --> K["Bộ thu phát"]
K --> L["Cáp giao diện"]
L --> M["Màn hình máy tính"]
M --> N["Bộ thu phát"]
N --> O["Cáp giao diện"]
O --> P["Màn hình máy tính"]
P --> Q["Bộ thu phát"]
Q --> R["Cáp giao diện"]
R --> S["Màn hình máy tính"]
S --> T["Bộ thu phát"]
T --> U["Cáp giao diện"]
U --> V["Màn hình máy tính"]
V --> W["Bộ thu phát"]
W --> X["Cáp giao diện"]
```
</details>

Hình 4-13. Kiến trúc của Ethernet cổ điển.

Mỗi phiên bản Ethernet có một chiều dài cáp tối đa trên mỗi segment (tức là chiều dài chưa được thay đổi) mà tín hiệu sẽ truyền qua đó.Để cho phép các mạng lớn hơn, Ethernet sẽ có chiều dài cáp tối đa trên mỗi segment.

Nhiều cáp có thể được kết nối bằng bộ lặp.Một bộ lặp là một thiết bị lớp vật lý nhận, khuếch đại (tức là tái tạo) và truyền lại tín hiệu theo cả hai hướng.Theo phần mềm, một loạt các đoạn cáp được kết nối bằng bộ lặp không khác gì một cáp duy nhất (ngoại trừ một lượng nhỏ độ trễ do bộ lặp tạo ra).

Trên mỗi dây cáp này, thông tin được gửi đi bằng mã hóa Manchester mà chúng ta đã nghiên cứu ở Mục 2.4.3. Một Ethernet có thể chứa nhiều đoạn cáp và nhiều bộ lặp, nhưng không có hai bộ thu phát nào có thể cách nhau hơn 2,5 km và không có đường đi giữa hai bộ thu phát nào có thể đi qua nhiều hơn bốn bộ lặp. Lý do cho hạn chế này là giao thức MAC, mà chúng ta sẽ xem xét tiếp theo, sẽ hoạt động chính xác.

# 4.3.2 Giao thức lớp con MAC Ethernet cổ điển

Định dạng dùng để gởi khung được hiển thị trong Hình 4-14. Đầu tiên là một Preamble gồm 8 byte, mỗi byte chứa mẫu bit 10101010 (ngoại trừ byte cuối cùng, trong đó 2 bit cuối được đặt thành 11). byte cuối này được gọi là dấu phân cách bắt đầu khung cho 802.3. Mã hóa Manchester của mẫu này tạo ra sóng vuông 10MHz cho 802.3.

/$6.4\mu \mathrm{sec}$
/
để cho phép đồng hồ của người nhận đồng bộ hóa với người gửi. 2 bit cuối cùng cho người nhận biết rằng phần còn lại của khung sắp bắt đầu.

![](images/176adf93295613e9ceaade541d0b5d416503dcefb092ed13b1ec057fff53245a.jpg)

<chi tiết>
<summary>text_image</summary>

Byte 8 6 6 2 0-1500 0-46 4
(a) Lời mở đầu Địa chỉ đích Địa chỉ nguồn Kiểu Bảng dữ liệu Kiểm tra-
tổng
(b) Mở đầu S ĐỊA ĐIỂM ĐỊA ĐIỂM ĐỊA ĐIỂM NGUỒN GỐC Chiều dài Đệm dữ liệu Kiểm tra-
tổng
</details>

Hình 4-14. Frame formats. (a) Ethernet (DIX). (b) IEEE 802.3.

Tiếp theo là hai địa chỉ, một cho đích và một cho nguồn. Mỗi địa chỉ dài 6 byte. Bit đầu tiên được truyền đi của địa chỉ đích là 0 cho địa chỉ thường và 1 cho địa chỉ nhóm. Địa chỉ nhóm cho phép nhiều trạm nghe một địa chỉ riêng lẻ. Khi một khung được gửi đến một địa chỉ nhóm, mọi trạm trong nhóm nhận nó. Việc gửi đến một nhóm trạm được gọi là đa luồng. Địa chỉ đặc biệt gồm mọi 1 bit được dành riêng cho phát sóng. Một khung chứa mọi 1s trong trường đích được mọi trạm trên mạng chấp nhận. Đa luồng có tính chọn lọc hơn, nhưng nó cần đến quản lý nhóm để xác định trạm nào trong nhóm. Ngược lại, phát sóng không phân biệt trạm nào, nên nó không cần quản lý nhóm.

Một tính năng thú vị của địa chỉ nguồn trạm là chúng duy nhất toàn cục, được IEEE gán tập trung để đảm bảo không có hai trạm ở bất cứ đâu trên thế giới có cùng địa chỉ. Ý tưởng là bất kỳ trạm nào cũng có thể gán địa chỉ duy nhất cho trạm khác chỉ bằng cách cho số 48-bit thích hợp. Để làm điều này, 3 byte đầu tiên của trường địa chỉ được dùng cho một OUI (Định danh duy nhất về tổ chức ). Giá trị cho trường này được IEEE gán và chỉ ra nhà sản xuất. Các nhà sản xuất được gán khối địa chỉ nguồn của trạm.

/$2^{24}$
/
địa chỉ. Nhà sản xuất gán 3 byte cuối cùng của địa chỉ và lập trình địa chỉ hoàn chỉnh vào NIC trước khi nó được bán.

Tiếp theo là trường Kiểu hay Chiều dài, tùy thuộc vào frame là Ethernet hay IEEE 802.3. Ethernet dùng trường Kiểu để ra lệnh cho bộ nhận phải làm gì với frame. Nhiều giao thức nhiều lớp mạng có thể được dùng cùng lúc trên cùng một máy, nên khi một frame Ethernet đến, hệ điều hành phải biết phải đưa frame cho cái nào. Trường Kiểu chỉ định tiến trình nào sẽ đưa frame đến. Ví dụ, một mã kiểu 0x0800 có nghĩa là dữ liệu chứa một gói tin IPv4.

IEEE 802.3, với sự thông thái của mình, đã quyết định rằng trường này sẽ mang chiều dài của frame, vì chiều dài Ethernet được xác định bằng cách nhìn vào bên trong dữ liệu-một sự vi phạm về phân lớp nếu có. Tất nhiên, điều này có nghĩa là không có cách nào để thiết bị nhận tìm ra phải làm gì với một frame đang đến. Vấn đề này được giải quyết bằng cách thêm một tiêu đề khác cho giao thức điều khiển liên kết lôgic bên trong dữ liệu, mà chúng ta sẽ xem xét sau. Nó sử dụng 8 byte để truyền tải 2 byte thông tin kiểu giao thức.

Không may là đến khi 802.3 được xuất bản, có quá nhiều phần cứng và phần mềm cho DIX Ethernet đã được sử dụng đến nỗi ít nhà sản xuất và người dùng nhiệt tình với việc đóng gói lại các trường Type và Length. Năm 1997, IEEE đã từ bỏ và nói rằng cả hai cách đều ổn. May thay, tất cả các trường Type được sử dụng trước năm 1997 đều có giá trị lớn hơn 1500, khi đó đã được thiết lập tốt để làm kích thước dữ liệu tối đa. Giờ đây quy tắc là bất cứ số nào nhỏ hơn hoặc bằng 0x600 (1536) đều có thể được hiểu là Chiều dài, và bất cứ số nào lớn hơn 0x600 đều có thể được hiểu là Type. Giờ đây IEEE có thể duy trì rằng mọi người đều đang dùng chuẩn của nó và mọi người khác có thể tiếp tục làm những gì họ đã làm (không bận tâm đến giao thức điều khiển liên kết logic) mà không cảm thấy tội lỗi về nó. Đây là điều xảy ra khi chính trị (công nghiệp) gặp phải công nghệ.

Tiếp đến là dữ liệu, lên đến 1500 byte. Giới hạn này được chọn hơi tùy tiện vào thời điểm tiêu chuẩn Ethernet bị ném đá, chủ yếu dựa trên thực tế là một bộ thu phát cần đủ RAM để chứa toàn bộ một frame và RAM thì đắt đỏ vào năm 1978. Một giới hạn trên lớn hơn có nghĩa là nhiều RAM hơn, và do đó một bộ thu phát đắt đỏ hơn.

Ngoài độ dài khung tối đa, còn có độ dài khung tối thiểu. Trong khi trường dữ liệu 0 byte đôi khi hữu ích, nó gây ra vấn đề. Khi bộ thu phát phát hiện sự va chạm, nó cắt ngắn khung hiện tại, nghĩa là các bit và mảnh khung lạc lõng luôn xuất hiện trên dây cáp. Để dễ phân biệt các frame hợp lệ với rác, Ethernet đòi hỏi frame hợp lệ phải được đặt trong một khoảng thời gian nhất định.

các khung phải có chiều dài ít nhất 64 byte, từ địa chỉ đích đến tổng kiểm tra, bao gồm cả hai. Nếu phần dữ liệu của một khung nhỏ hơn 46 byte, trường Pad được dùng để điền vào khung đến kích cỡ tối thiểu.

Một lý do khác (và quan trọng hơn) để có một khung có độ dài tối thiểu là ngăn không cho một trạm truyền một khung ngắn trước khi bit đầu tiên đến đầu xa của dây cáp, nơi nó có thể va chạm với một khung khác. Vấn đề này được minh hoạ trong Hình 4-15. Tại thời điểm 0, trạm A, ở một đầu của mạng, gửi đi một khung. Chúng ta gọi thời gian lan truyền cho khung này đến đầu kia là 1000 giây.

/$\tau$
/
Ngay trước khi khung hình đi đến đầu kia (tức là, tại thời điểm đó), bạn có thể đặt một khung hình ở giữa khung hình.

/$\tau - \varepsilon$
/
Khi B phát hiện nó nhận được nhiều điện hơn lượng nó phát ra, nó biết rằng có một vụ va chạm đã xảy ra, vì vậy nó ngừng truyền và tạo ra một tiếng ồn 48-bit để cảnh báo tất cả các trạm khác. Nói cách khác, nó chặn ê-te để đảm bảo người gửi không bỏ lỡ vụ va chạm. Vào khoảng thời gian đó, B phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín hiệu từ một trạm khác, và nó phát tín

/$2\tau$
/
Sau đó, người gửi sẽ thấy tiếng ồn phát ra và cũng sẽ ngắt kết nối. Sau đó, người gửi sẽ đợi một thời gian ngẫu nhiên trước khi thử lại.

![](images/04cbe4d8f2575c258fd3534e9e395bddac90eaa01ef61d21db72fe5b0e42fcbb.jpg)

<chi tiết>
<summary>text_image</summary>

Gói bắt đầu
tại thời điểm 0
A
B
(a)
</details>

![](images/be63a92462d3e95b891bb8969a3d8fd6fb44959d16cfc43c1b932400928325e2.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Gói gần như
tại B tại τ - ε
(b)
</details>

![](images/1e7c248227f1b0e460e497c818d4f9590f5838f03f198e3b540a54876f3dfe21.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

A
(b)
Va chạm ở
thời gian τ
B
</details>

![](images/7e9963030333392d542d2f304dcc84d8bbba83c19a5891881dc1eb1d63836807.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Tiếng ồn bùng nổ
trở lại A ở 2τ
(d)
</details>

Hình 4-15. Việc phát hiện va chạm có thể mất nhiều thời gian

/$2\tau$
/
.

Nếu một trạm cố gắng truyền một khung hình rất ngắn, có thể hiểu rằng một vụ va chạm sẽ xảy ra, nhưng việc truyền tải sẽ hoàn thành trước khi vụ nổ tiếng ồn trở lại trạm tại

/$2\tau$
/
. Người gửi sẽ kết luận không chính xác rằng frame đã được gửi thành công. Để ngăn tình trạng này xảy ra, mọi frame phải nhận nhiều hơn

/$2\tau$
/
để gửi để việc truyền vẫn diễn ra khi vụ nổ tiếng ồn trở lại người gửi.Đối với một mạng LAN 10-Mbps với chiều dài tối đa 2500 mét và bốn bộ lặp (từ đặc tả 802.3), thời gian khứ hồi (bao gồm cả thời gian truyền qua bốn bộ lặp) đã được xác định là gần như

/$50 \mu sec$
/
Trong trường hợp xấu nhất. Vì vậy, khung hình ngắn nhất được phép phải mất ít nhất khoảng thời gian này để truyền tải. Ở 10 Mbps, một bit mất 100 nsec, vì vậy 500 bit là khung hình nhỏ nhất được đảm bảo hoạt động. Để thêm một số biên an toàn, con số này được làm tròn lên 512 bit hoặc 64 byte.

Trường cuối cùng là Checksum. Nó là một CRC 32-bit thuộc loại chúng ta đã nghiên cứu ở Mục 3.2. Thực tế, nó được xác định chính xác bởi đa thức sinh mà chúng ta đưa ra ở đó,

đã bật lên cho PPP, ADSL, và các liên kết khác. CRC này là một mã phát hiện lỗi được dùng để xác định xem các bit của frame đã được nhận đúng chưa. Nó chỉ phát hiện lỗi, và khung sẽ bị bỏ nếu một lỗi được phát hiện.

# CSMA/CD với Backoff lũy thừa nhị phân

Ethernet cổ điển sử dụng thuật toán CSMA/CD 1-liên tục mà chúng ta đã nghiên cứu ở Mục 4.2. Mô tả này chỉ có nghĩa là các trạm cảm nhận môi trường khi chúng có một frame để gửi và gửi frame ngay khi môi trường trở nên nhàn rỗi. Chúng theo dõi kênh cho các va chạm khi gửi. Nếu có va chạm, chúng hủy bỏ việc truyền bằng tín hiệu kẹt ngắn và truyền lại sau một khoảng thời gian ngẫu nhiên.

Bây giờ chúng ta hãy xem khoảng thời gian ngẫu nhiên được xác định như thế nào khi xảy ra va chạm, vì đây là một phương pháp mới. Mô hình này vẫn là mô hình của Hình 4-5. Sau một va chạm, thời gian được chia thành các khe rời rạc có chiều dài bằng thời gian truyền vòng trong trường hợp xấu nhất trên ether.

/$(2\tau)$
/
. Để chứa đường dẫn dài nhất cho phép bởi Ethernet, thời gian khe cắm đã được đặt thành 512 bit lần, hay 51.2

/$\mu$
/
giây.

Sau va chạm đầu tiên, mỗi trạm chờ ngẫu nhiên 0 hoặc 1 lần trước khi thử lại.Nếu hai trạm va chạm và mỗi trạm chọn cùng một số ngẫu nhiên, chúng sẽ va chạm lại.Sau va chạm thứ hai, mỗi trạm chọn ngẫu nhiên 0, 1, 2 hoặc 3 và chờ số lần của các khe.Nếu xảy ra va chạm thứ ba (xác suất xảy ra là 0,25), lần tiếp theo số lượng khe chờ được chọn ngẫu nhiên từ khoảng 0 đến 3.

/$2^{3} - 1$
/
.

Nói chung, sau khi i va chạm, một số ngẫu nhiên giữa 0 và

/$2^{i}-1$
/
Sau 16 lần va chạm, bộ điều khiển sẽ dừng lại và báo cáo lỗi về máy tính. Khả năng phục hồi tiếp tục được nâng lên các lớp cao hơn.

Thuật toán này, được gọi là " đảo ngược hàm mũ nhị phân ", được chọn để thích ứng một cách động với số trạm cố gắng gửi. Nếu khoảng ngẫu nhiên hóa cho tất cả các va chạm là 1023, cơ hội hai trạm va chạm lần thứ hai sẽ không đáng kể, nhưng thời gian chờ trung bình sau một va chạm sẽ là hàng trăm lần, tạo ra sự chậm trễ đáng kể. Mặt khác, nếu mỗi trạm luôn bị chậm cho 0 hoặc 1 slot, thì nếu 100 trạm cố gắng gửi cùng một lúc, chúng sẽ va chạm liên tục cho đến khi 99 trạm chọn 1 và trạm còn lại chọn 0. Điều này có thể mất nhiều năm. Bằng cách tăng khoảng ngẫu nhiên hóa theo hàm mũ khi có nhiều va chạm liên tiếp xảy ra, thuật toán đảm bảo độ trễ thấp khi chỉ có vài trạm va chạm, nhưng cũng đảm bảo rằng các va chạm được giải quyết trong một khoảng thời gian hợp lý khi có nhiều trạm va chạm. Cắt ngắn khoảng đảo ngược ở 1023 giúp giới hạn không tăng quá lớn.

Nếu không có va chạm, người gửi giả định rằng khung có lẽ đã được gởi thành công. Tức là, cả CSMA/CD lẫn Ethernet đều không cung cấp sự xác nhận. Lựa chọn này thích hợp với kênh có dây và cáp quang có tỷ lệ lỗi thấp. Bất cứ lỗi nào xảy ra thì CRC phải phát hiện.

và được phục hồi bởi các lớp cao hơn. Đối với các kênh không dây có nhiều lỗi hơn, chúng ta sẽ thấy rằng các xác nhận được sử dụng.

# 4.3.3 Hiệu suất Ethernet

Bây giờ chúng ta hãy xem xét ngắn gọn hiệu suất của Ethernet cổ điển trong các điều kiện tải nặng và không đổi, tức là với k trạm luôn sẵn sàng truyền đi. Một phân tích chặt chẽ thuật toán ngắt mũ nhị phân là rất phức tạp. Thay vì thế, chúng ta sẽ theo Metcalfe và Boggs (1976) và giả định một xác suất truyền lại không đổi trong mỗi khe. Nếu mỗi trạm truyền đi trong một khe tranh chấp với xác suất p, thì xác suất A mà một trạm nào đó thu được kênh trong khe đó là 100%.

$$\mathrm{A} = \mathrm{kp} (1 - \mathrm{p}) ^ {\mathrm{k} - 1}$$

A đạt giá trị lớn nhất khi

/$p = 1 / k$
/
, với

/$A \to 1 / e$
/
như

/$k \to \infty$
/
. Xác suất khoảng tranh chấp có các khe j chính xác trong đó là

/$A(1 - A)^{j-1}$
/
, vì vậy số lượng khe trung bình trên mỗi tranh chấp được cho bởi

$$\sum_ {j = 0} ^ {\infty} j A (1 - A) ^ {j - 1} = \frac {1}{A}$$

Vì mỗi vị trí có thời lượng

/$2\tau$
/
, khoảng tranh chấp trung bình, w, là

/$2\tau/A$
/
. Giả sử p tối ưu, số lượng trung bình các khe cắm tranh chấp không bao giờ nhiều hơn e, vì vậy w nhiều nhất

/$2\tau e \approx 5.4\tau$
/
.

Nếu khung trung bình mất P giây để truyền, khi nhiều trạm có khung để gửi,

$$\text { Channel   efficiency } = \frac {\mathrm{P}}{\mathrm{P} + 2 \tau / \mathrm{A}} \tag {4-2}$$

Ở đây, ta thấy khoảng cách cáp cực đại giữa hai trạm bất kỳ có trong các số liệu hiệu suất. Cáp càng dài, khoảng tranh chấp càng dài, đó là lý do tại sao tiêu chuẩn Ethernet chỉ định độ dài cáp cực đại.

Sẽ có ích nếu xây dựng phương trình (4-2) dưới dạng chiều dài khung, F, băng thông mạng, B, chiều dài cáp, L, và tốc độ truyền tín hiệu, c, cho trường hợp tối ưu của các khe tranh chấp e trên mỗi khung. Với P = F/B, phương trình (4-2) trở thành

$$\text { Channel   efficiency } = \frac {1}{1 + 2 \mathrm{BLe} / \mathrm{cF}} \tag {4-3}$$

Khi số hạng thứ hai trong mẫu số lớn, hiệu suất mạng sẽ thấp. Cụ thể hơn, tăng băng thông mạng hay khoảng cách (sản phẩm BL) sẽ làm giảm hiệu suất cho một kích thước khung đã cho. Không may là nhiều nghiên cứu về phần cứng mạng lại nhắm chính xác đến việc tăng sản phẩm này. Người ta muốn băng thông cao trên những khoảng cách xa (ví dụ như các MAN quang sợi), nhưng Ethernet cổ điển được triển khai theo cách này không phải là hệ thống tốt nhất cho những ứng dụng này. Chúng ta sẽ thấy những cách khác để triển khai Ethernet trong phần tiếp theo.

Trong Hình 4-16, hiệu quả kênh được vẽ so với số lượng trạm sẵn sàng cho

/$2\tau = 51.2 \mu \mathrm{sec}$
/
và tốc độ dữ liệu 10 Mbps, dùng phương trình (4-3 ). Với thời gian slot 64 byte, không có gì ngạc nhiên khi các khung 64 byte không hiệu quả. Mặt khác, với các khung 1024 byte và giá trị tiệm cận của các khe 64 byte e trên mỗi khoảng tranh chấp, thời gian tranh chấp dài 174 byte và hiệu quả là 1024 byte.

/$85\%$
/
. Kết quả này tốt hơn nhiều so với

/$37\%$
/
hiệu quả của ALOHA có rãnh.

![](images/34cf5bf719841f73c7d881659e182ae55c8cb6ad073849e82e4c344e39718c65.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Số trạm cố gửi | khung 64 byte | khung 128 byte | khung 256 byte | khung 512 byte | khung 1024 byte |
| ---------------------------------- | -------------- | --------------- | --------------- | --------------- | ---------------- |
| 1                                  | 0.5            | 0.6             | 0.7             | 0.8             | 0.9              |
| 2                                  | 0.3            | 0.4             | 0.5             | 0.6             | 0.8              |
| 4                                  | 0.25           | 0.35            | 0.4             | 0.5             | 0.75             |
| 8                                  | 0.2            | 0.3             | 0.35            | 0.45            | 0.7              |
| 16                                 | 0.2            | 0.3             | 0.35            | 0.45            | 0.7              |
| 256                                | 0.2            | 0.3             | 0.35            | 0.45            | 0.7              |
</details>

Hình 4-16. Hiệu quả của Ethernet ở 10 Mbps với 512-bit thời gian khe cắm.

Có lẽ cũng nên nói rằng đã có một lượng lớn các phân tích hiệu suất lý thuyết về Ethernet (và các mạng khác). Hầu hết các kết quả nên được lấy bằng một hạt muối (hay tốt hơn là một tấn metric) vì hai lý do. Thứ nhất, gần như mọi công trình lý thuyết đều giả định lưu lượng Poisson. Khi các nhà nghiên cứu bắt đầu xem xét dữ liệu thực, họ phát hiện ra rằng lưu lượng mạng hiếm khi là Poisson. Thay vào đó, nó tự đồng dạng hoặc bùng nổ trong một phạm vi thang thời gian (Paxson và Floyd, 1995; và Fontugne et al. , 2017 ). Điều này có nghĩa là lấy trung bình trong những khoảng thời gian dài không làm cho lưu lượng được thông suốt. Cũng như sử dụng các mô hình đáng ngờ, nhiều phân tích tập trung vào các trường hợp hiệu suất " thú vị " của tải cao bất thường. Boggs et al. (1988) bằng cách thử nghiệm đã chứng tỏ rằng Ethernet hoạt động tốt trong thực tế, ngay cả ở tải cao vừa phải.

# 4.3.4 Chuyển mạch Ethernet

Ethernet sớm bắt đầu phát triển từ kiến trúc cáp đơn dài như Ethernet cổ điển. Các vấn đề liên quan đến việc tìm các điểm ngắt hay các kết nối lỏng lẻo đã dẫn nó đến một kiểu mẫu dây khác, trong đó mỗi trạm có một cáp chuyên dụng chạy tới một trung tâm. Một trung tâm chỉ đơn giản kết nối tất cả các trạm khác nhau với nhau, và Ethernet là một kiến trúc dây đơn dài.

Các dây nối với nhau bằng điện, như thể chúng được hàn với nhau. Cấu hình này được thể hiện trong Hình 4-17 (a).

![](images/ce39976cb36d8b540204d2dd8ff779cd929d8b1c71bfd25d5e93136838fabbe4.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Cổng"] --> B["Dòng"]
A --> C["Dòng"]
A --> D["Dòng"]
A --> E["Dòng"]
A --> F["Dòng"]
A --> G["Dòng"]
H["Hub"] --> I["Line"]
H --> J["Dòng"]
H --> K["Dòng"]
H --> L["Dòng"]
H --> M["Dòng"]
```
</details>

(a)

![](images/a5dd3f09dd0b326c7190319f36f6f3f267aabc82b14a392037931ed7cdd00b68.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Cổng"] --> B["Lưới"]
C["Dòng"] --> B
D["Chuyển"] --> B
B --> E["Lưới"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu D điền:#f9f,đột quỵ:#333
kiểu E điền:#ccf,đột quỵ:#333
```
</details>

(b)   
Hình 4-17. (a) Trung tâm. (b) Chuyển đổi.

Dây nối là các cặp xoắn của các công ty điện thoại, vì hầu hết các tòa nhà văn phòng đều đã được nối theo cách này và thông thường có rất nhiều bộ dự phòng. Việc tái sử dụng này là một thắng lợi, nhưng nó đã giảm lượng cáp tối đa chạy từ trung tâm xuống còn 100 mét (200 mét nếu dùng các cặp xoắn loại 5 chất lượng cao ). Việc thêm hoặc tháo một trạm đơn giản hơn trong cấu hình này, và có thể dễ dàng phát hiện sự cố cáp. Với lợi thế là có thể sử dụng dây nối sẵn có và dễ bảo trì, các trung tâm cặp xoắn nhanh chóng trở thành dạng Ethernet chủ đạo.

Tuy nhiên, các hub không tăng dung lượng vì chúng tương đương một cách logic với cáp đơn dài của Ethernet cổ điển. Khi càng nhiều trạm được thêm vào, mỗi trạm sẽ có một phần dung lượng cố định giảm đi. Cuối cùng, mạng LAN sẽ bão hòa. Một cách để thoát ra là đi đến tốc độ cao hơn, chẳng hạn, từ 10 Mbps đến 100 Mbps, 1 Gbps, hay thậm chí tốc độ cao hơn. Nhưng với sự phát triển của đa phương tiện và các máy chủ mạnh mẽ, ngay cả Ethernet 1-Gbps cũng có thể bị bão hòa.

May mắn thay, có một cách khác để giải quyết vấn đề tải tăng: Ethernet đã được chuyển mạch. Điểm mấu chốt của hệ thống này là một công tắc chứa một mặt sau tốc độ cao kết nối tất cả các cổng, như hình 4-17 (b ). Nhìn từ bên ngoài, công tắc trông giống như một cái trục. Chúng đều là những hộp, thường có 4 đến 48 cổng, mỗi cổng có một đầu nối RJ-45 tiêu chuẩn cho một cáp xoắn đôi. Mỗi cáp kết nối công tắc hoặc trục với một máy tính duy nhất, như hình 4-18. Công tắc cũng có những ưu điểm tương tự như trục. Rất dễ để thêm hoặc tháo một trạm mới bằng cách cắm hoặc rút dây, và rất dễ để tìm ra hầu hết các lỗi do cáp hoặc cổng bị bong thường chỉ ảnh hưởng đến một trạm. Vẫn còn một bộ phận chia sẻ có thể bị hỏng-chính công tắc-nhưng nếu tất cả các trạm mất kết nối thì những người làm công nghệ thông tin biết phải làm gì để khắc phục vấn đề: thay thế toàn bộ công tắc.

Tuy nhiên, bên trong công tắc, có cái gì đó rất khác đang xảy ra. Công tắc chỉ xuất khung ra các cổng mà các khung đó được dành riêng cho. Khi cổng chuyển mạch nhận một khung Ethernet từ một trạm, công tắc kiểm tra địa chỉ Ethernet để xem khung được dành riêng cho cổng nào. Bước này yêu cầu

![](images/c7ce2ec7f5f3a889a64f64808909852d92eb9845b318a841b8272a3bb19b9828.jpg)

<chi tiết>
<summary>text_image</summary>

Chuyển đổi
Chuyển cổng
Hub
Đôi xoắn
</details>

Hình 4-18. Một bộ chuyển mạch Ethernet.

Trong phần 4.8, chúng ta sẽ đề cập đến trường hợp chung của các công tắc được kết nối với các công tắc khác. Lúc này, giả sử công tắc biết cổng đích của khung hình. Công tắc sẽ chuyển tiếp khung hình qua mặt sau tốc độ cao đến cổng đích. Mặt sau thường chạy ở nhiều Gbps, sử dụng một giao thức độc quyền không cần phải được chuẩn hóa vì nó hoàn toàn ẩn bên trong công tắc. Cổng đích sau đó truyền khung hình trên dây để nó đến được trạm mong muốn. Không một cổng nào khác biết khung hình tồn tại.

Điều gì xảy ra nếu nhiều hơn một trạm hay cổng muốn gửi một khung hình cùng lúc? Một lần nữa, các bộ chuyển mạch khác với các trung tâm. Trong một trung tâm, mọi trạm đều ở cùng miền va chạm. Chúng phải dùng thuật toán CSMA/CD để lên lịch truyền. Trong một bộ chuyển mạch, mỗi cổng là miền va chạm độc lập của nó. Trong trường hợp thông thường, cáp là một đường song công hoàn toàn, cả trạm và cổng đều có thể gửi một khung hình trên cáp cùng lúc, mà không cần lo lắng về các trạm và cổng khác. Giờ đây không thể có va chạm và không cần CSMA/CD. Tuy nhiên, nếu cáp là một nửa đường song công, trạm và cổng phải đấu tranh để truyền với CSMA/CD theo cách thông thường.

Bộ chuyển mạch cải thiện hiệu suất qua trung tâm theo hai cách. Thứ nhất, vì không có va chạm, dung lượng được dùng hiệu quả hơn. Thứ hai, và quan trọng hơn, với một bộ chuyển mạch nhiều khung hình có thể được gửi cùng lúc (bởi các trạm khác nhau ). Những khung hình này sẽ đến cổng chuyển mạch và đi qua mặt sau của bộ chuyển mạch để được xuất ra trên các cổng thích hợp. Tuy nhiên, vì hai khung hình có thể được gửi đến cùng một cổng ra cùng lúc, bộ chuyển mạch phải có bộ đệm để tạm thời xếp hàng khung đầu vào cho đến khi nó có thể được truyền đến cổng ra. Nhìn chung, những cải tiến này mang lại một thắng lợi lớn về hiệu suất mà không thể có với một trung tâm. Tổng thông lượng hệ thống thường có thể được tăng lên theo thứ tự độ lớn, tùy vào số cổng và kiểu giao thông.

Sự thay đổi các cổng mà trên đó các khung là đầu ra cũng có lợi ích bảo mật. Phần lớn giao diện mạng LAN có chế độ bừa bãi, trong đó mọi khung được đưa cho mỗi máy tính, không chỉ những cái được gửi cho nó. Với một trung tâm, mọi máy tính được gắn kết có thể thấy lưu lượng được gửi giữa các máy tính khác. Gián điệp và những kẻ quấy rối thích tính năng này. Với một công tắc, lưu lượng được chuyển tiếp chỉ đến các cổng

Hạn chế này giúp cách ly tốt hơn để lưu lượng không dễ dàng thoát ra và rơi vào tay kẻ xấu. Tuy nhiên, tốt hơn hết là mã hóa lưu lượng nếu thực sự cần an ninh.

Vì công tắc chỉ mong đợi các khung Ethernet tiêu chuẩn trên mỗi cổng đầu vào, nên có thể dùng một số cổng làm thiết bị thu. Trong Hình 4-18, cổng ở góc trên bên phải được kết nối không phải với một trạm đơn lẻ, mà với một trung tâm 12 cổng. Khi các khung đến trung tâm, chúng tranh giành ê-te theo cách thông thường, bao gồm va chạm và backsoff nhị phân. Các khung thành công đi qua trung tâm đến công tắc và được xử lý ở đó như bất cứ khung nào đến. Công tắc không biết chúng phải tranh giành đường vào. Khi đã vào công tắc, chúng được gửi đến đường ra chính xác qua mặt sau tốc độ cao. Có thể đích đến chính xác là một đường nối với trung tâm, trong trường hợp đó khung đã được chuyển đi nên công tắc thả nó xuống. Các trung tâm đơn giản và rẻ hơn các trung tâm, nhưng do giá chuyển mạch giảm, chúng đã trở thành một loài có nguy cơ tuyệt chủng. Các mạng hiện đại chủ yếu sử dụng Ethernet đã chuyển mạch. Tuy nhiên, các trung tâm cũ vẫn tồn tại.

# 4.3.5 Ethernet nhanh

Cùng lúc đó, các công tắc đang trở nên phổ biến, tốc độ của Ethernet 10-Mbps đang chịu áp lực. Ban đầu, 10 Mbps như thiên đường, cũng như modem cáp dường như thiên đường đối với người dùng modem điện thoại 56-kbps. Nhưng sự mới lạ biến mất nhanh chóng. Như một hệ quả của Định luật Parkinson (" Công việc mở rộng để lấp đầy thời gian có sẵn để hoàn thành nó "), dường như dữ liệu mở rộng để lấp đầy băng thông có sẵn để truyền tải.

Nhiều thiết bị cần nhiều băng thông hơn và do đó có nhiều mạng LAN 10-Mbps được kết nối bởi một mê cung các bộ lặp, trung tâm và bộ chuyển mạch, mặc dù đối với các nhà quản lý mạng đôi khi cảm thấy chúng được giữ lại với nhau bởi kẹo cao su và dây thép. Nhưng ngay cả với các bộ chuyển mạch Ethernet, băng thông tối đa của một máy tính đơn lẻ bị giới hạn bởi cáp kết nối nó với cổng chuyển mạch.

Chính trong môi trường này IEEE đã triệu tập lại ủy ban 802.3 vào năm 1992 với những chỉ dẫn để đưa ra một mạng LAN nhanh hơn. Một đề xuất là giữ nguyên 802.3 nhưng chỉ làm cho nó chạy nhanh hơn. Một đề xuất khác là làm lại hoàn toàn và đưa cho nó nhiều tính năng mới, như lưu lượng thời gian thực và giọng nói số hóa, nhưng chỉ giữ lại cái tên cũ (vì lý do marketing ). Sau một vài tranh cãi, ủy ban đã quyết định giữ nguyên 802.3 và chỉ làm cho nó chạy nhanh hơn. Chiến lược này sẽ hoàn thành công việc trước khi công nghệ thay đổi và tránh được những vấn đề không lường trước được với một thiết kế hoàn toàn mới. Thiết kế mới cũng sẽ tương thích ngược với các mạng LAN Ethernet hiện có. Những người đứng đằng sau đề xuất thất bại này đã làm điều mà bất cứ người nào trong ngành công nghiệp máy tính có lòng tự trọng cũng sẽ làm trong những tình huống như thế này: họ đã bỏ cuộc và thành lập ủy ban riêng và dù sao cũng tiêu chuẩn hóa mạng LAN của họ (cuối cùng là 802.12 ). Nó thất bại thảm hại.

Công việc đã được thực hiện nhanh chóng (theo tiêu chuẩn của hội đồng tiêu chuẩn), và kết quả, 802.3u, đã được IEEE phê duyệt vào tháng 6 năm 1995. Về mặt kỹ thuật, 802.3u không thực sự là một

( 1) Ethernet: một chuẩn mới, nhưng là một phụ lục cho chuẩn 802.3 hiện tại (để nhấn mạnh tính tương thích ngược của nó ). Chiến lược này được sử dụng rất nhiều. Vì trên thực tế mọi người gọi nó là fast Ethernet, thay vì 802.3u, chúng tôi cũng sẽ làm điều đó.

Ý tưởng cơ bản đằng sau Ethernet nhanh rất đơn giản: giữ lại mọi định dạng frame cũ, giao diện và quy tắc thủ tục, nhưng giảm thời gian bit từ 100 nsec xuống còn 10 nsec. Về mặt kỹ thuật, có thể sao chép Ethernet cổ điển tốc độ 10-Mbps mà vẫn phát hiện được va chạm đúng lúc chỉ bằng cách giảm độ dài cáp tối đa xuống 10 lần. Tuy nhiên, ưu điểm của dây cặp xoắn quá lớn đến nỗi Ethernet nhanh hoàn toàn dựa vào thiết kế này. Vì thế, mọi hệ thống Ethernet nhanh đều dùng các hub và switch; cáp đa thả với vòi hút ma cà rồng hay đầu nối BNC đều không được phép.

Tuy nhiên, vẫn còn một số lựa chọn cần được đưa ra, quan trọng nhất là loại dây nào cần hỗ trợ. Một ứng cử viên là dây xoắn loại 3. Lý lẽ cho nó là trên thực tế, mọi văn phòng ở phương Tây đều có ít nhất bốn dây xoắn loại 3 (hoặc tốt hơn) chạy từ văn phòng đó đến tủ chứa dây điện thoại trong phạm vi 100 mét. Đôi khi có hai dây như vậy. Do đó, sử dụng dây xoắn loại 3 sẽ giúp kết nối các máy tính để bàn sử dụng Ethernet nhanh mà không cần phải nối lại dây trong tòa nhà, một lợi thế rất lớn đối với nhiều tổ chức.

Nhược điểm chính của một cặp xoắn loại 3 là không thể thực hiện 100 Mbps qua 100 mét, khoảng cách tối đa giữa máy tính và đầu đọc được chỉ định cho 10-Mbps hub. Ngược lại, việc kết nối giữa các cặp xoắn loại 5 có thể xử lý 100 m dễ dàng, và cáp quang có thể đi xa hơn nhiều. Sự thỏa hiệp được chọn là cho phép cả ba khả năng, như trong Hình 4-19, nhưng để tinh giản giải pháp Category 3 để cung cấp thêm dung lượng lưu trữ cần thiết.

<table><tr><td>Name</td><td>Cable</td><td>Max. segment</td><td>Advantages</td></tr><tr><td>100Base-T4</td><td>Twisted pair</td><td>100 m</td><td>Uses category 3 UTP</td></tr><tr><td>100Base-TX</td><td>Twisted pair</td><td>100 m</td><td>Full duplex at 100 Mbps (Cat 5 UTP)</td></tr><tr><td>100Base-FX</td><td>Fiber optics</td><td>2000 m</td><td>Full duplex at 100 Mbps; long runs</td></tr></table>

Hình 4-19. Cáp Ethernet nhanh ban đầu.

Chương trình UTP loại 3, chính thức được gọi là 100Base-T4, sử dụng tốc độ tín hiệu của

/$25\mathrm{MHz}$
/
, chỉ

/$25\%$
/
nhanh hơn Ethernet tiêu chuẩn

/$20\mathrm{MHz}$
/
. (Hãy nhớ rằng mã hóa Manchester, được thảo luận trong Mục 2.4.3, yêu cầu hai khoảng thời gian đồng hồ cho mỗi 10 triệu bit được gửi mỗi giây.) Tuy nhiên, để đạt được tỷ lệ bit cần thiết, 100Base-T4 yêu cầu bốn cặp xoắn. Trong số bốn cặp, một cặp luôn luôn đến trung tâm, một cặp luôn luôn từ trung tâm, và hai cặp còn lại có thể chuyển đổi sang hướng truyền hiện tại. Để có được 100 Mbps từ ba cặp xoắn theo hướng truyền, một chương trình khá phức tạp được sử dụng trên mỗi cặp xoắn. Nó liên quan đến việc gửi các chữ số ba chữ số với ba mức điện áp khác nhau. Chương trình này sẽ không bao giờ giành được giải thưởng nào về sự tao nhã, vì vậy chúng ta sẽ (một cách tử tế) bỏ qua các chi tiết.

Tuy nhiên, vì dây điện thoại tiêu chuẩn trong nhiều thập kỷ đã có bốn cặp xoắn trên mỗi dây cáp, hầu hết các văn phòng đều có thể sử dụng nhà máy dây điện hiện có. Điều đó có nghĩa là từ bỏ điện thoại văn phòng của bạn, nhưng đó chắc chắn là một cái giá nhỏ để trả cho email nhanh hơn.

100Base-T4 đã bị bỏ qua bên lề khi nhiều tòa nhà văn phòng được nối lại bằng UTP loại 5 cho Ethernet 100Base-TX, loại dây dẫn thống trị thị trường. Thiết kế này đơn giản hơn vì các dây dẫn có thể xử lý xung nhịp 125 MHz. Chỉ dùng hai cặp xoắn cho mỗi trạm, một đến trung tâm và một từ trung tâm. Không dùng mã nhị phân thẳng (ví dụ NRZ) hay mã Manchester. Thay vào đó, mã hóa 4B/5B mà chúng ta mô tả trong Mục 2.4.3 được dùng. Bốn bit dữ liệu được mã hóa thành 5 bit tín hiệu và gửi ở 125 MHz để cung cấp 100 Mbps. Lược đồ này đơn giản nhưng có đủ chuyển tiếp để đồng bộ hóa và sử dụng băng thông của dây dẫn tương đối tốt. Hệ thống 100Base-TX là hệ thống song công hoàn toàn; các trạm có thể truyền 100 Mbps trên một cặp xoắn và nhận 100 Mbps trên một cặp xoắn khác cùng lúc.

Tùy chọn cuối cùng, 100Base-FX, sử dụng hai đường truyền đa chế độ, một cho mỗi hướng, vì vậy nó, cũng có thể chạy song công đầy đủ với 100 Mbps cho mỗi hướng. Trong thiết lập này, khoảng cách giữa một trạm và công tắc có thể lên đến 2km.

Ethernet nhanh cho phép kết nối bằng các trung tâm hoặc các bộ chuyển mạch. Để đảm bảo thuật toán CSMA/CD tiếp tục hoạt động, mối quan hệ giữa kích cỡ khung hình nhỏ nhất và chiều dài cáp tối đa phải được duy trì khi tốc độ mạng tăng từ 10 Mbps lên 100 Mbps. Vậy, hoặc kích cỡ khung hình nhỏ nhất 64 byte phải được tăng lên hoặc chiều dài cáp tối đa 2500 m phải được giảm xuống, theo tỷ lệ. Lựa chọn dễ dàng là khoảng cách tối đa giữa hai trạm bất kỳ phải giảm xuống theo hệ số 10, vì một trung tâm với cáp 100m đã nằm trong giới hạn tối đa mới này rồi. Tuy nhiên, cáp 100Base-FX dài 2km là quá dài để cho phép một trung tâm 100 Mbps với thuật toán va chạm Ethernet thông thường. Thay vào đó, những cáp này phải được kết nối với một bộ chuyển mạch và hoạt động trong chế độ trọn cặp để không có va chạm.

Người dùng nhanh chóng triển khai Ethernet nhanh, nhưng họ không định vứt thẻ Ethernet 10-Mbps trên các máy tính cũ. Hệ quả là, gần như mọi công tắc Ethernet nhanh đều có thể xử lý được sự pha trộn giữa các trạm 10-Mbps và 100-Mbps. Để việc nâng cấp dễ dàng hơn, bản thân chuẩn này cung cấp một cơ chế gọi là tự động thỏa thuận cho phép hai trạm tự động thỏa thuận tốc độ tối ưu (10 hay 100 Mbps) và tính song công (một nửa hoặc đầy đủ ). Nó hoạt động tốt hầu hết thời gian nhưng được biết là dẫn đến vấn đề không khớp song công khi một đầu của liên kết tự động thỏa thuận nhưng đầu kia thì không và được đặt thành chế độ full-duplex (Shalunov và Carlson, 2005 ). Hầu hết các sản phẩm Ethernet dùng tính năng này để tự cấu hình.

# 4.3.6 Gigabit Ethernet

Mực chỉ vừa mới khô trên chuẩn Ethernet nhanh khi ủy ban 802 bắt đầu làm việc trên một Ethernet còn nhanh hơn, nhanh chóng đặt tên là gigabit Ethernet. IEEE phê chuẩn dạng phổ biến nhất là 802.3ab vào năm 1999. Dưới đây, chúng ta sẽ thảo luận một số dạng của 802.3ab.

Các tính năng chính của gigabit Ethernet. Thông tin thêm được đưa ra bởi Spurgeon và Zimmerman (2014).

Mục tiêu của ủy ban cho gigabit Ethernet về cơ bản giống như mục tiêu của ủy ban cho Ethernet nhanh: tăng hiệu suất gấp 10 lần trong khi vẫn duy trì khả năng tương thích với tất cả các chuẩn Ethernet hiện có. Đặc biệt, gigabit Ethernet phải cung cấp dịch vụ datagram không được công nhận với cả unicast và broadcast, sử dụng cùng sơ đồ địa chỉ 48-bit đã được dùng, và duy trì cùng một định dạng frame, bao gồm cả kích thước frame tối thiểu và tối đa. Tiêu chuẩn cuối cùng đáp ứng tất cả các mục tiêu này.

Giống như Ethernet nhanh, mọi cấu hình của gigabit Ethernet đều dùng liên kết điểm-điểm. Trong cấu hình đơn giản nhất, minh họa trong Hình 4-20 (a), hai máy tính được kết nối trực tiếp với nhau. Tuy nhiên, trường hợp phổ biến hơn dùng một công tắc hay một hub kết nối với nhiều máy tính và có thể thêm các công tắc hay hub khác, như trong Hình 4-20 (b ). Trong cả hai cấu hình, mỗi cáp Ethernet riêng lẻ có đúng hai thiết bị trên nó, không nhiều hơn và không ít hơn.

![](images/9b8d402787bd132e88beaba65f0de09ca7fcad725ff1a0bc2f031e4d2a2d2388.jpg)  
Hình 4-20. (a) Ethernet hai trạm. (b) Ethernet đa trạm.

Cũng giống như fast Ethernet, gigabit Ethernet hỗ trợ hai chế độ hoạt động khác nhau: chế độ đầy đủ và nửa phức tạp. Chế độ " bình thường " là chế độ đầy đủ phức tạp, cho phép lưu lượng theo cả hai hướng cùng một lúc. Chế độ này được dùng khi có một công tắc trung tâm kết nối với máy tính (hoặc các công tắc khác) trên ngoại vi. Trong cấu hình này, mọi đường dây được đệm để mỗi máy tính và công tắc được tự do gửi các khung hình bất cứ khi nào nó muốn. Người gửi không phải cảm nhận kênh để xem có ai khác đang sử dụng nó không, vì không thể có sự tranh chấp. Trên đường dây giữa máy tính và công tắc, máy tính là người gửi duy nhất có thể cho công tắc, và truyền dẫn sẽ thành công ngay cả khi công tắc đang gửi một khung hình cho máy tính (vì đường dây là hai chiều đầy đủ ). Vì không thể có tranh chấp, giao thức CSMA/CD không được dùng, nên độ dài tối đa của cáp được xác định bởi các vấn đề về độ mạnh tín hiệu, hơn là bởi thời gian để một nhiễu vỡ truyền ngược lại cho người gửi trong trường hợp xấu nhất. Các công tắc được tự do trộn và khớp tốc độ. Tự động kết hợp được hỗ trợ như trong fast Ethernet, chỉ bây giờ sự lựa chọn là 10, 100, và 1000 Mbps.

Một chế độ vận hành nửa phức hợp khác được dùng khi các máy tính được kết nối với một trung tâm thay vì một công tắc. Trung tâm không đệm các frame đến. Thay vào đó, nó kết nối nội bộ bằng điện, mô phỏng cáp đa thả dùng trong Ethernet cổ điển. Trong chế độ này, có thể có va chạm, nên cần đến giao thức CSMA/CD tiêu chuẩn. Vì một frame 64 byte (cỡ ngắn nhất cho phép) giờ có thể truyền nhanh hơn 100 lần so với Ethernet cổ điển, nên chiều dài cáp tối đa phải nhỏ hơn 100 lần, hay 25 mét, để duy trì thuộc tính thiết yếu là người gửi vẫn đang truyền khi có tiếng ồn ào dội ngược lại, ngay cả trong trường hợp xấu nhất. Với một cáp dài 2500m, người gửi frame 64 byte trên một hệ thống chạy ở tốc độ 1 Gbps sẽ kết thúc rất lâu trước khi frame đi được một phần mười quãng đường đến đầu kia, chứ đừng nói đến đến đầu cuối rồi quay lại.

Hạn chế độ dài này đủ đau đớn để thêm hai tính năng vào tiêu chuẩn để tăng chiều dài cáp tối đa lên 200 mét, có lẽ đủ cho hầu hết các văn phòng. Tính năng đầu tiên, được gọi là carrier extension, về cơ bản nói với phần cứng thêm đệm của riêng nó sau khung bình thường để mở rộng khung lên 512 byte. Vì đệm này được thêm bởi phần cứng gửi và loại bỏ bởi phần cứng nhận, phần mềm không biết về nó, có nghĩa là không cần thay đổi phần mềm hiện có. Nhược điểm là sử dụng băng thông giá trị 512 byte để truyền 46 byte dữ liệu người dùng (trọng tải của khung 64 byte) có hiệu suất đường truyền chỉ

/$9\%$
/
.

Tính năng thứ hai, gọi là vỡ khung, cho phép một người gửi truyền một chuỗi ghép nối của nhiều khung hình trong một lần truyền. Nếu tổng số vỡ nhỏ hơn 512 byte, phần cứng sẽ đệm nó một lần nữa. Nếu đủ khung hình đang chờ truyền, sơ đồ này rất hiệu quả và được ưu tiên hơn mở rộng sóng mang.

Nói một cách công bằng, thật khó để tưởng tượng một tổ chức mua các máy tính hiện đại có thẻ gigabit Ethernet và kết nối chúng với một trung tâm lỗi thời để mô phỏng Ethernet cổ điển với tất cả các va chạm của nó. Các giao diện và công tắc Gigabit Ethernet từng rất đắt, nhưng giá của chúng giảm nhanh chóng khi khối lượng bán hàng tăng lên. Tuy nhiên, khả năng tương thích ngược vẫn là điều thiêng liêng trong ngành công nghiệp máy tính, vì vậy ủy ban đã được yêu cầu đưa nó vào hoạt động. Ngày nay, hầu hết các máy tính đều được vận chuyển với một giao diện Ethernet có khả năng hoạt động với tốc độ 10-, 100-và 1000-Mbps (và có thể cao hơn) và tương thích với tất cả các giao diện này.

Gigabit Ethernet hỗ trợ cả cáp đồng và cáp sợi, như được liệt kê trong Hình 4-21. Tín hiệu ở hoặc gần 1 Gbps đòi hỏi phải mã hóa và gửi một bit mỗi nano giây. Thủ thuật này ban đầu được thực hiện với các cáp đồng ngắn, được che chắn (phiên bản 1000Base-CX) và sợi quang. Đối với sợi quang, hai bước sóng được cho phép và kết quả là hai phiên bản khác nhau: 0,85 micron (ngắn, cho 1000Base-SX) và 1,3

Tín hiệu ở bước sóng ngắn có thể đạt được bằng đèn LED rẻ tiền. Nó được sử dụng với sợi đa chế độ và rất hữu ích cho các kết nối trong tòa nhà, vì nó có thể chạy lên đến 500 m cho sợi 50 micron. Tín hiệu ở bước sóng dài đòi hỏi laser. Mặt khác, khi kết hợp với sợi đơn chế độ (10 micron ), cáp có thể lên đến 5 km. Giới hạn này cho phép kết nối đường dài giữa các tòa nhà, nhưng không phải là kết nối dài.

<table><tr><td>Name</td><td>Cable</td><td>Max. segment</td><td>Advantages</td></tr><tr><td>1000Base-SX</td><td>Fiber optics</td><td>550 m</td><td>Multimode fiber (50, 62.5 microns)</td></tr><tr><td>1000Base-LX</td><td>Fiber optics</td><td>5000 m</td><td>Single (10 μ) or multimode (50, 62.5 μ)</td></tr><tr><td>1000Base-CX</td><td>2 Pairs of STP</td><td>25 m</td><td>Shielded twisted pair</td></tr><tr><td>1000Base-T</td><td>4 Pairs of UTP</td><td>100 m</td><td>Standard category 5 UTP</td></tr></table>

Hình 4-21. Cáp Gigabit Ethernet.

Sau này các biến thể của tiêu chuẩn cho phép các liên kết dài hơn trên một chế độ sợi.

Để gửi bit qua các phiên bản gigabit Ethernet này, mã hóa 8B/10B mà chúng ta mô tả trong Mục 2.4.3 được mượn từ một công nghệ mạng khác gọi là Kênh sợi quang. Lược đồ này mã hóa 8 bit dữ liệu thành các mã 10-bit được gửi qua dây hoặc sợi quang, do đó có tên 8B/10B. Các mã được chọn sao cho chúng có thể cân bằng (tức là có cùng số 0 và 1) với đủ các chuyển tiếp để phục hồi đồng hồ. Gửi các bit được mã hóa bằng NRZ đòi

Tuy nhiên, tất cả những lựa chọn này đều cần cáp đồng hoặc cáp sợi mới để hỗ trợ tín hiệu nhanh hơn. Không có lựa chọn nào trong số đó sử dụng một lượng lớn UTP loại 5 đã được lắp cùng với Ethernet nhanh. Trong vòng một năm, 1000Base-T xuất hiện để lấp đầy khoảng trống này, và nó trở thành dạng phổ biến nhất của gigabit Ethernet kể từ đó. Mọi người rõ ràng không thích nối lại dây điện cho các tòa nhà của họ.

Cần có những tín hiệu phức tạp hơn để làm cho Ethernet chạy được ở 1000 Mbps qua các dây loại 5. Để bắt đầu, tất cả bốn cặp xoắn trong cáp được dùng, và mỗi cặp được dùng theo cả hai hướng cùng lúc bằng cách sử dụng xử lý tín hiệu số để phân tách tín hiệu. Trên mỗi dây, năm mức điện áp mang 2 bit được dùng để ra dấu hiệu ở 125 ký hiệu/giây. Việc ánh xạ để tạo ra các ký hiệu từ các bit không đơn giản. Nó cần phải xáo trộn, để chuyển tiếp, tiếp theo là một mã sửa lỗi trong đó bốn giá trị được nhúng vào năm mức tín hiệu.

Tốc độ 1 Gbps là khá nhanh. Chẳng hạn, nếu một bộ nhận bận với một công việc nào đó dù chỉ 1 msec và không làm cạn bộ đệm đầu vào trên một số đường dây, có thể có đến 1953 khung hình tích tụ trong khoảng trống đó. Cũng vậy, khi một máy tính trên một gigabit Ethernet đang chuyển dữ liệu xuống đường dây cho một máy tính trên Ethernet cổ điển, rất có thể bộ đệm bị tràn. Kết quả của hai quan sát này là gigabit Ethernet hỗ trợ điều khiển dòng chảy. Cơ chế này bao gồm một đầu gửi một frame điều khiển đặc biệt đến đầu kia bảo nó tạm dừng một thời gian. Những frame điều khiển PAUSE này là những frame Ethernet bình thường chứa một kiểu 0x8808. Tạm dừng được đưa ra theo đơn vị thời gian frame tối thiểu. Đối với gigabit Ethernet, đơn vị thời gian là 512 nsec, cho phép tạm dừng dài tới 33,6 msec.

Có một phần mở rộng nữa được giới thiệu cùng với gigabit Ethernet.Jumbo frames cho phép các frame dài hơn 1500 byte, thường lên tới 9 KB.

Phần mở rộng này là độc quyền. Tiêu chuẩn không nhận ra nó vì nếu dùng nó thì Ethernet sẽ không còn tương thích với các phiên bản trước đó, nhưng hầu hết các nhà cung cấp vẫn hỗ trợ nó. Lý do là 1500 byte là một đơn vị ngắn ở tốc độ gigabit. Bằng cách thao tác với các khối thông tin lớn hơn, tốc độ khung hình có thể giảm đi cùng với quá trình xử lý liên quan đến nó, chẳng hạn như ngắt bộ xử lý để nói rằng một frame đã đến, hay chia tách và tái kết hợp các message quá dài để có thể vừa một frame Ethernet.

# 4.3.7 Ethernet 10 Gigabit

Ngay khi gigabit Ethernet được chuẩn hóa, ủy ban 802 thấy chán và muốn quay lại làm việc. IEEE bảo họ bắt đầu trên 10-gigabit Ethernet. Công việc này theo mô hình tương tự như các tiêu chuẩn Ethernet trước đó, với các tiêu chuẩn cho cáp đồng và cáp đồng che chắn xuất hiện đầu tiên vào năm 2002 và 2004, tiếp theo là tiêu chuẩn cho cặp xoắn đồng vào năm 2006.

10 Gbps là tốc độ ấn tượng, nhanh gấp 1000 lần Ethernet ban đầu. Nó cần thiết ở đâu? Câu trả lời nằm bên trong các trung tâm dữ liệu và trao đổi để kết nối các bộ định tuyến, công tắc và máy chủ cao cấp, cũng như trong các trung tâm băng thông cao, đường dài giữa các văn phòng cho phép toàn bộ mạng lưới khu vực đô thị dựa trên Ethernet và sợi quang. Các kết nối đường dài sử dụng sợi quang, trong khi các kết nối ngắn có thể sử dụng đồng hoặc sợi quang.

Tất cả các phiên bản của 10-gigabit Ethernet chỉ hỗ trợ thao tác toàn bộ phức hợp. CSMA/CD không còn là một phần của thiết kế, và các tiêu chuẩn tập trung vào chi tiết của các lớp vật lý có thể chạy ở tốc độ rất cao. Tuy nhiên, tính tương thích vẫn là vấn đề, nên các giao diện 10-gigabit Ethernet tự động thỏa thuận và quay lại tốc độ cao nhất được hỗ trợ bởi cả hai đầu của đường dây.

Các loại chính của 10-gigabit Ethernet được liệt kê trong Hình 4-22. Đa chế độ sợi với

/$0.85\mu$
/
bước sóng (ngắn) được dùng cho khoảng cách trung bình, và sợi đơn chế độ tại

/$1.3\mu$
/
(dài) và

/$1.5\mu$
/
( mở rộng) được sử dụng cho khoảng cách dài. 10GBase-ER có thể chạy cho khoảng cách

/$40\mathrm{km}$
/
, làm cho nó phù hợp với các ứng dụng diện rộng.Tất cả các phiên bản này gửi một luồng thông tin nối tiếp được tạo ra bằng cách xáo trộn các bit dữ liệu, sau đó mã hóa chúng bằng mã 64B/66B. Mã hóa này có ít chi phí hơn mã 8B/10B.

<table><tr><td>Name</td><td>Cable</td><td>Max. segment</td><td>Advantages</td></tr><tr><td>10GBase-SR</td><td>Fiber optics</td><td>Up to 300 m</td><td>Multimode fiber (0.85 μ)</td></tr><tr><td>10GBase-LR</td><td>Fiber optics</td><td>10 km</td><td>Single-mode fiber (1.3 μ)</td></tr><tr><td>10GBase-ER</td><td>Fiber optics</td><td>40 km</td><td>Single-mode fiber (1.5 μ)</td></tr><tr><td>10GBase-CX4</td><td>4 Pairs of twinax</td><td>15 m</td><td>Twinaxial copper</td></tr><tr><td>10GBase-T</td><td>4 Pairs of UTP</td><td>100 m</td><td>Category 6a UTP</td></tr></table>

Hình 4-22. Cáp Ethernet 10 Gigabit.

Phiên bản đồng đầu tiên được định nghĩa, 10GBase-CX4, sử dụng một dây cáp với bốn cặp dây đồng trục đôi. Mỗi cặp sử dụng mã hoá 8B/10B và chạy ở 3,125 Gsymbols/giây để đạt tới 10 Gbps. Phiên bản này rẻ hơn sợi và mới được đưa ra thị trường, nhưng vẫn còn phải xem liệu nó có bị đánh bại về lâu dài bởi Ethernet 10-gigabit hơn là các dây xoắn đôi thông thường hay không.

10GBase-T là phiên bản sử dụng cáp UTP. Trong khi nó yêu cầu kết nối loại 6a, để chạy ngắn hơn, nó có thể sử dụng các loại thấp hơn (bao gồm loại 5) để cho phép tái sử dụng cáp đã cài đặt. Không ngạc nhiên, lớp vật lý khá tham gia để đạt được 10 Gbps trên cặp xoắn. Chúng ta sẽ chỉ phác thảo một số chi tiết cấp cao. Mỗi cặp xoắn được sử dụng để gửi 2500 Mbps theo cả hai hướng. Tốc độ này đạt được bằng cách sử dụng một tỷ lệ tín hiệu 800 ký hiệu/giây với các ký hiệu sử dụng 16 mức điện áp. Các ký hiệu được tạo ra bằng cách xáo trộn dữ liệu, bảo vệ nó bằng một mã LDPC (Low Density Parity Check ), và mã hoá thêm để sửa lỗi.

Ethernet 10 gigabit giờ đã phổ biến trên thị trường, nên ủy ban 802.3 đã chuyển sang. Cuối năm 2007, IEEE đã lập một nhóm để chuẩn hóa Ethernet hoạt động ở 40 Gbps và 100 Gbps. Nâng cấp này sẽ cho phép Ethernet cạnh tranh trong các cài đặt hiệu suất rất cao, bao gồm các kết nối đường dài trong mạng trục và các kết nối ngắn trên máy bay thiết bị. Tiêu chuẩn này chưa hoàn thiện, nhưng các sản phẩm độc quyền đã sẵn có.

# 4.3.8 Ethernet 40 và 100 Gigabit

Sau khi chuẩn hóa xong Ethernet 10 gigabit, ủy ban 802.11 bắt tay vào việc xây dựng các tiêu chuẩn mới cho Ethernet ở tốc độ 40 gigabit/giây và 100 gigabit/giây. Tiêu chuẩn đầu tiên nhắm vào các kết nối nội bộ trong trung tâm dữ liệu, không phải ở các văn phòng bình thường và chắc chắn không phải ở người dùng cuối. Tiêu chuẩn sau nhắm vào xương sống Internet và vì thế phải làm việc trên các đường truyền mạng quang hàng nghìn km. Một cách sử dụng khả dĩ là mạng LAN riêng ảo để kết nối một trung tâm dữ liệu với một triệu CPU với một trung tâm dữ liệu hàng triệu CPU khác.

Tiêu chuẩn đầu tiên là 802.3ba, được phê duyệt vào năm 2010, tiếp theo là 802.3bj (2014) và 802.3cd (2018). tất cả những tiêu chuẩn này định nghĩa Ethernet ở cả 40 Gbps và 100 Gbps. Mục tiêu thiết kế bao gồm:

1. Khả năng tương thích ngược với tiêu chuẩn 802.3 tới 1 gigabit/giây.   
2. Cho phép giữ nguyên kích thước khung tối thiểu và tối đa.
3. Xử lý tỷ lệ lỗi bit của

/$10^{-12}$
/
và tốt hơn nữa.   
4. Hoạt động tốt trên mạng quang.   
5. Có tốc độ truyền dẫn, phát sóng đạt 40 Gbps hoặc 100 Gbps.
6. Cho phép sử dụng máy bay một chế độ hoặc nhiều chế độ sợi và máy bay chuyên dụng.

Các tiêu chuẩn mới loại bỏ dây đồng để ủng hộ sợi quang và máy bay hậu hiệu suất cao (đồng) được sử dụng trong các trung tâm dữ liệu hỗ trợ điện toán đám mây. Nửa tá các sơ đồ điều chế được hỗ trợ, bao gồm 64B/66B (như 8B/10B, nhưng với nhiều bit hơn).

Bắt đầu từ khoảng năm 2018, một số ít công ty bắt đầu giới thiệu công tắc 100 Gbps và thẻ chuyển đổi mạng. Đối với những người mà 100 Gbps là không đủ, công việc đã bắt đầu về các tiêu chuẩn lên tới 400 gigabit/giây, đôi khi được gọi là 400GbE. Các tiêu chuẩn là 802.3cd, 802.3ck, 802.3cm và 802.3cn nếu bạn muốn tìm kiếm chúng. Ở mức 400 Gbps, một

# 4.3.9 Hồi cứu trên Ethernet

Ethernet đã xuất hiện hơn 40 năm và không có đối thủ cạnh tranh nào đáng gờm trong tầm mắt, vì vậy có lẽ nó sẽ xuất hiện trong nhiều năm nữa. Rất ít kiến trúc CPU, hệ điều hành hay ngôn ngữ lập trình là vua trong ba thập kỷ đang phát triển mạnh mẽ. Rõ ràng, Ethernet đã làm điều gì đó đúng đắn. Nó là gì?

Có lẽ lý do chính khiến nó tồn tại lâu dài là vì Ethernet đơn giản và linh hoạt. Trên thực tế, đơn giản có nghĩa là đáng tin cậy, rẻ và dễ bảo trì. Một khi kiến trúc trục và công tắc được chấp nhận, những thất bại trở nên cực kỳ hiếm hoi. Mọi người ngần ngại thay thế thứ luôn hoạt động hoàn hảo, đặc biệt khi họ biết rằng có quá nhiều thứ trong ngành công nghiệp máy tính hoạt động rất kém, đến nỗi nhiều thứ được gọi là " các cấp bậc " còn tệ hơn những gì họ thay thế.

Đơn giản cũng có thể chuyển thành rẻ. Dây cặp xoắn tương đối rẻ cũng như các thành phần phần cứng. Chúng có thể bắt đầu đắt đỏ khi có sự chuyển đổi, ví dụ, các NIC hoặc switch Gigabit Ethernet mới, nhưng chúng chỉ là bổ sung cho một mạng được thiết lập tốt (không phải là thay thế nó) và giá giảm nhanh chóng khi khối lượng bán hàng tăng lên.

Ethernet dễ bảo trì. Không có phần mềm để cài đặt (ngoài trình điều khiển) và không có nhiều cách quản lý các bảng cấu hình (và có thể sai).

Một điểm khác nữa là Ethernet dễ dàng giao tiếp với TCP/IP, thứ đã chiếm ưu thế. IP là một giao thức không kết nối, nên nó hoàn toàn phù hợp với Ethernet, cũng không kết nối. IP ít phù hợp hơn nhiều với các lựa chọn thay thế hướng kết nối như ATM. Sự không phù hợp này chắc chắn làm tổn hại đến cơ hội của ATM.

Cuối cùng, và có lẽ quan trọng nhất, Ethernet đã có thể tiến hóa theo những cách thức cốt yếu nhất định. Tốc độ đã tăng lên bốn bậc, các trung tâm và các công tắc đã được đưa vào, nhưng những thay đổi này không đòi hỏi phải thay đổi các đường thẳng nối với đường thẳng. Ethernet đã có thể phát triển theo những cách thức có tính chất tương đối, nhưng nó không thể phát triển theo cách có thể được thực hiện một cách dễ dàng.

Khi một nhân viên bán hàng mạng xuất hiện tại một cài đặt lớn và nói: " Tôi có mạng lưới mới tuyệt vời này cho bạn. Tất cả những gì bạn phải làm là vứt bỏ tất cả phần cứng và viết lại tất cả phần mềm của bạn ", anh ta gặp vấn đề.

Nhiều công nghệ thay thế mà bạn có lẽ chưa từng nghe đến nhanh hơn Ethernet khi chúng được giới thiệu. Cũng như ATM, danh sách này bao gồm FDDI (giao diện dữ liệu phân tán sợi) và Kênh sợi,

/$^{\dagger}$
/
Ethernet là một mạng LAN quang hai vòng. Cả hai đều không tương thích với Ethernet. Không cái nào làm ra nó. Chúng quá phức tạp, dẫn đến các chip phức tạp và giá thành cao. Bài học đáng lẽ phải học ở đây là KISS (Giữ đơn giản, ngốc nghếch ). Cuối cùng, Ethernet bắt kịp chúng về tốc độ, thường bằng cách mượn một số công nghệ của chúng, chẳng hạn mã hóa 4B/5B từ FDDI và mã hóa 8B/10B từ Kênh sợi quang. Sau đó, chúng không còn lợi thế nào nữa và lặng lẽ chết đi hoặc rơi vào vai trò chuyên biệt.

Có vẻ như Ethernet sẽ tiếp tục mở rộng trong các ứng dụng của nó trong một thời gian. Ethernet 10 gigabit giải phóng nó khỏi các ràng buộc khoảng cách của CSMA/CD. Nhiều nỗ lực đang được đổ vào Ethernet cấp sóng mang để cho phép các nhà cung cấp mạng cung cấp các dịch vụ dựa trên Ethernet cho khách hàng của họ đối với các mạng đô thị và rộng (Hawkins, 2016 ). Ứng dụng này mang các khung Ethernet ở khoảng cách xa trên sợi cáp và đòi hỏi các tính năng quản lý tốt hơn để giúp các nhà khai thác cung cấp các dịch vụ đáng tin cậy, chất lượng cao. Các mạng rất tốc độ cao như 100GbE cũng đang được dùng trong máy bay hậu cần kết nối các thành phần trong các bộ định tuyến hoặc máy chủ lớn. Cả hai cách dùng này đều ngoài việc gửi khung giữa các máy tính trong văn phòng. Bước tiếp theo là 400GbE và có lẽ đây không phải là bước cuối cùng.

# 4.4 MẠNG LAN KHÔNG DÂY

Mạng LAN không dây ngày càng phổ biến và các ngôi nhà, văn phòng, quán cà phê, thư viện, sân bay, vườn thú và các nơi công cộng khác đang được trang bị chúng để kết nối máy tính để bàn, máy tính xách tay, máy tính bảng và điện thoại thông minh với Internet.Mạng LAN không dây cũng có thể được sử dụng để cho phép hai hoặc nhiều máy tính gần đó giao tiếp mà không cần sử dụng Internet.

Tiêu chuẩn LAN không dây chính trong hơn hai thập kỷ là 802.11. Chúng tôi đã đưa ra một số thông tin cơ bản về nó ở Mục 1.5.3. Bây giờ là lúc xem xét kỹ hơn công nghệ này. Trong các phần sau, chúng ta sẽ xem xét ngăn xếp giao thức, kỹ thuật truyền dẫn vô tuyến lớp vật lý, giao thức lớp con MAC, cấu trúc khung và các dịch vụ được cung cấp. Để biết thêm thông tin về 802.11, xem Bing (2017) và Davis (201

# 4.4.1 Ngăn xếp giao thức và kiến trúc 802.11

Mạng 802.11 có thể được dùng theo hai chế độ. Chế độ phổ biến nhất là kết nối khách hàng, như máy tính xách tay và điện thoại thông minh, với một mạng khác, như mạng nội bộ của công ty hay Internet. Chế độ này được hiển thị trong Hình 4-23 (a ). Trong chế độ cơ sở hạ tầng, mỗi khách hàng được liên kết với một AP (Điểm truy cập) và nó lần lượt được kết nối với mạng khác. Khách hàng gửi và nhận gói tin của mình qua AP. Một số điểm truy cập có thể được

![](images/bd1fa9dc162f67eed3305c6143f121a9f58f82a1fc04fc719320b7bf0de5a35b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Máy khách -->|Điểm truy cập| Chuyển đổi1["Chuyển đổi"]
Switch1 -->|sang mạng| Chuyển2["Chuyển đổi"]
Switch2 -->|Điểm truy cập| khách hàng
Switch1 -->|Điểm truy cập| Máy tính xách tay1["Máy tính xách tay"]
Switch2 -->|Điểm truy cập| Máy tính xách tay2["Máy tính xách tay"]
Switch1 -->|Điểm truy cập| Máy tính xách tay3["Máy tính xách tay"]
Switch2 -->|Điểm truy cập| Máy tính xách tay4["Máy tính xách tay"]
```
</details>

(a)

![](images/e3dfd4d0cd8f93896394a2bf450cafd749c77ae0df0dca06b58d41d25a90a5c7.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A[" "] --> B[" "]
C[" "] --> D[" "]
E[" "] --> F[" "]
```
</details>

(b)   
Hình 4-23. Kiến trúc 802.11. (a) Chế độ cơ sở hạ tầng. (b) Chế độ bất thường.

Chế độ khác, được hiển thị trong Hình 4-23 (b), là một mạng ad hoc. Chế độ này là một tập hợp các máy tính được liên kết để chúng có thể gửi trực tiếp các khung cho nhau. Không có điểm truy cập. Vì truy cập Internet là ứng dụng sát thủ cho không dây, các mạng ad hoc không phổ biến lắm.

Bây giờ chúng ta sẽ xem xét các giao thức. Tất cả các giao thức 802, bao gồm 802.11 và Ethernet, đều có một cấu trúc chung nào đó. Hình 4-24 cho thấy một phần ngăn xếp giao thức 802.11 cho các biến thể 802.11 chính. Ngăn xếp này tương tự với các máy khách và các AP. Lớp vật lý tương ứng khá tốt với lớp vật lý OSI, nhưng lớp liên kết dữ liệu trong tất cả các giao thức 802 được chia thành hai hay nhiều lớp con. Trong 802.11, lớp con MAC xác định kênh được phân bổ như thế nào, nghĩa là ai sẽ được truyền tiếp theo. Ở trên nó là lớp con điều khiển liên kết logic, có nhiệm vụ che giấu sự khác nhau giữa các biến thể 802 khác nhau và làm cho chúng không thể phân biệt được theo mức độ liên quan của lớp mạng. Đây có thể là một trách nhiệm đáng kể, nhưng ngày nay điều khiển liên kết logic là một lớp keo xác định giao thức (ví dụ IP) được mang trong một frame 802.11.

Một số kỹ thuật truyền dẫn đã được thêm vào lớp vật lý khi 802.11 đã phát triển kể từ khi nó xuất hiện lần đầu tiên vào năm 1997. Hai trong số các kỹ thuật ban đầu, hồng ngoại theo cách điều khiển từ xa truyền hình và nhảy tần số trong băng tần 2,4 GHz, hiện đã không còn tồn tại. Kỹ thuật ban đầu thứ ba, chuỗi trực tiếp lan rộng

![](images/df0d65c5e802212f98ae9af9196f6d3f187043d4787cdd2f80befd4f3cd2eb26.jpg)

<chi tiết>
<tóm tắt>bar_stacked</tóm tắt>

| Lớp con MAC | 802.11 (cổ) Nhảy tần số và hồng ngoại | 802.11a OFDM | 802.11b Phổ trải rộng | 802.11g OFDM | 802.11n MIMO OFDM | 802.11ac MU-MIMO OFDM | 802.11ax MU-MIMO OFDMA |
|---|---|---|---|---|---|---|---|
| Lớp liên kết logic | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lớp vật lý | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
Ngày phát hành: 1997—1999 1999 1999 2003 2009 2013 2019
Các lớp trên
Lớp liên kết dữ liệu
Lớp liên kết dữ liệu
Lớp vật lý
</details>

Hình 4-24. Một phần của ngăn xếp giao thức 802.11.

phổ 1 hoặc 2 Mbps trong băng tần 2.4-GHz, được mở rộng để chạy ở tốc độ lên đến 11 Mbps và nhanh chóng trở thành một hit. Nó bây giờ được gọi là 802.11b.

Để giúp những người nghiện không dây tăng tốc độ đáng mong muốn, các kỹ thuật truyền dẫn mới dựa trên chương trình ghép kênh phân chia tần số trực giao mà chúng ta đã mô tả trong Sec. 2.5.3 được giới thiệu vào năm 1999 và 2003. Đầu tiên được gọi là 802.11a và sử dụng băng tần khác, 5 GHz. Thứ hai mắc kẹt với 2.4 GHz và tính tương thích. Nó được gọi là 802.11g. Cả hai đều cho tốc độ lên tới 54 Mbps.

Các kỹ thuật truyền đồng thời sử dụng nhiều ăng-ten ở máy phát và máy thu để tăng tốc độ đã được hoàn thành là 802,11n vào tháng 10 năm 2009.

Vào tháng 12 năm 2013, IEEE đã hết chữ cái và công bố tiêu chuẩn tiếp theo là 802.11ac.Nhưng một bên, các thành viên uỷ ban 802.11 biết toàn bộ bảng chữ cái và sử dụng các chữ cái "thiếu", chẳng hạn như 802.11r, cho các cải tiến và sửa đổi kỹ thuật nhỏ (thường để làm rõ và sửa lỗi). 802.11ac hoạt động trong băng tần 5 GHz, có nghĩa là các thiết bị cũ chỉ sử dụng băng tần 2.4 GHz không thể sử dụng nó.Hầu hết các thiết bị di động hiện đại sử dụng 802.11ac. Gần đây nhất, tiêu chuẩn 802.11ax đã được phê duyệt cho tốc độ thậm chí còn cao hơn.

Bây giờ chúng ta sẽ xem xét ngắn gọn từng kỹ thuật truyền này. Tuy nhiên, chúng ta sẽ chỉ bao quát những kỹ thuật đang được sử dụng, bỏ qua các phương pháp truyền 802.11 cũ. Về mặt kỹ thuật, những kỹ thuật này thuộc về lớp vật lý và đáng lẽ phải được xem xét trong Chương 2, nhưng vì chúng quá gắn bó với mạng LAN không dây nói chung và mạng LAN 802.11 nói riêng, nên chúng ta xử lý chúng ở đây thay thế.

# 4.4.2 Lớp vật lý 802.11

Mỗi kỹ thuật truyền dẫn đều có thể truyền một khung MAC từ trạm này sang trạm khác. Tuy nhiên, chúng khác nhau về công nghệ được sử dụng và tốc độ có thể đạt được trong thực tế. Phần thảo luận chi tiết về các công nghệ này nằm ngoài phạm vi của cuốn sách này, nhưng một vài từ về mỗi công nghệ sẽ liên hệ với tốc độ truyền dẫn của trạm MAC.

Các kỹ thuật cho tài liệu chúng tôi đề cập ở Chương 2 và cung cấp cho độc giả quan tâm những thuật ngữ chủ chốt để tìm kiếm ở nơi khác để có thêm thông tin.

Tất cả các kỹ thuật 802.11 đều sử dụng sóng vô tuyến tầm ngắn để truyền tín hiệu ở dải tần 2,4 GHz hoặc 5 GHz ISM. Các dải tần này có ưu điểm là không có giấy phép và do đó miễn phí cho bất kỳ máy phát nào sẵn sàng chấp nhận một số hạn chế, chẳng hạn như công suất phát sóng lớn nhất là 1 W (mặc dù 50 mW là điển hình hơn đối với sóng vô tuyến LAN không dây ). Không may là các nhà sản xuất cửa gara, điện thoại không dây, lò vi sóng và vô số các thiết bị khác đều biết điều này, tất cả đều cạnh tranh với laptop và điện thoại thông minh sử dụng WiFi để có cùng phổ. Dải tần 2,4 GHz thường đông hơn dải 5 GHz, vì vậy 5 GHz có thể tốt hơn cho một số ứng dụng mặc dù nó có dải tần số ngắn hơn. Không may là sóng vô tuyến ngắn hơn ở dải 5 GHz không xuyên qua tường như sóng dài hơn ở dải 2,4 GHz, vì vậy 5 GHz không phải là nhà vô địch không thể nghi ngờ.

Mọi phương pháp truyền cũng định nghĩa nhiều tốc độ. Ý tưởng là có thể dùng nhiều tốc độ khác nhau phụ thuộc vào điều kiện hiện thời. Nếu tín hiệu không dây yếu, có thể dùng một tốc độ thấp. Nếu tín hiệu rõ ràng, có thể dùng một tốc độ cao nhất. Sự điều chỉnh này được gọi là thích ứng tốc độ. Vì tốc độ thay đổi theo hệ số từ 10 trở lên, thích ứng tốc độ tốt là quan trọng cho hiệu suất tốt. Tất nhiên, vì nó không cần thiết cho khả năng tương tác, tiêu chuẩn không nói nên làm thích ứng tốc độ như thế nào.

Phương pháp truyền dẫn đầu tiên chúng ta sẽ xem xét là 802.11b. Nó là phương pháp phổ lan truyền hỗ trợ các tỷ lệ 1,2,5, và 11 Mbps, mặc dù trên thực tế tỷ lệ hoạt động gần như luôn là 11 Mbps. Nó tương tự như hệ thống CDMA mà chúng ta đã kiểm tra ở Sec. 2.4.4, ngoại trừ việc chỉ có một mã lan truyền được chia sẻ bởi tất cả người dùng. Việc lan truyền được dùng để thỏa mãn yêu cầu FCC rằng công suất được lan truyền qua băng tần ISM. Chuỗi lan truyền được sử dụng bởi 802.11b được gọi là chuỗi Barker. Nó có thuộc tính là tính tự tương quan của nó thấp trừ khi các chuỗi được sắp hàng. Thuộc tính này cho phép một người nhận khóa vào điểm bắt đầu của một truyền dẫn. Để gửi với tỷ lệ 1 Mbps, chuỗi Barker được dùng với điều chế BPSK để gửi 1 bit trên 11 chip. Các chip được truyền với tỷ lệ 11 Mchips/giây. Để gửi với tỷ lệ 2 Mbps, nó được dùng với điều chế QPSK để gửi 2 bit trên 11 chip. Tỷ lệ cao hơn thì khác. Những tỷ lệ này dùng một kĩ thuật gọi là CCK (Complementary Code Keying) để xây dựng mã thay vì chuỗi Barker. Tỷ lệ 5.5 Mbps gửi 4 bits trong mỗi 8 chip mã, và tỷ lệ 11 Mbps gửi 8 bits trong mỗi 8 chip mã.

Tiếp theo, chúng ta đến với 802.11a, hỗ trợ tốc độ lên đến 54 Mbps trong băng tần 5-GHz ISM. Bạn có thể đã mong đợi 802.11a sẽ đến trước 802.11b, nhưng điều đó không đúng. Mặc dù nhóm 802.11a được thiết lập trước, nhưng chuẩn 802.11b được phê duyệt đầu tiên và sản phẩm của nó đã được đưa ra thị trường trước sản phẩm 802.11a, một phần vì sự khó khăn trong việc vận hành ở băng tần 5-GHz cao hơn.

Phương pháp 802.11a dựa trên OFDM (Orthogonal Frequency Division Multiplexing) vì OFDM sử dụng phổ hiệu quả và chống lại không dây

Các bit được gửi qua 52 sóng con song song, 48 sóng mang dữ liệu và 4 sóng dùng để đồng bộ hóa. Mỗi ký hiệu kéo dài

/$4 \mu s$
/
và gửi 1, 2, 4, hoặc 6 bit. Các bit được mã hóa để sửa lỗi bằng một mã nhị phân tích chập trước, vì vậy chỉ 1/2, 2/3, hoặc 3/4 bit không dư thừa. Với các kết hợp khác nhau, 802.11a có thể chạy ở tám tốc độ khác nhau, từ 6 đến 54 Mbps. Những tốc độ này nhanh hơn đáng kể so với 802.11b, và có ít sự can thiệp hơn trong băng tần 5GHz. Tuy nhiên, 802.11b có một phạm vi lớn hơn khoảng 7 lần so với 802.11a, điều này quan trọng hơn trong nhiều tình huống.

Thậm chí với phạm vi lớn hơn, 802.11b người ta không có ý định để cho chương trình khởi động này giành chức vô địch tốc độ. May mắn thay, vào tháng 5 năm 2002, FCC đã bỏ quy tắc lâu đời của mình yêu cầu tất cả các thiết bị truyền thông không dây hoạt động trong băng tần ISM ở Mỹ phải sử dụng phổ lan truyền, vì vậy nó đã hoạt động trên 802.11g, được IEEE phê chuẩn vào năm 2003. Nó sao chép các phương pháp điều chế OFDM của 802.11a nhưng hoạt động trong băng tần hẹp 2.4 GHz ISM cùng với 802.11b. Nó cung cấp cùng tốc độ với 802.11a (6 đến 54 Mbps) cộng với khả năng tương thích với bất kỳ thiết bị 802.11b nào gần đó. Tất cả những lựa chọn khác nhau này có thể gây nhầm lẫn cho khách hàng, vì vậy nó phổ biến cho các sản phẩm để hỗ trợ 802.11a/b/g trong một thẻ giao diện mạng duy nhất.

Không chỉ dừng lại ở đó, ủy ban IEEE bắt đầu làm việc trên một lớp vật lý có thông lượng cao gọi là 802.11n. Nó được phê chuẩn vào năm 2009. Mục tiêu của 802.11n là thông lượng ít nhất 100 Mbps sau khi tất cả chi phí không dây bị loại bỏ. Mục tiêu này đòi hỏi tốc độ tăng ít nhất là 4 lần. Để thực hiện điều này, ủy ban đã tăng gấp đôi các kênh từ 20 MHz lên 40 MHz và giảm chi phí khung hình bằng cách cho phép một nhóm các khung hình được gửi cùng nhau. Tuy nhiên, đáng chú ý hơn, 802.11n sử dụng 4 ăng-ten để truyền 4 luồng thông tin cùng lúc. Tín hiệu của các luồng gây nhiễu ở đầu thu, nhưng chúng có thể được tách ra bằng các kỹ thuật truyền thông MIMO (Multiple Input Multiple Output ). Việc sử dụng nhiều ăng-ten cho tốc độ tăng lên, hoặc phạm vi và độ tin cậy tốt hơn. MIMO, giống như OFDM, là một trong những ý tưởng truyền thông thông minh đang thay đổi thiết kế không dây và chúng ta có thể sẽ nghe nhiều về nó trong tương lai. Để giới thiệu ngắn gọn về nhiều ăng-ten trong 802.11, xem Halperin và cộng sự (2010).

Vào năm 2013, IEEE đã công bố tiêu chuẩn 802.11ac.Nó sử dụng các kênh rộng hơn (80 MHz và 160 MHz ), điều chế 256-QAM, và MU-MIMO (MultiUser MIMO) với tối đa tám luồng và các thủ thuật khác để tăng tốc bit lên tối đa theo lý thuyết là 7 Gbps, mặc dù trong thực tế điều này hầu như không bao giờ được tiếp cận.Các thiết bị di động tiêu dùng hiện đại thường sử dụng 802.11ac.

Một tiêu chuẩn 802.11 gần đây là 802.11ad. Loại này hoạt động trong băng tần 60 GHz (57-71 GHz), có nghĩa là sóng vô tuyến rất ngắn: chỉ dài 5 mm. Những sóng này không xuyên qua tường hoặc bất cứ thứ gì khác, vì vậy tiêu chuẩn này chỉ hữu ích trong một phòng duy nhất. Tuy nhiên, đây cũng là một lợi thế cũng như bất lợi. Nó có nghĩa là bất cứ điều gì người ở văn phòng hoặc căn hộ tiếp theo đang làm sẽ không ảnh hưởng đến những gì

thâm nhập làm cho nó lý tưởng cho streaming phim 4K hoặc 8K không nén từ một trạm cơ sở trong phòng đến thiết bị di động trong phòng.Một cải tiến cho tiêu chuẩn này, tăng băng thông theo hệ số bốn, là tiêu chuẩn 802.11ay.

Bây giờ chúng ta đến với 802.11ax, đôi khi được gọi là không dây hiệu suất cao.

Tên thân thiện với người dùng của chuẩn này là WiFi 6 (trong trường hợp bạn nghĩ mình ngủ qua WiFi 1 đến 5 thì không; tên cũ dựa trên số tiêu chuẩn IEEE, và WiFi Alliance quyết định gọi bản sửa đổi này là WiFi 6 vì nó là phiên bản thứ sáu của chuẩn WiFi ). Nó cho phép mã hóa QAM hiệu quả hơn cùng với một chương trình điều chế mới, OFDMA. Về nguyên tắc, nó có thể hoạt động trong các phần không được cấp phép của phổ lên tới 7 GHz và (về mặt lý thuyết) có thể đạt được tốc độ dữ liệu 11 Gbps. Bạn có thể thử điều này tại nhà nếu muốn, nhưng trừ khi bạn có một phòng thí nghiệm được thiết kế hoàn hảo tại nhà, bạn sẽ không đạt được 11 Gbps. Tuy nhiên, bạn có thể đạt được 1 Gbps.

Trong 802.11ax OFDMA, một bộ định thời trung tâm phân bổ các đơn vị tài nguyên có độ dài cố định cho mỗi trạm phát, do đó giảm sự tranh cãi trong việc triển khai dày đặc. 802.11ax cũng hỗ trợ tái sử dụng phổ không gian, thông qua một kỹ thuật gọi là màu, theo đó người gửi đánh dấu sự bắt đầu truyền theo cách cho phép những người gửi khác xác định xem có thể dùng phổ đồng thời hay không. Trong một số trường hợp, người gửi có thể truyền đồng thời nếu nó giảm năng lượng của

Ngoài ra, 802.11ax sử dụng 1024-QAM, cho phép mỗi ký hiệu mã hoá 10 bit, trái ngược với 8 bit/ký hiệu trong 256-QAM mà 802.11ac sử dụng. Tiêu chuẩn này cũng hỗ trợ lập lịch thông minh hơn thông qua một tính năng gọi là thời gian đánh thức mục tiêu, cho phép bộ định tuyến đặt các thiết bị trong nhà theo lịch truyền để giảm thiểu va chạm.Chính tính năng này có thể hữu ích nhất trong các ngôi nhà thông minh, nơi ngày càng có nhiều thiết bị được kết nối có thể cần phải gửi nhịp tim định kỳ đến bộ định tuyến.

# 4.4.3 Giao thức lớp con MAC 802.11

Bây giờ chúng ta hãy quay trở lại từ vùng đất của kỹ thuật điện sang vùng đất của khoa học máy tính. Giao thức lớp con 802.11 MAC khá khác với giao thức của Ethernet, do hai yếu tố cơ bản đối với truyền thông không dây.

Thứ nhất, radio gần như luôn nửa song công, nghĩa là chúng không thể truyền và nghe thấy các vụ nổ nhiễu cùng một lúc trên một tần số duy nhất. Tín hiệu nhận được có thể dễ dàng yếu hơn tín hiệu truyền đi cả triệu lần, nên không thể nghe thấy nó cùng lúc. Với Ethernet, một trạm chỉ đợi cho đến khi ête im lặng rồi bắt đầu truyền. Nếu nó không nhận lại một vụ nổ nhiễu trong khi truyền 64 byte đầu tiên, thì khung hình gần như chắc chắn được truyền đi chính xác. Với không dây, cơ chế phát hiện va chạm này không hoạt động.

Thay vào đó, 802.11 cố gắng tránh va chạm với một giao thức gọi là CSMA/CA (CSMA với tránh va chạm).

tắt sau va chạm. Tuy nhiên, một trạm có khung để gửi bắt đầu bằng một sự lùi lại ngẫu nhiên (ngoại trừ trường hợp gần đây nó chưa dùng kênh và kênh đang idle). Nó không đợi một va chạm. Số khe để lùi lại được chọn trong khoảng từ 0 đến, ví dụ, 15 trong trường hợp lớp vật lý OFDM. Trạm đợi cho đến khi kênh idle, bằng cách cảm thấy không có tín hiệu trong một thời gian ngắn (gọi là DIFS, như chúng tôi giải thích dưới đây) và đếm ngược các khe idle, tạm dừng khi gửi khung. Nó gửi khung của nó khi bộ đếm đến 0. Nếu khung đi qua, đích gửi ngay một lời xác nhận ngắn. Thiếu một lời xác nhận được suy ra là một lỗi, dù là va chạm hay không. Trong trường hợp này, người gửi nhân đôi khoảng thời gian lùi lại và thử lại, tiếp tục với sự lùi lại hàm mũ như trong Ethernet cho đến khi frame đã được truyền thành công hoặc đạt được số lần truyền lại tối đa.

Một ví dụ về dòng thời gian được minh họa trong Hình 4-25. Trạm A là trạm đầu tiên gửi khung hình. Trong khi A gửi, trạm B và trạm C sẵn sàng gửi. Họ thấy kênh đang bận và chờ nó trở nên nhàn rỗi. Ngay sau khi A nhận được thông báo, kênh sẽ nhàn rỗi. Tuy nhiên, thay vì gửi ngay một khung hình và va chạm, B và C đều thực hiện một cú lùi. C chọn một cú lùi ngắn, và do đó gửi trước. B tạm dừng quá trình đếm ngược trong khi cảm thấy C đang sử dụng kênh, và tiếp tục sau khi C nhận được thông báo. B nhanh chóng hoàn thành cú lùi và gửi khung hình.

![](images/8c8534d93a525c75cc234e5148998cab8f437bafa835e3bc860902197ea9d87a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trạm A"] -->|A gửi tới D Ack| B["Dữ liệu"]
B --> C["B sẵn sàng gửi"]
C --> D["Chờ thời gian chờ không hoạt động"]
D --> E["Dữ liệu"]
E --> F["B gửi tới D Ack"]
F --> G["D acks B"]
G --> H["Phần còn lại"]
H --> I["Dữ liệu"]
I --> J["C sẵn sàng gửi"]
J --> K["Chờ thời gian chờ không hoạt động"]
K --> L["Dữ liệu"]
L --> M["C gửi tới D Ack"]
M --> N["D acks C"]
N --> O["Thời gian"]
```
</details>

Hình 4-25. Gửi khung với CSMA/CA.

So với Ethernet, có hai khác biệt chính. Thứ nhất, bắt đầu các backoff sớm giúp tránh được va chạm. Sự tránh này rất đáng giá vì va chạm rất tốn kém, vì toàn bộ frame được truyền đi ngay cả khi có va chạm xảy ra. Thứ hai, sự thừa nhận được dùng để suy luận ra va chạm vì không thể phát hiện ra va chạm.

Chế độ hoạt động này được gọi là DCF (Distributed Coordination Function) bởi vì mỗi trạm hoạt động độc lập, không có bất kỳ loại điều khiển trung tâm nào.Tiêu chuẩn này cũng bao gồm một chế độ hoạt động bổ sung tuỳ chọn gọi là PCF (Point

Chức năng điều phối-trong đó điểm truy cập kiểm soát tất cả các hoạt động trong tế bào của nó, giống như một trạm cơ sở tế bào.Tuy nhiên, PCF không được sử dụng trong thực tế vì thông thường không có cách nào để ngăn chặn các trạm trong mạng khác gần đó truyền tải lưu lượng cạnh tranh.

Vấn đề thứ hai là phạm vi truyền dẫn của các trạm khác nhau có thể khác nhau. Với một dây dẫn, hệ thống được thiết kế sao cho tất cả các trạm đều có thể nghe được lẫn nhau. Với sự phức tạp của việc truyền dẫn sóng RF, tình huống này không đúng với các trạm không dây. Do đó, có thể nảy sinh những tình huống như vấn đề đầu cuối ẩn đã đề cập ở trên và được minh họa lại trong Hình 4-26 (a ). Vì không phải tất cả các trạm đều nằm trong phạm vi vô tuyến của nhau, nên việc truyền dẫn diễn ra ở một phần của ô có thể không được nhận ở nơi khác trong cùng ô. Trong ví dụ này, trạm C đang truyền đến trạm B. Nếu A cảm nhận được kênh, nó sẽ không nghe thấy gì và sẽ kết luận sai rằng bây giờ nó có thể bắt đầu truyền đến B. Quyết định này dẫn đến một sự va chạm.

![](images/51d37dc89635cb7e3a3805dfa0e5e37556c294c85845b9345d08397e516f710e.jpg)  
Hình 4-26. (a) Vấn đề đầu cuối ẩn. (b) Vấn đề đầu cuối lộ ra.

Tình huống nghịch đảo là bài toán đầu cuối đã lộ ra, được minh họa trong Hình 4-26 (b ). Ở đây, B muốn gửi đến C, vì vậy nó lắng nghe kênh. Khi nó nghe một cuộc truyền phát, nó kết luận sai rằng nó có thể không gửi đến C, mặc dù A có thể thực sự đang truyền đến D (không được hiển thị ). Quyết định này lãng phí cơ hội truyền phát.

Để giảm bớt sự mơ hồ về việc trạm nào đang gửi, 802.11 định nghĩa cảm biến kênh bao gồm cả cảm biến vật lý lẫn cảm biến ảo. Cảm biến vật lý chỉ đơn giản là kiểm tra phương tiện để xem có tín hiệu hợp lệ hay không. Với cảm biến ảo, mỗi trạm giữ một bản ghi logic về thời gian kênh được sử dụng bằng cách theo dõi NAV (Vectơ phân bổ mạng lưới ). Mỗi khung mang một trường NAV cho biết trình tự của khung này sẽ mất bao lâu để hoàn thành. Các trạm nghe được khung này biết rằng kênh sẽ bận rộn trong khoảng thời gian được NAV chỉ ra, bất kể chúng có cảm nhận được tín hiệu vật lý hay không. Chẳng hạn, trạm cảm biến ảo có thể cảm nhận được một tín hiệu vật lý nào đó.

NAV của một khung dữ liệu bao gồm thời gian cần thiết để gửi một lời xác nhận. Tất cả các trạm nghe khung dữ liệu sẽ trì hoãn trong thời gian xác nhận, dù có nghe được lời xác nhận hay không. Về cơ bản, NAV hoạt động như một bộ đếm ngược, trong thời gian đó người gửi giả định rằng kênh đang bận. Trong 802.11, đơn vị của NAV là micro giây. Trong các triển khai dày đặc, NAV được đặt bởi một người gửi có thể được đặt lại bởi những người gửi khác trong cùng phạm vi truyền dẫn, do đó gây ra va chạm và hiệu suất dưới tối ưu. Để giảm thiểu hiệu ứng này, 802.11ax giới thiệu hai NAV; một NAV được sửa đổi bởi các khung tương ứng với các khung mà trạm liên kết, và NAV thứ hai được sửa đổi bởi các khung mà trạm nghe được nhưng bắt nguồn từ các mạng chồng chéo.

Một cơ chế RTS/CTS tùy chọn dùng NAV để ngăn chặn thiết bị cuối gửi khung cùng lúc với thiết bị cuối ẩn. Nó được hiển thị trong Hình 4-27. Trong ví dụ này, A muốn gửi đến B. C là một trạm trong phạm vi của A (và có thể trong phạm vi của B, nhưng không quan trọng). D là một trạm trong phạm vi của B nhưng không phải trong phạm vi của A.

![](images/e11f78198a7d692d1a4553e5e88208ddf43c354626934eab8fa5b2c7fe68cc43.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["RTS"] --> B["CTS"]
B --> C["NAV"]
D["Dữ liệu"] --> E["ACK"]
C --> F["NAV"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#ffc,đột quỵ:#333
kiểu F điền:#fcc,đột quỵ:#333
```
</details>

Hình 4-27. Cảm biến kênh ảo sử dụng CSMA/CA.

Giao thức bắt đầu khi A quyết định muốn gửi dữ liệu cho B. A bắt đầu bằng cách gửi khung RTS cho B để xin phép gửi nó một khung. Nếu B nhận được yêu cầu này, nó trả lời bằng khung CTS để chỉ ra kênh đã rõ để gửi. Khi nhận được CTS, A gửi khung của nó và bắt đầu bộ đếm thời gian ACK. Khi nhận đúng khung dữ liệu, B trả lời bằng khung ACK, hoàn tất trao đổi. Nếu bộ đếm thời gian ACK hết hạn trước khi ACK trở lại nó, nó bị xử lý như một sự va chạm và toàn bộ giao thức được chạy lại sau khi thoát.

Bây giờ chúng ta hãy xem xét trao đổi này từ các quan điểm của C và D. C nằm trong phạm vi của A, vì vậy nó có thể nhận được khung RTS. Nếu nó nhận được, nó nhận ra rằng ai đó sẽ gửi dữ liệu sớm. Từ thông tin cung cấp trong yêu cầu RTS, nó có thể ước tính chuỗi sẽ mất bao lâu, bao gồm cả ACK cuối cùng. Vì vậy, vì lợi ích của tất cả mọi người, nó từ chối truyền bất cứ điều gì cho đến khi trao đổi hoàn thành. Nó làm như vậy bằng cách cập nhật hồ sơ của NAV để chỉ ra rằng kênh đang bận, như trong Hình 4-27. D không nghe RTS, nhưng nó nghe CTS, vì vậy nó cũng cập nhật NAV của nó. Lưu ý rằng tín hiệu NAV không được truyền; chúng chỉ là lời nhắc nhở nội bộ để giữ im lặng trong một khoảng thời gian nhất định.

Tuy nhiên, RTS/CTS nghe có vẻ tốt về lý thuyết, nhưng nó lại là một trong những thiết kế ít có giá trị trong thực tế. Có một số lý do khiến nó hiếm khi được sử dụng. Nó không hỗ trợ cho các khung hình ngắn (được gửi thay cho RTS) hoặc cho AP (mà mọi người đều có thể nghe thấy theo định nghĩa ). Trong các trường hợp khác, nó chỉ làm chậm hoạt động. RTS/CTS trong 802.11 có chút khác biệt so với giao thức MACA mà chúng ta thấy trong Mục 4.2, vì mọi người nghe RTS hoặc CTS đều im lặng trong thời gian cho phép ACK đi qua mà không va chạm. Vì vậy, nó không hỗ trợ các đầu cuối lộ ra như MACA, chỉ hỗ trợ các đầu cuối ẩn. Thường thì chỉ có vài đầu cuối ẩn, và CSMA/CA đã giúp họ bằng cách làm chậm các trạm truyền không thành công, bất kể nguyên nhân là gì, để tăng khả năng truyền thành công.

CSMA/CA với cảm biến vật lý và ảo là cốt lõi của giao thức 802.11. Tuy nhiên, có một số cơ chế khác đã được phát triển đi kèm với nó. Mỗi cơ chế này được thúc đẩy bởi nhu cầu hoạt động thực tế, vì vậy chúng tôi sẽ xem xét ngắn gọn về chúng.

Nhu cầu đầu tiên chúng ta sẽ xem xét là độ tin cậy. Trái với mạng có dây, mạng không dây ồn ào và không đáng tin cậy, một phần không nhỏ là do sự nhiễu từ các thiết bị khác, chẳng hạn như lò vi sóng, vốn cũng sử dụng băng tần ISM không được cấp phép. Việc sử dụng các tín hiệu nhận và truyền lại không giúp ích gì nếu ngay từ đầu xác suất truyền được một khung hình là nhỏ.

Chiến lược chính được dùng để tăng khả năng truyền thành công là giảm tốc độ truyền. Tốc độ chậm hơn sử dụng các điều chế mạnh hơn, có nhiều khả năng nhận chính xác hơn đối với tỷ lệ tín hiệu/nhiễu đã cho. Nếu mất quá nhiều khung hình, một trạm có thể giảm tốc độ. Nếu các khung hình được truyền đi mà ít bị mất, một trạm đôi khi có thể kiểm tra tốc độ cao hơn để xem có nên sử dụng nó hay không.

Một chiến lược khác để cải thiện cơ hội khung nhận được thông qua không bị hư hại là gửi các khung ngắn hơn.Nếu xác suất của bất kỳ bit nào bị lỗi là p, xác suất của một khung n-bit được nhận hoàn toàn chính xác là

/$(1 - p)^{n}$
/
. Ví dụ, đối với

/$p = 10^{-4}$
/
, xác suất nhận đúng một frame Ethernet đầy đủ (12.144 bit) là dưới 30 %. Phần lớn các frame sẽ bị mất. Nhưng nếu các frame chỉ dài bằng 1/3 (4048 bit) thì 2/3 trong số chúng sẽ nhận đúng. Giờ thì hầu hết các frame sẽ qua được và sẽ cần ít truyền lại hơn.

Các khung ngắn hơn có thể được thực hiện bằng cách giảm kích cỡ tối đa của thông điệp được chấp nhận từ lớp mạng. Ngoài ra, 802.11 cho phép các khung được chia thành các mảnh nhỏ hơn, gọi là mảnh, mỗi mảnh có tổng kiểm tra riêng. Kích cỡ mảnh không được cố định bởi tiêu chuẩn, nhưng là một tham số có thể được điều chỉnh bởi AP. Các mảnh được đánh số riêng lẻ và được thừa nhận bằng giao thức dừng-và-chờ (tức là người gửi không thể gửi mảnh).

/$k + 1$
/
Khi kênh đã được thu nhận, nhiều mảnh được gửi đi như một vụ nổ. Chúng đi hết mảnh này đến mảnh khác với một sự xác nhận (và có thể truyền lại) ở giữa, cho đến khi toàn bộ khung hình đã được gửi thành công hoặc thời gian truyền đạt đạt đến mức tối đa cho phép. Cơ chế NAV mô tả ở trên giữ cho các trạm khác im lặng chỉ cho đến khi

tiếp theo ghi nhận, nhưng một cơ chế khác (xem bên dưới) được sử dụng để cho phép một vụ nổ các mảnh được gửi mà không cần các trạm khác gửi một khung ở giữa.

Nhu cầu thứ hai chúng ta sẽ thảo luận là tiết kiệm điện. Tuổi thọ pin luôn là một vấn đề với các thiết bị không dây di động. Tiêu chuẩn 802.11 chú ý đến vấn đề quản lý điện để khách hàng không cần lãng phí điện khi họ không có thông tin để gửi cũng như nhận.

Cơ chế cơ bản để tiết kiệm điện được xây dựng trên các khung đèn hiệu.Đèn hiệu là các chương trình phát sóng định kỳ bởi AP (ví dụ, cứ sau 100 msec). các khung quảng cáo sự hiện diện của AP cho khách hàng và mang các tham số hệ thống, chẳng hạn như định danh của AP, thời gian, bao lâu cho đến đèn hiệu tiếp theo và cài đặt bảo mật.

Khách hàng có thể đặt bit quản lý năng lượng trong các khung mà họ gửi đến AP để thông báo rằng họ đang bước vào chế độ tiết kiệm năng lượng. Trong chế độ này, khách hàng có thể ngủ và AP sẽ đệm lưu lượng dành riêng cho nó. Để kiểm tra lưu lượng đến, khách hàng thức dậy cho mỗi đèn hiệu và kiểm tra bản đồ lưu lượng được gửi như một phần của đèn hiệu. Bản đồ này cho khách hàng biết nếu có lưu lượng đệm. Nếu vậy, khách hàng gửi một thông báo thăm dò đến AP, sau đó gửi lưu lượng đệm. Khách hàng sau đó có thể ngủ lại cho đến khi đèn hiệu tiếp theo được gửi đi.

Một cơ chế tiết kiệm điện khác, gọi là APSD (Automatic Power Save Delivery), đã được thêm vào 802.11 vào năm 2005. Với cơ chế mới này, AP đệm các khung và gửi chúng cho khách ngay sau khi khách gửi khung cho AP. Khách sau đó có thể ngủ cho đến khi nó có nhiều lưu lượng hơn để gửi (và nhận ). Cơ chế này hoạt động tốt cho các ứng dụng như VoIP có lưu lượng thường xuyên ở cả hai hướng. Ví dụ, một điện thoại không dây VoIP có thể sử dụng nó để gửi và nhận khung cứ sau 20 msec, thường xuyên hơn nhiều so với khoảng thời gian đèn hiệu 100 msec, trong khi ngủ giữa chừng.

Nhu cầu thứ ba và cuối cùng chúng ta cần xem xét là chất lượng dịch vụ. Khi lưu lượng VoIP trong ví dụ trên cạnh tranh với lưu lượng ngang hàng, lưu lượng VoIP sẽ bị ảnh hưởng. Nó sẽ bị trì hoãn do cạnh tranh với lưu lượng ngang hàng băng thông rộng, mặc dù băng thông VoIP thấp. Sự trì hoãn này có thể làm giảm chất lượng cuộc gọi thoại. Để ngăn chặn sự xuống cấp này, chúng tôi muốn lưu lượng VoIP đi trước lưu lượng ngang hàng, vì nó được ưu tiên cao hơn.

IEEE 802.11 có một cơ chế thông minh để cung cấp loại chất lượng dịch vụ này, được giới thiệu như là một tập mở rộng dưới tên 802.11e năm 2005. Nó hoạt động bằng cách mở rộng CSMA/CA với khoảng thời gian được xác định cẩn thận giữa các khung. Sau khi một khung đã được gửi đi, cần một khoảng thời gian chờ nhất định trước khi bất kỳ trạm nào có thể gửi một khung để kiểm tra xem kênh đó không còn được dùng nữa. Thủ thuật là xác định khoảng thời gian khác nhau cho các kiểu khung khác nhau.

Năm khoảng thời gian được mô tả trong Hình 4-28. Khoảng thời gian giữa các khung dữ liệu thông thường được gọi là DIFS (DCF InterFrame Spacing ). Bất kỳ trạm nào cũng có thể cố gắng có được kênh để gửi một khung mới sau khi phương tiện đã được nhàn rỗi cho DIFS. Các quy tắc tranh chấp thông thường được áp dụng, và có thể cần lùi lại theo hàm mũ nhị phân nếu xảy ra va chạm. Khoảng thời gian ngắn nhất là SIFS (Short InterFrame Spacing ). Nó được sử dụng

Ví dụ bao gồm cho phép người nhận gửi ACK, các chuỗi khung điều khiển khác như RTS và CTS, hoặc cho phép người gửi truyền một loạt các mảnh vỡ.Gửi mảnh tiếp theo sau khi chỉ chờ SIFS là điều ngăn chặn một trạm khác nhảy vào với một khung ở giữa trao đổi.

![](images/a81f7730faeccea7480fc1c1e65e86d07b4eb0ffc4198b24a1bb641cd5e041db.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
SIFS --> AIFS1
AIFS1 --> DIFS
DIFS --> AIFS4
AIFS4 --> EIFS
EIFS -->|Đã khôi phục xong khung hình lỗi| DIFS
DIFS -->|Khung DCF thông thường tại đây| AIFS1
AIFS1 -->|Khung có mức độ ưu tiên cao tại đây| SIFS
SIFS -->|Control frame hoặc đoạn kế tiếp có thể được gửi tới đây| IIFS1
IIFS1 -->|ACK| SIFS
kiểu SIFS điền:#f9f,đột quỵ:#333
kiểu điền IIFS:#ccf,đột quỵ:#333
```
</details>

Hình 4-28. Khoảng cách giữa các khung trong 802.11.

Hai khoảng thời gian AIFS (Không gian khung liên tục) cho thấy các ví dụ về hai mức độ ưu tiên khác nhau.

/$\mathrm{AIFS}_1$
/
( AP) có thể dùng nó để di chuyển giọng nói hay lưu lượng ưu tiên cao đến đầu dòng. AP sẽ đợi một khoảng thời gian ngắn hơn trước khi gửi lưu lượng giọng nói, và do đó gửi trước lưu lượng thông thường. Khoảng thời gian dài, AP sẽ gửi lưu lượng giọng nói đến đầu dòng.

/$\mathrm{AIFS}_4$
/
, lớn hơn DIFS. Nó được dùng cho lưu lượng nền có thể hoãn lại cho đến sau lưu lượng thông thường. AP sẽ đợi một khoảng thời gian dài hơn trước khi gửi lưu lượng này, cho lưu lượng thông thường cơ hội để truyền trước. Cơ chế chất lượng dịch vụ hoàn chỉnh xác định bốn mức ưu tiên khác nhau có các tham số khởi động lại khác nhau cũng như các tham số nhàn rỗi khác nhau.

Khoảng thời gian cuối cùng, EIFS (Extended InterFrame Spacing), chỉ được sử dụng bởi một trạm vừa nhận được một khung hình xấu hoặc không rõ, để báo cáo vấn đề.Ý tưởng là vì người nhận có thể không biết gì về những gì đang xảy ra, nên chờ một thời gian để tránh can thiệp vào cuộc đối thoại đang diễn ra giữa hai trạm.

Một phần nữa của chất lượng phần mở rộng dịch vụ là khái niệm TXOP hay cơ hội truyền tải. Cơ chế CSMA/CA ban đầu cho phép các trạm gửi một khung hình tại một thời điểm. Thiết kế này ổn cho đến khi phạm vi tỷ lệ tăng lên. Với 802.11a/g, một trạm có thể gửi 6 Mbps và một trạm khác gửi 54 Mbps. Mỗi trạm nhận được một khung hình, nhưng trạm 6-Mbps mất 9 lần thời gian (bỏ qua chi phí cố định) để gửi khung hình của nó như trạm 54 Mbps. Sự chênh lệch này gây ra một tác dụng phụ không may là làm chậm một người gửi nhanh, người đang cạnh tranh với một người gửi chậm, xuống gần bằng với người gửi chậm. Ví dụ, một lần nữa bỏ qua chi phí cố định, khi gửi riêng những người gửi 6-Mbps và 54-Mbps sẽ nhận được tỷ lệ riêng, nhưng khi gửi chung chúng sẽ nhận được trung bình 5,4 Mbps. Đó là một sự trừng phạt nặng nề cho người gửi nhanh. Vấn đề này được gọi là sự bất thường tỷ lệ (Heusse et al. , 2003).

Với các cơ hội truyền tải, mỗi trạm nhận được một lượng thời gian phát sóng bằng nhau, không phải một số khung hình bằng nhau. Trạm nào gửi với tốc độ cao hơn cho thời gian phát sóng của họ sẽ có thông lượng cao hơn. Trong ví dụ của chúng ta, khi gửi cùng nhau các bộ gửi 6Mbps và 54Mbps sẽ có 3 Mbps và 27 Mbps, tương ứng.

# 4.4.4 Cấu trúc khung 802.11

Tiêu chuẩn 802.11 định nghĩa ba lớp khác nhau của khung trên không: dữ liệu, điều khiển, và quản lý. Mỗi lớp này có một tiêu đề với nhiều trường được sử dụng trong lớp con MAC. Ngoài ra, có một số tiêu đề được sử dụng bởi lớp vật lý, nhưng chúng chủ yếu liên quan đến các kỹ thuật điều chế được sử dụng, vì vậy chúng ta sẽ không thảo luận về chúng ở đây.

Chúng ta sẽ xem định dạng của khung dữ liệu làm ví dụ. Nó được hiển thị trong Hình 4-29. Trước tiên đến trường điều khiển Khung, được tạo thành từ 11 trường con. Trường đầu tiên là phiên bản Giao thức, đặt thành 00. Nó ở đó để cho phép các phiên bản 802.11 trong tương lai hoạt động cùng lúc trong cùng ô. Tiếp theo đến trường Kiểu (dữ liệu, điều khiển hay quản lý) và Trường Con (v. d. RTS hay CTS ). Đối với một khung dữ liệu thông thường (không có chất lượng dịch vụ) chúng được đặt thành 10 và 0000 theo hệ nhị phân. Các bit Tới DS và Từ DS được đặt để chỉ ra khung đi đến hay đến từ mạng kết nối với AP, được gọi là hệ thống phân phối. Bit Nhiều mảnh hơn có nghĩa là sẽ có nhiều mảnh hơn theo. Bit Thử lại đánh dấu sự truyền lại của một khung đã gửi trước đó. Bit Quản lý Năng lượng ngụ ý người gửi đang vào chế độ tiết kiệm năng lượng. Bit Nhiều dữ liệu ngụ ý người gửi có thêm khung cho người nhận. Bit Khung được Bảo vệ ngụ ý thân khung đã được mã hoá để bảo mật. Chúng ta sẽ thảo luận ngắn gọn về tính bảo mật trong phần tiếp theo. Cuối cùng, bit Trật tự ngụ ý người nhận rằng lớp cao hơn mong đợi chuỗi khung đến đúng thứ tự.

![](images/18f82e3b6c71988b2c03aaf8ce265d30708f57eb5b5238b05aceb8877905b304.jpg)  
Hình 4-29. Định dạng của khung dữ liệu 802.11.

Trường thứ hai của khung dữ liệu, trường Thời gian, cho biết khung và sự thừa nhận của nó sẽ chiếm kênh trong bao lâu, được đo bằng micro giây.Nó có mặt trong tất cả các loại khung, bao gồm cả các khung điều khiển, và là những gì các trạm sử dụng để quản lý cơ chế NAV.

Tiếp theo là địa chỉ. Các khung dữ liệu được gửi đến hay từ một AP có ba địa chỉ, tất cả đều ở định dạng chuẩn IEEE 802. Địa chỉ đầu tiên là địa chỉ nhận, và địa chỉ thứ hai là địa chỉ phát. Rõ ràng là chúng cần thiết, nhưng địa chỉ thứ ba để làm gì? Ghi nhớ rằng AP chỉ đơn giản là một điểm chuyển tiếp cho các khung khi chúng di chuyển giữa một máy khách và một điểm khác trên mạng, có lẽ là một máy khách ở xa hay một cổng Internet. Địa chỉ thứ ba cho điểm cuối ở xa này.

Trường Trình tự đánh số khung để có thể phát hiện các bản sao. Trong số 16 bit sẵn sàng, 4 nhận diện mảnh, và 12 mang một số được nâng cấp với mỗi lần truyền mới. Trường Dữ liệu chứa trọng tải, lên đến 2312 byte. Byte đầu tiên của trọng tải này có dạng được gọi là LLC (Logical Link Control ). Lớp này là lớp keo nhận diện giao thức lớp cao hơn (v. d. IP) mà trọng tải nên được truyền qua. Cuối cùng là chuỗi kiểm tra Khung, cùng một CRC 3

Các khung quản lý có cùng định dạng với các khung dữ liệu, cộng với định dạng phần dữ liệu thay đổi theo kiểu con (v. d. tham số trong các khung đèn hiệu).

# 4.4.5 Dịch vụ

Tiêu chuẩn 802.11 xác định các dịch vụ mà khách hàng, các điểm truy cập và mạng kết nối chúng phải là mạng LAN không dây phù hợp.Tiêu chuẩn 802.11 cung cấp các dịch vụ khác nhau.

# Liên kết và phân phối dữ liệu

Dịch vụ liên kết được dùng bởi đài di động để kết nối với AP. Thường thì nó được dùng ngay sau khi đài di chuyển trong phạm vi vô tuyến của AP. Khi đến nơi, đài tìm hiểu nhận dạng và khả năng của AP, hoặc từ khung đèn hiệu hoặc hỏi trực tiếp AP. Khả năng bao gồm hỗ trợ tốc độ dữ liệu, sắp xếp an ninh, khả năng tiết kiệm điện, hỗ trợ chất lượng dịch vụ, v. v. Thông điệp đèn hiệu của AP cũng có một SSID (Service Set IDentifier) mà nhiều người thường nghĩ là tên mạng. Đài gửi một yêu cầu liên kết với AP; AP có thể chấp nhận hoặc từ chối yêu cầu đó. Trong khi đèn hiệu luôn luôn được phát sóng, SSID có thể hoặc không được phát sóng. Nếu SSID không được phát sóng, đài phải biết (hoặc tìm ra) tên để liên kết với AP đó.

Sự tái phân ly cho phép một trạm thay đổi AP ưa thích của nó. Điều này rất hữu ích cho các trạm di động chuyển từ AP này sang AP khác trong cùng một mạng LAN 802.11 mở rộng, giống như sự bàn giao trong mạng di động. Nếu được sử dụng đúng, không có dữ liệu nào sẽ bị mất do sự bàn giao. (Nhưng 802.11, giống như Ethernet, là một dịch vụ tốt nhất.)

Không đưa ra sự đảm bảo giao hàng. Hoặc trạm hoặc AP cũng có thể tách rời, kết thúc quan hệ. Một trạm nên dùng dịch vụ này trước khi tắt hay rời mạng. AP có thể dùng nó trước khi đi xuống để bảo trì. Tiêu chuẩn 802.11w thêm xác thực vào các khung tách rời.

Khi các khung đến AP, dịch vụ phân phối xác định cách định tuyến chúng. Nếu đích là cục bộ với AP, các khung có thể được gửi ra trực tiếp qua không khí. Nếu không, chúng sẽ phải được chuyển tiếp qua mạng có dây. Dịch vụ tích hợp xử lý bất cứ sự dịch nào cần thiết để một khung được gửi ra ngoài mạng LAN 802.11, hoặc đến từ bên ngoài mạng LAN 802.11. Trường hợp thường gặp ở đây là kết nối mạng LAN không dây với Internet.

Truyền dữ liệu là tất cả, vì thế 802.11 tự nhiên cung cấp một dịch vụ truyền dữ liệu. Dịch vụ này cho phép các trạm truyền và nhận dữ liệu bằng các giao thức đã mô tả ở đầu chương này. Vì 802.11 được mô hình hóa trên Ethernet nên truyền qua Ethernet không được đảm bảo là có thể truyền được dữ liệu.

/$100\%$
/
đáng tin cậy, truyền trên 802.11 cũng không đảm bảo đáng tin cậy. Các lớp cao hơn phải xử lý phát hiện và sửa lỗi.

# Bảo mật và quyền riêng tư

Trạm cũng phải xác thực trước khi gửi ảnh qua AP, nhưng xác thực được xử lý theo cách khác nhau tuỳ thuộc vào lựa chọn chương trình bảo mật.Nếu mạng 802.11 "mở", bất cứ ai cũng được phép sử dụng nó.Nếu không, cần có thông tin xác thực.

Một cách tiếp cận xác thực phổ biến, WPA2 (WiFi Protected Access 2), thực hiện bảo mật như được định nghĩa trong chuẩn 802.11i. (WPA là sơ đồ tạm thời thực hiện một tập con của 802.11i. Bỏ qua nó và đi thẳng đến sơ đồ hoàn chỉnh.) Với WPA2, AP có thể nói chuyện với một máy phục vụ xác thực có cơ sở dữ liệu tên người dùng và mật khẩu để xác định xem trạm có được phép truy cập mạng hay không. Một cách khác,

Một cách xác thực khác thường dùng trong mạng doanh nghiệp là 802.1X, thực hiện cách xác thực dựa vào cổng. 802.1X dựa vào xác thực tập trung (ví dụ, xác thực thiết bị với máy chủ tập trung), tạo khả năng kiểm soát truy cập tinh vi hơn, kế toán, thanh toán và phân bổ. Trạm đang xác thực đôi khi được gọi là bộ giảm giá; thiết bị này xác thực mạng thông qua bộ xác thực, liên kết với máy chủ xác thực. 802.1X dựa vào khung xác thực EAP (Giao thức xác thực nâng cao) Khung EAP định nghĩa hơn 50 phương thức khác nhau để thực hiện xác thực, nhưng các phương thức phổ biến bao gồm EAP-TLS, thực hiện xác thực dựa trên chứng nhận; EAP-TTLS và PEAP, cho phép khách hàng liên kết bằng một cổng.

Nhiều phương pháp khác nhau, bao gồm xác thực dựa trên mật khẩu; và EAP-SIM, theo đó điện thoại di động có thể xác thực bằng SIM. 802.1X có nhiều ưu điểm so với WPA đơn giản, chẳng hạn như khả năng thực hiện kiểm soát truy cập hạt mịn dựa trên người dùng, nhưng nó yêu cầu cơ sở hạ tầng chứng chỉ để quản trị.

Người tiền nhiệm của WPA được gọi là WEP (Wired Equivalent Privacy-Bảo mật tương đương có dây ). Với chương trình này, việc xác thực bằng khóa được chia sẻ sẵn xảy ra trước khi kết hợp. WEP hiện được biết đến rộng rãi là không an toàn và không còn được sử dụng hiệu quả. Chứng minh thực tế đầu tiên về việc WEP bị phá vỡ là khi Adam Stubblefield là thực tập sinh mùa hè tại A T&T (Stubblefield et al., 2002 ). Anh đã có thể mã hóa và kiểm

Với WEP bị hỏng và WPA bị phản đối, lần thử tiếp theo là WPA2. Nó sử dụng một dịch vụ bảo mật quản lý các chi tiết mã hoá và giải mã. Thuật toán mã hoá cho WPA2 dựa trên AES (Advanced Encryption Standard - Tiêu chuẩn mã hoá tiên tiến), một tiêu chuẩn của chính phủ Hoa Kỳ được phê duyệt năm 2002. Các khoá được sử dụng để mã hoá được xác định trong thủ tục xác thực. Thật không may, WPA2 đã bị hỏng vào năm 2017 (V

# Ưu tiên và kiểm soát nguồn

Để xử lý lưu lượng với các ưu tiên khác nhau, có một dịch vụ lập lịch lưu lượng QoS. Nó sử dụng các giao thức mà chúng tôi đã mô tả để ưu tiên lưu lượng thoại và video so với nỗ lực tốt nhất và lưu lượng nền. Một dịch vụ đồng hành cũng cung cấp đồng bộ hóa bộ đếm thời gian tầng cao hơn. Điều này cho phép các trạm phối hợp hành động của họ, có thể hữu ích cho xử lý phương tiện.

Cuối cùng, có hai dịch vụ giúp các trạm quản lý việc sử dụng quang phổ của họ. Dịch vụ điều khiển điện năng truyền dẫn cung cấp cho các trạm thông tin họ cần để đáp ứng các giới hạn quy định về điện năng truyền dẫn khác nhau giữa các khu vực. Dịch vụ lựa chọn tần số động cung cấp cho các trạm thông tin họ cần để tránh truyền trên các tần số trong dải tần 5 GHz đang được sử dụng cho radar ở gần.

Với các dịch vụ này, 802.11 cung cấp một bộ chức năng phong phú để kết nối các khách hàng di động gần đó với Internet. Đó là một thành công lớn, và tiêu chuẩn này đã được sửa đổi nhiều lần để thêm nhiều chức năng hơn. Để biết tiêu chuẩn này đã ở đâu và nó đang hướng đến đâu, xem Hiertz et al. (2010).

# 4.5 BLUETOOTH

Năm 1994, công ty LM Ericsson của Thuỵ Điển bắt đầu quan tâm đến việc kết nối điện thoại di động của mình với các thiết bị khác (ví dụ: máy tính xách tay) mà không cần cáp.Cùng với bốn công ty khác (IBM, Intel, Nokia và Toshiba), họ đã thành lập một SIG (Special SIG).

Interest Group, hay consortium, vào năm 1998 phát triển một tiêu chuẩn không dây để kết nối các thiết bị điện toán và truyền thông bằng cách sử dụng radio không dây tầm ngắn, năng lượng thấp và rẻ tiền.Dự án được đặt tên là Bluetooth, theo tên của Harald Blaatand (Bluetooth) II (940-981), một vị vua Viking đã thống nhất (chinh phục) Đan Mạch và Na Uy, cũng không cần cáp.

Bluetooth 1.0 được phát hành vào tháng 7 năm 1999, và kể từ đó, SIG chưa bao giờ nhìn lại. Tất cả các thiết bị điện tử tiêu dùng hiện nay đều sử dụng Bluetooth, từ điện thoại di động và máy tính xách tay đến tai nghe, máy in, bàn phím, chuột, máy chơi game, đồng hồ, máy nghe nhạc, thiết bị điều hướng và nhiều hơn nữa. Các giao thức Bluetooth cho phép các thiết bị này tìm và kết nối với nhau, một hành động được gọi là ghép đôi và truyền dữ liệu an toàn.

Các giao thức cũng đã phát triển trong thập kỷ qua. Sau khi các giao thức ban đầu ổn định, tốc độ dữ liệu cao hơn đã được thêm vào Bluetooth 2.0 vào năm 2004. Với bản phát hành 3.0 năm 2009, Bluetooth có thể được sử dụng để ghép nối thiết bị kết hợp với 802.11 để truyền dữ liệu có dung lượng cao. Bản phát hành 4.0 vào tháng 6 năm 2010 quy định hoạt động năng lượng thấp. Điều đó sẽ hữu ích cho những người không muốn thay pin thường xuyên trong tất cả các thiết bị xung quanh nhà.

Chúng ta sẽ xem xét các khía cạnh chính của Bluetooth 4.0 dưới đây vì đây vẫn là phiên bản được sử dụng rộng rãi nhất. Sau đó, chúng ta sẽ thảo luận về Bluetooth 5 và sự khác biệt của nó với Bluetooth 4.0 (chủ yếu là ở các khía cạnh nhỏ).

# 4.5.1 Kiến trúc Bluetooth

Chúng ta hãy bắt đầu nghiên cứu về hệ thống Bluetooth bằng cách khái quát sơ qua về những gì nó chứa đựng và mục đích của nó. Đơn vị cơ bản của hệ thống Bluetooth là piconet, bao gồm một nút điều khiển và tối đa bảy nút công nhân hoạt động trong khoảng cách 10 mét. Nhiều piconet có thể tồn tại trong cùng một phòng (lớn) và thậm chí có thể được kết nối thông qua một nút cầu tham gia vào nhiều piconet, như trong Hình 4-30. Một tập hợp các piconet kết nối với nhau được gọi là scatternet.

Ngoài bảy nút công nhân hoạt động trong piconet, có thể có tới 255 nút dừng trong mạng. Đây là những thiết bị mà bộ điều khiển đã chuyển sang trạng thái công suất thấp để giảm sự hao phí pin. Trong trạng thái dừng, một thiết bị không thể làm gì ngoại trừ phản ứng với một kích hoạt hoặc tín hiệu đèn hiệu từ bộ điều khiển. Hai trạng thái công suất trung gian nhỏ, giữ và ngửi, cũng tồn tại

The reason for the controller/worker design is that the designers intended to facilitate the implementation of complete Bluetooth chips for under \$5. The consequence of this decision is that the workers are fairly dumb, basically just doing whatever the controller tells them to do. At its heart, a piconet is a centralized TDM system, with the controller controlling the clock and determining which device gets to communicate in which time slot. All communication is between the controller and a worker; direct worker-worker communication is not possible.

![](images/6efc89b63d3d61c700d024658028da8c75b409e0389a15c2190794729a4318b2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
subgraph_Piconet_1["1"]
A["W"] --> B["C"]
C["W"] --> B
D["W"] --> B
E["Nhân viên tích cực"] --> B
F["W"] --> B
G["W"] --> B
kết thúc
subgraph_Piconet_2["2"]
H["W"] --> I["C"]
J["W"] --> Tôi
K["W"] --> Tôi
L["W"] --> Tôi
M["Nhân viên đỗ xe"] --> N["W"]
O["W"] --> N
P["Nhân viên cầu đường"] --> Q["W"]
kết thúc
```
</details>

Hình 4-30. Hai piconet có thể được kết nối để tạo thành một scatternet.

# 4.5.2 Ứng dụng Bluetooth

Hầu hết các giao thức mạng chỉ cung cấp các kênh giữa các thực thể giao tiếp và cho phép các nhà thiết kế ứng dụng xác định mục đích sử dụng. Ví dụ, 802.11 không chỉ rõ người dùng có nên sử dụng máy tính xách tay để đọc email, lướt web hay không. Ngược lại, Bluetooth SIG chỉ định các ứng dụng cụ thể cần hỗ trợ và cung cấp các chồng giao thức khác nhau cho mỗi ứng dụng. Tại thời điểm viết cuốn sách này, có hơn hai chục ứng dụng được gọi là hồ sơ. Thật không may, cách tiếp cận này dẫn đến một mức độ phức tạp rất lớn. Chúng tôi sẽ bỏ qua sự phức tạp ở đây nhưng sẽ xem xét ngắn gọn các hồ sơ để thấy rõ hơn những gì Bluetooth SIG đang cố gắng thực hiện với chúng.

Sáu trong số các cấu hình dành cho các mục đích sử dụng khác nhau của âm thanh và video. Ví dụ, cấu hình liên lạc cho phép hai điện thoại kết nối như bộ đàm. Tai nghe và cấu hình không dùng tay đều cung cấp giao tiếp bằng giọng nói giữa tai nghe và trạm gốc của nó, như có thể được sử dụng cho điện thoại không dùng tay trong khi lái xe. Các cấu hình khác là để phát âm thanh và video chất lượng âm thanh nổi, ví dụ, từ máy nghe nhạc di động đến tai nghe hoặc từ máy ảnh kỹ thuật số đến TV.

Cấu hình thiết bị giao diện con người dùng để kết nối bàn phím và chuột với máy tính. Các cấu hình khác cho phép điện thoại di động hoặc máy tính khác nhận hình ảnh từ máy ảnh hoặc gửi hình ảnh đến máy in. Có lẽ đáng quan tâm hơn là một cấu hình dùng điện thoại di động như một điều khiển từ xa cho TV (có khả năng Bluetooth).

Vẫn còn các cấu hình khác cho phép kết nối mạng. Cấu hình mạng cá nhân cho phép các thiết bị Bluetooth tạo thành một mạng ad-hoc hoặc truy cập từ xa một mạng khác, chẳng hạn như mạng LAN 802.11, thông qua một điểm truy cập. Cấu hình mạng quay số thực sự là động lực ban đầu cho toàn bộ dự án. Nó cho phép một máy tính xách tay kết nối với điện thoại di động có chứa modem tích hợp mà không cần sử dụng bất kỳ cáp nào, chỉ là tín hiệu vô tuyến.

Hồ sơ để trao đổi thông tin lớp cao hơn cũng đã được xác định. Hồ sơ đồng bộ hóa nhằm tải dữ liệu vào điện thoại di động khi nó rời khỏi nhà và thu thập dữ liệu từ nó khi nó trở về.

Chúng ta sẽ bỏ qua phần còn lại của các cấu hình, ngoại trừ đề cập rằng một số cấu hình đóng vai trò là khối xây dựng nên các cấu hình trên. Cấu hình truy cập chung, mà tất cả các cấu hình khác được xây dựng, cung cấp một cách thiết lập và duy trì các liên kết (liên kết) an toàn giữa bộ điều khiển và nhân viên. Các cấu hình chung khác xác định những điều cơ bản của trao đổi đối tượng và vận chuyển âm thanh và hình ảnh. Các cấu hình hữu ích được dùng rộng rãi cho các chức năng như mô phỏng một đường nối tiếp, đặc biệt hữu ích cho nhiều ứng dụng cũ.

Có thực sự cần thiết phải giải thích chi tiết tất cả các ứng dụng này và cung cấp các ngăn giao thức khác nhau cho mỗi ứng dụng? Có lẽ là không, nhưng có một số nhóm làm việc khác nhau đã nghĩ ra các phần khác nhau của tiêu chuẩn, và mỗi nhóm chỉ tập trung vào vấn đề cụ thể của mình và tạo ra hồ sơ riêng. Hãy nghĩ về điều này như Định luật Conway trong hành động. (Trong số ra tháng 4 năm 1968 của tạp chí Datamation, Melvin Conway đã quan sát thấy rằng nếu bạn giao cho n người viết trình biên dịch, bạn sẽ có một trình biên dịch n-pass, hay nói chung, cấu trúc phần mềm phản ánh cấu trúc của nhóm tạo ra nó.) Có lẽ sẽ có thể thoát được với hai ngăn giao thức thay vì 25, một để truyền tệp và một để truyền phát giao tiếp thời gian thực.

# 4.5.3 Ngăn xếp giao thức Bluetooth

Tiêu chuẩn Bluetooth có nhiều giao thức được nhóm lỏng lẻo thành các lớp được hiển thị trong Hình 4-31. Quan sát đầu tiên là cấu trúc không tuân theo mô hình OSI, mô hình TCP/IP, mô hình 802 hoặc bất kỳ mô hình nào khác.

![](images/4524a49bdf83742e9f006bcb8f9ea19d98f71edb1012118e333713c82dba93d5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Giao diện bộ điều khiển máy chủ"] --> B["Hồ sơ"]
B --> C["Ứng dụng"]
C --> D["RFcomm"]
C --> E["..."]
C --> F["Khám phá dịch vụ"]
B --> G["L2CAP"]
G --> H["Trình quản lý liên kết"]
H --> I["Kiểm soát liên kết (Băng cơ sở)"]
Tôi --> J["Radio"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
kiểu G điền:#fcc,đột quỵ:#333
kiểu H điền:#cff,đột quỵ:#333
kiểu tôi điền:#ffc,đột quỵ:#333
kiểu J điền:#fcc,đột quỵ:#333
```
</details>

Hình 4-31. Kiến trúc giao thức Bluetooth.

Lớp dưới cùng là lớp vô tuyến vật lý, tương ứng khá tốt với lớp vật lý trong các mẫu OSI và 802. Nó liên quan đến truyền dẫn và điều chế vô tuyến. Nhiều mối quan tâm ở đây phải làm cho hệ thống rẻ tiền để nó có thể trở thành một mặt hàng thị trường đại chúng.

Lớp điều khiển liên kết (hoặc baseband) có phần tương tự như lớp con MAC nhưng cũng bao gồm các yếu tố của lớp vật lý.Nó liên quan đến cách bộ điều khiển điều khiển khe thời gian và cách các khe này được nhóm thành khung.

Tiếp theo là hai giao thức sử dụng giao thức điều khiển liên kết. Trình quản lý liên kết xử lý việc thiết lập các kênh logic giữa các thiết bị, bao gồm quản lý nguồn, ghép nối và mã hoá, và chất lượng dịch vụ. Nó nằm dưới đường giao diện điều khiển chủ. Giao diện này là một sự thuận tiện để thực hiện: thông thường, các giao thức dưới đường sẽ được thực hiện trên một chip Bluetooth, và các giao thức trên đường sẽ được thực hiện trên thiết bị Bluetooth lưu trữ chip.

Giao thức liên kết phía trên dòng là L2CAP (Giao thức Thích ứng Kiểm soát Liên kết Hợp lý ). Nó khung các thông điệp có độ dài thay đổi và cung cấp độ tin cậy nếu cần thiết. Nhiều giao thức sử dụng L2CAP, chẳng hạn như hai giao thức tiện ích được hiển thị. Giao thức khám phá dịch vụ được sử dụng để định vị các dịch vụ trong mạng. Giao thức RFcomm (Truyền thông Tần số Vô tuyến) mô phỏng cổng nối tiếp tiêu chuẩn được tìm thấy trên máy tính để kết nối bàn phím, chuột và

Lớp trên cùng là nơi đặt các ứng dụng. Cấu hình được biểu diễn bằng hộp dọc vì mỗi cấu hình xác định một lát của ngăn xếp giao thức cho một mục đích riêng. Cấu hình đặc trưng, như cấu hình tai nghe, thường chứa chỉ những giao thức cần thiết bởi ứng dụng đó và không có giao thức khác. Ví dụ, cấu hình có thể bao gồm L2CAP nếu chúng có gói tin để gửi, nhưng bỏ qua L2CAP nếu chúng chỉ có một dòng ổn định các mẫu âm thanh.

Trong các phần tiếp theo, chúng tôi sẽ kiểm tra lớp vô tuyến Bluetooth và các giao thức liên kết khác nhau, vì chúng tương ứng với các cơ sở vật lý và MAC trong các ngăn xếp giao thức khác mà chúng tôi đã nghiên cứu.

# 4.5.4 Lớp vô tuyến Bluetooth

Lớp vô tuyến di chuyển bit từ bộ điều khiển sang bộ làm việc, hoặc ngược lại. Nó là một hệ thống công suất thấp với phạm vi 10 mét hoạt động trong cùng một băng tần ISM 2,4 GHz là 802,11. Băng tần được chia thành 79 kênh, mỗi kênh 1 MHz. Để cùng tồn tại với các mạng khác sử dụng băng tần ISM, phổ nhảy tần số được sử dụng. Có thể có tới 1600 bước nhảy/giây trên các khe với thời gian dừng 625-625 giây

/$\mu$
/
Tất cả các nút trong một piconet hop tần số đồng thời, theo thời gian khe và pseudorandom hop trình tự do bộ điều khiển ra lệnh.

Thật không may, hóa ra các phiên bản đầu tiên của Bluetooth và 802.11 đã can thiệp đủ để phá hỏng việc truyền tải của nhau. Một số công ty phản ứng bằng cách cấm hoàn toàn Bluetooth, nhưng cuối cùng một giải pháp kỹ thuật đã được đưa ra.

giải pháp là để Bluetooth điều chỉnh chuỗi nhảy của nó để loại trừ các kênh có tín hiệu RF khác. Quá trình này làm giảm nhiễu có hại. Nó được gọi là nhảy tần số thích ứng.

Ba hình thức điều chế được dùng để gửi bit trên một kênh. Sơ đồ cơ bản là sử dụng phím chuyển tần số để gửi ký hiệu 1 bit mỗi micro giây, cho tỷ lệ tổng dữ liệu là 1 Mbps. Tốc độ tăng cường được giới thiệu với phiên bản 2.0 của Bluetooth. Những tốc độ này sử dụng phím chuyển pha để gửi 2 hoặc 3 bit mỗi symbol, cho tỷ lệ tổng dữ liệu là 2 hoặc 3 Mbps. Tốc độ tăng cường chỉ được dùng trong phần dữ liệu của khung hình.

# 4.5.5 Lớp liên kết Bluetooth

Lớp điều khiển liên kết (hay băng cơ sở) là thứ gần nhất mà Bluetooth có so với lớp con MAC. Nó biến luồng bit thô thành khung và xác định một số định dạng khóa. Ở dạng đơn giản nhất, bộ điều khiển trong mỗi piconet xác định một chuỗi 625-

/$\mu$
/
Các khe thời gian sec, với việc truyền của bộ điều khiển bắt đầu ở các khe chẵn và truyền của công nhân bắt đầu ở các khe lẻ. Sơ đồ này là ghép kênh phân chia thời gian truyền thống, với bộ điều khiển nhận được một nửa các khe và công nhân chia sẻ nửa còn lại. Các khung có thể dài 1, 3 hoặc 5 khe. Mỗi khung có một phần trên 126 bit cho mã truy cập và tiêu đề, cộng với thời gian giải quyết là 250-260

/$\mu$
/
Các bộ điều khiển và nhân viên kết nối. Các bước nhảy chỉ xảy ra giữa các khung hình, không phải trong một khung hình. Kết quả là một khung 5-slot hiệu quả hơn nhiều so với khung 1-slot vì chi phí không đổi nhưng nhiều dữ liệu được gửi hơn.

Giao thức quản lý liên kết thiết lập các kênh logic, được gọi là liên kết, để mang khung giữa bộ điều khiển và một thiết bị công nhân đã phát hiện ra nhau. Một quy trình ghép đôi được thực hiện để đảm bảo rằng hai thiết bị được phép giao tiếp trước khi liên kết được sử dụng. Phương pháp ghép đôi cũ là cả hai thiết bị phải được cấu hình với cùng một PIN (Số nhận dạng cá nhân) bốn chữ số. PIN phù hợp là cách mỗi thiết bị biết rằng nó đang kết nối với đúng thiết bị từ xa. Tuy nhiên, những người dùng

Phương pháp ghép đôi đơn giản an toàn mới cho phép người dùng xác nhận rằng cả hai thiết bị đang hiển thị cùng một mật khẩu, hoặc quan sát mật khẩu trên một thiết bị và nhập nó vào thiết bị thứ hai. Phương pháp này an toàn hơn vì người dùng không phải chọn hoặc đặt mã PIN. Họ chỉ xác nhận một mật khẩu dài hơn, do thiết bị tạo ra. Tất nhiên, nó không thể được sử dụng trên một số thiết bị có đầu vào/đầu ra hạn chế, chẳng hạn như tai nghe không có tay.

Khi việc ghép đôi hoàn tất, giao thức quản lý liên kết thiết lập các liên kết. Có hai loại liên kết chính tồn tại để mang trọng tải (dữ liệu người dùng).

Kết nối điện thoại. Kiểu liên kết này được phân bổ một khe cố định theo mỗi hướng. Một công nhân có thể có tối đa ba liên kết SCO với bộ điều khiển của mình. Mỗi liên kết SCO có thể truyền một kênh âm thanh PCM 64.000-bps. Do tính chất thời gian quan trọng của các liên kết SCO, các khung được gửi qua chúng không bao giờ được truyền lại. Thay vào đó, có thể sử dụng sửa lỗi chuyển tiếp để tăng độ tin cậy.

Kiểu khác là liên kết ACL (Asynchronous ConnectionLess ). Kiểu liên kết này được dùng cho dữ liệu chuyển mạch gói tin sẵn sàng không đều đặn. Lưu lượng ACL được phân phối dựa trên nỗ lực tốt nhất, không có gì đảm bảo. Các frame có thể bị mất và có thể phải được truyền lại. Một công nhân có thể chỉ có một liên kết ACL đến bộ điều khiển của nó.

Dữ liệu được gửi qua liên kết ACL đến từ lớp L2CAP. Lớp này có bốn chức năng chính. Thứ nhất, nó chấp nhận gói tin có kích cỡ lên đến 64 KB từ lớp trên, và chia chúng ra thành khung để truyền. Ở đầu kia, các khung được lắp ráp lại thành gói tin. Thứ hai, nó xử lý việc ghép kênh và tách kênh nhiều nguồn gói tin. Khi một gói tin đã được lắp ráp lại, lớp L2CAP xác định giao thức nào ở lớp trên sẽ trao nó cho, v. d. RFcomm hay dịch vụ tìm kiếm. Thứ ba, L2CAP xử lý việc kiểm soát lỗi và truyền lại. Nó phát hiện lỗi và chia sẻ các gói tin không được nhận ra. Cuối cùng, L2CAP thực thi các yêu cầu về chất lượng dịch vụ giữa nhiều liên kết.

# 4.5.6 Cấu trúc khung Bluetooth

Bluetooth định nghĩa một số định dạng khung, trong đó quan trọng nhất được hiển thị dưới hai hình thức trong Hình 4-32. Nó bắt đầu bằng một mã truy cập thường xác định bộ điều khiển để công nhân trong phạm vi vô tuyến của hai bộ điều khiển có thể biết lưu lượng truy cập nào dành cho họ. Tiếp theo là một tiêu đề 54 bit chứa các trường lớp con MAC điển hình. Nếu khung được gửi với tốc độ cơ bản, trường dữ liệu sẽ xuất hiện tiếp theo. Nó có tối đa 2744 bit cho một truyền năm khe. Đối với một khe

Nếu khung được gửi với tốc độ tăng cường, phần dữ liệu có thể có số bit nhiều hơn hai hay ba lần, vì mỗi ký hiệu mang 2 hay 3 bit thay vì 1 bit. Những dữ liệu này được đi trước bởi một trường bảo vệ và một mẫu đồng bộ được dùng để chuyển sang tốc độ dữ liệu nhanh hơn. Tức là, mã truy cập và tiêu đề được mang với tốc độ cơ bản và chỉ phần dữ liệu được mang với tốc độ nhanh hơn. Khung có tốc độ tăng cường kết thúc với một đoạn giới thiệu ngắn.

Hãy xem qua tiêu đề chung. Trường Địa chỉ xác định khung được dùng cho thiết bị nào trong tám thiết bị hoạt động. Trường Kiểu xác định kiểu khung (ACL, SCO, poll, hoặc null), kiểu sửa lỗi được dùng trong trường dữ liệu, và khung có bao nhiêu khe cắm. Bit Luồng được công nhân khẳng định khi bộ đệm của nó đầy và không thể nhận thêm dữ liệu. Bit này cho phép một dạng điều khiển luồng nguyên thủy. Bit Chú giải được dùng để gài ACK vào khung. Bit Tuần tự được dùng để đánh số khung để phát hiện sự truyền lại. Giao thức là dừng-và-chờ, vậy 1 bit là đủ. Rồi đến tiêu đề 8-bit Kiểm tra tổng. Toàn bộ tiêu đề 18-bit được lặp lại ba lần để tạo thành một tiêu đề kiểu " Kiểm tra tổng ".

![](images/7c37feb64382835bdf09af2aa65978309722c14dbb22cf09faa1810e2529f95e.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Bit 72 54 0-2744
Mã truy cập Dữ liệu tiêu đề (ở tốc độ 1X)
3 4 1 1 1 8 Lặp lại 3 lần
Addr Loại F A S CRC
Bit 72 54 16 0-8184 2
Mã truy cập Header Guard/Sync Data (tỉ lệ 2X hoặc 3X) Trailer
5 x 675 khe microsec
(a) Khung dữ liệu tỷ lệ cơ bản, trên (b) Khung dữ liệu tỷ lệ nâng cao, dưới
</details>

Hình 4-32. Khung dữ liệu Bluetooth điển hình ở mức (a) cơ bản và (b) tăng cường, tốc độ dữ liệu.

Phần đầu 54-bit được trình bày trong Hình 4-32. Ở phía nhận, một mạch đơn kiểm tra cả ba bản sao của mỗi bit. Nếu cả ba đều giống nhau, bit được chấp nhận. Nếu không, ý kiến đa số sẽ thắng. Như vậy, 54 bit dung lượng truyền được dùng để gửi 10 bit phần đầu. Lý do là để gửi dữ liệu một cách đáng tin cậy trong môi trường nhiễu sử dụng các thiết bị rẻ, công suất thấp (2,5 mW) với ít dung lượng tính toán, cần rất nhiều sự dư thừa.

Nhiều định dạng khác nhau được dùng cho trường dữ liệu cho các frame ACL và SCO. Các frame SCO có tốc độ cơ bản là một ví dụ đơn giản để nghiên cứu: trường dữ liệu luôn luôn có 240 bit. Ba biến thể được xác định, cho phép tải trọng thực tế 80,160, hoặc 240 bit, phần còn lại được dùng để sửa lỗi. Trong phiên bản đáng tin cậy nhất (tải trọng 80 bit), nội dung chỉ được lặp lại ba lần, giống như tiêu đề.

Chúng ta có thể tính dung lượng với khung này như sau. Vì người công nhân chỉ có thể sử dụng các khe cắm lẻ, nó sẽ có 800 khe cắm/giây, giống như bộ điều khiển. Với tải trọng 80 bit, dung lượng kênh từ người công nhân là 64.000 bps cũng như dung lượng kênh từ bộ điều khiển. Dung lượng này chính xác là đủ cho một kênh thoại PCM đầy đủ (đó là lý do tại sao tỷ lệ nhảy là 1600 hops/giây được chọn).

# 4.5.7 Bluetooth 5

Tháng 6 năm 2016, Nhóm quan tâm đặc biệt của Bluetooth giới thiệu Bluetooth 5. Tháng 1 năm 2019, nó ra mắt với Bluetooth 5.1. Đây là những nâng cấp tương đối nhỏ so với tiêu chuẩn Bluetooth 4. Tuy nhiên, có một số khác biệt

Đây là danh sách những cái chính trong Bluetooth 5.0

1. Hỗ trợ cho các thiết bị Internet of Things.   
2. Tốc độ đã được tăng từ 1 Mbps lên 2 Mbps.
3. Kích thước thư tăng từ 31 byte lên 255 byte.
4. Tầm bắn trong nhà tăng từ 10 m lên 40 m.
5. Yêu cầu về năng lượng đã giảm đi một chút.   
6. Phạm vi của đèn hiệu đã tăng lên một chút.
7. An ninh tốt hơn một chút.

Tóm lại, không phải là một sự thay đổi lớn, nhưng với nhu cầu tương thích ngược, điều đó không được mong đợi.Bluetooth 5.1 tiêu chuẩn có một vài bản cập nhật nhỏ trong các lĩnh vực theo dõi thiết bị, bộ nhớ đệm và một vài mục nhỏ khác.

# 4.6 TÀI LIỆU

Mạng truyền hình cáp ban đầu được thiết kế để đưa các chương trình truyền hình vào nhà. Hiện nay nó cũng được sử dụng rộng rãi như một hệ thống thay thế cho hệ thống điện thoại để đưa Internet vào nhà. Dưới đây chúng tôi mô tả "lớp MAC" trong tiêu chuẩn DOCSIS, mà hầu hết các nhà cung cấp cáp đều thực hiện.

# 4.6.1 Tổng quan

Đặc tả DOCIS cũng có một lớp con MAC, theo nghĩa nào đó, mặc dù lớp này hơi khác lớp liên kết hơn các giao thức khác, như chúng ta đã nghiên cứu trong các chương trước. Tuy nhiên, giao thức có nhiều khía cạnh khác nhau phù hợp với mục tiêu chuẩn của lớp con MAC, bao gồm phân bổ kênh (xảy ra thông qua một tiến trình cấp yêu cầu), cấu hình chất lượng dịch vụ, và một mô hình chuyển tiếp duy nhất. Phần này giải quyết cả ba vấn đề này. Gần đây hơn, DOCSI

DOCSIS có định dạng khung MAC tiêu chuẩn, bao gồm một tập hợp các trường, bao gồm độ dài của khung MAC, một tổng kiểm tra, và một trường tiêu đề mở rộng, hỗ trợ nhiều chức năng, bao gồm bảo mật lớp liên kết. Một số tiêu đề hỗ trợ các chức năng cụ thể, bao gồm thời gian xuôi dòng, điều chỉnh công suất ngược dòng, yêu cầu băng thông, và ghép các khung. Một loại khung cụ thể được gọi là khung yêu cầu, đó là cách modem cáp yêu cầu băng thông, như được mô tả sau trong

# 4.6.2 Phạm vi

Modem cáp truyền tải yêu cầu khác nhau, cho phép CMTS (đầu cuối) xác định độ trễ mạng cho modem cáp, cũng như thực hiện và điều chỉnh điện năng cần thiết. Sự khác nhau là việc điều chỉnh định kỳ các thông số truyền tải khác nhau, cụ thể là thời gian, tần số và điện năng. CMTS thăm dò modem cáp, kích hoạt modem gửi yêu cầu khác nhau. Dựa trên thông điệp này, CMTS cung cấp cho modem phản hồi để giúp modem cáp điều chỉnh thời gian và điện năng truyền tải tín hiệu. Theo mặc định, khoảng cách

# 4.6.3 Phân bổ băng thông kênh

Một DOCSIS CMTS phân bổ băng thông cho mỗi modem cáp thông qua một quá trình cấp yêu cầu.Mỗi lưu lượng truy cập ngược dòng hoặc xuôi dòng thường được gán một dòng dịch vụ và mỗi dòng dịch vụ được CMTS phân bổ băng thông.

# Luồng dịch vụ

Phân bổ kênh trong DOCSIS thường bao gồm phân bổ kênh giữa một CMTS và một hay nhiều modem cáp, đặt tại nhà thuê bao. CMTS phải phục vụ tất cả các kênh thượng nguồn và hạ nguồn, và nó loại bỏ bất kỳ khung nào có địa chỉ MAC nguồn không phải là một trong các modem cáp được chỉ định trong nhóm. Trung tâm của lớp MAC DOCSIS là khái niệm dòng dịch vụ, cung cấp cách quản lý chất lượng dịch vụ cả thượng nguồn và hạ nguồn. Mỗi modem cáp có một ID dòng dịch vụ liên quan, được thỏa thuận trong quá trình đăng ký modem cáp; mỗi modem cáp có thể có nhiều dòng dịch vụ liên quan. Các dòng dịch vụ khác nhau có thể có giới hạn khác nhau liên quan đến các loại lưu lượng khác nhau. Ví dụ, mỗi dòng dịch vụ có thể có kích thước gói tối đa; hoặc, một dòng dịch vụ có thể được dành riêng cho một loại ứng dụng nhất định, như ứng dụng tốc độ bit không đổi. Tất cả modem cáp phải hỗ trợ ít nhất một dòng dịch vụ thượng nguồn và một dòng dịch vụ hạ nguồn, gọi là dòng dịch vụ chính.

# Quy trình yêu cầu-cấp và DOCSIS có độ trễ thấp

Khi modem cáp có dữ liệu để gửi, nó sẽ gửi một yêu cầu ngắn cho CMTS biết bao nhiêu dữ liệu phải gửi và chờ tin nhắn phân bổ băng thông tiếp theo, mô tả các cơ hội truyền ngược dòng mà người gửi có thể phải truyền dữ liệu.

Truyền tải ngược dòng được chia thành các khoảng thời gian riêng biệt bởi một cơ chế phân bổ băng thông ngược dòng gọi là minislot.Một minislot chỉ đơn giản là một đơn vị thời gian của

độ chi tiết để truyền ngược dòng, thường ở mức 6,25

/$\mu$
/
gia số sec. Tùy thuộc vào phiên bản của DOCSIS, một minislot có thể cần phải là bội số mũ 2 của gia số này; trong các phiên bản DOCSIS hiện đại hơn, sự hạn chế này không được áp dụng. Bằng cách điều chỉnh các minislot được cấp cho một luồng dịch vụ riêng, CMTS có thể thực hiện một cách hiệu quả chất lượng dịch vụ và ưu tiên cho các luồng lưu lượng khác nhau.

Nói chung, chất lượng dịch vụ cho phép CMTS phân bổ nhiều băng thông hơn cho các modem cáp khác nhau (do đó cho phép một thuê bao được cung cấp dịch vụ cao hơn đạt được mức dịch vụ cao hơn ). Tuy nhiên, gần đây, các sửa đổi cho DOCSIS cũng cho phép dịch vụ khác biệt cho các ứng dụng nhạy với độ trễ. Đặc biệt, một sửa đổi mới cho giao thức DOCSIS cho phép độ trễ thấp, thông qua một đặc tả mới gọi là LLD (Low-Latency DOCSIS ). LLD nhận ra rằng đối với nhiều ứng dụng tương tác, như chơi game và hội nghị video, độ trễ thấp cũng quan trọng như thông lượng cao. Trong một số trường hợp, trong mạng DOCSIS hiện có, độ trễ cho một số dòng chảy có thể khá cao, do cả thời gian để có được phương tiện chia sẻ và thời gian xếp hàng.

LLD giải quyết vấn đề này bằng cách rút ngắn độ trễ khứ hồi liên quan đến quá trình cấp yêu cầu, và bằng cách sử dụng hai hàng đợi-một hàng đợi cho lưu lượng ứng dụng nhạy với độ trễ và hàng đợi thứ hai cho lưu lượng không nhạy với độ trễ. Độ trễ cấp yêu cầu ngắn hơn giúp giảm thời gian CMTS sử dụng để tính toán lập lịch, xuống còn 1 mili giây so với khoảng thời gian 2-4 mili giây trước đó. LLD cũng sử dụng cơ chế chủ động lên lịch cấp cho dòng dịch vụ để loại bỏ hoàn toàn

# 4.7 CHUYỂN ĐỔI LỚP LIÊN KẾT DỮ LIỆU

Nhiều tổ chức có nhiều mạng LAN và muốn kết nối chúng. Liệu có thuận tiện không nếu chúng ta có thể kết nối các mạng LAN với nhau để tạo ra một mạng LAN lớn hơn? Trên thực tế, chúng ta có thể làm điều này khi kết nối được thực hiện với các thiết bị được gọi là cầu nối. Các công tắc Ethernet mà chúng ta mô tả trong Mục 4.3.4 là tên hiện đại của các cầu nối; chúng cung cấp chức năng vượt ra ngoài các cổng Ethernet và Ethernet cổ điển để giúp việc kết nối nhiều mạng LAN thành một mạng

Các cầu hoạt động trong lớp liên kết dữ liệu, vì vậy chúng kiểm tra địa chỉ của lớp liên kết dữ liệu với các khung chuyển tiếp. Vì chúng không được cho là kiểm tra trường trọng tải của các khung mà chúng chuyển tiếp, chúng có thể xử lý các gói IP cũng như các loại gói khác, chẳng hạn như các gói AppleTalk. Ngược lại, các bộ định tuyến kiểm tra địa chỉ trong các gói và tuyến dựa trên chúng, vì vậy chúng chỉ hoạt động với các giao thức mà chúng được thiết kế để xử lý.

Trong phần này, chúng ta sẽ xem xét cách cầu hoạt động và được sử dụng để kết nối nhiều mạng LAN vật lý thành một mạng LAN logic duy nhất. Chúng ta cũng sẽ xem xét cách đảo ngược và xử lý một mạng LAN vật lý thành nhiều mạng LAN logic, được gọi là mạng LAN ảo. Cả hai công nghệ này cung cấp sự linh hoạt hữu ích cho việc quản lý mạng. Để xem cách xử lý toàn diện các cầu, switch và một số chủ đề liên quan, xem Perlman (2000) và Yu (20

# 4.7.1 Công dụng của cầu

Trước khi đi sâu vào công nghệ cầu, chúng ta hãy xem xét một số tình huống phổ biến mà cầu được sử dụng. Chúng tôi sẽ đề cập đến ba lý do tại sao một tổ chức có thể kết thúc với nhiều mạng LAN.

Đầu tiên, nhiều phòng ban của trường đại học và doanh nghiệp có mạng LAN riêng để kết nối máy tính cá nhân, máy chủ và các thiết bị như máy in. Vì mục tiêu của các phòng ban khác nhau, các phòng ban khác nhau có thể thiết lập mạng LAN khác nhau, không quan tâm đến việc các phòng ban khác đang làm gì. Tuy nhiên, sớm hay muộn, cần có sự tương tác, vì vậy cần có cầu nối. Trong ví dụ này, nhiều mạng LAN xuất hiện do quyền tự chủ của chủ sở hữu.

Thứ hai, tổ chức có thể trải rộng theo địa lý trên nhiều tòa nhà, cách nhau một khoảng cách đáng kể. Có thể sẽ rẻ hơn nếu tách riêng mạng LAN trong mỗi tòa nhà và kết nối chúng với cầu và một vài đường cáp quang đường dài hơn là chạy tất cả các cáp đến một công tắc trung tâm. Ngay cả khi dễ dàng đặt cáp, vẫn có giới hạn về độ dài của chúng (ví dụ 200 m đối với cáp gigabit Ethernet hai cặp xoắn).

Thứ ba, có thể cần phải chia một mạng LAN thành các mạng LAN riêng biệt (được kết nối bằng cầu) để có thể đáp ứng nhu cầu. Ví dụ, tại nhiều trường đại học lớn, có hàng nghìn máy trạm để phục vụ cho việc tính toán của sinh viên và giảng viên. Các công ty cũng có thể có hàng nghìn nhân viên. Quy mô của hệ thống này không cho phép đặt tất cả các máy trạm trên một mạng LAN-có nhiều máy tính hơn các cổng trên bất kỳ hub Ethernet nào và nhiều trạm hơn một Ethernet thông thường.

Ngay cả khi có thể nối tất cả các máy trạm lại với nhau, thì việc đặt thêm nhiều trạm trên một trung tâm Ethernet hay Ethernet cổ điển cũng không thể tăng dung lượng. Tất cả các trạm đều chia sẻ cùng một lượng băng thông cố định. Càng nhiều trạm thì băng thông trên mỗi trạm càng ít.

Tuy nhiên, hai mạng LAN riêng biệt có dung lượng gấp đôi một mạng LAN. Các cầu cho phép các mạng LAN được kết nối với nhau trong khi vẫn giữ được dung lượng này. Chìa khóa là không gửi lưu lượng đến các cảng không cần thiết, để mỗi mạng LAN có thể chạy với tốc độ tối đa. Hành vi này cũng làm tăng độ tin cậy, vì trên một mạng LAN, một nút bị lỗi liên tục xuất ra một dòng rác có thể làm tắc toàn bộ mạng LAN. Bằng cách này, các kết nối LAN có thể được kết nối với nhau.

quyết định cái gì nên và không nên làm, những cây cầu như cửa chữa cháy trong một tòa nhà, ngăn chặn một nút duy nhất đã nổi điên và phá hủy toàn bộ hệ thống.

Để những lợi ích này dễ dàng có được, những cây cầu lý tưởng phải hoàn toàn trong suốt. Có thể mua cầu, cắm cáp mạng LAN vào cầu, và mọi thứ sẽ hoạt động hoàn hảo ngay lập tức. Không cần thay đổi phần cứng, thay đổi phần mềm, không cài đặt công tắc địa chỉ, không tải bảng định tuyến hay tham số, không gì cả. Chỉ cắm cáp và đi. Hơn nữa, hoạt động của các mạng LAN hiện tại không bị ảnh hưởng bởi những cây cầu. Về các trạm, không có sự khác biệt có thể quan sát được nếu chúng có phải là một phần của mạng LAN nối. Việc di chuyển các trạm xung quanh mạng LAN nối cũng dễ dàng như di chuyển chúng xung quanh một mạng LAN duy nhất.

Đáng ngạc nhiên, nó thực sự có thể tạo ra những cây cầu trong suốt. Hai thuật toán được sử dụng: một thuật toán học ngược để ngăn chặn lưu lượng được gửi đến nơi không cần thiết; và một thuật toán cây bao trùm để phá vỡ các vòng lặp có thể được hình thành khi các công tắc được kích hoạt cùng nhau dù muốn hay không. Bây giờ chúng ta hãy xem xét các thuật toán này lần lượt để tìm hiểu cách thực hiện phép màu này.

# 4.7.2 Cầu nối học tập

Cấu trúc liên kết của hai mạng LAN nối với nhau được minh họa trong Hình 4-33 cho hai trường hợp. Ở phía bên trái, hai mạng LAN đa điều khiển, như Ethernet cổ điển, được nối với nhau bởi một trạm đặc biệt-cây cầu-nằm trên cả hai mạng LAN. Ở phía bên phải, các mạng LAN với các cáp điểm-điểm, bao gồm một hub, được nối với nhau. Các cây cầu là thiết bị mà các trạm và hub được gắn vào. Nếu công nghệ mạng LAN là Ethernet, các cây cầu

![](images/6e2f0605d130891ce5cb93c4bef7e952916f4e938b4fc51d34b3d830ba0ce1b6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] --> B["B"]
B --> C["C"]
B --> D["D"]
B --> E["E"]
B --> F["F"]
B --> G["G"]
B --> B1["B1"]
B1 -->|Cầu| B1
B1 -->|Cổng| B1
```
</details>

(a)

![](images/221ef6a69364d816a6da8a6e6854d296f46660990bb3e58f020304b2357f0fa5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] -->|1| B1["B1"]
B["B"] -->|2| B1
B -->|3| B1
C["C"] -->|4| B1
B1 -->|4| B2["B2"]
B2 -->|1| D["D"]
B2 -->|2| H1["H1"]
B2 -->|3| H1
D --> E["E"]
H1 --> F["F"]
B1 -->|Cổng| B2
B2 -->|Cầu| C
D --> Hub["Hub"]
H1 --> Hub
F --> Hub
```
</details>

(b)   
Hình 4-33. (a) Cầu nối hai mạng LAN đa điểm. (b) Cầu (và một trung tâm) nối bảy trạm điểm-điểm.

Cầu được phát triển khi Ethernet cổ điển được sử dụng, vì vậy chúng thường được thể hiện trong các topo với cáp đa thả, như trong Hình 4-33 (a).

Các topo hiện nay bao gồm cáp điểm-điểm và công tắc. Các cầu làm việc theo cùng một cách trong cả hai cài đặt. Tất cả các trạm gắn vào cùng một cổng trên cầu thuộc cùng một miền va chạm, và điều này khác với miền va chạm của các cổng khác. Nếu có nhiều hơn một trạm, như trong Ethernet cổ điển, một hub, hoặc một liên kết nửa phức hợp, giao thức CSMA/CD được sử dụng để gửi khung.

Tuy nhiên, có một sự khác biệt trong cách xây dựng các mạng LAN cầu nối. Để kết nối các mạng LAN đa điểm, một cây cầu được thêm vào như một trạm mới trên mỗi mạng LAN đa điểm, như trong Hình 4-33 (a ). Để kết nối các mạng LAN điểm-điểm, các trung tâm được kết nối với một cây cầu hoặc tốt hơn là được thay thế bằng một cây cầu để tăng hiệu suất. Trong Hình 4-33 (b), các cây cầu đã thay thế tất cả trừ một trung tâm.

Các loại cáp khác nhau cũng có thể được gắn vào một cây cầu. Ví dụ, cáp kết nối cầu B1 với cầu B2 trong Hình 4-33 (b) có thể là một liên kết cáp quang đường dài, trong khi cáp kết nối các cây cầu với các trạm có thể là đường ngắn xoắn cặp. Sự sắp xếp này rất hữu ích cho việc kết nối mạng LAN trong các tòa nhà khác nhau.

Bây giờ chúng ta hãy xét điều gì xảy ra bên trong những cây cầu. Mỗi cây cầu hoạt động trong một chế độ lộn xộn, tức là chấp nhận mọi khung được truyền đi bởi các trạm gắn vào mỗi cổng của nó. Cây cầu phải quyết định có chuyển tiếp hay loại bỏ từng khung, và nếu chuyển tiếp thì loại bỏ từng khung, thì nó sẽ đưa ra cổng nào. Quyết định này được đưa ra bằng cách sử dụng địa chỉ đích đến. Chẳng hạn, hãy xem tô pô của hình 4-33 (a ). Nếu trạm A gửi một khung cho trạm B, cầu B1 sẽ nhận khung ở cổng 1. Khung này có thể được loại bỏ ngay lập tức mà không cần phải đợi, vì nó đã ở đúng cổng. Tuy nhiên, trong tô pô của hình 4-33 (b ), giả sử A gửi một khung cho trạm D. Cầu B1 sẽ nhận khung ở cổng 1 và đưa nó ra ở cổng 4. Sau đó cầu B2 sẽ nhận khung ở cổng 4 và đưa nó ra ở cổng 1.

Một cách đơn giản để thực hiện sơ đồ này là có một bảng lớn (hash) bên trong cầu. Bảng này có thể liệt kê mỗi đích đến khả dĩ và cổng xuất nó thuộc về. Lấy thí dụ, trong Hình 4-33 (b), bảng tại B1 sẽ liệt kê D thuộc về cổng 4, vì B1 phải biết cổng nào để đặt khung vào để tới D. Thật ra, chuyển tiếp nhiều hơn sẽ xảy ra sau khi khung tới B2 không phải là điều B1 quan tâm.

Khi các cây cầu được cắm vào lần đầu, mọi bảng băm đều trống. Không cây cầu nào biết điểm đến ở đâu, nên chúng dùng thuật toán tràn: mỗi khung đến cho một đích chưa biết được xuất vào mọi cổng mà cây cầu được kết nối, ngoại trừ cổng nó đến. Theo thời gian, cây cầu tìm hiểu điểm đến ở đâu. Khi đã biết đích đến, các khung dành cho nó chỉ được đặt vào cổng thích hợp; chúng không bị tràn.

Thuật toán được dùng bởi các cây cầu là học ngược. Như đã nói ở trên, các cây cầu hoạt động trong chế độ bừa bãi, vì vậy chúng thấy mọi khung được gửi trên bất kỳ cổng nào của chúng. Bằng cách nhìn vào địa chỉ nguồn, chúng có thể nói máy nào có thể truy cập được trên cổng nào. Ví dụ, nếu cây cầu B1 trong Hình 4-33 (b)

thấy một khung trên cổng 3 đến từ C, nó biết rằng C phải có thể được truy cập qua cổng 3, vì vậy nó tạo một mục trong bảng băm của nó. Bất kỳ khung tiếp theo nào có địa chỉ C đến B1 trên bất kỳ cổng nào khác sẽ được chuyển tiếp đến cổng 3.

Cấu trúc liên kết có thể thay đổi khi các máy móc và cầu được cấp nguồn lên xuống và di chuyển xung quanh. Để xử lý các cấu trúc liên kết động, bất cứ khi nào một mục nhập bảng băm được tạo ra, thời gian đến của khung được ghi chú trong mục nhập. Bất cứ khi nào một khung có nguồn sẵn có trong bảng đến, mục nhập của nó được cập nhật theo thời gian hiện tại. Như vậy, thời gian liên quan đến mỗi mục nhập cho biết lần cuối cùng một khung từ máy đó được nhìn thấy.

Theo định kỳ, một tiến trình trong cầu quét bảng băm và thanh lọc tất cả các mục nhập có từ hơn vài phút trước. Bằng cách này, nếu một máy tính bị rút phích cắm từ mạng LAN, di chuyển xung quanh tòa nhà, và cắm lại ở nơi khác, trong vòng vài phút nó sẽ trở lại hoạt động bình thường, mà không cần bất kỳ can thiệp thủ công nào. Thuật toán này cũng có nghĩa là nếu một máy im lặng trong vài phút, bất kỳ lưu lượng nào được gửi đến nó sẽ bị ngập cho đến khi nó gửi một khung tiếp theo.

Thủ tục định tuyến cho một khung tới phụ thuộc vào cổng nó đến (cổng nguồn) và địa chỉ mà nó được gửi đến (địa chỉ đích đến ). Thủ tục như sau.

1. Trường hợp cảng cho địa chỉ đích trùng với cảng nguồn thì loại bỏ khung.
2. Trường hợp cảng cho địa chỉ đích và cảng nguồn khác nhau thì chuyển khung về cảng đích.
3. Trường hợp không xác định được cảng đến, sử dụng phương án bơm nước và gửi khung trên tất cả các cảng, trừ cảng đầu nguồn.

Bạn có thể tự hỏi liệu trường hợp đầu tiên có thể xảy ra với các liên kết điểm-điểm hay không. Câu trả lời là nó có thể xảy ra nếu các trung tâm được sử dụng để kết nối một nhóm máy tính với một cầu nối. Một ví dụ được trình bày trong Hình 4-33 (b ), trong đó các trạm E và F được kết nối với trung tâm H1, và trung tâm này sẽ lần lượt kết nối với cầu nối B2. Nếu E gửi một khung tới F, trung tâm sẽ chuyển tiếp nó tới B2 cũng như tới F. Đó là những gì các trung tâm làm-chúng nối tất cả các cổng lại với nhau để một khung nhập vào một cổng sẽ được xuất ra trên tất cả các cổng khác. Khung sẽ tới B2 trên cổng 2, đây là cổng xuất đúng để tới đích. Cầu nối B2 chỉ cần loại bỏ khung đó.

Khi mỗi khung đến, thuật toán này phải được áp dụng, vì thế nó thường được thực hiện với con chip VLSI có mục đích đặc biệt. Con chip thực hiện tra cứu và cập nhật mục nhập bảng, tất cả trong vài mili giây. Vì cầu chỉ nhìn vào địa chỉ MAC để quyết định cách chuyển tiếp khung, có thể bắt đầu chuyển tiếp ngay khi trường tiêu đề đích đến xuất hiện, trước khi phần còn lại của khung đến (tất nhiên, với điều kiện có đường ra ). Thiết kế này giảm độ trễ khi chuyển qua cầu, cũng như số khung cần thiết để đệm. Nó được gọi là chuyển mạch cắt qua hay định tuyến lỗ sâu, và thường được xử lý trong phần cứng.

Chúng ta có thể xem xét hoạt động của một cầu dưới dạng các ngăn xếp giao thức để hiểu nó có nghĩa gì khi là một thiết bị lớp liên kết. Hãy xem xét một khung được gửi từ trạm A đến trạm D trong cấu hình của Fig. 4-33 (a), trong đó các mạng LAN là Ethernet. Khung sẽ đi qua một cầu. Chế độ xử lý ngăn xếp giao thức được hiển thị trong Fig. 4-34.

![](images/773ad901c68b35a97ba77101f951492d179f9a68e02cf7a9ad370908d40a8b1a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
subgraph_Station_A["Trạm A"]
A1["Mạng"] --> B1["Gói"]
B1 --> C1["Eth"]
B1 --> D1["Vật lý"]
C1 --> E1["Eth"]
D1 --> F1["Gói"]
kết thúc

subgraph_Station_D["Trạm D"]
D1 --> E2["Eth"]
D1 --> F2["Eth"]
D1 --> G2["Gói"]
kết thúc

B1 --> H1["Eth"]
B1 --> I1["Gói"]
C1 --> J1["Eth"]
C1 --> K1["Gói"]
I1 --> L1["Eth"]
I1 --> M1["Gói"]
J1 --> N1["Eth"]
J1 --> O1["Gói"]
K1 --> P1["Eth"]
K1 --> Q1["Gói"]
L1 --> R1["Eth"]
L1 --> S1["Gói"]
M1 --> T1["Eth"]
M1 --> U1["Gói"]
N1 --> V1["Eth"]
N1 --> W1["Gói"]
O1 --> X1["Eth"]
O1 --> Y1["Gói"]
P1 --> Z1["Eth"]
P1 --> AA1["Gói"]
Q1 --> AB1["Eth"]
Q1 --> AC1["Gói"]
R1 --> AD1["Eth"]
R1 --> AE1["Gói"]
S1 --> AF1["Eth"]
S1 --> AG1["Gói"]
T1 --> AH1["Eth"]
T1 --> AI1["Gói"]
U1 --> AJ1["Eth"]
U1 --> AK1["Gói"]
V1 --> AL1["Eth"]
V1 --> AM1["Gói"]
W1 --> ANE1["Eth"]
W1 --> AO1["Gói"]
X1 --> AP1["Eth"]
X1 --> AQ["Gói"]
Y1 --> ARE1["Eth"]
Y1 --> AS["Gói"]
Z1 --> ATEN["Eth"]
Z1 --> AU["Gói"]
AA1 --> AVEN["Eth"]
AA1 --> AWEN["Gói"]
AB1 --> AXEN["Eth"]
AB1 --> AYEN["Gói"]
AC1 --> AZEN["Eth"]
AC1 --> BAEN["Gói"]
AD1 --> Bben["Eth"]
AD1 --> BCEN["Gói"]
AE1 --> BDEN["Eth"]
AE1 --> BEEN["Gói"]
AFEN --> BFEN["Eth"]
AFEN --> BGEN["Gói"]
AGEN --> BHEN["Eth"]
AGEN --> BIEN["Gói"]
```
</details>

Hình 4-34. Xử lý giao thức tại bridge.

Gói tin đến từ một lớp cao hơn và đi xuống vào lớp MAC Ethernet. Nó nhận một header Ethernet (và một trailer, không có trong hình ). Đơn vị này được truyền đến lớp vật lý, đi ra qua cáp, và được cầu nối nhấc lên.

Trong cầu, khung được truyền lên từ lớp vật lý đến lớp MAC Ethernet. Lớp này có xử lý mở rộng so với lớp MAC Ethernet tại một trạm. Nó truyền khung đến một rơle, vẫn còn trong lớp MAC. Chức năng rơle cầu chỉ dùng phần đầu MAC Ethernet để xác định cách xử lý khung. Trong trường hợp này, nó truyền khung đến lớp MAC Ethernet của cổng được dùng để tới trạm D, và khung tiếp tục trên đường đi của nó.

Trong trường hợp chung, các rơle tại một lớp đã cho có thể viết lại tiêu đề cho lớp đó. Mạng LAN ảo sẽ cung cấp một ví dụ ngắn. Trong trường hợp không cần thiết, cây cầu nên nhìn vào bên trong khung và biết nó đang mang gói tin IP; điều đó không thích hợp với xử lý cây cầu và sẽ vi phạm phân lớp giao thức. Cũng ghi chú rằng một cây cầu có k cổng sẽ có k trường hợp của MAC và các lớp vật lý. Giá trị của k là 2 cho ví dụ đơn giản của chúng ta.

# 4.7.3 Cầu cây kéo dài

Để tăng độ tin cậy, các liên kết dư thừa có thể được sử dụng giữa các cầu. Trong ví dụ của Fig. 4-35, có hai liên kết song song giữa một cặp cầu. Thiết kế này đảm bảo rằng nếu một liên kết bị cắt, mạng sẽ không được phân vùng thành hai bộ máy tính không thể nói chuyện với nhau.

![](images/e3670ba3a114b1bc112b18f23ae4d702f90a3a3eabee9b680d313acdcf3b2068.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Khung F0"] --> B["B1"]
B --> C["F1"]
B --> D["F2"]
B --> E["F3"]
B --> F["B2"]
B --> G["F4"]
B --> H["Cầu"]
tô màu kiểu B:#f9f,đột quỵ:#333
tô kiểu B1:#ccf,đột quỵ:#333
tô kiểu B2:#cfc,đột quỵ:#333
tô kiểu B1:#ffc,đột quỵ:#333
tô kiểu B2:#fcc,đột quỵ:#333
tô kiểu B1:#cfc,đột quỵ:#333
tô kiểu B2:#cfc,đột quỵ:#333
tô kiểu B1:#cfc,đột quỵ:#333
tô kiểu B2:#cfc,đột quỵ:#333
tô kiểu B1:#cfc,đột quỵ:#333
tô kiểu B2:#cfc,đột quỵ:#333
tô kiểu B1:#cfc,đột quỵ:#333
tô kiểu B2:#cfc,đột quỵ:#333
kiểu A điền:#fff,đột quỵ:#000
kiểu điền F0:#fff,đột quỵ:#000
kiểu điền F1:#fff,đột quỵ:#000
kiểu điền F2:#fff,đột quỵ:#000
kiểu điền F3:#fff,đột quỵ:#000
kiểu điền F4:#fff,đột quỵ:#000
lưu ý bên phải Cầu B: Liên kết dư thừa
```
</details>

Hình 4-35. Cầu có hai mắt xích song song.

Tuy nhiên, sự dư thừa này gây ra một số vấn đề bổ sung bởi vì nó tạo ra các vòng lặp trong tô pô. Một ví dụ về những vấn đề này có thể được thấy bằng cách xem cách xử lý một khung được gửi bởi A đến một đích không được quan sát trước đó trong Hình 4-35. Mỗi cầu tuân theo quy tắc thông thường để xử lý các đích đến không xác định, đó là làm ngập khung. Gọi khung từ A đến cầu B1

/$F_{0}$
/
. Cầu sẽ gửi các bản sao của khung này ra tất cả các cổng khác của nó. Chúng ta sẽ chỉ xem xét các cổng cầu nối B1 với B2 (mặc dù khung cũng sẽ được gửi ra các cổng khác ). Vì có hai liên kết từ B1 đến B2, nên hai bản sao của khung sẽ đến được B2. Hình 4-35 sẽ cho thấy hai liên kết này.

/$F_{1}$
/
và

/$F_{2}$
/
.

Ngay sau đó, cầu B2 nhận được những khung hình này. Tuy nhiên, nó không (và không thể) biết rằng chúng là bản sao của cùng một khung hình, chứ không phải là hai khung hình khác nhau được gửi đi tiếp theo nhau. Vì vậy, cầu B2 nhận

/$F_{1}$
/
Và gửi bản sao của nó ra tất cả các cổng khác, và nó cũng nhận

/$F_{2}$
/
và gửi bản sao của nó ra tất cả các cổng khác. Nó tạo ra các khung

/$F_{3}$
/
và

/$F_{4}$
/
Cầu B1 sau đó thấy hai khung hình mới với điểm đến không xác định và sao chép chúng một lần nữa. Chu kỳ này tiếp diễn mãi mãi.

Giải pháp cho khó khăn này là để các cây cầu giao tiếp với nhau và phủ lên tô pô thực tế một cây bao trùm đến mọi cây cầu. Trên thực tế, một số kết nối tiềm năng giữa các cây cầu bị bỏ qua vì lợi ích của việc xây dựng một tô pô không có vòng lặp hư cấu, một tập hợp con của tô pô thực tế.

Ví dụ, trong Hình 4-36, chúng ta thấy năm cây cầu nối với nhau và cũng có các trạm nối với chúng. Mỗi trạm chỉ nối với một cây cầu. Có một số kết nối dư thừa giữa các cây cầu để các khung sẽ được chuyển tiếp trong các vòng lặp nếu tất cả các liên kết được sử dụng. Tô pô này có thể được coi như một đồ thị trong đó các cây cầu là các nút và các liên kết điểm-điểm là các cạnh. Đồ thị có thể được rút gọn thành một cây bao quanh, không có chu kỳ theo định nghĩa, bằng cách bỏ các liên kết được hiển thị như các đường đứt đoạn trong Hình 4-36. Sử dụng cây bao quanh này, có chính xác một đường dẫn từ mỗi trạm đến mỗi trạm khác. Khi các cây cầu đã thống nhất trên cây bao quanh, tất cả chuyển tiếp giữa các trạm sẽ được thực hiện sau đó.

Cây bao trùm. Vì có một đường dẫn duy nhất từ mỗi nguồn đến mỗi đích đến, các vòng lặp là không thể.

![](images/36ead4f31f396937ca2aeb7906780692f5bbf0a2a09d996954742fb520d96108.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Cầu gốc"] --> B1["B1"]
B1 --> C1["B3"]
C1 --> D1["B5"]
D1 --> E["B4"]
E --> F["B2"]
F --> G1["B1"]
C3 -.-> D3["B3"]
D3 -.-> E
bên phải ghi chú của C3: Liên kết không phải là một phần của cây bao quanh
nốt bên phải của D3: Cầu
nốt bên phải của E: Bridge
nốt bên phải của C4
nốt bên phải của D4
nốt bên phải của E
nốt bên phải của F
nốt bên phải của G4
nốt bên phải của G5
nốt bên phải của G6
nốt quyền của G7
nốt bên phải của G8
nốt bên phải của G9
nốt bên phải của G10
nốt bên phải của G11
nốt bên phải của G12
nốt bên phải của G13
nốt bên phải của G14
nốt bên phải của G15
nốt bên phải của G16
nốt bên phải của G17
nốt bên phải của G18
nốt bên phải của G19
nốt quyền của G20
nốt quyền của G21
nốt quyền của G22
nốt bên phải của G23
nốt quyền của G24
nốt quyền của G25
nốt quyền của G26
nốt bên phải của G27
nốt bên phải của G28
nốt bên phải của G29
nốt quyền của G30
nốt bên phải của G31
nốt bên phải của G32
nốt bên phải của G33
nốt bên phải của G34
nốt bên phải của G35
nốt bên phải của G36
nốt bên phải của G37
nốt bên phải của G38
nốt bên phải của G39
nốt bên phải của G40
nốt bên phải của G41
nốt bên phải của G42
nốt bên phải của G43
nốt bên phải của G44
nốt bên phải của G45
nốt bên phải của G46
nốt bên phải của G47
nốt bên phải của G48
nốt bên phải của G49
nốt bên phải của G50
```
</details>

Hình 4-36. Một cây cầu nối 5 cây cầu. Các đường đứt khúc là các đường nối không phải là một phần của cây cầu.

Để xây dựng cây bao trùm, các cây cầu chạy một thuật toán phân tán. Mỗi cây định kỳ phát một thông điệp cấu hình ra tất cả các cổng của nó cho các cây cầu lân cận và xử lý các thông điệp nhận được từ các cây cầu khác, như mô tả ở phần sau. Những thông điệp này không được chuyển tiếp, vì mục đích của chúng là xây dựng cây, sau đó có thể được sử dụng để chuyển tiếp.

Trước tiên, các cây cầu phải chọn một cây cầu làm gốc của cây bao trùm. Để lựa chọn, mỗi cây cầu phải bao gồm một định danh dựa trên địa chỉ MAC của chúng trong thông điệp cấu hình, cũng như định danh của cây cầu mà chúng tin là gốc. Địa chỉ MAC được cài đặt bởi nhà sản xuất và đảm bảo là duy nhất trên toàn thế giới, điều này làm cho các định danh này thuận tiện và duy nhất. Các cây cầu chọn cây cầu có định danh thấp nhất làm gốc. Sau khi trao đổi đủ thông điệp để truyền bá tin tức, tất cả các cây cầu sẽ đồng ý về cây cầu nào là gốc. Trong Hình 4-36, cây cầu B1 có định danh thấp nhất và trở thành gốc.

Tiếp theo, xây dựng một cây cầu có đường đi ngắn nhất từ gốc đến mỗi cây cầu. Hình 4-36, cầu B2 và B3 có thể đi trực tiếp từ cầu B1, trong một nhịp là đường đi ngắn nhất. Cầu B4 có thể đi qua hai nhịp, qua B2 hoặc B3. Để phá vỡ mối liên kết này, đường đi qua cây cầu có định danh thấp nhất được chọn, do đó B4 đi qua B2. Cầu B5 có thể đi qua hai nhịp qua B3.

Để tìm đường ngắn nhất, các cây cầu bao gồm khoảng cách từ gốc trong thông điệp cấu hình của chúng. Mỗi cây cầu nhớ đường ngắn nhất nó tìm đến gốc. Các cây cầu sau đó tắt các cổng không phải là một phần của đường ngắn nhất.

Mặc dù cây trải ra mọi cây cầu, không phải mọi liên kết (hay thậm chí các cây cầu) nhất thiết phải có trong cây. Điều này xảy ra vì tắt các cổng sẽ cắt bớt một số liên kết từ mạng để ngăn chặn vòng lặp. Ngay cả sau khi cây trải ra đã được thiết lập, thuật toán vẫn tiếp tục chạy trong khi hoạt động bình thường để tự động phát hiện thay đổi tô pô và cập nhật cây.

Thuật toán để tự động xây dựng cây bao trùm được phát minh bởi Radia Perlman. Công việc của cô là giải quyết vấn đề tham gia mạng LAN mà không có vòng lặp. Cô được cho một tuần để làm điều đó, nhưng cô đã đưa ra ý tưởng cho thuật toán cây bao trùm trong một ngày. May mắn thay, điều này đã cho cô đủ thời gian để viết nó như một bài thơ (Perlman, 1985):

Tôi nghĩ rằng tôi sẽ không bao giờ nhìn thấy

Một đồ thị đáng yêu hơn một cái cây.

Một loại cây có đặc tính quan trọng

Là kết nối không vòng lặp.

Một cái cây phải chắc chắn vươn dài.

Vì vậy các gói tin có thể đến được mọi mạng LAN.

Đầu tiên phải chọn Root

Theo ID thì được bầu.

Các đường dẫn có chi phí thấp nhất từ Root được truy tìm

Trong cây những đường dẫn này được đặt.

Một tấm lưới được tạo ra bởi những người như tôi

Rồi những cây cầu tìm được cây bao trùm.

Thuật toán cây bao trùm sau đó được chuẩn hoá thành IEEE 802.1D và được sử dụng trong nhiều năm.Năm 2001, nó được sửa đổi để nhanh chóng tìm ra một cây bao trùm mới sau khi thay đổi cấu trúc liên kết.Để biết chi tiết về các cây cầu, xem Perlman (2000).

# 4.7.4 Bộ lặp, Hub, Cầu nối, Bộ chuyển mạch, Bộ định tuyến và Cổng

Trong cuốn sách này, chúng ta đã xem xét nhiều cách khác nhau để truyền các khung hình và gói tin từ máy tính này sang máy tính khác. Chúng ta đã đề cập đến bộ lặp, trung tâm, cầu nối, công tắc, bộ định tuyến và cổng. Tất cả các thiết bị này đều được sử dụng phổ biến, nhưng chúng đều khác nhau một cách tinh tế và không tinh tế. Vì có rất nhiều thiết bị như vậy, nên có lẽ chúng ta nên xem xét chúng cùng nhau để tìm ra điểm tương đồng và khác biệt.

Chìa khoá để hiểu các thiết bị này là nhận ra chúng hoạt động trong các lớp khác nhau, như minh hoạ trong Hình 4-37 (a). Lớp quan trọng vì các thiết bị khác nhau sử dụng các phần thông tin khác nhau để quyết định cách chuyển đổi. Trong một kịch bản điển hình, người dùng tạo ra một số dữ liệu để gửi đến một máy từ xa. Những dữ liệu này được truyền đến lớp vận chuyển, sau đó lớp này thêm một tiêu đề (ví dụ, tiêu đề TCP) và chuyển đơn vị kết quả xuống lớp mạng. Lớp mạng thêm tiêu đề riêng của nó để tạo

Bây giờ chúng ta hãy nhìn vào các thiết bị chuyển đổi và xem cách chúng liên quan đến các gói tin và khung. Ở dưới cùng, trong lớp vật lý, chúng ta tìm thấy các bộ lặp. Đây là các thiết bị tương tự làm việc với tín hiệu trên các cáp mà chúng được kết nối.

![](images/ecb12804dde1f184a942ba9cddf5c3258f2db04968e463caca70a224960ce31d.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Lớp vật lý"] --> B["Lớp liên kết dữ liệu"]
B --> C["Lớp mạng"]
C --> D["Lớp vận chuyển"]
D --> E["Lớp ứng dụng"]

sơ đồ con Physical_layer
F["Bộ lặp, trung tâm"]
kết thúc

sơ đồ con Data_link_layer
G["Cầu, công tắc"]
kết thúc

sơ đồ con Network_layer
H["Bộ định tuyến"]
kết thúc

sơ đồ con Transport_layer
I["Cửa ngõ giao thông"]
kết thúc

sơ đồ con Application_layer
J["Cổng ứng dụng"]
kết thúc
```
</details>

(a)

![](images/a8d95ad574062c844884f90f8fb8d9063d81908889e297141af43b5857fd4431.jpg)

<chi tiết>
<summary>text_image</summary>

Packet (được cung cấp bởi lớp mạng)
Tiêu đề khung Tiêu đề gói Tiêu đề TCP Dữ liệu người dùng CRC
Frame (được xây dựng bởi lớp liên kết dữ liệu)
</details>

(b)   
Hình 4-37. (a) Thiết bị nào nằm trong lớp nào. (b) Khung, gói tin và tiêu đề.

Tín hiệu xuất hiện trên một sợi cáp được làm sạch, khuếch đại và truyền đi trên một sợi cáp khác. Bộ lặp không hiểu khung, gói tin hay tiêu đề. Chúng hiểu các ký hiệu mã hóa bit dưới dạng vôn. Ví dụ, Ethernet cổ điển được thiết kế cho phép bốn bộ lặp có thể tăng tín hiệu để kéo dài chiều dài cáp tối đa từ 500 mét lên 2500 mét.

Tiếp theo chúng ta đến với các trung tâm. Một trung tâm có một số đường vào nối với nhau bằng điện. Các khung đến trên bất cứ đường nào đều được gửi đi trên tất cả các đường còn lại. Nếu hai khung đến cùng một lúc, chúng sẽ va chạm với nhau, giống như trên cáp đồng trục. Tất cả các đường đi vào trung tâm phải hoạt động ở cùng tốc độ. Các trung tâm khác với các bộ lặp ở chỗ chúng không (thường) khuếch đại tín hiệu đến và được thiết kế cho nhiều đường vào, nhưng sự khác biệt chỉ là nhỏ. Giống như bộ lặp, các trung tâm là các thiết bị lớp vật lý không kiểm tra địa chỉ lớp liên kết hoặc sử dụng chúng theo bất cứ cách nào.

Bây giờ chúng ta hãy đi lên lớp liên kết dữ liệu, nơi chúng ta tìm thấy các cầu nối và các công tắc. Chúng ta vừa mới nghiên cứu các cầu ở một độ dài nào đó. Một cầu nối kết nối hai hoặc nhiều mạng LAN. Giống như một trung tâm, một cầu nối hiện đại có nhiều cổng, thường đủ cho 4 đến 48 dòng đầu vào của một kiểu nhất định. Không giống như ở trung tâm, mỗi cổng được cô lập để trở thành miền va chạm riêng của nó; nếu cổng có một đường điểm-điểm hoàn toàn phức tạp, thì không cần thuật toán CSMA/CD. Khi một frame đến, cầu nối trích xuất địa chỉ đích từ tiêu đề frame và tra cứu nó trong một bảng để xem nên gửi frame đi đâu. Đối với Ethernet, địa chỉ này là địa chỉ đích 48-bit được hiển thị trong Hình 4-14. Cầu nối chỉ xuất frame trên cổng ở nơi cần nó và có thể chuyển tiếp nhiều frame cùng lúc.

Các cầu có hiệu suất tốt hơn nhiều so với các trung tâm, và sự cách ly giữa các cổng cầu cũng có nghĩa là các đường dây đầu vào có thể chạy ở tốc độ khác nhau, thậm chí có thể với các loại mạng khác nhau. Một ví dụ phổ biến là một cầu có các cổng kết nối với Ethernet 10-, 100-và 1000-Mbps. Cần đệm bên trong cầu để chấp nhận một frame trên một cổng và truyền frame ra trên một cổng khác. Nếu các frame vào nhanh hơn khả năng truyền lại, cầu có thể hết dung lượng.

không gian đệm và phải bắt đầu loại bỏ các frame. Ví dụ, nếu một gigabit Ethernet đang đổ bit vào Ethernet 10-Mbps ở tốc độ cao nhất, bridge sẽ phải đệm chúng, hy vọng không hết bộ nhớ. Vấn đề này vẫn tồn tại ngay cả khi tất cả các cổng chạy ở cùng tốc độ, vì nhiều hơn một cổng có thể gửi các frame đến một cổng đích đã cho.

Ban đầu các bridge được dự định để có thể tham gia vào các loại mạng LAN khác nhau, ví dụ, Ethernet và mạng LAN Token Ring. Tuy nhiên, điều này không bao giờ hoạt động tốt vì sự khác biệt giữa các mạng LAN. Các định dạng frame khác nhau đòi hỏi sao chép và định dạng lại, điều này tốn thời gian của CPU, đòi hỏi một tính toán tổng kiểm tra mới, và có khả năng lỗi không bị phát hiện do bit xấu trong bộ nhớ của bridge. Độ dài frame tối đa khác nhau cũng là một vấn đề nghiêm trọng mà không có giải pháp tốt. Về cơ bản, các frame quá lớn để chuyển tiếp phải bị loại bỏ. Quá nhiều cho tính minh bạch.

Hai lĩnh vực khác nhau mà mạng LAN có thể khác nhau là an ninh và chất lượng dịch vụ. Một số mạng LAN có mã hóa lớp liên kết, ví dụ 802.11, và một số không, ví dụ Ethernet. Một số mạng LAN có các tính năng chất lượng dịch vụ như ưu tiên, ví dụ 802.11, và một số không, ví dụ Ethernet. Do đó, khi một frame phải di chuyển giữa các mạng LAN này, tính an ninh hay chất lượng dịch vụ mà người gửi mong đợi có thể không được cung cấp. Vì tất cả các lý do này, các bridge hiện đại thường hoạt động cho một kiểu mạng, và các router (mà chúng ta sẽ sớm tìm ra) được dùng để tham gia các kiểu mạng khác nhau.

Bộ chuyển mạch là một cái tên khác của cầu nối hiện đại. Sự khác biệt liên quan nhiều đến marketing hơn là kỹ thuật, nhưng có một vài điểm đáng để biết. Các cầu nối được phát triển khi Ethernet cổ điển được sử dụng, vì vậy chúng có xu hướng tham gia tương đối ít mạng LAN và do đó có tương đối ít cổng. Thuật ngữ " công tắc " ngày nay phổ biến hơn. Ngoài ra, các cài đặt hiện đại đều sử dụng các liên kết điểm-điểm, chẳng hạn như cáp xoắn đôi, vì vậy các máy tính riêng lẻ cắm trực tiếp vào một công tắc và do đó công tắc sẽ có xu hướng có nhiều cổng. Cuối cùng, " công tắc " cũng được sử dụng như một thuật ngữ chung. Với một cầu nối, chức năng là rõ ràng. Mặt khác, một công tắc có thể đề cập đến một công tắc Ethernet hoặc một loại thiết bị hoàn toàn khác đưa ra quyết định chuyển tiếp, chẳng hạn như công tắc điện thoại.

Cho đến nay, chúng ta đã thấy các bộ lặp và trung tâm, thực ra khá giống nhau, cũng như các cầu nối và công tắc, thậm chí còn giống nhau hơn nữa. Bây giờ chúng ta chuyển lên các bộ định tuyến, khác với tất cả những cái trên. Khi một gói tin đi vào bộ định tuyến, tiêu đề khung và trailer bị tước đi và gói tin nằm trong trường tải trọng của khung (được tô màu trong Hình 4-37) được chuyển cho phần mềm định tuyến. Phần mềm này sử dụng tiêu đề gói tin để chọn một đường ra. Đối với gói tin IP, tiêu đề gói tin sẽ chứa địa chỉ 32-bit (IPv4) hoặc 128-bit (IPv6 ), nhưng không phải là địa chỉ IEEE 802 48-bit. Phần mềm định tuyến không thấy địa chỉ khung và thậm chí không biết liệu gói tin đi vào trên mạng LAN hay trên đường điểm-điểm. Chúng ta sẽ nghiên cứu các bộ định tuyến và định tuyến trong Chương 5.

Lên một lớp khác, chúng ta tìm thấy cổng vận chuyển. Những kết nối này kết nối hai máy tính sử dụng các giao thức vận chuyển hướng kết nối khác nhau. Ví dụ, giả sử một

máy tính sử dụng giao thức TCP/IP định hướng kết nối cần phải nói chuyện với một máy tính sử dụng một giao thức vận chuyển định hướng kết nối khác gọi là SCTP. Cổng vận chuyển có thể sao chép các gói tin từ một kết nối này sang kết nối khác, định dạng lại chúng khi cần thiết.

Cuối cùng, cổng ứng dụng hiểu định dạng và nội dung của dữ liệu và có thể dịch tin nhắn từ định dạng này sang định dạng khác. Một cổng email có thể dịch tin nhắn Internet thành tin nhắn SMS cho điện thoại di động, ví dụ. Giống như "chuyển đổi", "cổng" là một thuật ngữ chung. Nó đề cập đến một quá trình chuyển tiếp chạy ở một lớp cao.

# 4.7.5 Mạng LAN ảo

Trong những ngày đầu của mạng nội bộ, những sợi cáp dày màu vàng luồn qua các ống dẫn cáp của nhiều tòa nhà văn phòng. Tất cả các máy tính mà họ đi qua đều được cắm vào mạng. Không ai nghĩ rằng máy tính nào thuộc mạng LAN nào. Tất cả mọi người trong các văn phòng liền kề đều được đặt trên cùng một mạng LAN, cho dù họ có thuộc về nhau hay không. Địa lý đã làm nổi bật các biểu đồ tổ chức doanh nghiệp.

Với sự ra đời của dây xoắn và trục quay vào thập niên 1990, mọi thứ đã thay đổi. Các tòa nhà được nối dây (với chi phí đáng kể) để tách tất cả các ống màu vàng trong vườn ra và lắp các dây xoắn từ mọi văn phòng đến các tủ nối dây trung tâm ở cuối hành lang hoặc trong phòng máy trung tâm, như hình 4-38. Nếu Phó chủ tịch phụ trách nối dây là người có tầm nhìn xa, các dây xoắn loại 5 sẽ được lắp đặt; nếu ông là người nối dây, dây điện thoại (loại 3) sẽ được sử dụng (chỉ được thay thế vài năm sau đó, khi Ethernet nhanh xuất hiện).

Ngày nay, cáp đã thay đổi và các trung tâm đã trở thành các công tắc, nhưng mô hình dây dẫn vẫn như cũ. Mô hình này giúp định cấu hình mạng LAN một cách logic hơn là vật lý. Ví dụ, nếu một công ty muốn có mạng LAN k, họ có thể mua các công tắc k. Bằng cách cẩn thận chọn đầu nối để cắm vào các công tắc, người sử dụng mạng LAN có thể được lựa chọn theo cách có ý nghĩa tổ chức, không quan tâm quá nhiều đến địa lý.

Ai trên mạng LAN nào có quan trọng không? Xét cho cùng, trong hầu hết các tổ chức, tất cả các mạng LAN đều được kết nối với nhau. Nói tóm lại, đúng là như vậy. Các nhà quản trị mạng thích nhóm người dùng trên mạng LAN để phản ánh cấu trúc tổ chức hơn là bố cục vật lý của tòa nhà, vì nhiều lý do. Một vấn đề là an ninh. Một mạng LAN có thể lưu trữ các máy chủ Web và các máy tính khác dành cho mục đích công cộng. Một mạng LAN khác có thể lưu trữ các máy tính chứa các hồ sơ của bộ phận Nhân sự không được truyền ra ngoài bộ phận. Trong tình huống như vậy, việc đặt tất cả các máy tính vào một mạng LAN duy nhất và không cho phép truy cập bất kỳ máy chủ nào từ mạng LAN là điều có ý nghĩa. Ban quản lý có xu hướng cau mày khi nghe thấy rằng một sự sắp xếp như vậy là không thể.

Vấn đề thứ hai là tải. Một số mạng LAN được sử dụng nhiều hơn những mạng khác và có thể sẽ rất tốt nếu tách chúng ra. Ví dụ, nếu những người trong nghiên cứu đang tiến hành tất cả các loại thí nghiệm hấp dẫn mà đôi khi vượt khỏi tầm kiểm soát và hoàn toàn không thể kiểm soát được, thì bạn có thể làm một số việc như: " Tôi không thể kiểm soát được việc này ".

![](images/fec331b60d25423677e5d7ca25cc2d7f34e67e5ad67446b7cac34ae8c14f7277.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trạm Máy Tính 1"] --> B["Ống cáp"]
C["Trạm Máy Tính 2"] --> B
D["Trạm Máy Tính 3"] --> B
E["Trạm Máy Tính 4"] --> B
F["Trạm Máy Tính 5"] --> B
G["Trạm Máy Tính 6"] --> B
H["Trạm Máy Tính 7"] --> B
I["Trạm Máy Tính 8"] --> B
J["Switch Hub"] --> K["Hub"]
L["Tháp văn phòng"] --> M["Tháp văn phòng"]
N["Cặp xoắn vào trục"] --> O["Tháp văn phòng"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu D điền:#f9f,đột quỵ:#333
kiểu E điền:#f9f,đột quỵ:#333
kiểu F điền:#f9f,đột quỵ:#333
kiểu G tô:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
kiểu tôi điền:#f9f,đột quỵ:#333
kiểu J điền:#f9f,đột quỵ:#333
kiểu K điền:#ccf,đột quỵ:#333
kiểu L điền:#ccf,đột quỵ:#333
kiểu M điền:#ccf,đột quỵ:#333
kiểu N điền:#ccf,đột quỵ:#333
```
</details>

Hình 4-38. Một tòa nhà có hệ thống dây dẫn tập trung sử dụng các nút điều khiển và công tắc.

Khi các nhà quản lý không thể đáp ứng được nhu cầu sử dụng mạng LAN của họ, họ có thể không nhiệt tình trong việc đóng góp một phần năng lực mà họ dự định sử dụng cho hội nghị truyền hình để giúp đỡ. Tuy nhiên, điều này có thể gây ấn tượng với ban quản lý về sự cần thiết phải cài đặt một mạng lưới nhanh hơn.

Vấn đề thứ ba là lưu lượng phát sóng. Các cầu phát sóng lưu lượng khi không biết vị trí của điểm đến, và các giao thức tầng trên cũng sử dụng phát sóng. Ví dụ, khi người dùng muốn gửi gói tin đến địa chỉ IP x, làm thế nào để biết địa chỉ MAC nào để đặt vào khung? Chúng ta sẽ nghiên cứu câu hỏi này trong Chương 5, nhưng tóm tắt ngắn gọn, câu trả lời là nó phát sóng một khung chứa câu hỏi "Ai sở hữu địa chỉ IP x?" Sau đó, nó chờ câu trả lời. Khi số lượng máy tính trong mạng LAN tăng lên, số lượng phát sóng cũng tăng theo. Mỗi phát sóng tiêu tốn nhiều dung lượng mạng LAN hơn một khung thông thường vì nó được gửi đến mọi máy tính trên mạng LAN. Bằng cách giữ cho mạng LAN không lớn hơn số lượng cần thiết, ảnh hưởng của lưu lượng phát sóng sẽ giảm.

Liên quan đến các chương trình phát sóng là vấn đề mà một lần trong một thời gian một giao diện mạng sẽ bị hỏng hoặc bị cấu hình sai và bắt đầu tạo ra một dòng vô tận của các khung phát sóng. Nếu mạng thực sự không may mắn, một số trong những khung này sẽ gợi ra các phản ứng dẫn đến lưu lượng truy cập nhiều hơn bao giờ hết. Kết quả của cơn bão phát sóng này là (1) toàn bộ dung lượng mạng LAN bị chiếm bởi các khung này, và (2) tất cả các máy trên tất cả các mạng LAN kết nối với nhau bị tê liệt chỉ xử lý và loại bỏ tất cả các khung đang được phát sóng.

Lúc đầu, có vẻ như các cơn bão phát sóng có thể bị giới hạn về phạm vi và tiếp cận bằng cách tách các mạng LAN bằng cầu hoặc công tắc, nhưng nếu mục tiêu là đạt được

transparency (nghĩa là một máy có thể được di chuyển đến một mạng LAN khác trên cầu mà không ai nhận thấy nó), sau đó các cây cầu phải chuyển tiếp các khung phát sóng.

Đã hiểu tại sao các công ty muốn có nhiều mạng LAN với phạm vi giới hạn, chúng ta hãy quay lại vấn đề tách rời cấu trúc liên kết logic khỏi cấu trúc liên kết vật lý. Xây dựng một cấu trúc liên kết vật lý để phản ánh cơ cấu tổ chức có thể tăng thêm công việc và chi phí, ngay cả khi có dây dẫn và công tắc tập trung. Ví dụ, nếu hai người trong cùng một bộ phận làm việc trong các tòa nhà khác nhau, có thể dễ dàng nối họ với các công tắc khác nhau thuộc các mạng LAN khác nhau. Ngay cả khi điều này không xảy ra, một người dùng có thể bị chuyển từ bộ phận này sang bộ phận khác mà không thay đổi văn phòng, hoặc thay đổi văn phòng mà không thay đổi phòng ban. Điều này có thể dẫn đến việc người dùng bị chuyển nhầm mạng LAN cho đến khi một quản trị viên thay đổi thủ công đầu nối của người dùng từ bộ phận này sang bộ phận khác. Hơn nữa, số lượng máy tính thuộc các bộ phận khác nhau có thể không phù hợp với số cổng trên công tắc; một số bộ phận quá nhỏ và một số khác quá lớn đến mức cần nhiều công tắc. Điều này dẫn đến việc các cổng chuyển mạch bị lãng phí và không được sử dụng.

Trong nhiều công ty, thay đổi tổ chức xảy ra mọi lúc, có nghĩa là quản trị hệ thống dành rất nhiều thời gian kéo phích cắm ra và đẩy chúng trở lại một nơi khác.Ngoài ra, trong một số trường hợp, sự thay đổi không thể được thực hiện hoàn toàn vì cặp xoắn từ máy của người dùng quá xa công tắc chính xác (ví dụ: trong nhà không đúng) hoặc các cổng chuyển mạch có sẵn trên mạng LAN không đúng.

Để đáp ứng yêu cầu linh hoạt hơn của khách hàng, các nhà cung cấp mạng bắt đầu tìm cách kết nối lại các tòa nhà hoàn toàn bằng phần mềm. Khái niệm được tạo ra được gọi là VLAN (LAN ảo ). Nó đã được ủy ban IEEE 802 tiêu chuẩn hóa và hiện đang được triển khai rộng rãi trong nhiều tổ chức. Giờ chúng ta hãy xem xét nó.

Mạng VLAN dựa vào bộ chuyển đổi nhận biết VLAN. Để thiết lập mạng dựa vào VLAN, quản trị mạng quyết định sẽ có bao nhiêu VLAN, máy tính nào sẽ dùng VLAN nào, và VLAN sẽ được gọi là gì. Thường thì các VLAN được đặt tên (không chính thức) theo màu sắc, vì khi đó có thể in sơ đồ màu hiển thị bố trí vật lý của máy, với các thành viên của mạng LAN màu đỏ màu đỏ, các thành viên của mạng LAN màu xanh lá cây màu xanh lá, v. v. Bằng cách này, cả bố trí vật lý và lôgíc đều có thể nhìn thấy trong một ô xem duy nhất.

Ví dụ, xem xét mạng LAN cầu nối của Hình 4-39, trong đó 9 máy thuộc VLAN G (màu xám) và 5 máy thuộc VLAN W (trắng ). Các máy từ VLAN xám được trải rộng trên hai công tắc, bao gồm hai máy kết nối với công tắc thông qua một trung tâm.

Để làm cho VLAN hoạt động đúng, cần thiết lập các bảng cấu hình trong các cây cầu. Những bảng này cho biết có thể truy cập VLAN nào qua cổng nào. Khi một khung xuất hiện từ, v. d., VLAN màu xám, nó phải được chuyển tiếp trên mọi cổng đánh dấu G. Điều này đúng với lưu lượng thông thường (v. d., unicast) mà cây cầu chưa biết vị trí đích đến, cũng với lưu lượng đa cổng và phát thanh. Ghi chú rằng một cổng có thể được đánh dấu nhiều màu VLAN.

![](images/c2320841713f16c354b3df7ed3ee500169a43a2b750603c7b885ffa6b122e831.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Trạm xám"] --> B["G"]
C["Cổng xám"] --> D["G"]
E["Cầu"] --> F["G"]
B --> G["B1"]
D --> G
F --> G
G --> H["GW"]
H --> I["Cổng Xám và Trắng"]
Tôi --> J["W"]
J --> K["B2"]
K --> L["W"]
L --> M["Hub"]
M --> N["Cổng trắng"]
N --> O["Trạm trắng"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu E điền:#f9f,đột quỵ:#333
kiểu K điền:#ccf,đột quỵ:#333
kiểu M điền:#ccf,đột quỵ:#333
```
</details>

Hình 4-39. Hai mạng VLAN màu xám và trắng trên một mạng LAN nối tiếp nhau.

Ví dụ, giả sử một trong các trạm xám được cắm vào cầu B1 trong Hình 4-39 gửi một khung đến một đích mà không được quan sát trước. Cầu B1 sẽ nhận khung và thấy rằng nó đến từ một máy trên VLAN xám, vì vậy nó sẽ làm ngập khung trên tất cả các cổng có nhãn G (ngoại trừ cổng đến ). Khung sẽ được gửi đến năm trạm xám khác gắn vào B1 cũng như trên liên kết từ B1 đến cầu B2. Tại cầu B2, khung tương tự được chuyển tiếp trên tất cả các cổng có nhãn G. Điều này gửi khung đến một trạm khác và trung tâm (sẽ truyền khung đến tất cả các trạm của nó ). Trung tâm có cả hai nhãn vì nó kết nối với máy từ cả hai VLAN. Khung không được gửi trên các cổng khác không có nhãn G vì cầu biết rằng không có máy nào trên VLAN xám có thể đến được qua các cổng này.

Trong ví dụ của chúng ta, khung chỉ được gửi từ cầu B1 đến cầu B2 vì có các máy trên VLAN màu xám được kết nối với B2. Nhìn vào VLAN màu trắng, chúng ta có thể thấy rằng cổng cầu B2 kết nối với cầu B1 không được dán nhãn W. Điều này có nghĩa là một khung trên VLAN màu trắng sẽ không được chuyển tiếp từ cầu B2 đến cầu B1. Hành vi này là đúng vì không có trạm nào trên VLAN màu trắng được kết nối với B1.

# Tiêu chuẩn IEEE 802.1Q

Để thực hiện sơ đồ này, các cầu cần biết khung tới thuộc về VLAN nào. Không có thông tin này, ví dụ, khi cầu B2 nhận một khung từ cầu B1 trong Hình 4-39, nó không thể biết chuyển tiếp khung tới trên VLAN màu xám hay trắng. Nếu chúng ta đang thiết kế một kiểu mạng LAN mới, sẽ đủ dễ để thêm một trường VLAN vào tiêu đề. Nhưng phải làm gì với Ethernet, mạng LAN chiếm ưu thế, và không có trường dự phòng nào cho định danh VLAN?

Ủy ban IEEE 802 đã gặp phải vấn đề này vào năm 1995. Sau nhiều thảo luận, họ làm một việc không tưởng và thay đổi phần đầu Ethernet. Định dạng mới này được xuất bản trong tiêu chuẩn IEEE 802.1Q, phát hành năm 1998. Định dạng mới này được dùng để thay đổi cấu hình Ethernet.

chứa một thẻ VLAN; chúng ta sẽ kiểm tra nó trong chốc lát. Không có gì ngạc nhiên khi việc thay đổi một cái gì đó đã được thiết lập tốt như là phần đầu Ethernet không phải là hoàn toàn tầm thường. Một vài câu hỏi nảy ra trong đầu là: '

1. Có cần chúng ta vứt bỏ vài trăm triệu thẻ Ethernet hiện có không?
2. Nếu không, ai tạo ra các trường mới?   
3. Điều gì xảy ra với những khung hình đã có kích thước tối đa?

Tất nhiên, ủy ban 802 đã nhận thức được (một cách quá đau đớn) những vấn đề này và phải đưa ra giải pháp, và đã làm được.

Chìa khoá của giải pháp là nhận ra rằng các trường VLAN chỉ được sử dụng bởi các cầu và công tắc chứ không phải bởi các máy người dùng. Như vậy, trong Hình 4-39, chúng không thực sự cần thiết phải có mặt trên các đường đi ra đến các trạm cuối chừng nào chúng còn nằm trên đường giữa các cầu. Ngoài ra, để sử dụng VLAN, các cầu phải được VLAN nhận thức. Điều này làm cho thiết kế khả thi.

Về việc vứt bỏ mọi thẻ Ethernet hiện có, câu trả lời là không. Hãy nhớ rằng ủy ban 802.3 thậm chí còn không thể yêu cầu người ta thay đổi trường Kiểu thành trường Chiều dài. Bạn có thể hình dung phản ứng của người ta trước thông báo rằng mọi thẻ Ethernet hiện có phải bị vứt bỏ. Tuy nhiên, các thẻ Ethernet mới thì tương thích với 802.1Q và có thể điền đúng vào các trường VLAN.

Bởi vì có thể có máy tính (và bộ chuyển mạch) không nhận biết VLAN, cầu nhận biết VLAN đầu tiên chạm vào khung thêm trường VLAN, và cầu cuối cùng sẽ gỡ bỏ chúng. Một ví dụ về tô pô hỗn hợp được hiển thị trong Hình 4-40. Trong hình này, máy tính nhận biết VLAN tạo ra trực tiếp khung có thẻ (tức là 802.1Q ), và chuyển mạch tiếp theo sử dụng các thẻ này. Các ký hiệu được tô đậm là nhận biết VLAN, còn

![](images/4437e116092e802de5db2f01e398cad6a02e481a834a3bcfe5347aa851175519.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Khung được gắn thẻ"] --> B1
B1 --> B2
B2 --> B3
B3 --> B5
B5 --> B6
B6 --> B4
B4 --> B1
B4 --> B2
B4 --> B3
B3 --> B6
B6 --> B5
B5 --> B6
B4 -->|Máy chủ và cầu nối nhận biết Vlan| B1
B6 -->|Cầu nối và máy chủ cũ| B5
```
</details>

Hình 4-40. Mạng LAN kết nối chỉ nhận biết một phần VLAN. Các ký hiệu được tô sáng là nhận biết VLAN. Các ký hiệu trống thì không.

Với 802.1Q, khung được tô màu tùy theo cổng nhận chúng. Để phương pháp này hoạt động, mọi máy trên một cổng phải thuộc về cùng một VLAN, làm giảm tính linh hoạt. Lấy thí dụ, trong Hình 4-47, thuộc tính này đúng cho

tất cả các cổng nơi một máy tính riêng lẻ kết nối với cầu nối, nhưng không dành cho cổng nơi trung tâm kết nối với cầu nối B2.

Ngoài ra, bridge có thể sử dụng giao thức lớp cao hơn để chọn màu.Theo cách này, các khung đến một cổng có thể được đặt trong các VLAN khác nhau tùy thuộc vào việc chúng mang gói IP hoặc khung PPP.

Có thể dùng các phương pháp khác, nhưng không được 802.1Q hỗ trợ. Lấy ví dụ, địa chỉ MAC có thể được dùng để chọn màu VLAN. Có thể hữu ích cho các khung hình đến từ mạng LAN 802.11 gần đó, trong đó máy tính xách tay gửi khung hình qua các cổng khác nhau khi di chuyển. Một địa chỉ MAC sẽ được ánh xạ tới một VLAN cố định bất kể nó nhập vào cổng nào trên mạng LAN.

Đối với vấn đề của khung dài hơn 1518 byte, 802.1Q chỉ cần nâng giới hạn lên 1522 byte. May mắn thay, chỉ có máy tính nhận biết VLAN và các công tắc phải hỗ trợ các khung dài hơn.

Bây giờ chúng ta hãy xem định dạng frame 802.1Q. Nó được hiển thị trong Hình 4-41. Thay đổi duy nhất là thêm một cặp trường 2 byte. Trường đầu tiên là ID VLANprotocol. Nó luôn có giá trị 0x8100. Vì con số này lớn hơn 1500, mọi thẻ Ethernet đều diễn giải nó như một kiểu chứ không phải là chiều dài. Một thẻ cũ làm gì với một frame như thế thì còn chưa rõ vì những frame như thế không được gửi cho thẻ cũ.

![](images/005b296e12e3b2de692667c6d3f06d1d1d44874b2b6f6003a25009b1e2962716.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Địa chỉ đích 802.3"] --> B["Địa chỉ đích 802.1Q"]
B --> C["6000 Địa chỉ nguồn"]
C --> D["Thẻ"]
D --> E["Chiều dài"]
E --> F["Dữ liệu"]
F --> G["Pad"]
G --> H["Tổng kiểm tra"]
I["ID giao thức Vlan (0x8100)"] --> J["Pri"]
J --> K["C FI"]
K --> L["Mã định danh Vlan"]
```
</details>

Hình 4-41. Các định dạng frame Ethernet 802.3 (cũ) và 802.1Q.

Trường ưu tiên 3-bit không liên quan gì đến các VLAN, nhưng vì thay đổi tiêu đề Ethernet là một sự kiện chỉ xảy ra một lần trong một thập kỷ, mất ba năm và có tới một trăm người tham gia, tại sao không đưa vào một số điều tốt đẹp khác khi bạn đang làm việc đó? Trường này giúp phân biệt lưu lượng thời gian thực cứng với lưu lượng thời gian thực mềm với lưu lượng không nhạy với thời gian để cung cấp dịch vụ chất lượng hơn qua Ethernet. Nó cần thiết cho voice over Ethernet (mặc dù nói cho công bằng, IP đã có một trường tương tự trong một phần tư thế kỷ và không ai sử dụng nó).

Lĩnh vực cuối cùng, CFI (chỉ thị định dạng quy ước), nên được gọi là CEI (chỉ thị bản ngã công ty). ban đầu nó được dự định để chỉ ra thứ tự của

Các bit trong địa chỉ MAC (về cuối nhỏ so với về cuối lớn) nhưng việc sử dụng đó đã bị lãng quên trong những tranh cãi khác. Sự hiện diện của nó giờ đây chỉ ra rằng trọng tải chứa một khung 802.5 đóng băng-tái sấy, nó hy vọng tìm thấy một mạng LAN 802.5 khác tại đích trong khi được Ethernet mang đi ở giữa. Tất nhiên, toàn bộ sự sắp xếp này không liên quan gì đến VLAN. Nhưng chính trị của ủy ban tiêu chuẩn không khác gì chính trị thông thường: nếu bạn bỏ phiếu cho bit của tôi, tôi sẽ bỏ phiếu cho bit của bạn. Giao dịch ngựa là tốt nhất.

Như đã nói ở trên, khi một khung được gắn thẻ đến một công tắc nhận biết VLAN, công tắc này dùng định danh VLAN như một chỉ mục vào bảng để tìm ra cổng nào để gửi nó vào. Nhưng bảng này từ đâu đến? Nếu nó được xây dựng thủ công, chúng ta trở lại bình phương không: cấu hình thủ công của các cây cầu. Cái hay của cây cầu trong suốt là nó cắm-và-chạy và không yêu cầu bất kỳ cấu hình thủ công nào. Sẽ là một sự xấu hổ khủng khiếp nếu mất tính chất đó. May mắn thay, các cây cầu nhận biết VLAN cũng có thể tự động định hình dựa trên quan sát các thẻ đi qua. Nếu một khung được gắn thẻ là VLAN 4 đến cổng 3, rõ ràng một số máy trên cổng 3 là trên VLAN 4. Tiêu chuẩn 802.1Q giải thích cách xây dựng các bảng động, chủ yếu bằng cách tham chiếu các phần thích hợp của tiêu chuẩn 802.1D.

Trước khi rời đề tài định tuyến VLAN, chúng ta cần quan sát lần cuối. Nhiều người trong thế giới Internet và Ethernet cuồng tín ủng hộ mạng không kết nối và kịch liệt phản đối bất cứ thứ gì làm hỏng kết nối trong các lớp liên kết dữ liệu hay mạng. Tuy nhiên, các VLAN lại giới thiệu một thứ tương tự đến kinh ngạc với kết nối. Để sử dụng đúng cách các VLAN, mỗi frame mang một định danh đặc biệt mới được dùng như một chỉ mục vào một bảng bên trong công tắc để tra cứu nơi frame được cho là sẽ được gửi đi. Đó chính xác là điều xảy ra trong các mạng hướng kết nối. Trong các mạng không kết nối, chính địa chỉ đích được dùng để định tuyến, chứ không phải một loại định danh kết nối nào đó. Chúng ta sẽ thấy thêm về tính kết nối đang bò trườn này trong Chương 5.

# 4.8 TÓM TẮT

Một số mạng lưới có một kênh duy nhất được sử dụng cho tất cả các hoạt động giao tiếp. Trong các mạng lưới này, vấn đề thiết kế chính là phân bổ kênh này cho các trạm cạnh tranh muốn sử dụng nó. FDM và TDM là hai phương pháp phân bổ đơn giản và hiệu quả khi số lượng trạm nhỏ và cố định và lưu lượng truy cập liên tục. Cả hai đều được sử dụng rộng rãi trong những trường hợp này, ví dụ như để phân chia băng thông trên các trung tâm điện thoại. Tuy nhiên, khi số lượng trạm lớn và thay đổi hoặc lưu lượng truy

Nhiều thuật toán phân bổ kênh động đã được phát minh. Giao thức ALOHA, có và không có rãnh, được sử dụng trong nhiều dẫn xuất trong thực tế

Ví dụ, trong các mạng DOCSIS, các trạm có thể tránh bắt đầu truyền trong khi một trạm khác đang truyền. Kỹ thuật này, cảm biến sóng mang, đã dẫn đến nhiều giao thức CSMA cho mạng LAN và MAN. Nó là cơ sở cho các mạng Ethernet và 802.11 cổ điển.

Một nhóm giao thức loại bỏ hoàn toàn sự tranh cãi, hoặc ít nhất là giảm thiểu nó đáng kể, đã được biết đến trong nhiều năm. Giao thức bitmap, các tô pô như vòng, và giao thức đếm ngược nhị phân loại bỏ hoàn toàn sự tranh cãi. Giao thức cây đi bộ giảm nó bằng cách tự động chia các trạm thành hai nhóm rời nhau có kích thước khác nhau và chỉ cho phép tranh cãi trong một nhóm; lý tưởng là nhóm đó được chọn sao cho chỉ một trạm sẵn sàng gửi khi được phép. Các phiên bản hiện đại của giao thức MAC, bao gồm D

Các mạng LAN không dây có thêm các vấn đề như khó cảm nhận được sự va chạm truyền dẫn, và các vùng phủ sóng của các trạm có thể khác nhau. Trong mạng LAN không dây chiếm ưu thế, IEEE 802.11, các trạm sử dụng CSMA/CA để giảm thiểu vấn đề đầu tiên bằng cách để lại các khoảng trống nhỏ để tránh va chạm. Các trạm cũng có thể sử dụng giao thức RTS/CTS để chống lại các thiết bị đầu cuối ẩn phát sinh do vấn đề thứ hai, mặc dù chi

Ngược lại, nhiều khách hàng hiện nay sử dụng cơ chế để thực hiện lựa chọn kênh để tránh tranh chấp.IEEE 802.11 thường được sử dụng để kết nối máy tính xách tay và các thiết bị khác với các điểm truy cập không dây, nhưng nó cũng có thể được sử dụng giữa các thiết bị.Bất kỳ một trong nhiều lớp vật lý có thể được sử dụng, bao gồm FDM đa kênh có và không có nhiều ăng-ten, và phổ trải rộng.Các phiên bản hiện đại của 802.11 bao gồm các tính năng bảo mật ở lớp liên kết, bao gồm hỗ trợ xác thực, cũng như mã hoá nâng cao để hỗ trợ truyền MIMO.

Ethernet là dạng chủ đạo của mạng LAN có dây. Ethernet cổ điển dùng CSMA/CD để phân bổ kênh trên một cáp màu vàng có kích thước bằng một ống nước chạy ngoằn ngoèo từ máy này sang máy khác. Kiến trúc đã thay đổi khi tốc độ tăng từ 10 Mbps lên 10 Gbps và tiếp tục tăng. Giờ thì các liên kết điểm-điểm như xoắn pair được gắn vào các hub và switch. Với các switch hiện đại và các liên kết đầy đủ phức tạp, không có sự tranh cãi nào trên các liên kết và switch có thể chuyển tiếp khung giữa các cổng khác nhau song song.

Với các tòa nhà đầy các mạng LAN, cần có một cách để kết nối tất cả chúng. Cầu cắm-và-chạy được dùng cho mục đích này. Các cầu được xây dựng với thuật toán học ngược và thuật toán cây bao trùm. Vì chức năng này được xây dựng trong các công tắc hiện đại, thuật ngữ " cầu " và " công tắc " được dùng thay thế cho nhau. Để giúp quản lý các mạng LAN được bắc cầu, các VLAN cho phép tô pô vật lý được chia thành các tô pô logic khác nhau. Tiêu chuẩn VLAN

# VẤN ĐỀ

1. Đối với vấn đề này, hãy dùng công thức trong chương này, nhưng trước tiên hãy nêu công thức. Các khung đến ngẫu nhiên một kênh 100-Mbps để truyền. Nếu kênh bận khi khung đến, nó sẽ đợi đến lượt trong hàng đợi. Chiều dài khung được phân phối theo hàm mũ với trung bình 10.000 bit/khung. Với mỗi tỷ lệ khung đến sau đây, hãy cho độ trễ mà khung trung bình trải nghiệm, bao gồm cả thời gian xếp hàng và thời gian truyền.

(a) 90 khung hình/giây.   
(b) 900 khung hình/giây.   
(c) 9000 khung hình/giây.

2. Một nhóm N trạm dùng chung một kênh ALOHA thuần túy 56kbps. Mỗi trạm trung bình xuất ra một khung hình 1000bit cứ mỗi 100 giây, ngay cả khi khung hình trước chưa được gửi đi (v. d., các trạm có thể đệm các khung hình đi).
3. Hãy xem xét độ trễ của ALOHA nguyên chất so với ALOHA có rãnh ở mức tải thấp. Cái nào ít trễ hơn? Hãy giải thích câu trả lời của bạn.
4. Một lượng lớn người dùng ALOHA có thể tạo ra 50 yêu cầu/giây, bao gồm cả truyền gốc và truyền lại. Thời gian được phân chia theo đơn vị 40 msec.

(a) Cơ hội thành công trong lần thử đầu tiên là bao nhiêu?

(b) Xác suất chính xác của

/$k$
/
va chạm rồi thành công?

(c) Số lần cố gắng truyền tin dự kiến cần thiết là bao nhiêu?

5. Trong hệ thống ALOHA có khe cắm vô hạn dân số, số khe trung bình một trạm chờ giữa va chạm và truyền tải lại là 4. Vẽ đường cong độ trễ so với thông lượng của hệ thống này.

6. Chiều dài khe cắm tranh chấp trong CSMA/CD đối với (a) cáp đôi dẫn điện dài 2km (trong đó tốc độ truyền tín hiệu là 2km) là bao nhiêu?

/$82\%$
/
( b) một cáp quang đa chế độ 40 km (tốc độ truyền tín hiệu là

/$65\%$
/
của tốc độ truyền tín hiệu trong chân không)?

7. Trong trường hợp xấu nhất, một trạm, s, phải đợi bao lâu trước khi nó có thể bắt đầu truyền khung hình của nó qua một mạng LAN sử dụng giao thức bitmap cơ bản?

8. Trong giao thức đếm ngược nhị phân, giải thích cách một trạm có số thấp hơn có thể bị bỏ đói khi gửi một gói tin.

9. Xem Hình 4-10. Giả sử rằng các trạm biết rằng có bốn trạm sẵn sàng: B, D, G và H. Làm thế nào để giao thức thích nghi cây đi bộ đi qua cây để cho cả bốn trạm gửi khung của chúng? Có bao nhiêu va chạm bổ sung xảy ra nếu việc tìm kiếm bắt đầu từ gốc?

10.16 trạm, từ 1 đến 16 trạm, đang tranh giành việc sử dụng một kênh chia sẻ bằng cách sử dụng giao thức thích ứng với lối đi trên cây. Nếu tất cả các trạm có địa chỉ là số nguyên tố đột nhiên sẵn sàng ngay lập tức, cần bao nhiêu khe bit để giải quyết tranh chấp?

11. Một nhóm bạn bè tụ tập lại để chơi các trò chơi điện tử có tính tương tác cao và sử dụng mạng. Những người bạn chơi cùng nhau bằng cách sử dụng mạng không dây băng thông rộng. Tín hiệu không dây không thể truyền qua tường, nhưng những người bạn ở cùng một phòng. Trong một thiết lập như vậy, tốt nhất nên sử dụng CSMA không liên tục hoặc giao thức vòng token? Xin giải thích câu trả lời của bạn.
12. Hãy xem xét năm trạm không dây A, B, C, D và E. Trạm A có thể liên lạc với tất cả các trạm khác. Trạm B có thể liên lạc với A, C và E. C có thể liên lạc với A, B và D. D có thể liên lạc với A, C và E. E có thể liên lạc với A, D và B.

(a) Khi A gửi cho B, những thông tin liên lạc nào khác có thể có?
(b) Khi B gửi cho A, những thông tin liên lạc nào khác có thể có?
(c) Khi B gửi cho C, những thông tin liên lạc nào khác có thể có?

13. Sáu trạm, từ A đến F, liên lạc với nhau bằng giao thức MACA. Liệu có thể có hai lần truyền tín hiệu xảy ra cùng lúc không? Hãy giải thích câu trả lời của bạn.
14. Tòa nhà văn phòng 7 tầng có 15 văn phòng liền kề nhau trên một tầng. Mỗi văn phòng có một ổ cắm trên tường để cắm đầu cuối ở bức tường phía trước, do đó các ổ cắm tạo thành một lưới hình chữ nhật trên mặt phẳng đứng, khoảng cách giữa các ổ cắm theo cả hai chiều ngang và dọc là 4 m. Giả sử có thể chạy cáp thẳng giữa bất kỳ cặp ổ cắm nào theo chiều ngang, dọc hoặc chéo thì cần bao nhiêu mét cáp để nối tất cả các ổ cắm sử dụng hệ thống cáp này.

(a) Một cấu hình sao với một bộ định tuyến duy nhất ở giữa?
(b) Mạng LAN 802.3 cổ điển?

15. Tốc độ baud của Ethernet 10-Mbps cổ điển là bao nhiêu?
16. Phác thảo mã hóa Manchester trên Ethernet cổ điển cho luồng bit 0001110101.
17. Mạng CSMA/CD LAN dài 1km, tốc độ 10Mbps (không phải 802.3) có tốc độ truyền dẫn là :

/$200 \, m/\mu sec$
/
. Các bộ lặp không được phép trong hệ thống này. Các khung dữ liệu dài 256 bit, bao gồm 32 bit phần đầu, tổng kiểm tra và các chi phí khác. Khe bit đầu tiên sau khi truyền thành công được dành cho bộ nhận để chụp kênh để gửi một khung nhận 32 bit. Tốc độ dữ liệu hiệu quả, không tính chi phí, là bao nhiêu, giả sử không có va chạm?
18. Hai trạm CSMA/CD đang cố gắng truyền một khung hình. Cả hai đều tranh giành kênh, sử dụng thuật toán lùi mũ nhị phân sau một va chạm. Xác suất để tranh chấp kết thúc vào vòng k là bao nhiêu, và số vòng trung bình trong mỗi khoảng thời gian tranh chấp là bao nhiêu?
19. Một packet IP được truyền bằng Ethernet có chiều dài 60 byte, bao gồm tất cả các dòng đầu của nó. Nếu công ty trách nhiệm hữu hạn không được sử dụng, thì khung Ethernet có cần đệm thêm gì không, và nếu có thì bao nhiêu byte?
20. Các khung Ethernet phải dài ít nhất 64 byte để đảm bảo rằng máy phát vẫn còn chạy được trong trường hợp có va chạm ở đầu xa của cáp. Ethernet nhanh có cùng kích cỡ khung tối thiểu 64 byte nhưng có thể lấy bit ra nhanh hơn 10 lần. Làm sao để duy trì cùng kích cỡ khung tối thiểu?

21. Một số cuốn sách trích dẫn kích thước tối đa của một frame Ethernet là 1522 byte thay vì 1500 byte. Họ có sai không? Hãy giải thích câu trả lời của bạn.
( 22) Gigabit Ethernet có thể xử lý bao nhiêu frame/giây? Hãy suy nghĩ cẩn thận và tính đến tất cả các trường hợp liên quan. Gợi ý: việc gigabit Ethernet là một vấn đề là rất quan trọng. '
23. Đặt tên cho mạng cho phép đóng gói các khung liên tiếp nhau. Tại sao tính năng này lại đáng để có?
Hình 4-27: Bốn trạm A, B, C và D được hiển thị. Bạn nghĩ trạm nào gần trạm A nhất và tại sao?
25. Đưa ra một ví dụ để chứng minh rằng RTS/CTS trong giao thức 802.11 có một chút khác biệt so với giao thức MACA.
Hình 4-33 (b ). Hãy tưởng tượng rằng tất cả các trạm, cầu và trung tâm được hiển thị trong hình đều là các trạm không dây, và các liên kết chỉ ra rằng hai trạm nằm trong phạm vi của nhau. Nếu B2 đang truyền đến D khi B1 muốn truyền đến A và H1 muốn truyền đến F, cặp trạm nào là các đầu cuối bị che giấu hoặc bị lộ?
27. Mạng LAN không dây với một AP có 10 trạm khách. Bốn trong số các trạm này có tốc độ truyền dữ liệu 6 Mbps, bốn trạm có tốc độ truyền dữ liệu 18 Mbps, và hai trạm cuối cùng có tốc độ truyền dữ liệu 54 Mbps. Tốc độ truyền dữ liệu của mỗi trạm khi cả mười trạm truyền dữ liệu cùng nhau được truyền đi là bao nhiêu, và
(a) TXOP không được sử dụng?   
(b) TXOP được sử dụng?   
28. Giả sử một mạng LAN 802.11b 11Mbps đang truyền các khung 64 byte liên tiếp qua một kênh vô tuyến với một tỷ lệ bit sai số là

/$10^{-7}$
/
Trung bình sẽ có bao nhiêu khung hình bị hỏng mỗi giây?
29. Hai thiết bị kết nối với cùng một mạng 802.11 đang tải một tập tin lớn từ Internet. Giải thích cách một thiết bị có thể đạt được tốc độ dữ liệu cao hơn thiết bị kia bằng cách sử dụng cơ chế 802.11 nhằm cung cấp chất lượng dịch vụ.
Hình 4-28 cho thấy thời gian chờ đợi khác nhau trong 802.11 cho các khung hình có các ưu tiên khác nhau. Cách tiếp cận này ngăn chặn lưu lượng truy cập ưu tiên cao, chẳng hạn như các khung hình mang dữ liệu thời gian thực, khỏi bị kẹt sau lưu lượng thông thường. Nhược điểm của cách tiếp cận này là gì?
31. Đưa ra hai lý do tại sao mạng có thể sử dụng một mã sửa lỗi thay cho việc phát hiện và truyền lại lỗi.
32. Tại sao các giải pháp như PCF (Point Coordination Function) lại phù hợp hơn cho các phiên bản 802.11 hoạt động ở tần số cao hơn?
33. Một nhược điểm của cấu hình Bluetooth là chúng làm tăng độ phức tạp đáng kể cho giao thức. Làm thế nào để các cấu hình này trở thành một lợi thế từ góc độ ứng dụng?
Hãy tưởng tượng một mạng lưới trong đó các trạm liên lạc bằng cách sử dụng các chùm tia laser, tương tự như thiết lập trong Hình 2-11. Giải thích cách thiết lập này tương tự và khác với cả Ethernet và 802.11 như thế nào, và nó sẽ ảnh hưởng đến thiết kế của lớp liên kết dữ liệu và các giao thức MAC của nó ra sao.

35. Từ Hình 4-30, chúng ta thấy rằng một thiết bị Bluetooth có thể được đặt trong hai piconet cùng một lúc. Có lý do nào tại sao một thiết bị không thể là bộ điều khiển ở cả hai cùng một lúc?
36. Kích cỡ tối đa của trường dữ liệu cho khung Bluetooth 3 khe ở tốc độ cơ bản là bao nhiêu? Hãy giải thích câu trả lời của bạn.
Hình 4-24 cho thấy một số giao thức lớp vật lý. Giao thức lớp vật lý nào gần nhất với giao thức lớp vật lý Bluetooth? Sự khác biệt lớn nhất giữa hai giao thức là gì?
38. Trong văn bản có đề cập đến hiệu suất của khung 1 dòng có mã hóa lặp lại là khoảng

/$13\%$
/
Hiệu quả sẽ ra sao nếu một khung 5-slot với mã hóa lặp lại được sử dụng ở tốc độ dữ liệu cơ bản?
39. Các khung Beacon trong biến thể phổ nhảy tần số 802.11 chứa thời gian dừng. Bạn có nghĩ các khung đèn hiệu tương tự trong Bluetooth cũng chứa thời gian dừng không? Hãy thảo luận câu trả lời của bạn.
40. Một bộ chuyển mạch được thiết kế để sử dụng với Ethernet nhanh có một mặt sau có thể di chuyển 10 Gbps. Trong trường hợp xấu nhất nó có thể xử lý được bao nhiêu frame/giây?
41. Hãy xem xét mạng LAN mở rộng được kết nối bằng cầu nối B1 và B2 trong Hình 4-33 (b ). Giả sử bảng băm trong hai cầu nối này trống rỗng. Bảng băm của B2 sẽ trông như thế nào sau chuỗi truyền dữ liệu sau đây:

(a) B gửi khung tới E.

(b) F gửi khung tới A.

(c) A gửi khung cho B.

(d) G gửi khung tới E.

(e) D gửi khung tới C.

(f) C gửi khung cho A.

Coi rằng mọi khung được gửi sau khi khung trước đã được nhận.

42. Hãy xem xét mạng LAN mở rộng được kết nối bằng cầu nối B1 và B2 trong Hình 4-33 (b ). Giả sử bảng băm trong hai cầu trống. Việc truyền dữ liệu nào trong hai cầu này dẫn đến một bản phát:

(a) A gửi khung tới C.

(b) B gửi khung cho E.

(c) C gửi khung cho B.

(d) G gửi khung tới C.

(e) E gửi khung tới F.

(f) D gửi gói tin đến C.

Coi rằng mọi khung được gửi sau khi khung trước đã được nhận.

43. Hãy xem xét mạng LAN mở rộng được kết nối bằng cầu nối B1 và B2 như hình 4-33 (b ). Giả sử bảng băm trong hai cầu nối trống. Liệt kê tất cả các cổng mà một gói tin sẽ được chuyển tiếp cho chuỗi truyền dữ liệu sau:

(a) A gửi gói tin đến C.   
(b) E gửi gói tin đến F.   
(c) F gửi gói tin đến E.   
(d) G gửi gói tin đến E.

(e) D gửi gói tin đến A.   
(f) B gửi gói tin đến F.

Hình 4-36. Hình dung một cây cầu bổ sung, B0, nối với các cây cầu B4 và B5. Vẽ một cây bao trùm mới cho cấu trúc tô pô này.
45. Mô tả vắn tắt sự khác nhau giữa công tắc lưu-vận-tuyến và công tắc cắt qua.
46. Hãy xem xét một mạng LAN Ethernet với bảy cầu nối. Cầu 0 được nối với 1 và 2. Các cầu 3, 4, 5 và 6 được nối với cả 1 và 2. Giả sử phần lớn các frame được gửi tới các trạm nối với cầu 2. Trước tiên phác thảo cây bao quanh được xây dựng bởi giao thức Ethernet, sau đó phác thảo một cây bao quanh thay thế để giảm độ trễ trung bình của frame.
47. Hãy xem xét hai mạng Ethernet. Trong mạng (a) các trạm được kết nối với một hub bằng cáp nửa phức hợp. Trong mạng (b) các trạm được kết nối với một switch bằng cáp nửa phức hợp. Đối với mỗi mạng này, tại sao lại không cần CSMA/CD?
48. Công tắc đóng cắt có ưu điểm hơn công tắc cắt xuyên qua đối với các khung bị hỏng. Giải thích công tắc này là gì.
49. Trong mục 4.8.3, có thể có một số cầu thậm chí không có mặt trên cây cầu bao quanh. Nêu một kịch bản trong đó cây cầu không có mặt trên cây cầu bao quanh.
50. Để VLAN hoạt động, cần có các bảng cấu hình trong các cầu. Nếu VLAN của Hình 4-39 sử dụng các trung tâm thay vì các công tắc thì sao? Các trung tâm có cần các bảng cấu hình không? Tại sao và tại sao không?
51. Viết một chương trình để mô phỏng ALOHA thuần túy. Giả sử rằng độ dài gói tin tuân theo một phân phối Gauss với độ lệch trung bình và độ lệch chuẩn là tham số. Số trạm cũng là một tham số. Chạy đồng hồ theo các bước của

/$\Delta T$
/
Tại mỗi bước, mỗi trạm có một xác suất phát, bất kể có phát đi hay không. Nghiên cứu hành vi của hệ thống trong các điều kiện tải khác nhau.
52. Ghi lại các dấu vết tin nhắn được gửi bởi máy tính của bạn với chế độ bừa bãi trong vài phút. Xây dựng trình mô phỏng cho một kênh truyền thông duy nhất và triển khai các giao thức CSMA/CD. Đánh giá hiệu quả của các giao thức này bằng cách sử dụng các dấu vết của bạn để thể hiện các trạm khác nhau cạnh tranh cho kênh. Thảo luận về tính đại diện của các dấu vết này như khối lượng công việc của lớp liên kết.
53. Viết một chương trình mô phỏng hoạt động của giao thức CSMA/CD qua Ethernet khi có N trạm sẵn sàng để truyền trong khi một frame đang được truyền. Chương trình của bạn nên báo cáo thời gian mỗi trạm bắt đầu gửi frame thành công. Giả sử một tiếng tíc tắc đồng hồ xảy ra một lần trong mỗi khe (51.2 )

/$\mu$
/
( sec) và một phát hiện va chạm và gửi một chuỗi gây nhiễu mất một thời gian khe. Tất cả các khung hình đều có độ dài tối đa cho phép.
54. Tải chương trình wireshark từ www. wireshark.org. Đây là một chương trình mã nguồn mở miễn phí để theo dõi các mạng và báo cáo về những gì đang diễn ra ở đó. Tìm hiểu về nó bằng cách

Có rất nhiều trang web thảo luận về các thí nghiệm bạn có thể làm với nó. Đó là một cách tốt để có được một cảm giác thực tế cho những gì đang diễn ra trên một mạng.

# 5

# LỚP MẠNG

Lớp mạng liên quan đến việc lấy gói tin từ nguồn đến đích. Để đến đích có thể cần nhiều bước nhảy ở bộ định tuyến trung gian trên đường đi. Chức năng này tương phản với lớp liên kết dữ liệu, có mục đích khiêm tốn hơn là chỉ di chuyển các khung từ một đầu của " dây " (ảo) sang đầu kia. Như vậy, lớp mạng là lớp thấp nhất liên quan đến truyền từ đầu này sang đầu kia.

Để đạt được mục tiêu, lớp mạng phải học về cấu trúc liên kết của mạng (tức là tập hợp tất cả các bộ định tuyến và liên kết) và tính toán các đường dẫn thích hợp qua nó, ngay cả đối với các mạng lớn. Nó cũng phải cẩn thận khi chọn các đường dẫn để tránh quá tải một số đường truyền và bộ định tuyến, trong khi để các đường khác chạy không tải. Cuối cùng, khi nguồn và đích nằm trong các mạng vận hành độc lập khác nhau, đôi khi được gọi là các hệ thống tự trị, những thách thức mới sẽ nảy sinh, như điều phối lưu lượng qua nhiều mạng và quản lý việc sử dụng mạng. Những vấn đề này thường được xử lý ở lớp mạng; các nhà khai thác mạng thường được giao nhiệm vụ xử lý những thách thức này bằng tay. Thông thường, các nhà khai thác mạng phải cấu hình lại lớp mạng bằng tay, thông qua cấu hình cấp thấp. Tuy nhiên, gần đây, sự ra đời của mạng được xác định bằng phần mềm và phần cứng có thể lập trình được đã giúp cho việc cấu hình lớp mạng từ các chương trình phần mềm cấp cao hơn, và thậm chí định nghĩa lại toàn bộ các chức năng của lớp mạng trở nên khả thi. Trong chương này, chúng ta sẽ nghiên cứu tất cả các vấn đề này và minh hoạ chúng, đặc biệt là Internet và giao thức lớp mạng của nó, IP (giao thức Internet).

# 5.1 VẤN ĐỀ THIẾT KẾ LỚP MẠNG

Trong các phần sau, chúng tôi sẽ giới thiệu một số vấn đề mà các nhà thiết kế của lớp mạng phải vật lộn. Những vấn đề này bao gồm dịch vụ được cung cấp cho lớp vận chuyển và thiết kế nội bộ của mạng.

# 5.1.1 Chuyển mạch gói lưu trữ và chuyển tiếp

Trước khi bắt đầu giải thích chi tiết về lớp mạng, chúng ta cần phải trình bày lại bối cảnh hoạt động của các giao thức lớp mạng. Bối cảnh này có thể được xem trong Hình 5-1. Các thành phần chính của mạng là thiết bị của ISP (bộ định tuyến, công tắc và hộp giữa được kết nối bằng đường truyền) được hiển thị bên trong hình bầu dục được tô đậm và thiết bị của khách hàng được hiển thị bên ngoài hình bầu dục. Máy chủ H1 được kết nối trực tiếp với một trong các bộ định tuyến của ISP, A, có lẽ là máy tính gia đình được cắm vào modem DSL. Ngược lại, H2 nằm trên mạng LAN, có thể là Ethernet văn phòng, với một bộ định tuyến, F, do khách hàng sở hữu và vận hành. Bộ định tuyến này có một đường dây thuê đến thiết bị của ISP. Chúng ta đã chỉ ra F nằm bên ngoài hình bầu dục vì nó không thuộc về ISP. Tuy nhiên, để phục vụ mục đích của chương này, các bộ định tuyến tại nhà khách hàng được coi là một phần của mạng ISP vì chúng chạy cùng thuật toán với các bộ định tuyến của ISP (và mối quan tâm chính của chúng ta ở đây là các thuật toán).

![](images/e27d21dd70d6c72dcafadd0ca544cad294e25c64829d94ae273df1a1a9c155e4.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Host_H1["Host H1"] --> A["A"]
Host_H1 --> B["B"]
Host_H1 --> C["C"]
Host_H1 --> D["D"]
Host_H1 --> E["E"]
Host_H1 --> F["F"]
Host_H1 --> H2["H2"]
Host_H1 --> I["Process P1"]
Tôi --> Bộ định tuyến["Bộ định tuyến"]
Bộ định tuyến --> ISP_Equipment["Thiết bị của ISP"]
Thiết bị ISP --> D
Thiết bị ISP --> E
Thiết bị ISP --> F
IP2["P2"] --> H2
IP2 --> F
IP2 --> A
IP2 --> C
IP2 --> D
IP2 --> E
IP2 --> F
IP2 --> A
IP2 --> C
IP2 --> D
IP2 --> E
IP2 --> F
```
</details>

Hình 5-1. Môi trường của các giao thức lớp mạng.

Thiết bị này được dùng như sau. Một máy có gói tin gửi truyền nó đến bộ định tuyến gần nhất, hoặc qua mạng LAN riêng của nó, hoặc qua một liên kết điểm-điểm đến nhà mạng ISP (v. d., qua đường ADSL hay dây truyền hình cáp ). Gói tin được cất giữ ở đó cho đến khi nó đến đầy đủ và liên kết đã xử lý xong bằng cách kiểm tra tổng kiểm. Sau đó nó được chuyển tiếp đến bộ định tuyến kế tiếp dọc theo đường dẫn cho đến khi nó đến máy đích, nơi nó được gửi đi. Cơ chế này là chuyển đổi gói tin lưu trữ và chuyển tiếp, như chúng ta đã thấy trong các chương trước.

# 5.1.2 Dịch vụ được cung cấp cho Lớp vận chuyển

Lớp mạng cung cấp các dịch vụ cho lớp vận chuyển tại giao diện lớp mạng/lớp vận chuyển. Một câu hỏi quan trọng là chính xác loại dịch vụ nào lớp mạng cung cấp cho lớp vận chuyển. Các dịch vụ cần được thiết kế cẩn thận với các mục tiêu sau:

1. Các dịch vụ phải độc lập với công nghệ của bộ định tuyến.
2. Lớp vận chuyển phải được che chắn khỏi số lượng, loại và cấu trúc liên kết của các bộ định tuyến có mặt.
3. Các địa chỉ mạng được cấp cho lớp vận chuyển phải sử dụng phương án đánh số thống nhất, kể cả giữa mạng LAN và mạng WAN.

Với những mục tiêu này, các nhà thiết kế của lớp mạng có rất nhiều tự do trong việc viết các thông số kỹ thuật chi tiết của các dịch vụ sẽ được cung cấp cho lớp vận chuyển. Sự tự do này thường thoái hóa thành một cuộc chiến dữ dội giữa hai phe chiến đấu. Thảo luận tập trung vào việc lớp mạng nên cung cấp dịch vụ hướng kết nối hay dịch vụ không kết nối.

Một nhóm (đại diện bởi cộng đồng Internet) lập luận rằng công việc của bộ định tuyến chỉ là di chuyển gói tin mà thôi. Theo quan điểm này (dựa trên 40 năm kinh nghiệm với mạng máy tính thực sự), mạng vốn dĩ không đáng tin cậy, bất kể nó được thiết kế như thế nào. Do đó, các máy chủ nên chấp nhận thực tế này và kiểm soát lỗi (nghĩa là phát hiện và sửa lỗi) và tự kiểm soát luồng.

Quan điểm này dẫn đến kết luận rằng dịch vụ mạng phải là không kết nối, với các nguyên thủy là GÓI GÓI, GÓI TIẾP và rất ít thứ khác. Đặc biệt, không nên thực hiện việc sắp xếp gói tin và kiểm soát luồng, vì dù sao các máy chủ cũng sẽ làm như vậy, và thường sẽ không đạt được gì nhiều nếu làm hai lần. Lập luận này là một ví dụ về lập luận từ đầu đến cuối, một nguyên tắc thiết kế có ảnh hưởng rất lớn trong việc định hình Internet (Saltzer et al. , 1984 ). Hơn nữa, mỗi gói tin phải mang địa chỉ đích đầy đủ, vì mỗi gói tin được gửi đi được mang độc lập với những gói tin trước đó, nếu có.

Phe còn lại (đại diện là các công ty điện thoại) cho rằng mạng lưới nên cung cấp dịch vụ đáng tin cậy, định hướng kết nối. Họ cho rằng 100 năm kinh nghiệm thành công với hệ thống điện thoại toàn cầu là một hướng dẫn tuyệt vời. Theo quan điểm này, chất lượng dịch vụ là yếu tố chủ đạo, và nếu không có kết nối trong mạng lưới, chất lượng dịch vụ rất khó đạt được, đặc biệt là đối với lưu lượng thời gian thực như thoại và video.

Ngay cả sau nhiều thập kỷ, cuộc tranh cãi này vẫn còn tồn tại. Các mạng dữ liệu được sử dụng rộng rãi từ rất sớm, như X.25 vào thập niên 1970 và kế nhiệm Frame Relay vào thập niên 1980, đều hướng đến kết nối. Tuy nhiên, từ thời ARPANET và Internet sơ khai, các lớp mạng không kết nối đã trở nên phổ biến. Giao thức IP ngày nay là biểu tượng thành công. Nó không hề nao núng trước công nghệ hướng đến kết nối có tên ATM, một công nghệ được phát triển từ năm 1980.

Trong một số trường hợp, Internet đã phát triển để lật đổ nó vào những năm 1980; thay vào đó, ATM được sử dụng trong các mục đích thích hợp và IP đang chiếm lĩnh các mạng điện thoại. Tuy nhiên, bên dưới lớp vỏ, Internet đang phát triển các tính năng hướng kết nối khi chất lượng dịch vụ trở nên quan trọng hơn. Hai ví dụ về công nghệ hướng kết nối là chuyển đổi nhãn giao thức đa phương thức mà chúng ta sẽ mô tả trong chương này và mạng VLAN mà chúng ta đã thấy trong Chương 4. Cả hai công nghệ này đều được sử dụng rộng rãi.

# 5.1.3 Triển khai dịch vụ không kết nối

Sau khi xem xét hai loại dịch vụ mà lớp mạng có thể cung cấp cho người dùng, đã đến lúc xem lớp này hoạt động như thế nào bên trong. Có thể có hai tổ chức khác nhau, tùy thuộc vào loại dịch vụ được cung cấp. Nếu cung cấp dịch vụ không kết nối, các gói tin được đưa vào mạng riêng lẻ và định tuyến độc lập với nhau. Không cần thiết lập trước. Trong bối cảnh này, các gói tin thường được gọi là dữ liệu đồ (tương tự như điện tín) và mạng được gọi là mạng dữ liệu đồ. Nếu sử dụng dịch vụ định hướng kết nối, một đường dẫn từ bộ định tuyến nguồn đến bộ định tuyến đích phải được thiết lập trước khi bất kỳ gói dữ liệu nào có thể được gửi đi. Kết nối này được gọi là VC (Virtual Circuit), tương tự như các mạch vật lý được thiết lập bởi hệ thống điện thoại (cũ) và mạng được gọi là mạng mạch ảo. Trong phần này, chúng ta sẽ kiểm tra các mạng dữ liệu đồ; trong phần tiếp theo, chúng ta sẽ kiểm tra các mạng mạch ảo.

Bây giờ chúng ta hãy xem cách mạng dữ liệu hoạt động. Giả sử quá trình P1 trong Hình 5-2 có một thông điệp dài cho P2. Nó chuyển thông điệp đến lớp vận chuyển, với các chỉ dẫn để chuyển nó đến quá trình P2 trên máy chủ H2. Mã lớp vận chuyển chạy trên H1, thường là trong hệ điều hành. Nó phụ thuộc vào một tiêu đề vận chuyển ở phía trước của thông điệp và chuyển kết quả đến lớp mạng, có lẽ chỉ là một thủ tục khác trong hệ điều hành.

Trong ví dụ này, chúng ta giả định rằng tin nhắn dài hơn kích thước gói tối đa bốn lần, vì vậy lớp mạng phải chia nó thành bốn gói, 1, 2, 3 và 4, và lần lượt gửi từng gói đến bộ định tuyến A bằng một giao thức điểm-điểm nào đó, ví dụ PPP. Tại thời điểm này, ISP sẽ tiếp quản. Mỗi bộ định tuyến có một bảng nội bộ cho biết nơi gửi gói tin cho mỗi điểm đến khả thi. Mỗi mục nhập trong bảng là một cặp bao gồm điểm đến và đường đi để sử dụng cho điểm đến đó. Chỉ có thể sử dụng các đường kết nối trực tiếp. Ví dụ, trong Hình 5-2, A chỉ có hai đường đi-đến B và C-vì vậy mọi gói tin đến phải được gửi đến một trong các bộ định tuyến này, ngay cả khi đích cuối cùng là một bộ định tuyến khác. Bảng định tuyến ban đầu của A được hiển thị trong hình dưới nhãn "ban đầu ".

Tại

/$A$
/
, gói tin 1, 2, và 3 được lưu trữ ngắn gọn, đã đến trên liên kết đến và đã kiểm tra tổng kiểm tra của chúng. Sau đó, mỗi gói tin được chuyển tiếp theo

/$A$
/
's, trên liên kết gửi đi tới

/$C$
/
trong một khung mới. Gói tin 1 được chuyển tiếp tới

/$E$
/
và sau đó đến

/$F$
/
. Khi nó đến

/$F$
/
, nó được gửi trong khung qua mạng LAN đến

/$H2$
/
. Gói 2 và 3 theo cùng một lộ trình.

![](images/33d3cde656237ec01c1f7dc0e04b222b86539ab43fc7bcec03b0c9ab59f8e110.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy chủ H1"] --> B["Bộ định tuyến"]
B --> C["Thiết bị của ISP"]
C --> D["Thiết bị IP"]
D --> E["LAN"]
E --> F["Máy tính"]
G["Quy trình P1"] --> B
H["H2"] --> I["Máy tính"]
J ["Bảng của A (ban đầu)"] --> K ["A '-B C C D E F C"]
L ["Bảng của A (sau này)"] - -> M ["A-B C C D E F B"]
N ["Bảng C"] - - > O ["A A B C - D E F E"]
P ["Bảng E"] - - > Q ["A C B D C D E F F"]
```
</details>

Hình 5-2. Định tuyến trong mạng datagram.

Tuy nhiên, có cái gì khác xảy ra với gói tin 4. Khi nó đến A, nó được gửi đến bộ định tuyến B, mặc dù nó cũng được định sẵn cho F. Vì lý do nào đó, A quyết định gửi gói tin 4 theo một lộ trình khác với lộ trình của ba gói tin đầu tiên. Có lẽ nó đã biết về tắc đường đâu đó dọc theo đường dẫn ACE và cập nhật bảng định tuyến của nó, như được hiển thị dưới nhãn "sau này. " Thuật toán quản lý các bảng và ra quyết định định tuyến được gọi là thuật toán định tuyến. Thuật toán định tuyến là một trong những chủ đề chính mà chúng ta sẽ nghiên cứu trong chương này. Có nhiều loại thuật toán khác nhau, như chúng ta sẽ thấy.

IP, cơ sở cho toàn bộ Internet, là ví dụ chủ yếu của một dịch vụ mạng không kết nối. Mỗi gói tin mang một địa chỉ IP đích mà các bộ định tuyến dùng để chuyển tiếp từng gói tin. Các địa chỉ là 32 bit trong gói IPv4 và 128 bit trong gói IPv6. Chúng ta sẽ mô tả IP và hai phiên bản này chi tiết hơn nhiều ở chương sau.

# 5.1.4 Triển khai dịch vụ hướng kết nối

Đối với dịch vụ hướng kết nối, chúng ta cần có mạng mạch ảo. Hãy xem cách thức hoạt động của nó. Ý tưởng đằng sau mạch ảo là tránh phải chọn một lộ trình mới cho mỗi gói tin được gửi đi, như trong Hình 5-2. Thay vào đó, khi kết nối được thiết lập, một lộ trình từ máy nguồn đến máy đích được chọn làm một phần của thiết lập kết nối và được lưu trữ trong các bảng bên trong bộ định tuyến. Lộ trình đó được sử dụng cho tất cả lưu lượng truyền qua kết nối, giống hệt như cách mà chúng ta đã làm với các gói tin truyền đi.

hệ thống điện thoại hoạt động. Khi kết nối được phát hành, mạch ảo cũng bị chấm dứt. Với dịch vụ hướng kết nối, mỗi gói tin mang một định danh cho biết nó thuộc về mạch ảo nào.

Ví dụ, hãy xem xét tình huống minh họa trong Hình 5-3. Ở đây, máy chủ

/$H1$
/
đã thiết lập kết nối 1 với máy chủ

/$H2$
/
. Kết nối này được ghi nhớ là mục đầu tiên trong mỗi bảng định tuyến. Dòng đầu tiên của bảng định tuyến sẽ được ghi là " Đường truyền ".

/$A$
/
bảng của nói rằng nếu một gói mang kết nối định danh 1 đến từ

/$H1$
/
, nó sẽ được gửi đến bộ định tuyến

/$C$
/
và đã cho định danh kết nối 1. Tương tự, mục đầu tiên tại

/$C$
/
định tuyến gói tới

/$E$
/
, cũng có mã định danh kết nối 1.

![](images/34bb7a9d3a12ad0fda1d24beeb8d6ac05a6e4d4190395e6ddc8685b097a8df78.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Host_H1["Host H1"] --> Process_P1["Process P1"]
Quá trình P1 --> A["A"]
A --> B["B"]
B --> D["D"]
D --> E["E"]
E --> F["F"]
F --> LAN["P2"]
LAN --> H2["H2"]
H3["H3"] --> Quy trình P1
A -->|4| C["C"]
A -->|3| C
B -->|2| C
D -->|1| F
E -->|1| F
F -->|LAN| H2
kiểu Máy chủ H1 điền:#f9f,đột quỵ:#333
kiểu Quy trình P1 điền:#ccf,đột quỵ:#333
kiểu A điền:#cfc,đột quỵ:#333
kiểu B điền:#fcc,đột quỵ:#333
kiểu D điền:#cff,đột quỵ:#333
kiểu E điền:#ffc,đột quỵ:#333
kiểu F điền:#cfc,đột quỵ:#333
kiểu điền H2:#fcc,đột quỵ:#333
```
</details>

Hình 5-3. Định tuyến trong mạng mạch ảo.

Bây giờ hãy xem xét điều gì xảy ra nếu H3 cũng muốn thiết lập một kết nối với H2. Nó chọn định danh kết nối 1 (bởi vì nó khởi tạo kết nối và đây là kết nối duy nhất của nó) và yêu cầu mạng thiết lập mạch ảo. Điều này dẫn đến hàng thứ hai trong bảng. Xin chú ý rằng chúng ta có xung đột ở đây, vì mặc dù A có thể dễ dàng phân biệt kết nối gói 1 với H1 và kết nối gói 1 với H3, C không thể làm điều này. Vì lý do này, A gán một định danh kết nối khác cho lưu lượng đi cho kết nối thứ hai. Tránh xung đột kiểu này là lý do tại sao bộ định tuyến cần khả năng thay thế định danh kết nối trong gói đi.

Một ví dụ về dịch vụ mạng định hướng kết nối là MPLS (MultiProtocol Label Switching-Sao đổi nhãn đa giao thức). nó được sử dụng trong các mạng ISP trong Internet, với các gói IP được bao bọc trong một tiêu đề MPLS có định danh kết nối 20 bit hoặc nhãn. MPLS

MPLS thường được giấu kín với khách hàng, với việc ISP thiết lập kết nối dài hạn cho lượng lưu lượng lớn, nhưng ngày càng được sử dụng để hỗ trợ khi chất lượng dịch vụ là quan trọng và cũng với các nhiệm vụ quản lý lưu lượng khác của ISP. Chúng ta sẽ nói thêm về MPLS trong chương này.

# 5.1.5 So sánh mạng mạch ảo và mạng datagram

Cả mạch điện ảo và biểu đồ dữ liệu đều có những người ủng hộ lẫn người gièm pha. Bây giờ chúng ta sẽ cố gắng tóm tắt cả hai bộ lập luận này. Những vấn đề chính được liệt kê trong Hình 5-4, mặc dù những người theo chủ nghĩa thuần túy có thể tìm thấy một phản ví dụ cho mọi thứ trong hình.

<table><tr><td>Issue</td><td>Datagram network</td><td>Virtual-circuit network</td></tr><tr><td>Circuit setup</td><td>Not needed</td><td>Required</td></tr><tr><td>Addressing</td><td>Each packet contains the full source and destination address</td><td>Each packet contains a short VC number</td></tr><tr><td>State information</td><td>Routers do not hold state information about connections</td><td>Each VC requires router table space per connection</td></tr><tr><td>Routing</td><td>Each packet is routed independently</td><td>Route chosen when VC is set up; all packets follow it</td></tr><tr><td>Effect of router failures</td><td>None, except for packets lost during the crash</td><td>All VCs that passed through the failed router are terminated</td></tr><tr><td>Quality of service</td><td>Difficult</td><td>Easy if enough resources can be allocated in advance for each VC</td></tr><tr><td>Congestion control</td><td>Difficult</td><td>Easy if enough resources can be allocated in advance for each VC</td></tr></table>

Hình 5-4. So sánh datagram và mạng mạch ảo.

Trong mạng, có vài sự cân bằng giữa mạch ảo và các tập tin dữ liệu. Một sự cân bằng là thời gian thiết lập so với thời gian phân tích địa chỉ. Dùng mạch ảo cần giai đoạn thiết lập, mất thời gian và tiêu tốn tài nguyên. Tuy nhiên, khi trả giá này, tìm ra gói dữ liệu trong mạng mạch ảo rất dễ: bộ định tuyến chỉ cần dùng số mạch để chỉ mục vào bảng để tìm ra gói dữ liệu đi đâu. Trong mạng lưới dữ liệuagram, không cần thiết lập, nhưng cần một thủ tục tra cứu phức tạp hơn để định vị mục nhập cho đích đến.

Một vấn đề liên quan là các địa chỉ đích được sử dụng trong mạng dữ liệuagram dài hơn các số mạch được sử dụng trong mạng mạch ảo vì chúng có ý nghĩa toàn cục.Nếu các gói có xu hướng khá ngắn, bao gồm một đích đến đầy đủ

địa chỉ trong mỗi gói tin có thể đại diện cho một khoản chi phí đáng kể, và do đó lãng phí băng thông.

Một vấn đề khác là số lượng không gian bảng cần thiết trong bộ nhớ bộ định tuyến. Mạng dữ liệu cần có một mục nhập cho mọi đích đến có thể, trong khi mạng mạch ảo chỉ cần một mục nhập cho mỗi mạch ảo. Tuy nhiên, lợi thế này hơi hão huyền vì thiết lập kết nối các gói tin cũng phải được định tuyến, và chúng dùng địa chỉ đích đến, giống như dữ liệu đồ thị.

Các mạch ảo có một số lợi thế trong việc đảm bảo chất lượng dịch vụ và tránh tắc nghẽn trong mạng vì các tài nguyên (ví dụ: bộ đệm, băng thông và chu kỳ CPU) có thể được dành riêng trước, khi kết nối được thiết lập.Một khi các gói tin bắt đầu đến, băng thông và dung lượng bộ định tuyến cần thiết sẽ có ở đó.Với mạng dữ liệuagram, việc tránh tắc nghẽn sẽ khó khăn hơn.

Đối với các hệ thống xử lý giao dịch (ví dụ: các cửa hàng gọi điện để xác minh mua hàng bằng thẻ tín dụng), chi phí cần thiết để thiết lập và xóa mạch ảo có thể dễ dàng vượt trội so với việc sử dụng mạch.Nếu phần lớn lưu lượng được dự kiến thuộc loại này, việc sử dụng mạch ảo bên trong mạng không có ý nghĩa.Mặt khác, đối với các mục đích sử dụng lâu dài như lưu lượng VPN giữa hai văn phòng công ty, mạch ảo vĩnh viễn (được thiết lập thủ công và kéo dài hàng tháng hoặc hàng năm) có thể hữu ích.

Các mạch ảo cũng có vấn đề dễ tổn thương. Nếu một bộ định tuyến bị treo và mất bộ nhớ, ngay cả khi nó bật lên một giây sau đó, tất cả các mạch ảo đi qua nó sẽ phải bị hủy. Ngược lại, nếu một bộ định tuyến dữ liệu bị hỏng, chỉ những người dùng có gói tin xếp hàng trong bộ định tuyến lúc đó mới cần phải chịu (và có lẽ không phải lúc đó vì người gửi có thể sẽ truyền lại chúng ngay sau đó ). Mất một đường truyền thông tin là tai họa cho các mạch ảo sử dụng nó, nhưng có thể dễ dàng bù đắp nếu dùng biểu đồ dữ liệu. Biểu đồ dữ liệu cũng cho phép các bộ định tuyến cân bằng lưu lượng trong mạng, vì các tuyến có thể được thay đổi một phần thông qua một chuỗi dài các gói tin truyền đi.

# 5.2 Thuật toán định tuyến trong một mạng duy nhất

Chức năng chính của lớp mạng là định tuyến các gói tin từ máy nguồn đến máy đích. Trong phần này, chúng ta thảo luận cách lớp mạng đạt được chức năng này trong một miền quản trị hay hệ thống tự trị duy nhất. Trong hầu hết các mạng, các gói tin sẽ cần nhiều bước nhảy để đi. Ngoại lệ đáng chú ý duy nhất là cho mạng phát sóng, nhưng ngay cả ở đây định tuyến cũng là một vấn đề nếu nguồn và đích không nằm trên cùng một đoạn mạng. Các thuật toán chọn các tuyến và cấu trúc dữ liệu mà chúng dùng là một phần chính của thiết kế lớp mạng

Thuật toán định tuyến là một phần của phần mềm lớp mạng chịu trách nhiệm quyết định đường ra nào mà một gói tin đến nên được truyền trên đó.Nếu mạng sử dụng sơ đồ dữ liệu trong nội bộ, quyết định định tuyến phải được thực hiện lại cho

mỗi gói dữ liệu đến từ tuyến đường tốt nhất có thể đã thay đổi kể từ lần trước.Nếu mạng sử dụng mạch ảo bên trong, quyết định định tuyến chỉ được thực hiện khi một mạch ảo mới được thiết lập.Sau đó, gói dữ liệu chỉ theo tuyến đường đã được thiết lập.Trường hợp sau đôi khi được gọi là định tuyến phiên vì một tuyến đường vẫn còn hiệu lực cho toàn bộ phiên (ví dụ, trong khi đăng nhập qua VPN).

Đôi khi cần phân biệt giữa định tuyến (quyết định đường nào nên dùng) và chuyển tiếp (gửi tiếp) khi gói tin đến. Người ta có thể nghĩ về bộ định tuyến như có hai tiến trình bên trong nó. Một trong hai tiến trình xử lý mỗi gói tin khi nó đến, tìm đường đi để dùng cho nó trong bảng định tuyến. Tiến trình này chuyển tiếp. Tiến trình kia chịu trách nhiệm điền vào và cập nhật bảng định tuyến. Thuật toán định tuyến hoạt động.

Dù cho các tuyến được chọn riêng cho mỗi gói tin gửi đi hay chỉ khi thiết lập kết nối mới, một số thuộc tính nhất định cần thiết trong thuật toán định tuyến: đúng, đơn giản, mạnh mẽ, ổn định, công bằng, và hiệu quả. Sự đúng đắn và đơn giản không cần ghi chú, nhưng sự mạnh mẽ có thể ít rõ ràng hơn lúc đầu. Khi một mạng lớn hoạt động, nó có thể được trông đợi chạy liên tục nhiều năm mà không có lỗi toàn hệ thống. Trong thời gian đó sẽ có lỗi phần cứng và phần mềm đủ loại. Máy, bộ định tuyến, và đường dây sẽ hỏng liên tục, và cấu trúc liên kết sẽ thay đổi nhiều lần. Thuật toán định tuyến phải có khả năng đối phó với thay đổi trong cấu trúc liên kết và lưu lượng mà không cần hủy bỏ mọi công việc trên mọi máy. Hãy tưởng tượng sự tàn phá nếu mạng cần được khởi động lại mỗi khi một bộ định tuyến nào đó bị hỏng.

Tính ổn định cũng là một mục tiêu quan trọng cho thuật toán định tuyến. Có những thuật toán định tuyến không bao giờ hội tụ về một tập hợp đường dẫn cố định, bất kể chúng chạy trong bao lâu. Một thuật toán ổn định đạt tới trạng thái cân bằng và ở đó. Nó cũng hội tụ rất nhanh, vì liên lạc có thể bị gián đoạn cho đến khi thuật toán định tuyến đạt trạng thái cân bằng.

Sự công bằng và hiệu quả nghe có vẻ hiển nhiên-chắc chắn không một người nào có lý trí lại phản đối chúng-nhưng hóa ra, chúng lại là những mục tiêu mâu thuẫn nhau. Một ví dụ đơn giản về mâu thuẫn này là hình 5-5. Giả sử có đủ lượng truy cập giữa A và B.

/$A'$
/
, giữa B và

/$B'$
/
, và giữa C và

/$C'$
/
Để tối đa hóa tổng lưu lượng, X sẽ tạo ra một đường thẳng nối giữa hai đường thẳng.

/$X'$
/
giao thông phải bị tắt hoàn toàn. Thật không may, X và

/$X'$
/
Rõ ràng là cần có một sự thỏa hiệp nào đó giữa hiệu quả toàn cầu và sự công bằng đối với các mối liên hệ cá nhân.

Trước khi chúng ta có thể tìm ra sự cân bằng giữa công bằng và hiệu quả, chúng ta phải quyết định xem mình muốn tối ưu hóa cái gì. Rõ ràng, giảm thiểu độ trễ gói tin trung bình là một ứng cử viên để gửi lưu lượng qua mạng một cách hiệu quả, nhưng tối đa hóa tổng thông lượng mạng cũng vậy. Hơn nữa, hai mục tiêu này cũng mâu thuẫn nhau, vì vận hành bất kỳ hệ thống xếp hàng nào gần dung lượng đều có nghĩa là có độ trễ xếp hàng dài. Như một sự thỏa hiệp, nhiều mạng cố gắng giảm thiểu khoảng cách mà gói tin phải đi, hoặc thay vào đó, đơn giản là giảm số lần phải chen hàng. Lựa chọn nào cũng có xu hướng cải thiện độ trễ và giảm số lần phải chen hàng.

![](images/353f4d209f13df66d54799bcecd306931b7833cdce87c14ab01548866937818d.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
X --> A
A --> B
B --> C
C --> X'
A --> A'
A --> A'
B --> B'
B --> B'
C --> C'
C --> C'
```
</details>

Hình 5-5. Xây dựng mạng lưới với mâu thuẫn giữa sự công bằng và hiệu quả.

băng thông tiêu thụ trên mỗi gói, thường có xu hướng cải thiện thông lượng mạng tổng thể.

Các thuật toán định tuyến có thể được nhóm lại thành hai lớp chính: không thích nghi và thích nghi. Các thuật toán không thích nghi không đưa ra quyết định định tuyến dựa trên bất kỳ phép đo hay ước lượng nào về tô pô và lưu lượng hiện thời. Thay vào đó, việc chọn tuyến đường cần dùng để đi từ I đến J (cho tất cả I và J) được tính trước, ngoại tuyến, và được tải về các bộ định tuyến khi mạng được khởi động. Thủ tục này đôi khi được gọi là định tuyến tĩnh. Vì nó không phản ứng với các lỗi, định tuyến tĩnh hầu

Ngược lại, các thuật toán thích ứng thay đổi các quyết định định tuyến của chúng để phản ánh những thay đổi trong cấu trúc liên kết và đôi khi thay đổi cả lưu lượng truy cập.Các thuật toán định tuyến động này khác nhau ở nơi chúng lấy thông tin của chúng (ví dụ: cục bộ, từ các bộ định tuyến liền kề hoặc từ tất cả các bộ định tuyến), khi chúng thay đổi các tuyến (ví dụ: khi cấu trúc liên kết thay đổi, hoặc mọi bộ định tuyến khác nhau).

/$\Delta T$
/
giây khi tải thay đổi) và số liệu nào được sử dụng để tối ưu hoá (ví dụ: khoảng cách, số bước nhảy hoặc thời gian vận chuyển ước tính).

Trong các phần sau, chúng ta sẽ thảo luận về nhiều thuật toán định tuyến. Các thuật toán này bao gồm các mô hình phân phối bên cạnh việc gửi gói tin từ nguồn đến đích. Đôi khi mục tiêu là gửi gói tin đến nhiều, tất cả hoặc một trong nhiều điểm đến. Tất cả các thuật toán định tuyến mà chúng ta mô tả ở đây đều đưa ra quyết định dựa trên cấu trúc liên kết; chúng ta trì hoãn khả năng đưa ra quyết định dựa trên lưu lượng đến Mục 5.3.

# 5.2.1 Nguyên tắc tối ưu

Trước khi chúng ta đi sâu vào các thuật toán cụ thể, có thể sẽ hữu ích nếu lưu ý rằng người ta có thể đưa ra một tuyên bố tổng quát về các tuyến tối ưu mà không liên quan đến tô pô mạng hay lưu lượng. Tuyên bố này được gọi là nguyên lý tối ưu (Bellman, 1957).

Nó nói rằng nếu router J là trên con đường tối ưu từ router I đến router K, sau đó con đường tối ưu từ J đến K cũng rơi dọc theo cùng một tuyến đường.Để thấy điều này, gọi một phần của tuyến đường từ I đến

/$Jr_{1}$
/
và phần còn lại của lộ trình

/$r_{2}$
/
. Nếu một tuyến đường tốt hơn

/$r_{2}$
/
tồn tại từ J đến K, nó có thể được nối với

/$r_{1}$
/
để cải thiện lộ trình từ I đến K, mâu thuẫn với tuyên bố của chúng tôi rằng

/$r_{1}r_{2}$
/
là tối ưu.

Hệ quả trực tiếp của nguyên lý tối ưu là tập hợp các tuyến tối ưu từ mọi nguồn đến một đích đã cho tạo thành một cái cây bắt rễ tại đích đó. Một cái cây như thế được gọi là cây bồn rửa và được minh họa trong Hình 5-6 (b) cho mạng lưới của Hình 5-6 (a ). Ở đây, metric khoảng cách là số bước nhảy. Mục tiêu của tất cả các thuật toán định tuyến là khám phá và sử dụng cây bồn rửa cho tất cả các bộ định tuyến.

![](images/d1a93a3d49f2f89b310a7174b9864e7a143461f7b5dfd49f1c58dec26cd0d850.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A --> B
A --> D
A --> G
F --> H
F --> L
K --> M
K --> L
D --> E
D --> Tôi
G --> H
G --> L
H --> Tôi
H --> M
E --> C
E --> J
Tôi --> N
Tôi --> O
M --> O
M --> N
O --> N
```
</details>

(a)

![](images/2caa04eb48f5bff38938a574f3b92c461cf4d2b699b04144a2f4dd3ca48551b7.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A --> B
A --> D
A --> F
A --> K
D --> G
D -->H
D --> L
E --> C
E --> J
Tôi --> N
J --> O
K --> M
L --> M
M --> O
```
</details>

(b)   
Hình 5-6. (a) Mạng. (b) Cây bồn rửa cho bộ định tuyến B.

Lưu ý rằng một cây chìm không nhất thiết phải là duy nhất; những cây khác có cùng độ dài đường đi có thể tồn tại. Nếu chúng ta cho phép tất cả các đường đi có thể được chọn, cây sẽ trở thành một cấu trúc tổng quát hơn gọi là DAG (Directed Acyclic Graph-Biểu đồ tuần hoàn hướng tâm ). DAG không có vòng lặp. Chúng ta sẽ sử dụng cây chìm như một cách viết tắt thuận tiện cho cả hai trường hợp. Cả hai trường hợp đều phụ thuộc vào giả định kỹ thuật rằng các đường đi không can thiệp vào nhau, ví dụ như tắc đường trên một đường đi sẽ không làm cho một đường đi khác bị chuyển hướng.

Vì chậu rửa quả thực là một cái cây, nó không chứa vòng lặp nào, nên mỗi gói tin sẽ được gửi đi trong một số bước nhảy giới hạn và giới hạn. Trên thực tế, cuộc sống không dễ dàng đến thế. Các đường dẫn và bộ định tuyến có thể đi xuống rồi quay trở lên trong lúc hoạt động, nên các bộ định tuyến khác nhau có thể có ý tưởng khác nhau về cấu trúc liên kết hiện tại. Ngoài ra, chúng tôi đã thầm lặng tìm hiểu vấn đề liệu mỗi bộ định tuyến có phải tự mình thu thập thông tin để làm nền tảng cho tính toán chậu rửa hay thông tin này được thu thập bằng một phương tiện khác. Chúng tôi sẽ quay lại với các vấn đề này ngay. Tuy nhiên, nguyên lý tối ưu và chậu rửa cung cấp một chuẩn để có thể đo lường các thuật toán định tuyến khác.

# 5.2.2 Thuật toán đường đi ngắn nhất

Hãy bắt đầu nghiên cứu các thuật toán định tuyến bằng một kỹ thuật đơn giản để tính toán các đường tối ưu cho một bức tranh hoàn chỉnh của mạng. Những đường dẫn này là những đường mà chúng ta muốn một thuật toán định tuyến phân tán tìm thấy, mặc dù không phải tất cả các bộ định tuyến đều biết tất cả các chi tiết của mạng.

Ý tưởng là xây dựng một biểu đồ của mạng, với mỗi nút của biểu đồ đại diện cho một bộ định tuyến và mỗi cạnh của biểu đồ đại diện cho một đường truyền thông tin, hoặc liên kết.Để chọn một tuyến đường giữa một cặp router nhất định, thuật toán chỉ cần tìm đường đi ngắn nhất giữa chúng trên biểu đồ.

Khái niệm đường đi ngắn nhất cần được giải thích. Một cách đo độ dài đường đi là số bước nhảy. Sử dụng số liệu này, các đường đi ABC và ABE trong Hình 5-7 đều dài như nhau. Một số liệu khác là khoảng cách địa lý tính bằng km, trong trường hợp đó ABC rõ ràng dài hơn nhiều so với ABE (giả sử hình vẽ được vẽ theo tỷ lệ).

![](images/2e97025487e6a02015e8fc5ac1d5563297580f86aed2068087eb0c686bb8dabd.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút A"] --|2| B["Nút B"]
A -->|6| G["Nút G"]
B -->|2| E["Nút E"]
B -->|7| C["Nút C"]
E -->|1| G
E -->|2| F["Nút F"]
F -->|3| C
F -->|2| H["Nút H"]
H -->|2| D["Nút D"]
H -->|4| G
C -->|3| D
kiểu A tô màu:#000,đột quỵ:#000,màu:#fff
tô màu kiểu B:#000,đột quỵ:#000,màu:#fff
tô màu kiểu E:#000,đột quỵ:#000,màu:#fff
tô màu kiểu F:#000,đột quỵ:#000,màu:#fff
kiểu G tô màu:#000,đột quỵ:#000,màu:#fff
kiểu H tô màu:#000,đột quỵ:#000,màu:#fff
tô màu kiểu D:#000,đột quỵ:#000,màu:#fff
```
</details>

![](images/66fbf90abff28a2efcae24bd9e032ca1ddae1374675c5879c71d09202f9c4dc8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A[""] --> B["B (2, A)"]
B --> C["C (∞, -)"]
B --> E["E (∞, -)"]
E --> F["F (∞, -)"]
F --> D["D (∞, -)"]
E --> G["G (6, A)"]
G --> H["H (∞, -)"]
H --> D
kiểu A điền:#000,đột quỵ:#000
kiểu B điền:#000,đột quỵ:#000
kiểu C điền:#000,đột quỵ:#000
kiểu D điền:#000,đột quỵ:#000
kiểu E điền:#000,đột quỵ:#000
kiểu F điền:#000,đột quỵ:#000
kiểu G điền:#000,đột quỵ:#000
kiểu H điền:#000,đột quỵ:#000
```
</details>

![](images/6670e37425700c85f0be25119dc2b8ffe617906fe5460a758254ffbb144f76b7.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] --> B["B (2, A)"]
B --> E["E (4, B)"]
E --> F["F (∞, -)"]
F --> H["H (∞, -)"]
H --> D["D (∞, -)"]
D --> C["C (9, B)"]
C --> B
G["G(6,A)"] --> E
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
kiểu G điền:#fff,đột quỵ:#000
kiểu H điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
kiểu G điền:#fff,đột quỵ:#000
kiểu H điền:#fff,đột quỵ:#000
```
</details>

![](images/88496a0e3d70756d46cf3d8f99ab79472d2397a189fefa4640eda2b50581a8a6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A --> B["2, A"]
A --> G["5, E"]
B --> E["4,B"]
E --> F["6, E"]
F --> H["∞, -"]
C["9, B"] --> D["∞, 1"]
D --> H
G --> H
kiểu A điền:#000,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
kiểu G điền:#fff,đột quỵ:#000
kiểu H điền:#fff,đột quỵ:#000
```
</details>

![](images/6713bb100a65e1b65064ca35eeb24c952eaf0a3e313f8c19707adecc0bb35ba0.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A --> B["2, A"]
B --> C["9, B"]
A --> G["5, E"]
G --> H["9, G"]
B --> E["4,B"]
E --> F["6, E"]
F --> D["∞,-"]
C --> D
H --> D
kiểu A điền:#000,đột quỵ:#000
kiểu G điền:#000,đột quỵ:#000
kiểu B điền:#000,đột quỵ:#000
kiểu E điền:#000,đột quỵ:#000
kiểu F điền:#000,đột quỵ:#000
kiểu H điền:#000,đột quỵ:#000
linkStyle 0 nét:#000,độ rộng nét:2px
linkStyle 1 nét:#000,độ rộng nét:2px
linkStyle 2 nét:#000,độ rộng nét:2px
linkStyle 3 nét:#000,độ rộng nét:2px
linkStyle 4 nét:#000,độ rộng nét:2px
linkStyle 5 nét:#000,độ rộng nét:2px
linkStyle 6 nét:#000,độ rộng nét:2px
linkStyle 7 nét:#000,độ rộng nét:2px
linkStyle 8 nét:#000,độ rộng nét:2px
linkStyle 9 nét:#000,độ rộng nét:2px
linkStyle 10 nét:#000,độ rộng nét:2px
```
</details>

![](images/9d57c00f93a61431ecea51466ce9cc4a53557d81e829d655f1fbb07ea2f8b00c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A --> B["2, A"]
B --> E["4,B"]
E --> F["6, E"]
F --> D["∞, -"]
D --> H["8,F"]
H --> H
G["5, E"] --> F
C["9, B"] --> D
kiểu A điền:#000,đột quỵ:#000
kiểu B điền:#000,đột quỵ:#000
kiểu C điền:#000,đột quỵ:#000
kiểu D điền:#000,đột quỵ:#000
kiểu E điền:#000,đột quỵ:#000
kiểu F điền:#000,đột quỵ:#000
kiểu G điền:#000,đột quỵ:#000
kiểu H điền:#000,đột quỵ:#000
```
</details>

Hình 5-7. Sáu bước đầu tiên được sử dụng trong tính toán đường đi ngắn nhất từ A đến D. Các mũi tên chỉ nút làm việc.

Tuy nhiên, nhiều số liệu khác ngoài bước nhảy và khoảng cách vật lý cũng có thể.Ví dụ, mỗi cạnh có thể được dán nhãn với độ trễ trung bình của một tiêu chuẩn

gói tin thử, được đo bằng chạy hàng giờ. Với việc ghi nhãn đồ thị này, đường ngắn nhất là đường nhanh nhất thay vì đường có ít cạnh nhất hoặc km nhất.

Trong trường hợp tổng quát, các nhãn trên các cạnh có thể được tính toán như một hàm của khoảng cách, băng thông, lưu lượng trung bình, chi phí truyền thông, độ trễ đo được và các yếu tố khác.Bằng cách thay đổi hàm trọng số, thuật toán sau đó sẽ tính toán đường dẫn "ngắn nhất" được đo theo bất kỳ một trong một số tiêu chí hoặc kết hợp các tiêu chí.

Đã biết một số thuật toán để tính đường đi ngắn nhất giữa hai nút của một đồ thị. Thuật toán này là do Dijkstra (1959) và tìm đường đi ngắn nhất giữa một nguồn và mọi đích đến trong mạng. Mỗi nút được dán nhãn (trong ngoặc đơn) với khoảng cách từ nút nguồn dọc theo đường đi được biết rõ nhất. Khoảng cách phải không âm, như chúng sẽ là nếu chúng dựa trên các đại lượng thực như băng thông và độ trễ. Ban đầu, không có đường đi nào được biết, nên mọi nút được dán nhãn vô hạn. Khi thuật toán tiến hành và tìm thấy các đường đi, các nhãn có thể thay đổi, phản ánh các đường đi tốt hơn. Một nhãn có thể là tạm thời hoặc vĩnh viễn. Ban đầu, mọi nhãn đều tạm thời. Khi phát hiện ra rằng một nhãn đại diện cho đường đi ngắn nhất có thể từ nguồn đến nút đó, nó được coi là vĩnh viễn và không bao giờ thay đổi sau đó.

Để minh họa cách thức hoạt động của thuật toán ghi nhãn, hãy nhìn vào đồ thị có trọng số, không định hướng của Hình 5-7 (a), trong đó các trọng số đại diện cho, ví dụ, khoảng cách. Chúng ta muốn tìm đường ngắn nhất từ

/$A$
/
đến

/$D$
/
. Chúng tôi bắt đầu bằng cách đánh dấu nút

/$A$
/
Sau đó, chúng ta kiểm tra, lần lượt, mỗi nút tiếp giáp với

/$A$
/
(nút hoạt động), dán nhãn lại từng cái với khoảng cách đến

/$A$
/
. Bất cứ khi nào một nút được dán nhãn lại, chúng ta cũng dán nhãn nó bằng nút mà đầu dò được tạo ra để sau đó chúng ta có thể tái tạo đường dẫn cuối cùng. Nếu mạng có nhiều hơn một đường ngắn nhất từ

/$A$
/
đến

/$D$
/
và chúng ta muốn tìm tất cả chúng, chúng ta cần phải nhớ tất cả các nút thăm dò có thể đến một nút với cùng một khoảng cách.

Sau khi kiểm tra từng nút liền kề với A, chúng ta kiểm tra tất cả các nút được dán nhãn tạm thời trong toàn bộ đồ thị và làm cho nút có nhãn nhỏ nhất trở thành vĩnh viễn, như trong Hình 5-7 (b ). Nút này trở thành nút hoạt động mới.

Bây giờ chúng ta bắt đầu tại B và kiểm tra tất cả các nút liền kề với nó. Nếu tổng nhãn trên B và khoảng cách từ B đến nút đang xem xét nhỏ hơn nhãn trên nút đó, chúng ta có một đường dẫn ngắn hơn, do đó nút được dán nhãn lại.

Sau khi kiểm tra tất cả các nút lân cận nút làm việc và thay đổi nhãn dự kiến nếu có thể, toàn bộ đồ thị được tìm kiếm nút được dán nhãn dự kiến với giá trị nhỏ nhất. Nút này được tạo ra vĩnh viễn và trở thành nút làm việc cho vòng tiếp theo. Hình 5-7 cho thấy sáu bước đầu tiên của thuật toán.

Để xem thuật toán này hoạt động như thế nào, hãy xem Hình 5-7 (c ). Ở điểm này chúng ta vừa làm cho E vĩnh cửu. Giả sử có một đường đi ngắn hơn ABE, nói AXYZE (đối với một số X và Y ). Có hai khả năng: hoặc nút Z đã được làm vĩnh cửu, hoặc chưa. Nếu nó đã được làm, thì E đã được thăm dò (trên một số X và Y).

(Trường hợp này là vòng lặp tiếp theo vòng lặp khi Z được tạo vĩnh viễn), vì vậy đường dẫn AXYZE đã không thoát khỏi sự chú ý của chúng ta và do đó không thể là một đường ngắn hơn.

Bây giờ xét trường hợp Z vẫn còn được dán nhãn tạm thời. Nếu nhãn ở Z lớn hơn hoặc bằng nhãn ở E, thì AXYZE không thể là một đường ngắn hơn ABE. Nếu nhãn nhỏ hơn E, thì Z chứ không phải E sẽ trở thành vĩnh viễn trước, cho phép E được thăm dò từ Z.

Thuật toán này được đưa ra bằng C trong Hình 5-8. Các biến toàn cục n và dist mô tả đồ thị và được khởi tạo trước khi gọi đường ngắn nhất. Sự khác biệt duy nhất giữa chương trình và thuật toán được mô tả ở trên là trong Hình 5-8, chúng ta tính đường ngắn nhất bắt đầu tại nút cuối, t, thay vì tại nút nguồn, s.

Vì đường ngắn nhất từ t đến s trong đồ thị không định hướng cũng giống như đường ngắn nhất từ s đến t, nên chúng ta bắt đầu từ đâu không quan trọng. Lý do để tìm ngược lại là mỗi nút được gắn nhãn với nút trước đó thay vì nút kế tiếp. Khi đường cuối cùng được sao chép vào biến đầu ra, đường dẫn sẽ bị đảo ngược. Hai hiệu ứng đảo ngược sẽ bị triệt tiêu và câu trả lời sẽ được đưa ra theo đúng thứ tự.

# 5.2.3 Lũ lụt

Khi một thuật toán định tuyến được thực hiện, mỗi bộ định tuyến phải đưa ra quyết định dựa trên kiến thức cục bộ, chứ không phải toàn bộ bức tranh của mạng.Một kỹ thuật cục bộ đơn giản là ngập lụt, trong đó mọi gói tin đến được gửi ra trên mọi dòng đi ngoại trừ dòng mà nó đến.

Tràn ngập hiển nhiên tạo ra một số lượng lớn gói tin trùng lặp, thật ra, vô hạn, trừ khi dùng một số biện pháp để giảm bớt tiến trình. Một biện pháp như thế là có một bộ đếm hop chứa trong đầu mỗi gói tin, nó bị giảm dần tại mỗi hop, và gói tin bị loại bỏ khi bộ đếm đạt đến số không. Lý tưởng nhất là bộ đếm hop nên được khởi tạo theo độ dài đường dẫn từ nguồn đến đích. Nếu người gửi không biết đường dẫn dài bao nhiêu, nó có thể khởi tạo bộ đếm theo trường hợp xấu nhất, tức là đường kính đầy đủ của mạng.

Tràn ngập với số đếm hop có thể tạo ra số mũ các gói tin trùng lặp khi số đếm hop tăng lên và bộ định tuyến trùng lặp các gói tin đã thấy trước đó. Một kỹ thuật tốt hơn để ngăn chặn lũ lụt là có bộ định tuyến theo dõi những gói tin nào bị tràn, để tránh gửi chúng đi lần thứ hai. Một cách để đạt được mục tiêu này là để bộ định tuyến nguồn đặt một số thứ tự trong mỗi gói tin nó nhận được từ máy chủ của nó. Mỗi bộ định tuyến sau đó cần một danh sách cho mỗi bộ định tuyến nguồn nói rằng những số thứ tự nào bắt nguồn từ nguồn đó đã được nhìn thấy. Nếu một gói tin đến trong danh sách, nó không bị tràn.

Để ngăn danh sách phát triển không giới hạn, mỗi danh sách nên được tăng bởi một bộ đếm k, có nghĩa là mọi dãy số qua k đã được nhìn thấy. Khi một gói tin được gửi vào, rất dễ để kiểm tra xem gói tin đã bị tràn chưa (bằng cách so sánh số dãy của nó với k); nếu vậy, nó sẽ bị loại bỏ. Hơn nữa, bộ đếm k sẽ không thể được sử dụng để đếm gói tin.

```c
#define MAX_NODES 1024 /* số lượng nút tối đa */
# xác định TRÍCH 1000000000 /* một số lớn hơn mọi đường dẫn tối đa */
int n, dist [MAX NODES] [MAX NODES]; /* dist [i] [j] là khoảng cách từ i đến gì */

void short_path(int s, int t, int path[])
{ trạng thái cấu trúc {
int tiền thân;    /* nút trước đó */
chiều dài int; /* chiều dài từ nguồn tới nút này */
nhãn enum {vĩnh viễn, dự kiến};    /*trạng thái nhãn */
} trạng thái[MAX_NODES];

int i, k, min;
trạng thái cấu trúc *p;

cho (p = & trạng thái (0); p < & trạng thái (n); p++) { /* trạng thái khởi tạo */
p->người tiền nhiệm = -1;
p->length = INFINITY;
p->label = thăm dò;
}
trạng thái[t].length = 0; state[t].label = vĩnh viễn;
k = t; /* k là nút làm việc ban đầu */
làm {
với (i = 0; i < n; i++) /* đồ thị này có n nút */
if (dist[k][i] != 0 && state[i].label == dự kiến) {
if (state[k].length + dist[k][i] < state[i].length) {
state[i].tiền thân = k;
state[i].length = state[k].length + dist[k][i];
}
}

/* Tìm nút được dán nhãn dự kiến với nhãn nhỏ nhất. */
k = 0; phút = VÔ CÙNG;
cho (i = 0; i < n; i++)
if (state[i].label == dự kiến && state[i].length < min) {
min = state[i].length;
k = i;
}
state[k].label = vĩnh viễn;
} while (k != s);

/* Sao chép đường dẫn vào mảng đầu ra. */
i = 0; k = s;
do {đường [i++] = k; k = quốc gia [k].tiền thân;} while (k >= 0);
} 
```  
Hình 5-8. Thuật toán Dijkstra để tính đường đi ngắn nhất qua đồ thị.

danh sách đầy đủ bên dưới

/$k$
/
không cần thiết, vì

/$k$
/
tóm tắt nó một cách hiệu quả.

Tràn không thực tế để gửi hầu hết gói tin, nhưng nó có một số ứng dụng quan trọng. Đầu tiên, nó đảm bảo rằng gói tin được gửi đến mọi nút trong mạng. Điều này có thể lãng phí nếu có một đích đến duy nhất cần gói tin, nhưng nếu có một đích đến cần gói tin, thì nó sẽ không được gửi đến.

Trong mạng không dây, tất cả các tin nhắn truyền bởi một đài có thể được nhận bởi tất cả các đài khác trong phạm vi radio của nó, điều này, trên thực tế, bị ngập, và một số thuật toán sử dụng thuộc tính này.

Thứ hai, ngập lụt là vấn đề rất nghiêm trọng. Ngay cả khi một số lượng lớn các bộ định tuyến bị thổi bay thành từng mảnh (ví dụ, trong mạng quân sự nằm trong vùng chiến sự), lũ lụt vẫn sẽ tìm ra một đường đi nếu có, để đưa gói tin đến đích. Ngập lụt cũng không đòi hỏi thiết lập nhiều. Các bộ định tuyến chỉ cần biết những người lân cận. Điều này có nghĩa là lũ lụt có thể được sử dụng như một khối xây dựng cho các thuật toán định tuyến khác hiệu quả hơn nhưng cần thiết lập nhiều hơn. Lụt cũng có thể được sử dụng như một số liệu để so sánh với các thuật toán định tuyến khác. Lũ lụt luôn chọn đường đi ngắn nhất vì nó chọn mọi đường đi có thể song song với nó. Do đó, không một thuật toán nào khác có thể tạo ra độ trễ ngắn hơn (nếu chúng ta bỏ qua sự tốn kém do chính quá trình ngập lụt gây ra).

# 5.2.4 Định tuyến vectơ khoảng cách

Mạng máy tính thường dùng các thuật toán định tuyến động phức tạp hơn tràn, nhưng hiệu quả hơn vì chúng tìm đường ngắn nhất cho tô pô hiện tại. Đặc biệt, hai thuật toán động, định tuyến vector khoảng cách và định tuyến trạng thái liên kết, là phổ biến nhất. Trong phần này, chúng ta sẽ xem xét thuật toán trước. Trong phần tiếp theo, chúng ta sẽ nghiên cứu thuật toán sau.

Thuật toán định tuyến véc tơ khoảng cách hoạt động bằng cách cho mỗi bộ định tuyến duy trì một bảng (tức là một véc tơ) cho khoảng cách được biết đến nhiều nhất đến mỗi đích và liên kết nào để sử dụng để đến đó. Các bảng này được cập nhật bằng cách trao đổi thông tin với các bộ lân cận. Cuối cùng, mọi bộ định tuyến đều biết liên kết tốt nhất để đến mỗi đích.

Thuật toán định tuyến véc tơ khoảng cách đôi khi được gọi bằng các tên khác, phổ biến nhất là thuật toán định tuyến Bellman-Ford phân tán, sau khi các nhà nghiên cứu phát triển nó (Bellman, 1957; và Ford và Fulkerson, 1962). nó là thuật toán định tuyến ARPANET ban đầu và cũng được sử dụng trong Internet dưới tên RIP.

Trong định tuyến vectơ khoảng cách, mỗi bộ định tuyến duy trì một bảng định tuyến được lập chỉ mục, và chứa một mục nhập cho mỗi bộ định tuyến trong mạng. Mục nhập này có hai phần: đường đi ưa thích dùng cho đích đến đó, và ước lượng khoảng cách đến đích đến đó. Khoảng cách có thể được đo bằng số bước nhảy, hoặc dùng số liệu khác, như đã thảo luận để tính các đường ngắn nhất.

Bộ định tuyến được giả định là biết "khoảng cách" cho mỗi hàng xóm của nó. Nếu số liệu là bước nhảy, khoảng cách chỉ là một bước nhảy. Nếu số liệu là độ trễ lan truyền, bộ định tuyến có thể đo trực tiếp nó bằng các gói ECHO đặc biệt mà người nhận chỉ cần đánh dấu thời gian và gửi lại càng nhanh càng tốt.

Ví dụ, giả sử rằng độ trễ được sử dụng như một số liệu và bộ định tuyến biết độ trễ cho mỗi người hàng xóm của nó.Mỗi T msec, mỗi bộ định tuyến gửi cho mỗi người hàng xóm một danh sách các độ trễ ước tính của nó cho mỗi đích đến.Nó cũng nhận được một số liệu tương tự

Hãy tưởng tượng rằng một trong những bảng này vừa đến từ hàng xóm X, với

/$X_{i}$
/
là ước lượng của X về thời gian cần thiết để tới bộ định tuyến i. Nếu bộ định tuyến biết rằng độ trễ tới X là m msec, nó cũng biết rằng nó có thể tới bộ định tuyến i thông qua X trong

/$X_{i} + m$
/
msec. Bằng cách thực hiện tính toán này cho mỗi lân cận, bộ định tuyến có thể tìm ra ước lượng nào có vẻ là tốt nhất, và dùng ước lượng đó và liên kết tương ứng trong bảng định tuyến mới của nó. Ghi chú rằng bảng định tuyến cũ không được dùng trong tính toán.

Quá trình cập nhật này được minh hoạ trong Hình 5-9. Phần (a) cho thấy một mạng. Bốn cột đầu tiên của phần (b) cho thấy các vectơ trễ nhận được từ các bộ lân cận của bộ định tuyến J. A tuyên bố có độ trễ 12-msec đến B, độ trễ 25-msec đến C, độ trễ 40-msec đến D, v. v. Giả sử J đã đo hoặc ước lượng độ trễ của nó cho các bộ lân cận A, I, H và K, lần lượt là 8, 10, 12

![](images/447cb0ae620d5931a3d22f0cf0c9d909660a980764e71d59f6ee088cb2e4b4f1.jpg)  
Hình 5-9. (a) Mạng A. (b) Đầu vào từ A, I, H, K và bảng định tuyến mới cho J.

Hãy xem cách J tính tuyến đường mới đến bộ định tuyến G. Nó biết nó có thể đến A trong 8 msec, và hơn nữa A tuyên bố có thể đến G trong 18 msec, vì vậy J biết nó có thể tính độ trễ 26 msec đến G nếu nó chuyển tiếp các gói tin bị ràng buộc cho G đến A. Tương tự, nó tính độ trễ đến G qua I, H, và K là 41 (31 + 10), 18 (6 + 12), và 37 (31 + 6) msec, tương ứng. Giá trị tốt nhất trong số này là 18, vì vậy nó tạo một mục trong bảng định tuyến của nó rằng độ trễ đến G là 18 msec và tuyến đường được sử dụng là qua H. Tính toán tương tự được thực hiện cho tất cả các điểm đến khác, với bảng định tuyến mới được hiển thị trong cột cuối cùng của hình.

# Bài toán đếm đến vô cực

Việc định tuyến các tuyến đến các đường tốt nhất trên mạng được gọi là hội tụ. Định tuyến vector khoảng cách rất hữu ích vì nó là một kỹ thuật đơn giản mà nhờ đó các bộ định tuyến có thể tính toán chung các đường ngắn nhất, nhưng nó có một hạn chế nghiêm trọng trong thực tế: mặc dù hội tụ để tìm ra đáp án đúng, nó có thể làm điều đó chậm. Đặc biệt, nó phản ứng nhanh với tin tốt, nhưng lại nhàn nhã với tin xấu. Hãy xem xét một bộ định tuyến có tuyến đường tốt nhất đến đích X là dài. Nếu, trong lần trao đổi tiếp theo, hàng xóm A đột nhiên báo cáo một khoảng thời gian trễ ngắn đến X, bộ định tuyến sẽ chuyển sang sử dụng đường dây đến A để gửi lưu lượng đến X. Trong một lần trao đổi vector, tin tốt sẽ được xử lý.

Để xem tin tốt lan truyền nhanh như thế nào, hãy xem xét mạng lưới năm nút (tuyến tính) của Hình 5-10, trong đó metric độ trễ là số bước nhảy. Giả sử A bị giảm ban đầu và tất cả các bộ định tuyến khác đều biết điều này. Nói cách khác, tất cả đều ghi lại độ trễ đến A là vô hạn.

![](images/68c541b0090834e8051628c2fee366fd49e8e98e657393328700390b51f21a4b.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Sân khấu | Giá trị |
|---|---|
| A | 1 |
| B | 2 |
| C | 3 |
| D | 4 |
| E | 5 |
| Ban đầu | 6 |
(a)
</details>

![](images/867cc7ba911ab8c0d96003c2c1a209acd992bebaa21e042508ae0985514c65dc.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Điểm thời gian | Giá trị |
| :--- | :--- |
| A | 1 |
| B | 2 |
| C | 3 |
| D | 4 |
| E | Ban đầu |
| 1 | 3 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| 5 | 4 |
| 6 | 5 |
| 7 | 6 |
| 8 | 7 |
| 9 | 8 |
| 10 | Sau 1 lần trao đổi |
| 11 | Sau 2 lần trao đổi |
| 12 | Sau 3 lần trao đổi |
| 13 | Sau 4 lần trao đổi |
| 14 | Sau 5 lần trao đổi |
| 15 | Sau 6 lần trao đổi |
| . | . |
| . | . |
(b)
</details>

Hình 5-10. Vấn đề đếm đến vô cùng.

Khi A xuất hiện, các bộ định tuyến khác sẽ biết về nó thông qua các trao đổi vector. Để đơn giản, chúng ta sẽ giả định rằng có một cái cồng khổng lồ ở đâu đó được ấn định kỳ để bắt đầu trao đổi vector ở tất cả các bộ định tuyến cùng một lúc. Vào thời điểm trao đổi đầu tiên, B biết rằng người hàng xóm bên trái của nó có độ trễ bằng 0 so với A. B bây giờ đưa ra một mục trong bảng định tuyến của nó, chỉ ra rằng A cách A một bước nhảy về bên trái. Tất cả các bộ định tuyến khác vẫn nghĩ rằng A đã bị hạ xuống. Tại thời điểm này, các mục trong bảng định tuyến của A như được hiển thị ở hàng thứ hai của Hình 5-10 (a ). Vào lần trao đổi tiếp theo, C biết rằng B có đường đi từ 1 đến A, vì vậy nó cập nhật bảng định tuyến của mình để chỉ ra đường đi có độ dài 2, nhưng D và E không nghe thấy tin tốt cho đến sau đó. Rõ ràng, tin tốt đang lan truyền với tốc độ một bước nhảy trên mỗi lần trao đổi. Trong một mạng lưới có đường đi dài nhất là N bước nhảy, trong N cuộc trao đổi, mọi người sẽ biết về các liên kết và bộ định tuyến mới được hồi sinh.

Bây giờ chúng ta hãy xem xét tình huống trong Hình 5-10 (b ), trong đó tất cả các liên kết và bộ định tuyến ban đầu đều được đưa lên. Bộ định tuyến B, C, D và E có khoảng cách đến A là 1, 2, 3 và 4.

hop tương ứng. Đột nhiên, hoặc

/$A$
/
đi xuống hoặc liên kết giữa

/$A$
/
và

/$B$
/
bị cắt (điều này thực sự giống với

/$B$
/
quan điểm của).

Tại lần trao đổi gói đầu tiên, B không nghe thấy gì từ A. May mắn thay, C nói "Đừng lo; tôi có một đường dẫn đến A có độ dài 2." B không mấy ngờ rằng đường dẫn của C chạy qua chính B. Với tất cả những gì B biết, C có thể có 10 liên kết với các đường dẫn riêng biệt đến A có độ dài 2. Kết quả là, B nghĩ rằng nó có thể đến A thông qua C, với độ dài đường dẫn là 3. D và E không cập nhật các mục của họ cho A trong lần trao đổi đầu tiên

Trong lần trao đổi thứ hai, C nhận thấy rằng mỗi cạnh của nó tuyên bố có một đường dẫn đến A có độ dài 3. Nó chọn một trong số chúng một cách ngẫu nhiên và làm cho khoảng cách mới của nó đến A 4, như được hiển thị trong hàng thứ ba của Fig. 5-10 (b ). Các trao đổi tiếp theo tạo ra lịch sử được hiển thị trong phần còn lại của Fig. 5-10 (b).

Từ con số này, ta sẽ thấy rõ tại sao tin xấu lại trôi chậm: không bộ định tuyến nào có giá trị cao hơn một bậc so với giá trị nhỏ nhất của tất cả các bộ định tuyến lân cận. Dần dần, tất cả các bộ định tuyến đều đi lên vô cực, nhưng số lần trao đổi cần thiết phụ thuộc vào giá trị số được dùng cho vô cực. Vì lý do này, sẽ là khôn ngoan nếu đặt vô cực thành đường dài nhất cộng với 1.

Không có gì ngạc nhiên khi vấn đề này được biết đến với tên gọi bài toán đếm-vô cực. Đã có rất nhiều nỗ lực giải quyết nó, ví dụ như ngăn chặn các bộ định tuyến quảng cáo đường đi tốt nhất của chúng về phía những người hàng xóm mà họ nghe thấy. Quy tắc đảo ngược chia đôi đường chân trời được thảo luận trong RFC 1058. Tuy nhiên, không có phương pháp phỏng đoán nào có hiệu quả trong thực tế, bất chấp những cái tên đầy màu sắc. Cốt lõi của vấn đề là khi X cho Y biết nó có đường đi ở đâu đó, Y không có cách nào biết liệu bản thân nó có đang đi trên đường đi đó hay không.

# 5.2.5 Định tuyến trạng thái liên kết

Định tuyến vector khoảng cách đã được dùng trong ARPANET cho đến năm 1979, khi nó được thay thế bằng định tuyến trạng thái liên kết. Vấn đề chính gây ra sự sụp đổ của nó là thuật toán thường mất quá lâu để hội tụ sau khi tô pô mạng thay đổi (do vấn đề đếm đến vô cực ). Do đó, nó được thay thế bằng một thuật toán hoàn toàn mới, bây giờ gọi là định tuyến trạng thái liên kết. Các biến thể của định tuyến trạng thái liên kết gọi là IS-IS và OSPF là các

Ý tưởng đằng sau việc định tuyến trạng thái liên kết khá đơn giản và có thể được trình bày thành năm phần.Mỗi bộ định tuyến phải làm những điều sau để hoạt động:

1. Khám phá hàng xóm của nó và tìm hiểu địa chỉ mạng của họ.
2. Đặt chỉ số khoảng cách hoặc chi phí cho từng hàng xóm của nó.
3. Xây dựng một gói tài liệu nói về tất cả những gì nó vừa học được.
4. Gửi gói tin này đến và nhận gói tin từ tất cả các bộ định tuyến khác.
5. Tính toán đường đi ngắn nhất tới mọi bộ định tuyến khác.

Trên thực tế, cấu trúc liên kết hoàn chỉnh được phân phối cho mọi bộ định tuyến. Sau đó, thuật toán Dijkstra có thể được chạy tại mỗi bộ định tuyến để tìm đường đi ngắn nhất đến mọi bộ định tuyến khác. Dưới đây chúng ta sẽ xem xét chi tiết hơn từng bước trong năm bước này.

# Tìm hiểu về hàng xóm

Khi bộ định tuyến được khởi động, nhiệm vụ đầu tiên của nó là tìm hiểu những người lân cận nó. Nó hoàn thành mục tiêu này bằng cách gửi một gói tin HELLO đặc biệt trên mỗi đường điểm-điểm. Bộ định tuyến ở đầu kia sẽ gửi trả lời có tên của nó. Những tên này phải là duy nhất trên toàn cục, vì khi một bộ định tuyến ở xa sau đó nghe nói rằng ba bộ định tuyến đều được kết nối với F, điều cần thiết là nó có thể xác định xem cả ba có phải cùng một F hay không.

Khi hai hay nhiều bộ định tuyến được kết nối bằng một liên kết phát sóng (ví dụ, một switch, ring, hoặc Ethernet cổ điển), tình huống sẽ phức tạp hơn một chút. Hình 5-11 (a) minh họa một mạng LAN phát sóng mà ba bộ định tuyến A, C và F được kết nối trực tiếp với nó. Mỗi bộ định tuyến này được kết nối với một hoặc nhiều bộ định tuyến bổ sung, như hình minh họa bên dưới.

![](images/3e37117cee345eaca93609b4dd962e9725658f485f50203a49b2ad9668cd7e63.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] --> B["B"]
B --> C["C"]
C --> D["D"]
D --> E["E"]
E --> F["F"]
F --> G["G"]
G --> H["H"]
H --> I["I"]
Tôi --> J["Bộ định tuyến"]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
kiểu G điền:#fff,đột quỵ:#000
kiểu H tô màu:#fff,đột quỵ:#000
kiểu tôi điền:#fff,đột quỵ:#000
đồ thị con LAN
A
B
C
D
E
F
G
H
kết thúc
đồ thị con (a)
H
Tôi
F
G
D
E
B
kết thúc
```
</details>

![](images/0bc892734ef925f31a2c69d908f33cec1d40f573300f49a1fd1101756bb5058a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
B --> A
A --> C
C --> N
D --> E
E --> G
G --> H
H --> Tôi
Tôi --> F
F --> N
kiểu A điền:#000,đột quỵ:#000
kiểu C điền:#000,đột quỵ:#000
kiểu N điền:#000,đột quỵ:#000
kiểu D điền:#000,đột quỵ:#000
kiểu E điền:#000,đột quỵ:#000
kiểu G điền:#000,đột quỵ:#000
kiểu H điền:#000,đột quỵ:#000
kiểu tôi điền:#000,đột quỵ:#000
```
</details>

Hình 5-11. (a) Chín bộ định tuyến và một mạng LAN phát sóng. (b) Một mô hình đồ thị của (a).

Mạng LAN phát sóng cung cấp khả năng kết nối giữa mỗi cặp bộ định tuyến đã gắn. Tuy nhiên, việc mô hình hóa mạng LAN thành nhiều liên kết điểm-điểm làm tăng kích cỡ tô pô và dẫn đến các thông điệp lãng phí. Một cách tốt hơn để mô hình hóa mạng LAN là xem xét nó như một nút, như trong Hình 5-11 (b ). Ở đây, chúng tôi đã giới thiệu một nút nhân tạo mới, N, mà A, C và F được kết nối. Một bộ định tuyến được chỉ định trên mạng LAN được

# Đặt chi phí liên kết

Thuật toán định tuyến trạng thái liên kết yêu cầu mỗi liên kết có một khoảng cách hay một metric chi phí để tìm đường dẫn ngắn nhất. Chi phí để đến được các đường dẫn lân cận có thể được đặt tự động, hoặc được nhà điều hành mạng cấu hình. Một lựa chọn thông thường là làm cho chi phí tỷ lệ nghịch với băng thông của liên kết. Lấy thí dụ, 1-Gbps Ethernet có thể có chi phí là 1 và 100-Mbps Ethernet có thể có chi phí là 10. Điều này làm cho đường dẫn có dung lượng cao hơn có nhiều lựa chọn hơn.

Nếu mạng được phân tán theo địa lý, độ trễ của liên kết có thể được tính vào chi phí để đường dẫn trên liên kết ngắn hơn là lựa chọn tốt hơn. Cách trực tiếp nhất để xác định độ trễ này là gửi qua đường dây một gói tin ECHO đặc biệt mà phía bên kia cần phải gửi lại ngay lập tức. Bằng cách đo thời gian khứ hồi và chia nó cho hai, bộ định tuyến gửi có thể ước tính độ trễ.

# Gói trạng thái liên kết xây dựng

Khi đã thu thập thông tin cần thiết cho trao đổi, bước tiếp theo là mỗi bộ định tuyến xây dựng gói chứa mọi dữ liệu. Gói bắt đầu với danh tính của người gửi, theo sau là số thứ tự và tuổi (sẽ được mô tả sau) và danh sách các nước láng giềng. Chi phí cho mỗi nước láng giềng cũng được đưa ra. Một mạng ví dụ được trình bày trong Hình 5-12 (a) với chi phí được hiển thị như nhãn trên các dòng. Gói trạng thái liên kết tương ứng cho cả sáu bộ định tuyến được hiển thị trong Hình 5-12 (b

![](images/d433166ff80d36faae8f3cacc4f698ef23ac5d97115620d5e4e5e31cceff40ef.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A -->|4| B
A -->|5| E
B -->|2| C
B -->|3| D
C -->|6| E
C -->|7| F
E -->|8| F
E -->|1| A
F -->|2| B
```
</details>

(a)

![](images/c128887ac82967e5f40841be1a5c86bd88b412b9cb1c942ce5a3f30ee052337b.jpg)

<chi tiết>
<summary>text_image</summary>

Liên kết các gói trạng thái
A B C D E F
Seq. Thứ tự. Thứ tự. Thứ tự. Thứ tự.
Tuổi Tuổi Tuổi Tuổi
B 4 A 4 B 2 C 3 A 5 B 6
E 5 C 2 D 3 C 1 D 7
F 6 E 1 F 8 E 8
</details>

(b)   
Hình 5-12. (a) Một mạng. (b) Các gói tin trạng thái liên kết cho mạng này.

Xây dựng các gói tin liên kết là việc dễ dàng. Phần khó nhất là xác định khi nào nên xây dựng chúng. Một khả năng là xây dựng chúng định kỳ, theo khoảng thời gian đều đặn. Một khả năng khác là xây dựng chúng khi một số sự kiện cụ thể xảy ra, chẳng hạn như một đường hoặc hàng xóm đi xuống hoặc trở lên một lần nữa hoặc thay đổi thuộc tính của nó.

# Phân phối các gói trạng thái liên kết

Phần khó nhất của thuật toán là phân phối các gói tin trạng thái liên kết. Tất cả các bộ định tuyến phải nhận được tất cả các gói tin trạng thái liên kết một cách nhanh chóng và đáng tin cậy. Nếu các bộ định tuyến khác nhau đang sử dụng các phiên bản tô pô khác nhau, các tuyến mà chúng tính toán có thể có sự không nhất quán, như các vòng lặp, các máy không thể tới được, và các vấn đề khác.

Trước tiên, chúng tôi sẽ mô tả thuật toán phân phối cơ bản. Sau đó, chúng tôi sẽ đưa ra một số cải tiến. Ý tưởng cơ bản là dùng sự tràn để phân phối các gói tin trạng thái liên kết cho mọi bộ định tuyến. Để kiểm tra sự tràn, mỗi gói tin chứa một số thứ tự được tăng lên cho mỗi gói tin mới được gửi đi. Các bộ định tuyến theo dõi mọi cặp (bộ định tuyến nguồn, dãy) mà chúng thấy. Khi một gói tin trạng thái liên kết mới đến, nó được kiểm tra với danh sách các gói tin đã thấy. Nếu nó mới, nó được chuyển tiếp trên mọi dòng, trừ dòng nó đến. Nếu nó trùng lặp, nó bị bỏ đi. Nếu một gói tin có số thứ tự thấp hơn số cao nhất đã thấy cho đến nay đến, nó bị từ chối vì đã lỗi thời, vì bộ định tuyến có dữ liệu gần đây hơn.

Thuật toán này có vài vấn đề, nhưng có thể quản lý được. Trước tiên, nếu chuỗi số quấn quanh, sự nhầm lẫn sẽ ngự trị. Giải pháp ở đây là dùng chuỗi số 32-bit. Với một gói tin trạng thái liên kết mỗi giây, sẽ mất 137 năm để quấn quanh, nên khả năng này có thể bị bỏ qua.

Thứ hai, nếu một bộ định tuyến bị hỏng, nó sẽ mất dấu vết số thứ tự của nó. Nếu nó bắt đầu lại từ 0, gói tin tiếp theo nó gửi sẽ bị từ chối như là một bản sao.

Thứ ba, nếu một dãy số bị hỏng và nhận được 65.540 thay vì 4 (lỗi 1 bit), các gói 5 đến 65.540 sẽ bị từ chối vì lỗi thời, vì số chuỗi hiện tại sẽ được cho là 65.540.

Giải pháp cho những vấn đề này là tính tuổi của mỗi gói tin sau số thứ tự và giảm nó mỗi giây một lần. Khi tuổi chạm 0, thông tin từ bộ định tuyến đó bị loại bỏ. Thông thường, một gói tin mới xuất hiện, ví dụ, cứ mỗi 10 giây, nên thông tin bộ định tuyến chỉ bị giảm khi bộ định tuyến bị hỏng (hoặc sáu gói tin liên tiếp bị mất, một sự kiện không chắc chắn) Trường Tuổi cũng bị giảm bởi mỗi bộ định tuyến trong quá trình ngập ban đầu, để đảm bảo không gói tin nào bị mất và tồn tại trong một khoảng thời gian vô hạn (gói tin có tuổi bằng 0 bị loại bỏ).

Một số cải tiến cho thuật toán này làm cho nó mạnh hơn. Khi gói tin trạng thái liên kết vào bộ định tuyến để tràn, nó không được xếp hàng để truyền đi ngay. Thay vào đó, nó được để trong một khu vực tạm để đợi một lúc, phòng khi có thêm liên kết lên hay xuống. Nếu một gói tin trạng thái liên kết khác từ cùng nguồn vào trước khi gói tin đầu tiên được truyền đi, các số thứ tự của chúng được so sánh. Nếu chúng bằng nhau, bản sao bị bỏ đi. Nếu chúng khác nhau, bản cũ bị bỏ đi. Để tránh lỗi trên liên kết, mọi gói tin trạng thái liên kết được thừa nhận.

Cấu trúc dữ liệu được bộ định tuyến B dùng cho mạng được hiển thị trong Hình 5-12 (a) được mô tả trong Hình 5-13. Mỗi hàng ở đây tương ứng với gói tin trạng thái liên kết mới đến, nhưng chưa được xử lý đầy đủ. Bảng ghi lưu nơi gói tin bắt nguồn, số thứ tự và tuổi của nó, và dữ liệu. Ngoài ra, có cờ gửi và cờ xác nhận cho mỗi liên kết của B (tương ứng với A, C và F ). Cờ gửi có nghĩa là gói tin phải được gửi trên liên kết đã chỉ ra. Cờ xác nhận có nghĩa là nó phải được nhận biết ở

Trong Hình 5-13, gói tin trạng thái liên kết từ A đến trực tiếp, vì vậy nó phải được gửi đến C và F và được thừa nhận đến A, như được chỉ ra bởi các bit cờ. Tương tự, gói tin từ F phải được chuyển tiếp đến A và C và được thừa nhận đến F.

<table><tr><td rowspan="2">Source</td><td rowspan="2">Seq.</td><td rowspan="2">Age</td><td colspan="3">Send flags</td><td colspan="3">ACK flags</td><td rowspan="2">Data</td></tr><tr><td>A</td><td>C</td><td>F</td><td>A</td><td>C</td><td>F</td></tr><tr><td>A</td><td>21</td><td>60</td><td>0</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td></td></tr><tr><td>F</td><td>21</td><td>60</td><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td></td></tr><tr><td>E</td><td>21</td><td>59</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td><td></td></tr><tr><td>C</td><td>20</td><td>60</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td><td></td></tr><tr><td>D</td><td>21</td><td>59</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td></td></tr></table>

Hình 5-13. Bộ đệm gói tin cho bộ định tuyến B trong Hình 5-12 (a).

Tuy nhiên, tình huống với gói tin thứ ba, từ E, là khác nhau.Nó đến hai lần, một lần qua EAB và một lần qua EFB.Do đó, nó chỉ phải được gửi đến C nhưng phải được nhận biết đến cả A và F, như được chỉ ra bởi các bit.

Nếu một bản sao đến trong khi bản gốc vẫn còn trong bộ đệm, các bit phải được thay đổi.Ví dụ, nếu một bản sao của trạng thái C đến từ F trước khi mục nhập thứ tư trong bảng đã được chuyển tiếp, sáu bit sẽ được thay đổi thành 100011 để chỉ ra rằng gói tin phải được thừa nhận với F nhưng không được gửi đến đó.

# Tính toán các tuyến đường mới

Khi bộ định tuyến đã tích luỹ đầy đủ các gói trạng thái liên kết, nó có thể xây dựng toàn bộ đồ thị mạng vì mọi liên kết được biểu diễn. Mỗi liên kết, trên thực tế, được biểu diễn hai lần, một lần cho mỗi hướng. Các hướng khác nhau thậm chí có thể có chi phí khác nhau. Tính toán đường ngắn nhất sau đó có thể tìm thấy các đường dẫn khác nhau từ bộ định tuyến A đến B so với từ bộ định tuyến B đến A.

Bây giờ có thể chạy cục bộ thuật toán Dijkstra để xây dựng đường dẫn ngắn nhất đến mọi đích đến khả dĩ. Kết quả của thuật toán này cho bộ định tuyến biết liên kết nào cần dùng để đến mỗi đích đến. Thông tin này được cài đặt trong bảng định tuyến, và hoạt động bình thường được tiếp tục lại.

So với định tuyến vector khoảng cách, định tuyến trạng thái liên kết đòi hỏi nhiều bộ nhớ và tính toán hơn. Đối với mạng có n bộ định tuyến, mỗi bộ có k lân cận, bộ nhớ cần thiết để lưu trữ dữ liệu đầu vào tỷ lệ với kn, ít nhất lớn bằng bảng định tuyến liệt kê tất cả các điểm đến. Ngoài ra, thời gian tính toán tăng nhanh hơn kn, ngay cả với cấu trúc dữ liệu hiệu quả nhất, một vấn đề trong mạng lớn. Tuy nhiên, trong nhiều tình huống thực tế, định tuyến trạng thái liên kết hoạt động tốt vì nó không gặp các

Định tuyến trạng thái liên kết được sử dụng rộng rãi trong các mạng thực tế, vì vậy một vài từ về một số giao thức ví dụ là đủ. Nhiều ISP sử dụng giao thức trạng thái liên kết IS-IS (Hệ thống trung gian đến hệ thống trung gian) ( Oran, 1990 ). Nó được thiết kế để định tuyến các mạng này.

cho một mạng ban đầu được gọi là DECnet, sau đó được ISO thông qua để sử dụng với các giao thức OSI và sau đó được sửa đổi để xử lý các giao thức khác, đáng chú ý nhất là IP. OSPF (Con đường ngắn nhất), sẽ được thảo luận trong Mục 5.7.6, là giao thức trạng thái liên kết chính khác.Nó được IETF thiết kế vài năm sau IS-IS và áp dụng nhiều đổi mới được thiết kế cho IS-IS. Những đổi mới này bao gồm phương pháp tự ổn định để tràn các bản cập nhật trạng thái liên kết, khái niệm về bộ định tuyến được chỉ định trên mạng LAN, và phương pháp tính toán và hỗ trợ chia tách đường dẫn và nhiều chỉ số.Hậu quả là, có rất ít sự khác biệt giữa IS-IS và OSPF.Điều khác biệt quan trọng nhất là IS-IS có thể mang thông tin về nhiều giao thức lớp mạng cùng một lúc (ví dụ: IP, IPX và AppleTalk). OSPF không có tính năng này, và nó là một lợi thế trong môi trường đa giao thức lớn.

Một nhận xét chung về các thuật toán định tuyến cũng được đưa ra. Trạng thái liên kết, véc tơ khoảng cách, và các thuật toán khác dựa vào việc xử lý tất cả các bộ định tuyến để tính toán các đường đi. Vấn đề với phần cứng hay phần mềm ở một số ít bộ định tuyến có thể tàn phá mạng lưới. Chẳng hạn, nếu một bộ định tuyến tuyên bố nó không có liên kết hoặc quên một liên kết mà nó có, biểu đồ mạng sẽ không chính xác. Nếu bộ định tuyến không chuyển tiếp được gói tin hoặc làm hỏng chúng trong khi chuyển tiếp, thì đường đi sẽ không hoạt động như mong đợi. Cuối cùng, nếu nó hết bộ nhớ hoặc tính toán định tuyến sai, những điều tồi tệ sẽ xảy ra. Khi mạng lưới phát triển thành hàng chục hay hàng trăm nghìn nút, xác suất một số bộ định tuyến bị hỏng đôi khi trở nên không đáng kể. Bí quyết là cố gắng sắp xếp để hạn chế thiệt hại khi điều không thể tránh khỏi xảy ra. Perlman (1988) thảo luận chi tiết về những vấn đề này và các giải pháp khả dĩ của chúng.

# 5.2.6 Định tuyến phân cấp trong mạng

Khi mạng lớn lên, các bảng định tuyến bộ định tuyến tăng lên theo tỷ lệ. Bộ nhớ bộ định tuyến không chỉ tiêu thụ bởi các bảng ngày càng tăng, mà còn cần nhiều thời gian CPU hơn để quét chúng và cần nhiều băng thông hơn để gửi báo cáo trạng thái về chúng. Ngoài ra, ngay cả khi mọi bộ định tuyến có thể lưu trữ toàn bộ cấu trúc liên kết, việc tính toán lại các đường ngắn nhất mỗi khi mạng gặp thay đổi cấu trúc liên kết sẽ là không thể; ví dụ, hãy tưởng tượng nếu một mạng rất lớn sẽ cần máy tính tính các đường ngắn nhất mỗi khi một liên kết trong mạng bị lỗi hoặc phục hồi. Tại một thời điểm nhất định, mạng có thể phát triển đến một kích thước mà không còn khả thi để mỗi bộ định tuyến có một mục nhập cho mỗi bộ định tuyến khác, vì vậy việc định tuyến sẽ phải được thực hiện theo thứ bậc, thông qua việc sử dụng các khu vực định tuyến.

Khi sử dụng định tuyến phân cấp, các bộ định tuyến được chia thành những gì chúng ta gọi là vùng hoặc khu vực. Mỗi bộ định tuyến biết tất cả các chi tiết về cách định tuyến gói tin đến các điểm đến trong vùng riêng của nó nhưng không biết gì về cấu trúc bên trong của các vùng khác. Khi các mạng khác nhau được kết nối với nhau, việc coi mỗi mạng là một vùng riêng biệt là điều tự nhiên để các bộ định tuyến trong mạng này không phải biết cấu trúc tôpô của các mạng khác.

Đối với mạng lưới lớn, một hệ thống phân cấp hai cấp có thể không đủ; có thể cần phải nhóm các vùng thành cụm, cụm thành vùng, vùng thành nhóm, v. v. cho đến khi chúng ta hết tên cho các đơn vị tập hợp. Để làm ví dụ về hệ thống phân cấp đa cấp đơn giản, hãy xem xét cách định tuyến một gói tin từ Berkeley, California đến Malindi, Kenya. Bộ định tuyến Berkeley sẽ biết cấu trúc liên kết chi tiết ở California nhưng sẽ gửi tất cả lưu lượng ngoài tiểu bang đến bộ định tuyến Los Angeles. Bộ định tuyến Los Angeles sẽ có thể định tuyến lưu lượng trực tiếp đến các bộ định tuyến trong nước khác nhưng sẽ gửi tất cả lưu lượng nước ngoài đến New York. Bộ định tuyến New York sẽ được lập trình để chuyển tất cả lưu lượng đến bộ định tuyến ở quốc gia đích chịu trách nhiệm xử lý lưu lượng nước ngoài, chẳng hạn như Nairobi. Cuối cùng, gói tin sẽ đi xuống cây ở Kenya cho đến Malindi.

Hình 5-14 đưa ra một ví dụ định lượng về định tuyến trong hệ thống phân cấp hai cấp với năm vùng. Bảng định tuyến đầy đủ cho bộ định tuyến

/$IA$
/
có 17 mục, như trong Hình 5-14 (b). khi định tuyến được thực hiện theo thứ bậc, như trong Hình 5-14 (c), có các mục cho tất cả các bộ định tuyến cục bộ, như trước đây, nhưng tất cả các khu vực khác được cô đặc thành một bộ định tuyến duy nhất, vì vậy tất cả lưu lượng truy cập cho khu vực 2 đi qua

/$IB - 2A$
/
Tôi không biết. Tôi không biết.

/$IC - 3B$
/
dòng. Định tuyến phân cấp đã giảm bảng từ 17 xuống còn 7 mục. Khi tỷ lệ số vùng trên số bộ định tuyến trên mỗi vùng tăng lên, thì sự tiết kiệm không gian bảng sẽ tăng lên.

![](images/b9faf6205ebbafdbe74ca7ec14c495804db3b4d340bf966e013f3be900176f8b.jpg)  
Hình 5-14. Định tuyến phân cấp.

Thật không may, những lợi ích này trong không gian không phải là miễn phí. Có một hình phạt phải trả: tăng chiều dài đường đi. Ví dụ, tuyến đường tốt nhất từ

/$IA$
/
đến

/$5C$
/
là qua vùng 2,

nhưng với định tuyến phân cấp tất cả lưu lượng đến khu vực 5 đi qua khu vực 3, vì điều đó tốt hơn cho hầu hết các điểm đến trong khu vực 5.

Khi một mạng trở nên rất lớn, một câu hỏi thú vị là "Chế độ phân cấp nên có bao nhiêu cấp độ?" Ví dụ, xem xét một mạng có 720 bộ định tuyến. Nếu không có phân cấp, mỗi bộ định tuyến cần 720 mục nhập bảng định tuyến. Nếu mạng được phân chia thành 24 vùng, mỗi vùng có 30 bộ định tuyến, mỗi bộ định tuyến cần 30 mục nhập cục bộ cộng với 23 mục nhập từ xa cho tổng số 53 mục nhập. Nếu một hệ thống phân cấp ba cấp được chọn, với 8 cụm chứa 9 vùng của 10 bộ định tuyến, mỗi bộ định tuyến cần 10 mục nhập cho bộ định tuyến cục bộ, 8 mục nhập để định tuyến các khu vực khác trong cụm của mình và 7 mục nhập cho các cụm xa, cho tổng số 25 mục nhập. Kamoun và Kleinrock (1979) đã phát hiện ra rằng số lượng cấp độ tối ưu cho mạng N bộ định tuyến là

/$\ln N$
/
, yêu cầu tổng số e

/$\ln N$
/
các mục nhập trên mỗi bộ định tuyến. Họ cũng đã chỉ ra rằng sự gia tăng độ dài đường dẫn trung bình hiệu quả gây ra bởi định tuyến phân cấp là đủ nhỏ để nó thường được chấp nhận.

# 5.2.7 Định tuyến phát sóng

Trong một số ứng dụng, máy chủ cần gửi tin nhắn đến nhiều hay tất cả các máy chủ khác. Ví dụ, một dịch vụ phân phối các báo cáo thời tiết, cập nhật thị trường chứng khoán, hay các chương trình radio trực tiếp có thể hoạt động tốt nhất bằng cách gửi đến tất cả các máy và cho phép những máy quan tâm đọc dữ liệu. Gửi gói tin đến tất cả các đích đến cùng một lúc được gọi là phát sóng. Nhiều phương pháp đã được đề xuất để làm điều đó.

Một phương pháp phát sóng không cần tính năng đặc biệt nào từ mạng là nguồn gửi một gói tin riêng biệt đến mỗi đích. Phương pháp này không chỉ lãng phí băng thông và chậm, mà còn cần nguồn có danh sách đầy đủ các đích đến. Phương pháp này không được mong muốn trong thực tế, mặc dù nó được áp dụng rộng rãi.

Một cải tiến là định tuyến đa điểm, trong đó mỗi gói chứa một danh sách các điểm đến hoặc một sơ đồ bit chỉ ra các điểm đến mong muốn. Khi một gói đến một bộ định tuyến, bộ định tuyến kiểm tra tất cả các điểm đến để xác định tập hợp các đường ra cần thiết. (Một đường ra cần thiết nếu nó là đường tốt nhất đến ít nhất một trong các điểm đến.) Bộ định tuyến tạo một bản sao mới của gói cho mỗi đường ra cần dùng, và trong mỗi gói chỉ bao gồm những điểm đến cần dùng đường đó. Thực tế, tập hợp đích được phân vùng giữa các đường ra. Sau một số bước nhảy đủ, mỗi gói sẽ chỉ mang một điểm đến như một gói tin bình thường. Định tuyến đa điểm giống như dùng các gói tin riêng rẽ có địa chỉ, ngoại trừ khi nhiều gói tin phải đi theo cùng một đường, một trong số chúng trả tiền đầy đủ, và phần còn lại đi tự do. Băng thông mạng do đó được dùng hiệu quả hơn. Tuy nhiên, sơ đồ này vẫn cần nguồn biết tất cả các điểm đến, và bộ định tuyến xác định nơi gửi một gói tin đa điểm cũng khó như nhiều gói tin riêng biệt.

Chúng ta đã thấy một kỹ thuật định tuyến phát sóng tốt hơn: ngập lụt. Khi được thực hiện với một số thứ tự cho mỗi nguồn, ngập lụt sử dụng các liên kết một cách hiệu quả

Với một quy tắc quyết định tại các bộ định tuyến tương đối đơn giản. Mặc dù ngập lụt không phù hợp cho giao tiếp điểm-điểm thông thường, nó đánh giá nghiêm trọng xem xét cho phát sóng. Tuy nhiên, nó chỉ ra rằng chúng ta có thể làm tốt hơn một khi các tuyến đường ngắn nhất cho các gói tin thông thường đã được tính toán.

Ý tưởng chuyển tiếp đường ngược rất hay và cực kỳ đơn giản khi đã được chỉ ra (Dalal và Metcalfe, 1978 ). Khi gói tin phát đi đến bộ định tuyến, bộ định tuyến kiểm tra xem gói tin có đến đường dẫn thường dùng để gửi gói tin đến nguồn phát đi hay không. Nếu có, rất có thể bản thân gói tin phát đi đã đi theo đường tốt nhất từ bộ định tuyến, và do đó là bản sao đầu tiên đến bộ định tuyến. Trong trường hợp này, bộ định tuyến chuyển tiếp bản sao của nó vào mọi đường dẫn, trừ đường dẫn nó đến. Tuy nhiên, nếu gói tin phát đi đến một đường dẫn khác với đường dẫn nó muốn đến nguồn, gói tin sẽ bị loại bỏ như là một bản sao.

![](images/0d578a268b42cd820f4537e1d4f0525a437d039f6d4308c5e00e3d0aedefd56d.jpg)

<chi tiết>
<summary>text_image</summary>

A
B
C
D
E
F
G
H
Tôi
J
L
N
K
M
O
</details>

(a)

![](images/79c20ed439292547e231c083dbaa27d9eb03bab17279aada43634a8ea56c432c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A --> E
A --> Tôi
B --> C
B --> D
C --> F
D --> G
E --> H
F --> I
G --> J
H --> K
Tôi --> L
J --> M
K --> M
L --> N
M --> N
```
</details>

(b)

![](images/971222432b3c1ac54f381a3ca5ef494effd2a4eb8718bd78cbdd7018fe902fcb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Tôi --> F
Tôi --> H
Tôi --> J
Tôi --> N
F --> A
F --> D
H --> E
H --> K
J --> G
J --> O
N --> M
N --> O
E --> H
C --> B
G --> L
D --> H
O --> N
M --> K
K --> L
L --> B
```
</details>

(c)   
Hình 5-15. Chuyển tiếp đường ngược. (a) Một mạng. (b) Cây chìm cho bộ định tuyến I. (c) Cây được xây dựng bằng chuyển tiếp đường ngược từ I.

Một ví dụ về chuyển tiếp đường dẫn ngược được hiển thị trong Hình 5-15. Phần (a) hiển thị một mạng, phần (b) hiển thị một cây chìm cho bộ định tuyến I của mạng đó, và phần (c) hiển thị thuật toán chuyển tiếp đường dẫn ngược hoạt động như thế nào. Trong giai đoạn đầu tiên, tôi gửi các gói tin đến F, H, J, và N, như được chỉ ra bởi hàng thứ hai của cây. Mỗi gói tin đến trên đường dẫn ưa thích đến I (giả sử đường dẫn ưa thích nằm dọc theo cây chìm) và được chỉ ra như vậy bằng một vòng tròn quanh chữ cái. Trong giai đoạn thứ hai, tám gói tin được tạo ra, hai gói bởi mỗi bộ định tuyến nhận gói tin trong giai đoạn đầu tiên. Hóa ra, cả tám gói tin đến các bộ định tuyến chưa được xem trước, và năm gói tin đến dọc theo đường dẫn ưa thích. Trong sáu gói tin được tạo ra trong giai đoạn thứ ba, chỉ có ba gói đến trên đường dẫn ưa thích (ở C, E, và K); những gói còn lại là trùng lặp. Sau năm bước nhảy và 24 gói tin, việc phát sóng chấm dứt, so sánh với bốn bước nhảy và 14 gói tin, người ta đã theo dõi chính xác cây chìm.

Ưu điểm chính của chuyển tiếp đường dẫn ngược là nó hiệu quả trong khi dễ thực hiện. Nó gửi gói tin phát sóng trên mỗi liên kết chỉ một lần theo mỗi hướng, giống như trong ngập lụt, nhưng nó chỉ yêu cầu các bộ định tuyến biết cách chuyển tiếp

có thể tới mọi đích đến, mà không cần nhớ số thứ tự (hoặc dùng cơ chế khác để dừng lũ lụt) hay liệt kê mọi đích đến trong gói.

Thuật toán phát sóng cuối cùng của chúng tôi cải thiện hành vi chuyển tiếp đường dẫn ngược. Nó sử dụng cây bồn rửa-hoặc bất kỳ cây bao quanh nào khác-cho bộ định tuyến bắt đầu phát sóng. Cây bao quanh là tập hợp con của mạng lưới bao gồm tất cả các bộ định tuyến nhưng không chứa vòng lặp nào. Cây chìm là cây bao quanh. Nếu mỗi bộ định tuyến biết đường nào thuộc cây bao quanh, nó có thể sao chép gói tin phát sóng đến vào tất cả các đường bao quanh trừ đường bao mà nó đến. Phương pháp này sử dụng băng thông rất tốt, tạo ra số gói tin tối thiểu tuyệt đối cần thiết để thực hiện công việc. Ví dụ, trong Hình 5-15, khi cây bồn rửa của phần (b) được sử dụng làm cây bao quanh, gói tin phát sóng được gửi với tối thiểu 14 gói tin. Vấn đề duy nhất là mỗi bộ định tuyến phải có kiến thức về một số cây bao quanh để phương pháp có thể áp dụng. Đôi khi thông tin này có sẵn (ví dụ, với định tuyến trạng thái liên kết, tất cả các bộ định tuyến đều biết cấu trúc liên kết hoàn chỉnh, vì vậy họ có thể tính toán một cây bao quanh) nhưng đôi khi nó không có sẵn (ví dụ, với định tuyến vector khoảng cách).

# 5.2.8 Định tuyến đa hướng

Một số ứng dụng, như trò chơi nhiều người chơi hoặc video trực tiếp về một sự kiện thể thao được truyền đến nhiều địa điểm xem, gửi gói tin đến nhiều người nhận. Trừ khi nhóm rất nhỏ, nếu không thì gửi gói tin riêng biệt cho mỗi người nhận là rất tốn kém. Mặt khác, phát một gói tin là lãng phí nếu nhóm bao gồm, ví dụ, 1000 máy trên mạng hàng triệu nút, do đó hầu hết người nhận không quan tâm đến tin nhắn (hoặc tệ hơn, họ chắc chắn quan tâm nhưng không được xem nó, ví dụ, vì nó là một phần của sự kiện thể thao trả tiền theo lượt xem).

Việc gửi tin nhắn đến nhóm như vậy được gọi là đa biến, thuật toán định tuyến được sử dụng gọi là định tuyến multicast. Tất cả các lược đồ đa biến đều yêu cầu một số cách để tạo và hủy nhóm, cũng như xác định bộ định tuyến nào là thành viên của nhóm. Cách thực hiện các nhiệm vụ này không liên quan đến thuật toán định tuyến. Hiện tại, chúng ta sẽ giả định rằng mỗi nhóm được xác định bởi một địa chỉ multicast và các bộ định tuyến biết nhóm của chúng. Chúng ta sẽ xem xét lại tư cách thành viên nhóm khi mô tả đa biến

Các lược đồ định tuyến đa cột được xây dựng dựa trên các lược đồ định tuyến phát sóng mà chúng ta đã nghiên cứu, gửi các gói tin dọc theo các cây bao quanh để chuyển các gói tin đến các thành viên trong nhóm trong khi sử dụng băng thông hiệu quả. Tuy nhiên, cây bao quanh tốt nhất để sử dụng phụ thuộc vào nhóm có dày đặc, với các máy thu rải rác trên hầu hết mạng lưới hay thưa thớt, với phần lớn mạng lưới không thuộc nhóm hay không. Trong phần này, chúng ta sẽ xem xét cả hai trường hợp.

Nếu nhóm đông, việc phát sóng là một khởi đầu tốt vì nó có hiệu quả đưa gói tin đến tất cả các phần của mạng. Nhưng phát sóng sẽ đến một số bộ định tuyến có

Một giải pháp được khám phá bởi Deering và Cheriton (1990) là cắt tỉa cây bao trùm bằng cách loại bỏ các liên kết không dẫn đến các thành viên. Kết quả là một cây bao trùm nhiều cột hiệu quả.

Ví dụ, xem xét hai nhóm, 1 và 2, trong mạng được hiển thị trong Hình 5-16 (a ). Một số bộ định tuyến được gắn vào các máy chủ không thuộc nhóm nào, một hoặc cả hai nhóm này, như được chỉ ra trong hình. Một cây bao quanh cho bộ định tuyến ngoài cùng bên trái được hiển thị trong Hình 5-16 (b ). Cây này có thể được dùng để phát sóng nhưng lại quá mức cho multicast, như có thể thấy từ hai phiên bản cắt gọt tiếp theo. Trong Hình 5-16 (c ), tất cả

![](images/30ae7a8eb2d926969a74656160cf214afb9d0c9ec75c8f92c47084187c49798b.jpg)

<chi tiết>
<summary>text_image</summary>

1,2
1,2
2
2
1
2
1
</details>

(a)

![](images/0b905a80f8c846f7fd33ea9b7670c7ceb8ad3fa46744b86df53e8c4271f01ea9.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1,2"] --> B["1,2"]
A --> C["1,2"]
B --> D["2"]
C --> E["2"]
D --> F["1"]
E --> G["2"]
F --> H["1"]
G --> I["2"]
```
</details>

(b)

![](images/4cc052e106fd7f88617a0982460d816ab75919c7536809505ccc2f237e33ba8e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["1"]
B --> C["1"]
C --> D["1"]
D --> E["1"]
E --> F["1"]
F --> G["1"]
G --> H["1"]
H --> I["1"]
Tôi --> J["1"]
J --> K["1"]
K --> L["1"]
L --> M["1"]
M --> N["1"]
N --> O["1"]
O --> P["1"]
P --> Q["1"]
Q --> R["1"]
R --> S["1"]
S --> T["1"]
T --> U["1"]
U --> V["1"]
V --> W["1"]
W --> X["1"]
X --> Y["1"]
Y --> Z["1"]
```
</details>

(c)

![](images/ed53a1912c139efc7751d57f479909424bf3f4294eb4fac2ccdc0364320bf1a9.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["2"]
A --> C["2"]
C --> D["3"]
D --> E["2"]
E --> F["2"]
```
</details>

(d)   
Hình 5-16. (a) Mạng. (b) Cây bao trùm cho bộ định tuyến ngoài cùng bên trái. (c) Cây nhiều trục cho nhóm 1. (d) Cây nhiều trục cho nhóm 2.

Có thể có nhiều cách cắt tỉa cây bao trùm. Cách đơn giản nhất có thể được dùng nếu định tuyến trạng thái liên kết được dùng, và hơn nữa mỗi bộ định tuyến nhận biết cấu trúc liên kết hoàn chỉnh, bao gồm máy nào thuộc về nhóm nào. Mỗi bộ định tuyến có thể

sau đó xây dựng cây bao trùm được cắt tỉa riêng cho mỗi người gửi cho nhóm được đề cập bằng cách xây dựng một cây bồn rửa cho người gửi như bình thường và sau đó loại bỏ tất cả các liên kết không kết nối các thành viên nhóm với nút bồn rửa.MOSPF (Multicast OSPF) là một ví dụ về giao thức trạng thái liên kết hoạt động theo cách này (Moy, 1994).

Với định tuyến vectơ khoảng cách, có thể theo chiến lược cắt khác. Thuật toán cơ bản là chuyển tiếp đường đi ngược. Tuy nhiên, mỗi khi bộ định tuyến không có máy nào quan tâm đến một nhóm riêng và không có kết nối đến các bộ định tuyến khác nhận một thông điệp multicast cho nhóm đó, nó đáp ứng bằng một thông điệp PRUNE, nói với máy lân cận đã gửi thông điệp đó đừng gửi thêm multicast nào từ người gửi cho nhóm đó. Khi bộ định tuyến không có thành viên nhóm nào trong số các máy của nó đã nhận những thông điệp như thế trên mọi dòng mà nó gửi multicast, nó cũng có thể đáp ứng bằng một thông điệp PRUNE. Bằng cách này, cây bao trùm được cắt đệ quy. DVMRP (Distance Vector Multicast Routing Protocol) là một ví dụ về giao thức định tuyến multicast hoạt động theo cách này (Waitzman et al. , 1988).

Việc cắt tỉa sẽ giúp cây cối trải dài hiệu quả, chỉ sử dụng các liên kết thực sự cần thiết để tiếp cận các thành viên trong nhóm chứ không phải các liên kết khác. Một bất lợi tiềm tàng là rất nhiều việc đối với các bộ định tuyến, đặc biệt là đối với các mạng lưới rất lớn. Giả sử một mạng lưới có các đường truyền tín hiệu, các đường truyền tín hiệu có thể được truyền đi bằng một đường truyền tín hiệu, và các đường truyền tín hiệu có thể được truyền đi bằng một đường truyền tín hiệu.

/$n$
/
nhóm, mỗi nhóm có giá trị trung bình là

/$m$
/
node. Tại mỗi bộ định tuyến và cho mỗi nhóm

/$m$
/
cây bao quanh đã cắt tỉa phải được lưu trữ, cho tổng số

/$mn$
/
cây. Lấy thí dụ, Hình 5-16 (c) đưa ra cây bao quanh cho bộ định tuyến ngoài cùng bên trái gửi cho nhóm 1. Cây bao quanh cho bộ định tuyến ngoài cùng bên phải gửi cho nhóm 1 (không được hiển thị trong hình) sẽ trông khá khác, vì gói tin sẽ gửi trực tiếp cho các thành viên nhóm hơn là qua bên trái của đồ thị. Điều này có nghĩa là các bộ định tuyến phải chuyển tiếp các gói tin gửi cho nhóm 1 theo các hướng khác nhau tùy thuộc vào nút nào đang gửi cho nhóm. Khi tồn tại nhiều nhóm lớn với nhiều bộ gửi, cần có bộ nhớ đáng kể để lưu trữ tất cả các cây.

Một thiết kế thay thế sử dụng cây dựa trên lõi để tính một cây bao trùm cho nhóm (Ballardie et al. , 1993 ). Tất cả các bộ định tuyến đồng ý về một gốc (gọi là lõi hay điểm hẹn) và xây dựng cây bằng cách gửi gói tin từ mỗi thành viên đến gốc. Cây là sự kết hợp của các đường dẫn được các gói tin này truy tìm. Hình 5-17 (a) cho thấy một cây dựa trên lõi cho nhóm 1. Để gửi đến nhóm này, người gửi sẽ gửi gói tin đến lõi. Khi gói tin đến

Có một cây chia sẻ không phải là tối ưu cho tất cả các nguồn. Ví dụ, trong Hình 5-17 (b), gói tin từ người gửi ở phía bên phải đến thành viên nhóm trên cùng bên phải thông qua lõi trong ba bước nhảy, thay vì trực tiếp. Sự không hiệu quả phụ thuộc vào vị trí của lõi và người gửi, nhưng thường là hợp lý khi lõi ở giữa những người gửi. Khi chỉ có một người gửi, như trong video được truyền đến một nhóm, sử dụng người gửi làm lõi là tối ưu.

![](images/05b5d68edf8d4ec5bafd713fd0d7c15ab3d3c7619611527d9da2eb7d86c267eb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["1"]
B --> C["1"]
C --> D["Lõi"]
D --> E["1"]
E --> F["1"]
```
</details>

(a)

![](images/dca47a1e465eaf956bc4e18857603a82478a877de621a5e8187b874bdb161fb1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
Cốt lõi -->|1| Người gửi1["Người gửi"]
Cốt lõi -->|1| Người gửi2["Người gửi"]
Cốt lõi -->|1| Người gửi3["Người gửi"]
Cốt lõi -->|1| Người gửi4["Người gửi"]
Cốt lõi -->|1| Người gửi5["Người gửi"]
Cốt lõi -->|1| Người gửi6["Người gửi"]
Cốt lõi -->|1| Người gửi7["Người gửi"]
Cốt lõi -->|1| Người gửi8["Người gửi"]
Cốt lõi -->|1| Người gửi9["Người gửi"]
Cốt lõi -->|1| Người gửi10["Người gửi"]
```
</details>

(b)   
Hình 5-17. (a) Cây dựa vào lõi cho nhóm 1. (b) Gửi cho nhóm 1.

Cũng cần lưu ý là cây chia sẻ có thể tiết kiệm đáng kể chi phí lưu trữ, tin nhắn được gửi và tính toán.Mỗi bộ định tuyến phải giữ chỉ một cây cho mỗi nhóm, thay vì m cây. Hơn nữa, các bộ định tuyến không phải là một phần của cây không làm việc gì để hỗ trợ nhóm.Vì lý do này, phương pháp cây chia sẻ như cây dựa trên lõi được sử dụng để đa biến cho các nhóm thưa thớt trong Internet như một phần của các giao thức phổ biến như multicast độc lập giao thức (Fenner et al., 2006).

# 5.2.9 Định tuyến Anycast

Cho đến nay, chúng ta đã đề cập đến các mô hình phân phối trong đó một nguồn gửi đến một đích đến duy nhất (gọi là unicast), đến tất cả các điểm đến (gọi là broadcast) và đến một nhóm các điểm đến (gọi là multicast ). Một mô hình phân phối khác, gọi là anycast, đôi khi cũng hữu ích. Trong anycast, một gói tin được phân phối đến thành viên gần nhất của một nhóm (Partridge et al., 1993 ). Các kế hoạch tìm ra các đường dẫn này được gọi là định

Tại sao chúng ta lại muốn anycast? Đôi khi các nút cung cấp một dịch vụ, chẳng hạn như thời gian trong ngày hoặc phân phối nội dung mà nó đang nhận được thông tin phù hợp, không phải nút được liên hệ; bất kỳ nút nào cũng được. Ví dụ: anycast được sử dụng trên Internet như một phần của DNS, như chúng ta sẽ thấy trong Chương 7.

May mắn thay, định tuyến vector khoảng cách thông thường và trạng thái liên kết có thể tạo ra các tuyến anycast, vì thế chúng ta không cần phải nghĩ ra một sơ đồ định tuyến mới cho anycast. Giả sử chúng ta muốn anycast đến các thành viên của nhóm 1. Tất cả họ sẽ được cho địa chỉ "1", thay vì các địa chỉ khác nhau. Định tuyến vector khoảng cách sẽ phân phối các vectơ như bình thường, và các nút sẽ chọn đường ngắn nhất đến đích 1. Điều này sẽ dẫn đến các nút gửi đến trường hợp gần nhất của đích 1. Các

![](images/e9964d3cf8698f26dc36f3199b2e3da6350ea4a76a50476b98b82673cd0801f8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["1"]
B --> C["1"]
C --> D["1"]
D --> E["1"]
E --> F["1"]
F --> G["1"]
G --> H["1"]
H --> I["1"]
Tôi --> J["1"]
J --> K["1"]
K --> L["1"]
L --> M["1"]
M --> N["1"]
N --> O["1"]
O --> P["1"]
P --> Q["1"]
Q --> R["1"]
R --> S["1"]
S --> T["1"]
T --> U["1"]
U --> V["1"]
V --> W["1"]
W --> X["1"]
X --> Y["1"]
Y --> Z["1"]
Z --> A
```
</details>

(a)

![](images/42bc45544c8d02792fbbac2bd0bfe09fe09c53dae50499284f208018c88a8c82.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ã"] --> B["Ã"]
B --> C["Ã"]
C --> D["Ã"]
D --> E["Ã"]
E --> F["Ã"]
F --> G["Ã"]
G --> H["Ã"]
H --> I["Ã"]
Tôi --> J["Ã"]
J --> K["Ã"]
K --> L["Ã"]
L --> M["Ã"]
M --> N["Ã"]
N --> O["Ã"]
O --> P["Ã"]
P --> Q["Ã"]
Q --> R["Ã"]
R --> S["Ã"]
S --> T["Ã"]
T --> U["Ã"]
U --> V["Ã"]
V --> W["Ã"]
W --> X["Ã"]
X --> Y["Ã"]
Y --> Z["Ã"]
Z --> A
kiểu A tô màu:#000,đột quỵ:#000,màu:#fff
tô màu kiểu B:#000,đột quỵ:#000,màu:#fff
tô màu kiểu C:#000,đột quỵ:#000,màu:#fff
tô màu kiểu D:#000,đột quỵ:#000,màu:#fff
tô màu kiểu E:#000,đột quỵ:#000,màu:#fff
tô màu kiểu F:#000,đột quỵ:#000,màu:#fff
kiểu G tô màu:#000,đột quỵ:#000,màu:#fff
kiểu H tô màu:#000,đột quỵ:#000,màu:#fff
kiểu tôi điền:#000,đột quỵ:#000,color:#fff
kiểu J tô màu:#000,đột quỵ:#000,màu:#fff
kiểu K tô màu:#000,đột quỵ:#000,màu:#fff
kiểu L tô:#000,đột quỵ:#000,màu:#fff
kiểu M tô:#000,đột quỵ:#000,màu:#fff
kiểu N tô:#000,đột quỵ:#000,màu:#fff
kiểu O điền:#000,đột quỵ:#000,màu:#fff
kiểu P tô màu:#000,đột quỵ:#000,màu:#fff
kiểu Q điền:#000,đột quỵ:#000,màu:#fff
kiểu R tô màu:#000,đột quỵ:#000,màu:#fff
kiểu S tô màu:#000,đột quỵ:#000,màu:#fff
kiểu chữ T tô:#000,đột quỵ:#000,màu:#fff
kiểu chữ U tô:#000,đột quỵ:#000,màu:#fff
tô màu kiểu V:#000,đột quỵ:#000,màu:#fff
kiểu W tô màu:#000,đột quỵ:#000,màu:#fff
```
</details>

(b)   
Hình 5-18. (a) Anycast các tuyến đến nhóm 1. (b) Tô pô được thấy bởi giao thức định tuyến.

Thủ tục này cũng hoạt động cho định tuyến trạng thái liên kết, mặc dù có thêm điều cần xem xét là giao thức định tuyến không được tìm các đường dường như ngắn đi qua nút 1. Điều này sẽ dẫn đến những bước nhảy qua siêu không gian, vì các trường hợp nút 1 thật ra là các nút nằm ở những phần khác nhau của mạng. Tuy nhiên, các giao thức trạng thái liên kết đã phân biệt điều này giữa các bộ định tuyến và máy chủ. Chúng tôi đã che đậy sự kiện này trước đó, vì nó không cần thiết cho thảo luận của chúng tôi.

# 5.3 QUẢN LÝ GIAO THÔNG TẠI LỚP MẠNG

Quá nhiều gói tin trong bất kỳ phần nào của mạng cuối cùng có thể giới thiệu sự chậm trễ gói tin và mất mát làm giảm hiệu suất. Tình trạng này được gọi là tắc nghẽn.

# 5.3.1 Nhu cầu quản lý giao thông: Tắc nghẽn

Các lớp mạng và lớp vận chuyển có chung trách nhiệm quản lý tắc nghẽn. Vì tắc nghẽn xảy ra trong mạng, lớp mạng trực tiếp trải nghiệm nó và cuối cùng phải quyết định phải làm gì với gói tin dư thừa. Cách hiệu quả nhất để kiểm soát tắc nghẽn là giảm tải mà lớp vận chuyển đặt lên mạng. Điều này đòi hỏi các lớp mạng và lớp vận chuyển phải làm việc cùng nhau. Lớp mạng không tự động giảm thiểu tắc nghẽn, nhưng các nhà khai thác mạng có thể cấu hình các bộ định tuyến, công tắc và các thiết bị khác ở lớp mạng để giảm thiểu ảnh hưởng của tắc

sẽ thảo luận về các thực hành để quản lý tắc nghẽn tại lớp mạng như quản lý tắc nghẽn hoặc quản lý giao thông. Trong Chương 6, chúng ta sẽ hoàn thành chủ đề bằng cách bao gồm các cơ chế mà lớp giao thông sử dụng để quản lý kiểm soát tắc nghẽn.

Hình 5-19 cho thấy sự bắt đầu của hiện tượng nghẽn. Khi số gói tin mà các máy chủ gửi vào mạng nằm trong dung lượng của mạng, lưu lượng truyền tải sẽ tỷ lệ thuận với lưu lượng truyền tải: Nếu lưu lượng truyền tải tăng gấp đôi, thì lưu lượng truyền tải sẽ tăng gấp đôi. Tuy nhiên, khi tải được cung cấp tiến gần đến dung lượng lưu tải, các vụ nổ lưu lượng thỉnh thoảng sẽ lấp đầy bộ đệm bên trong các bộ định tuyến và một số gói tin bị mất. Những gói tin bị mất này tiêu tốn một phần dung lượng, nên số gói tin được truyền tải sẽ giảm xuống dưới đường cong lý tưởng. Tại thời điểm này, mạng đang gặp phải hiện tượng nghẽn.

![](images/d370f4b910a595a83486bd4189f69a5b536b6e0a01208b4deef8e5dd3b8682a0.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tải được cung cấp (gói/giây) | Goodput (gói/giây) |
| ------------------------- | --------------------- |
| 0 | 0 |
| Bắt đầu tắc nghẽn | Đỉnh |
| Lý tưởng | Tối đa |
| Phản hồi mong muốn | Tối thiểu |
| tắc nghẽn sụp đổ | Tối thiểu |
</details>

Hình 5-19. Hiệu suất giảm đáng kể khi có tắc nghẽn: tỷ lệ mất gói tăng, và độ trễ cũng tăng khi hàng đợi bộ định tuyến đầy gói.

Tại một thời điểm nào đó, mạng có thể bị sụp đổ do nghẽn mạch, khi đó hiệu suất giảm mạnh do tải tăng vượt quá dung lượng. Nói ngắn gọn, tắc nghẽn xảy ra khi tăng tải trên mạng dẫn đến giảm lưu lượng truyền tải thành công. Tình trạng này có thể xảy ra nếu gói tin bị trì hoãn đủ lâu trong mạng để chúng không còn hữu ích khi rời khỏi mạng. Ví dụ, trong Internet thời kỳ đầu, thời gian một gói tin chờ đợi một gói tin tồn đọng trước đó được gửi qua một liên kết chậm 56kbps có thể đạt đến thời gian tối đa được phép ở lại trong mạng. Sau đó, nó phải bị vứt đi. Một chế độ thất bại khác xảy ra khi người gửi truyền lại các gói tin bị trì hoãn rất nhiều, nghĩ rằng chúng đã bị mất. Trong trường hợp này, các bản sao của cùng một gói tin sẽ được mạng truyền đi, một lần nữa làm lãng phí dung lượng của nó. Để nắm bắt các yếu tố này, trục y của hình 5-19 được cho là goodput, tức tốc độ mà các gói tin hữu ích được mạng truyền đi.

Chúng tôi muốn thiết kế mạng tránh tắc nghẽn nếu có thể và không bị sụp đổ tắc nghẽn nếu chúng bị tắc nghẽn. Không may là, trong mạng chuyển mạch gói, tắc nghẽn không thể tránh được hoàn toàn. Nếu chúng tôi không thể tránh tắc nghẽn, chúng tôi sẽ không thể thiết kế mạng này.

Đột nhiên, một dòng các gói tin bắt đầu đến từ ba hoặc bốn dòng đầu vào và tất cả đều cần cùng một dòng đầu ra, một hàng đợi sẽ được hình thành. Nếu không đủ bộ nhớ để chứa tất cả các gói tin, các gói tin sẽ bị mất. Việc tăng thêm bộ nhớ có thể giúp ích đến một mức nào đó, nhưng Nagle (1987) nhận ra rằng nếu các bộ định tuyến có một lượng bộ nhớ vô hạn, tắc nghẽn sẽ trở nên tồi tệ hơn chứ không tốt hơn. Gần đây, các nhà nghiên cứu phát hiện ra rằng nhiều thiết bị mạng có xu hướng có nhiều bộ nhớ hơn mức cần thiết, một khái niệm được gọi là bộ đệm. Các thiết bị mạng có quá nhiều bộ nhớ có thể làm giảm hiệu suất của mạng vì nhiều lý do. Thứ nhất, trước khi các gói tin đến trước hàng đợi, chúng đã bị tính thời gian (lặp lại) và các bản sao đã được gửi đi. Thứ hai, như chúng ta sẽ thảo luận trong Chương 6, người gửi cần thông tin kịp thời về sự tắc nghẽn của mạng, và nếu các gói tin được lưu trữ trong bộ đệm của bộ định tuyến, thay vì bị bỏ đi, thì người gửi sẽ tiếp tục gửi lưu lượng làm nghẽn mạng. Tất cả những điều này khiến vấn đề trở nên tồi tệ hơn chứ không tốt hơn-nó dẫn đến sự sụp đổ của tắc nghẽn.

Các liên kết băng thông thấp hoặc các bộ định tuyến xử lý gói tin chậm hơn dung lượng của liên kết mạng cũng có thể bị tắc nghẽn. Trong trường hợp mạng có thêm dung lượng ở các phần khác của mạng, tắc nghẽn có thể được giảm thiểu bằng cách hướng một số lưu lượng truy cập ra khỏi nút cổ chai đến các phần khác (ít bị tắc nghẽn hơn) của mạng. Tuy nhiên, cuối cùng, nhu cầu lưu lượng truy cập tăng lên có thể dẫn đến tắc nghẽn lan rộng khắp mạng. Khi điều này xảy ra, có hai cách mà các nhà khai thác có thể thực hiện: giảm

Cần chỉ ra sự khác biệt giữa kiểm soát tắc nghẽn, quản lý giao thông và kiểm soát luồng, vì mối quan hệ này rất mơ hồ. Quản lý giao thông (đôi khi còn được gọi là kỹ thuật giao thông) liên quan đến việc đảm bảo mạng lưới có thể truyền tải lượng truy cập; nó có thể được thực hiện bởi các thiết bị trong mạng lưới hoặc bởi người gửi lưu lượng (thường thông qua các cơ chế trong giao thức vận tải, thường được gọi là kiểm soát tắc nghẽn ). Quản lý tắc nghẽn và kiểm soát tắc nghẽn liên quan đến hành vi của tất cả các máy chủ và bộ định tuyến. Ngược lại, kiểm soát luồng liên quan đến lưu lượng giữa người gửi và người nhận, và thường liên quan đến việc đảm bảo người gửi không truyền dữ liệu nhanh hơn người nhận xử lý. Công việc của nó là đảm bảo không mất dữ liệu vì người gửi mạnh hơn người nhận và có thể gửi dữ liệu nhanh hơn người nhận hấp thụ.

Để thấy sự khác biệt giữa hai khái niệm này, hãy xem xét một mạng được tạo thành từ các liên kết cáp quang 100 Gbps mà trên đó siêu máy tính đang cố gắng ép buộc truyền một tệp lớn đến máy tính cá nhân có khả năng xử lý chỉ 1 Gbps.Mặc dù không có tắc nghẽn (bản thân mạng không gặp rắc rối), điều khiển dòng chảy là cần thiết để buộc siêu máy tính phải dừng thường xuyên để cho máy tính cá nhân có cơ hội thở.

Ở một thái cực khác, hãy xem xét một mạng lưới với các đường truyền 1Mbps và 1000 máy tính lớn, một nửa trong số đó đang cố gắng chuyển các tập tin với tốc độ 100 kb/g tới nửa còn lại. Ở đây, vấn đề không phải là những người gửi nhanh áp đảo những người nhận chậm, mà là tổng lưu lượng truy cập vượt quá khả năng xử lý của mạng lưới.

Lý do mà kiểm soát tắc nghẽn và kiểm soát dòng chảy thường bị nhầm lẫn là cách tốt nhất để xử lý cả hai vấn đề này là làm cho máy chủ chậm lại. Như vậy, một máy chủ có thể nhận được một thông điệp " chậm lại " hoặc bởi vì máy nhận không thể xử lý tải hoặc bởi vì mạng không thể xử lý nó. Chúng ta sẽ trở lại điểm này trong Chương 6.

Chúng ta sẽ bắt đầu nghiên cứu về quản lý tắc nghẽn bằng cách xem xét các phương pháp mà các nhà khai thác mạng có thể áp dụng ở các thang thời gian khác nhau. Sau đó chúng ta sẽ xem xét các phương pháp có thể ngăn chặn tắc nghẽn xảy ra ngay từ đầu, tiếp theo là các phương pháp để đối phó với nó khi nó đã thiết lập.

# 5.3.2 Các phương pháp tiếp cận quản lý giao thông

Sự hiện diện của tắc nghẽn có nghĩa là tải trọng (tạm thời) lớn hơn các tài nguyên (trong một phần của mạng) có thể xử lý. Có hai cách tiếp cận để xử lý nó: tăng tài nguyên hoặc giảm tải. Như trong Hình 5-20, các giải pháp này thường được áp dụng trên các thang thời gian khác nhau để ngăn chặn tắc nghẽn hoặc phản ứng với nó khi nó xảy ra.

![](images/a2613d0f8937e055faa3676b69dfe2ead218c5ddff4391cb6d165e564b9dbdc1.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Cung cấp mạng"] --> B["Định tuyến nhận biết lưu lượng"]
B --> C["Kiểm soát nhập học"]
C --> D["Điều chỉnh lưu lượng"]
D --> E["Giảm tải"]
kiểu A điền:#f9f,đột quỵ:#333
tô màu kiểu E:#f9f,đột quỵ:#333
sơ đồ con "Chậm hơn (Phòng ngừa)"
A
B
C
D
E
kết thúc
sơ đồ con "Nhanh hơn (Phản ứng)"
E
kết thúc
```
</details>

Hình 5-20. Phân chia thời gian các giải pháp quản lý giao thông và ùn tắc giao thông

Cách đơn giản nhất để tránh tắc nghẽn là xây dựng một mạng lưới cung cấp cho lượng lưu lượng mà nó phải chịu. Nếu có một liên kết băng thông thấp trên đường dẫn mà hầu hết lưu lượng được hướng dẫn, tắc nghẽn có thể xảy ra. Đôi khi nguồn lực có thể được thêm vào một cách linh hoạt khi có tắc nghẽn nghiêm trọng, ví dụ, bật các bộ định tuyến dự phòng hoặc cho phép các đường dây thường chỉ được sử dụng như dự phòng (để có thể chấp nhận lỗi hệ thống) hoặc mua băng thông trên thị trường mở. Thông thường, các liên kết và bộ định tuyến được sử dụng nhiều sẽ được nâng cấp ngay khi có cơ hội. Đây được gọi là cung cấp và xảy ra trong khoảng thời gian vài tháng, do xu hướng lưu lượng dài hạn.

Để tận dụng tối đa dung lượng mạng hiện có, các tuyến đường có thể được điều chỉnh theo mô hình giao thông thay đổi trong ngày khi người dùng mạng thức và ngủ ở các múi giờ khác nhau. Ví dụ, các tuyến đường có thể được thay đổi để chuyển giao thông khỏi các đường được sử dụng nhiều bằng cách thay đổi trọng số đường ngắn nhất. Một số đài phát thanh địa phương có trực thăng bay quanh thành phố của họ để báo cáo tắc đường, giúp người nghe di động định tuyến gói dữ liệu (xe hơi) xung quanh điểm nóng. Điều này được gọi là định tuyến nhận thức giao thông. Phân chia giao thông qua nhiều đường dẫn cũng có thể hữu ích.

Tuy nhiên, đôi khi không thể tăng dung lượng, đặc biệt là trong quy mô thời gian ngắn.Cách duy nhất để đánh bại sự tắc nghẽn là giảm tải.

Trong một mạng lưới mạch ảo, các kết nối mới có thể bị từ chối nếu chúng sẽ khiến mạng bị tắc nghẽn. Đây là một ví dụ về kiểm soát nhập học, một khái niệm đơn giản từ chối người gửi khả năng gửi lưu lượng nếu dung lượng mạng không thể hỗ trợ nó.

Khi sắp xảy ra tắc nghẽn, mạng có thể gửi phản hồi đến các nguồn có lưu lượng giao thông chịu trách nhiệm cho vấn đề. Mạng có thể yêu cầu các nguồn này giảm tốc độ gửi, hoặc đơn giản là giảm lưu lượng, một quá trình đôi khi được gọi là "hạn chế". Hai khó khăn với cách tiếp cận này là làm thế nào để xác định sự khởi đầu của tắc nghẽn, và làm thế nào để thông báo cho nguồn cần giảm tốc. Để giải quyết vấn đề đầu tiên, các bộ định tuyến có thể theo dõi tải trung bình, độ trễ xếp hàng, hoặc mất gói và gửi phản hồi cho người gửi, hoặc rõ ràng hoặc ngầm (ví dụ, bằng cách thả gói tin) để yêu cầu họ giảm tốc.

Trong trường hợp thông tin phản hồi rõ ràng, bộ định tuyến phải tham gia vào một vòng lặp phản hồi với nguồn. Để một lược đồ hoạt động đúng, cần điều chỉnh cẩn thận khoảng thời gian. Nếu mỗi lần hai gói tin đến liên tiếp, bộ định tuyến hét " DỪNG LẠI ", và mỗi lần bộ định tuyến ngừng chạy trong một lúc, thì nó sẽ không được sử dụng.

/$20\mu \mathrm{sec}$
/
Nếu hệ thống không thể kiểm soát được sự tắc nghẽn, nó sẽ không thể phát tín hiệu báo động. Nếu hệ thống không thể phát tín hiệu báo động, nó sẽ hét lên GO, hệ thống sẽ dao động dữ dội và không bao giờ hội tụ. Mặt khác, nếu nó đợi 30 phút để chắc chắn trước khi nói bất cứ điều gì, cơ chế kiểm soát tắc nghẽn sẽ phản ứng quá chậm chạp để có thể sử dụng được. Cung cấp phản hồi kịp thời là một vấn đề không tầm thường. Một mối quan tâm nữa là có các bộ định tuyến gửi nhiều tin nhắn hơn khi mạng đã bị tắc nghẽn.

Một cách tiếp cận khác là mạng loại bỏ các gói tin mà nó không thể gửi đi. Tên chung của cách tiếp cận này là sa thải tải, và có nhiều cách để đạt được nó, bao gồm shaping traffic (giản chế tốc độ truyền cho một người gửi cụ thể) và policing traffic (giảm lưu lượng truy cập từ một người gửi cụ thể nếu nó vượt quá một tốc độ nào đó ). Một chính sách tốt để chọn loại bỏ gói tin nào có thể giúp ngăn chặn sự sụp đổ tắc nghẽn. Chúng ta sẽ thảo luận tất cả các chủ đề dưới đây.

# Định tuyến nhận biết lưu lượng truy cập

Cách tiếp cận đầu tiên chúng ta sẽ xem xét là định tuyến nhận biết lưu lượng. Cách tiếp cận định tuyến mà chúng ta đã xem xét ở Mục 5.2 sử dụng trọng số liên kết cố định phù hợp với những thay đổi trong cấu trúc liên kết, nhưng không phù hợp với những thay đổi về tải trọng lưu lượng. Mục tiêu khi tính toán các tuyến là chuyển lưu lượng khỏi các điểm nóng, những nơi đầu tiên trong mạng bị tắc nghẽn.

Cách trực tiếp nhất để làm điều này là đặt trọng số liên kết là một hàm của băng thông liên kết (cố định) và độ trễ lan truyền cộng với tải (biến) được đo hoặc độ trễ xếp hàng trung bình. Các đường dẫn trọng số nhỏ nhất sau đó sẽ ưu tiên các đường dẫn được tải nhẹ hơn, tất cả các đường dẫn khác đều bằng nhau.

Nhận biết định tuyến giao thông đã được sử dụng trong Internet thời kỳ đầu theo mô hình này (Khanna và Zinky, 1989 ). Tuy nhiên, có một mối nguy hiểm. Hãy xem xét mạng lưới Fig. 5-21, được chia thành hai phần, Đông và Tây, được kết nối bằng hai liên kết, CF và EI. Giả sử hầu hết lưu lượng Đông-Tây đều sử dụng liên kết CF, kết quả là mạng lưới này sẽ được kết nối với nhau.

trong liên kết này có nhiều trễ dài. Tính cả trễ xếp hàng trong trọng số dùng để tính đường đi ngắn nhất sẽ làm cho ĐTM hấp dẫn hơn. Sau khi bảng định tuyến mới được cài đặt, phần lớn lưu lượng Đông-Tây sẽ đi qua ĐTM, tải liên kết này. Do đó, trong bản cập nhật tới, CF sẽ có vẻ là đường đi ngắn nhất. Kết quả là, bảng định tuyến có thể dao động dữ dội, dẫn đến định tuyến thất thường và nhiều vấn đề tiềm tàng.

![](images/e1aa0cee662b646dc7599b622a4ac6b011416a946633b379a3946159fe3d8ca7.jpg)

<chi tiết>
<summary>text_image</summary>

Tây
Đông
A
B
C
D
E
F
G
H
Tôi
J
</details>

Hình 5-21. Mạng lưới trong đó phần Đông và Tây được kết nối bằng hai đường dây.

Nếu tải bị bỏ qua và chỉ xem xét băng thông và độ trễ truyền dẫn, vấn đề này sẽ không xảy ra. Nỗ lực đưa tải vào nhưng thay đổi trọng số trong phạm vi hẹp chỉ làm chậm dao động định tuyến. Có hai kỹ thuật có thể góp phần vào giải pháp thành công. Đầu tiên là định tuyến multipath, trong đó có thể có nhiều đường dẫn từ nguồn đến đích. Trong ví dụ của chúng ta, điều này có nghĩa là lưu lượng có thể được trải rộng trên cả hai đường nối Đông-Tây. Thứ hai là sơ đồ định tuyến để chuyển lưu lượng qua các tuyến

Với những khó khăn này, các giao thức định tuyến Internet thường không điều chỉnh các tuyến tùy thuộc vào tải trọng. Thay vào đó, các nhà khai thác mạng điều chỉnh các giao thức định tuyến theo thang thời gian chậm hơn bằng cách thay đổi chậm cấu hình và tham số định tuyến, một quá trình đôi khi được gọi là kỹ thuật giao thông. Kỹ thuật giao thông từ lâu đã là một quá trình tỉ mỉ, thủ công, giống như một nghệ thuật đen tối. Một số công trình đã cố gắng chính thức hóa quá trình này, nhưng tải trọng giao thông Internet là không thể đoán trước, và các tham số cấu hình giao thức thô sơ và vụng về đến nỗi quá trình này vẫn còn khá sơ khai. Tuy nhiên, gần đây, sự ra đời của mạng được xác định bằng phần mềm đã giúp tự động hóa một số nhiệm vụ này, và việc sử dụng ngày càng nhiều các công nghệ như đường hầm MPLS trên mạng đã giúp các nhà khai thác linh hoạt hơn trong nhiều nhiệm vụ kỹ thuật giao thông.

# Kiểm soát nhập học

Một kỹ thuật được sử dụng rộng rãi trong mạng lưới mạch ảo để ngăn chặn tắc nghẽn là kiểm soát nhập viện. Ý tưởng rất đơn giản: không thiết lập mạch ảo mới trừ khi mạng có thể mang thêm lưu lượng mà không bị tắc nghẽn. Do đó, những nỗ lực thiết lập mạch ảo có thể thất bại. Cách tiếp cận này tốt hơn phương pháp thay thế, vì cho phép nhiều người vào khi mạng bận rộn chỉ làm vấn đề tồi tệ hơn. Tương tự, trong hệ thống điện thoại, khi một công tắc bị quá tải, nó thực hành kiểm soát nhập viện bằng cách không phát ra tiếng quay số.

Bí quyết của phương pháp này là khi một mạch ảo mới sẽ dẫn đến tắc nghẽn. Nhiệm vụ này rất đơn giản trong mạng điện thoại vì băng thông cuộc gọi cố định (64 kb/g đối với âm thanh không nén ). Tuy nhiên, mạch ảo trong mạng máy tính có nhiều hình dạng và kích thước. Do đó, mạch này phải có đặc điểm lưu lượng nếu chúng ta muốn áp dụng kiểm soát nhập học.

Lưu lượng truy cập thường được mô tả bằng tốc độ và hình dạng của nó. Vấn đề làm thế nào để mô tả nó một cách đơn giản nhưng có ý nghĩa lại khó khăn bởi vì lưu lượng truy cập thường bùng nổ-tốc độ trung bình chỉ là một nửa câu chuyện. Ví dụ, lưu lượng thay đổi trong khi duyệt web khó xử lý hơn so với một bộ phim phát trực tuyến có cùng thông lượng dài hạn vì sự bùng nổ lưu lượng truy cập web có nhiều khả năng làm cong các bộ định tuyến trong mạng lưới. Một mô tả thường được sử dụng để nắm bắt hiệu ứng này là " bucket rò rỉ " hoặc " bucket token ". Một " bucket rò rỉ " có hai tham số ràng buộc tốc độ trung bình và kích thước bùng nổ tức thời của lưu lượng truy cập. Vì đây là hai cơ chế phổ biến để thực hiện việc định hình lưu lượng, chúng ta sẽ đề cập chi tiết hơn về những chủ đề này trong phần đó.

Với mô tả lưu lượng, mạng có thể quyết định chấp nhận mạch ảo mới hay không. Một khả năng là mạng sẽ dành đủ dung lượng dọc theo đường đi của mỗi mạch ảo để không xảy ra tắc nghẽn. Trong trường hợp này, mô tả lưu lượng là thỏa thuận dịch vụ mà mạng sẽ đảm bảo cho người dùng. Chúng tôi đã ngăn chặn tắc nghẽn nhưng chuyển sang chủ đề chất lượng dịch vụ hơi sớm; chúng tôi sẽ quay lại ngay.

Thậm chí không cần đảm bảo, mạng lưới vẫn có thể sử dụng mô tả lưu lượng truy cập để kiểm soát việc đăng ký. Nhiệm vụ là ước tính có bao nhiêu mạch sẽ phù hợp với dung lượng lưu lượng của mạng lưới mà không bị nghẽn. Giả sử rằng các mạch ảo có thể làm nghẽn lưu lượng ở tốc độ lên tới 10 Mbps tất cả đều đi qua cùng một liên kết vật lý 100 Mbps. Có bao nhiêu mạch nên được đăng ký? Rõ ràng, 10 mạch có thể được đăng ký mà không có nguy cơ bị nghẽn, nhưng điều này thật lãng phí trong trường hợp bình thường vì hiếm khi xảy ra việc tất cả 10 mạch đều đang truyền tải toàn bộ một lúc. Trong mạng lưới thực, các phép đo hành vi trong quá khứ có thể được sử dụng để ước tính số lượng mạch cần đăng ký, để đổi hiệu suất tốt hơn lấy rủi ro chấp nhận được.

Kiểm soát tuyển sinh có thể được kết hợp với định tuyến nhận biết giao thông bằng cách xem xét các tuyến đường xung quanh điểm nóng giao thông như một phần của quy trình thiết lập. Ví dụ, hãy xem xét mạng lưới của Hình 5-22 (a), trong đó hai tuyến đường bị tắc nghẽn, như đã chỉ ra.

![](images/dcc9590198d44229ef14817623098d4cc873052c82b12d41d0748641778540d7.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút A"] --> B["Nút B"]
A --> C["Nút C"]
A --> D["Nút D"]
A --> E["Nút E"]
A --> F["Nút F"]
A --> G["Nút G"]
A --> H["Nút H"]
B --> I["Nút I"]
B --> J["Nút J"]
B --> K["Nút K"]
B --> L["Nút L"]
B --> M["Nút M"]
B --> N["Nút N"]
B --> O["Nút O"]
B --> P["Nút P"]
C --> Q["Nút Q"]
C --> R["Nút R"]
C --> S["Nút S"]
C --> T["Nút T"]
C --> U["Nút U"]
C --> V["Nút V"]
C --> W["Nút W"]
C --> X["Nút X"]
D --> Y["Nút Y"]
D --> Z["Nút Z"]
D --> AA["Nút AA"]
D --> AB["Nút AB"]
D --> AC["Nút AC"]
E --> AD["Nút D"]
E --> AE["Nút E"]
E --> AF["Nút F"]
E --> AG["Nút G"]
E --> AH["Nút H"]
F --> AI["Nút I"]
F --> AJ["Nút J"]
F --> AK["Nút K"]
F --> AL["Nút L"]
F --> AM["Nút M"]
G --> AN["Nút N"]
G --> AO["Nút O"]
```
</details>

(a)

![](images/87102a2ea10f4e8292c50e361954e094d30ffb1c17a9a5c0dbe0bce2aa20357c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút A"] --> B["Nút B"]
A --> C["Nút C"]
A --> D["Nút D"]
A --> E["Nút E"]
A --> F["Nút F"]
A --> G["Nút G"]
A --> H["Nút H"]
A --> I["Nút I"]
A --> J["Nút J"]
A --> K["Nút K"]
A --> L["Nút L"]
A --> M["Nút M"]
A --> N["Nút N"]
A --> O["Nút O"]
A --> P["Nút P"]
A --> Q["Nút Q"]
A --> R["Nút R"]
A --> S["Nút S"]
A --> T["Nút T"]
A --> U["Nút U"]
A --> V["Nút V"]
A --> W["Nút W"]
A --> X["Nút X"]
A --> Y["Nút Y"]
A --> Z["Nút Z"]
A --> AA["Nút AA"]
A --> AB["Nút AB"]
A --> AC["Nút AC"]
A --> AD["Nút AD"]
A --> AE["Nút AE"]
A --> AF["Nút AF"]
A --> AG["Nút AG"]
A --> AH["Nút AH"]
```
</details>

(b)
Hình 5-22. (a) Một mạng bị tắc nghẽn. (b) Phần mạng không bị tắc nghẽn. Một mạch ảo từ A đến B cũng được hiển thị.

Giả sử máy chủ gắn với bộ định tuyến A muốn thiết lập kết nối với máy chủ gắn với bộ định tuyến B. Bình thường, kết nối này sẽ đi qua một trong các bộ định tuyến bị tắc nghẽn. Để tránh tình trạng này, chúng ta có thể vẽ lại mạng như trong Hình 5-22 (b), bỏ qua các bộ định tuyến bị tắc nghẽn và tất cả các đường dây của chúng. Đường gạch gạch cho thấy một lộ trình khả dĩ cho mạch ảo để tránh các bộ định tuyến bị tắc nghẽn. Shaikh et al. (1999) đưa ra một thiết

# Giảm tải

Khi không có phương pháp nào trên đây có thể làm cho sự tắc nghẽn biến mất, các bộ định tuyến có thể mang lại những tiếng pháo lớn: sự rơi vãi tải. Đây là một cách nói hoa mỹ rằng khi các bộ định tuyến bị ngập trong những gói dữ liệu mà chúng không thể xử lý được, chúng sẽ vứt bỏ chúng. Thuật ngữ này xuất phát từ thế giới phát điện, nơi nó đề cập đến việc các tiện ích cố tình phá hủy một số khu vực nhất định để cứu toàn bộ lưới điện khỏi sụp đổ vào những ngày hè nóng bức khi nhu cầu điện (cho điều hòa không khí) vượt quá cung cấp.

Câu hỏi chính cho bộ định tuyến chìm trong gói tin là cần thả gói tin nào. Lựa chọn ưu tiên có thể phụ thuộc vào kiểu ứng dụng dùng mạng. Đối với truyền tập tin, gói tin cũ có giá trị hơn gói mới. Điều này là vì thả gói tin 6 và giữ gói tin từ 7 đến 10, ví dụ, sẽ chỉ ép người nhận làm nhiều việc hơn để đệm dữ liệu mà nó chưa thể dùng. Ngược lại, đối với phương tiện thời gian thực, gói tin mới có giá trị hơn gói tin cũ. Điều này là vì gói tin trở nên vô ích nếu bị trễ và trễ thời gian phải phát cho người dùng.

Chính sách cũ (cũ tốt hơn mới) thường được gọi là rượu vang và chính sách mới (mới tốt hơn cũ) thường được gọi là sữa vì hầu hết mọi người thích sữa mới hơn sữa cũ và rượu cũ hơn rượu mới.

Để chuyển tải thông minh hơn đòi hỏi sự hợp tác từ những người gửi. Một ví dụ là các gói tin mang thông tin định tuyến. Những gói tin này quan trọng hơn các gói tin dữ liệu thông thường vì chúng thiết lập các tuyến; nếu chúng bị mất, mạng có thể mất kết nối. Một ví dụ khác là các thuật toán nén video, như MPEG, định kỳ truyền toàn bộ khung hình và sau đó gửi các khung hình tiếp theo như là sự khác biệt so với khung hình đầy đủ cuối cùng. Trong trường hợp này, thả một gói tin là một phần của sự khác biệt là thích hợp hơn để thả một gói tin là một phần của khung hình đầy đủ vì các gói tin trong tương lai phụ thuộc vào khung hình đầy đủ.

Để thực hiện chính sách loại bỏ thông minh, ứng dụng phải đánh dấu gói tin của chúng để cho mạng biết chúng quan trọng đến mức nào.Sau đó, khi các gói tin phải được loại bỏ, các bộ định tuyến có thể bỏ các gói tin từ lớp ít quan trọng nhất, sau đó là lớp quan trọng nhất tiếp theo, và cứ thế.

Tất nhiên, trừ khi có động cơ đáng kể để tránh đánh dấu mọi gói tin là QUAN TRỌNG-KHÔNG BAO GIỜ, KHÔNG BAO GIỜ, không ai sẽ làm điều đó. Thường thì kế toán và tiền bạc được sử dụng để ngăn cản việc đánh dấu phù phiếm. Ví dụ, mạng có thể cho phép người gửi truyền nhanh hơn dịch vụ họ mua nếu họ đánh dấu các gói tin thừa là ưu tiên thấp. Chiến lược này thực ra không phải là một ý tưởng tồi vì nó sử dụng hiệu quả hơn các nguồn lực nhàn rỗi, cho phép các máy chủ sử dụng chúng miễn là không ai khác quan tâm, nhưng không thiết lập quyền đối với chúng khi thời điểm khó khăn.

# Định hình giao thông

Trước khi mạng có thể đảm bảo hiệu suất, nó phải biết lưu lượng được đảm bảo là gì. Trong mạng điện thoại, đặc tính này rất đơn giản. Ví dụ, một cuộc gọi thoại (ở định dạng không nén) cần 64 kb/g và bao gồm một mẫu 8-bit trong mỗi 125 giây.

/$\mu$
/
sec. Tuy nhiên, lưu lượng trong mạng dữ liệu là bùng nổ. Nó thường đến với tốc độ không đồng nhất vì tốc độ lưu lượng thay đổi (ví dụ: hội nghị truyền hình với nén), người dùng tương tác với các ứng dụng (ví dụ: duyệt một trang web mới) và máy tính chuyển đổi giữa các tác vụ. Các bùng nổ lưu lượng khó xử lý hơn lưu lượng không đổi vì chúng có thể lấp đầy bộ đệm và làm mất gói tin.

Tạo hình lưu lượng là kỹ thuật điều chỉnh tốc độ trung bình và độ bùng nổ của dòng dữ liệu đi vào mạng lưới. Mục tiêu là cho phép ứng dụng truyền nhiều loại lưu lượng phù hợp với nhu cầu, bao gồm một số bùng nổ, nhưng có cách đơn giản và hữu ích để mô tả các mô hình lưu lượng có thể đến mạng lưới. Khi một dòng được thiết lập, người dùng và mạng lưới (khách hàng và nhà cung cấp) đồng ý về một mô hình lưu lượng nhất định (hình dạng) cho dòng đó. Khách hàng nói với nhà cung cấp: "Mô hình truyền tải

Đôi khi thoả thuận này được gọi là SLA (Thoả thuận cấp dịch vụ), đặc biệt là khi nó được thực hiện trên các luồng tổng hợp và thời gian dài, chẳng hạn như tất cả các

Lưu lượng truy cập cho một khách hàng nhất định. Miễn là khách hàng hoàn thành phần thỏa thuận và chỉ gửi các gói theo hợp đồng đã thỏa thuận, nhà cung cấp cam kết sẽ giao tất cả các gói kịp thời.

Tạo hình lưu lượng truy cập giúp giảm tắc nghẽn và do đó giúp mạng lưới thực hiện được lời hứa của mình. Tuy nhiên, để làm cho nó hoạt động, cũng có vấn đề về cách nhà cung cấp có thể biết liệu khách hàng có tuân thủ thoả thuận hay không và phải làm gì nếu khách hàng không tuân thủ. Các gói tin vượt quá quy định có thể bị mạng bỏ qua hoặc được đánh dấu là có mức độ ưu tiên thấp hơn. Giám sát lưu lượng truy cập được gọi là an ninh giao thông.

Định dạng và tính chính xác không quá quan trọng đối với các dịch vụ truyền tải ngang hàng và các dịch vụ truyền tải khác, những dịch vụ sẽ tiêu tốn mọi băng thông sẵn có, nhưng chúng rất quan trọng đối với dữ liệu thời gian thực, chẳng hạn như kết nối âm thanh và video, những dịch vụ có yêu cầu nghiêm ngặt về chất lượng dịch vụ. Chúng ta đã thấy một cách để hạn chế lượng dữ liệu mà một ứng dụng gửi đi: cửa sổ trượt, sử dụng một tham số để giới hạn lượng dữ liệu đang được truyền đi tại một thời điểm nhất định, gián tiếp giới hạn tốc độ. Giờ chúng ta sẽ xem xét một cách tổng quát hơn để mô tả lưu lượng, với thuật toán " bucket rò rỉ " và " bucket token ". Các công thức hơi khác nhau nhưng cho kết quả tương đương.

Hãy thử tưởng tượng một cái xô có một lỗ nhỏ ở đáy, như hình 5-23 (b ). Bất kể tốc độ nước chảy vào xô là bao nhiêu, dòng chảy ra sẽ không đổi, R, khi có nước trong xô và bằng 0 khi xô rỗng. Ngoài ra, khi xô đầy đến mức B, bất kỳ lượng nước nào chảy vào xô sẽ tràn ra hai bên và mất đi.

![](images/dce3af38e804560ddb40d093d0e26cae23a673244644cffe0169c1a7710cbda2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy chủ"] --> B["Gói"]
B --> C["Kiểm tra nhóm tại đây"]
C --> D["Mạng"]
```
</details>

(a)

![](images/5d82e1a5720e93848ffa7c83731800261722affbb23080d52c00ad8795efcf76.jpg)

<chi tiết>
<summary>text_image</summary>

Cho vào nước
B
Rate R
</details>

(b)

![](images/039a35004b2a59d700ae1cfd4bba913735501f3aff5103d51b202302408cf1bf.jpg)

<chi tiết>
<summary>text_image</summary>

Tỷ lệ
R
Lấy ra
nước/mã thông báo
B
</details>

(c)   
Hình 5-23. (a) Định dạng gói. (b) Một xô rò rỉ. (c) Một xô token.

Vùng chứa này có thể được dùng để định hình hay cảnh báo gói tin vào mạng, như trong Hình 5-23 (a ). Về mặt khái niệm, mỗi máy được kết nối với mạng bằng một giao diện chứa vùng chứa rò rỉ. Để gửi gói tin vào mạng, phải có khả năng đổ thêm nước vào vùng chứa. Nếu gói tin đến khi vùng chứa đầy, gói tin phải được xếp hàng cho đến khi đủ nước rò rỉ để giữ nó, hoặc bị loại bỏ. Vùng chứa có thể xảy ra ở máy chủ định hình lưu lượng cho mạng như là một phần của hệ điều hành. Vùng

Giao diện mạng mà là chính sách lưu lượng truy cập vào mạng.Kỹ thuật này được đề xuất bởi Turner (1986) và được gọi là thuật toán "leaky bucket".

Một công thức khác nhưng tương đương là tưởng tượng giao diện mạng như một cái xô đang được lấp đầy, như trong Hình 5-23 (c ). Vòi nước chạy ở tốc độ R và xô có dung lượng B, như trước đây. Bây giờ để gửi một gói, chúng ta phải có khả năng lấy nước, hay tiền ảo, như thường được gọi, ra khỏi xô (thay vì đổ nước vào xô ). Không quá một số lượng cố định tiền ảo, B, có thể tích lũy trong xô, và nếu xô trống, chúng ta phải đợi cho đến khi có thêm tiền ảo đến trước khi gửi một gói khác. Thuật toán này được gọi là thuật toán " xô tiền ảo ".

Các thùng thông báo rò rỉ hạn chế tốc độ dòng chảy dài hạn nhưng cho phép các chớp ngắn hạn đạt đến độ dài được điều chỉnh tối đa để truyền qua mà không bị thay đổi và không bị chậm trễ nhân tạo. Các chớp lớn sẽ được làm mịn bằng một khuôn mẫu lưu lượng các thùng rò rỉ để giảm tắc nghẽn trong mạng. Ví dụ, tưởng tượng rằng một máy tính có thể tạo ra dữ liệu với tốc độ lên đến 1000 Mbps (125 triệu byte/giây) và liên kết đầu tiên của mạng cũng chạy ở tốc độ này. Mô hình lưu lượng mà

![](images/ec6bda64899d1d3fba1df70dae306a561807a01c2b4710ea627edac3334f8080.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Tốc độ (Mbps) | Giá trị |
| :--- | :--- |
| 125 | 125 |
| 250 | 250 |
</details>

(a)

![](images/1ab7b0c97b6304286ad53f749a75ec06dd941461021e8084c8709ee247fab58a.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Điểm | Xô (KB) |
|-------|-------------|
| 1 | 16000 |
| 2 | 0 |
| 3 | 16000 |
| 4 | 16000 |
| 5 | 16000 |
| 6 | 16000 |
| 7 | 16000 |
| 8 | 16000 |
| 9 | 16000 |
| 10 | 16000 |
</details>

(d)

![](images/cfe9f18264356de468e1a2645d7edf40d7cf3de108b951e10a094ee6a2a709ed.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Danh mục | Giá trị |
| -------- | --------- |
| Với R | 25 MB/giây |
| B | 9600 KB |
</details>

(b)

![](images/9770d1d68d2c2c9c4125a0129c953c2a5c4c774765c6e4c2187d898d3aec5f52.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian | Giá trị |
|------|-------|
| Bắt đầu | 9600 |
| Giữa | Thấp |
| Kết thúc | Cao |
</details>

(e)

![](images/31a3c72fc499823972e74271bd46cdfe169e7c4c27ec66ee18b9976c68eb3ca7.jpg)

<chi tiết>
<summary>text_image</summary>

Với R = 25 MB/s, B = 0
Thời gian (msec) 1000
</details>

(c)

![](images/ba7cf06a5092d02a63f9cd118160f12e945ea2751f5258887da18a6c4cbbc6d8.jpg)

<chi tiết>
<summary>text_image</summary>

Xô luôn trống
0
Thời gian (msec) 1000
</details>

(f)   
Hình 5-24. (a) Lưu lượng từ máy chủ. Kết quả được định dạng bởi một vùng mã hóa có tốc độ 200 Mbps và dung lượng (b) 9600 KB và (c) 0 KB. Vùng mã hóa để định dạng với tốc độ 200 Mbps và dung lượng (d) 16,000 KB, (e) 9600 KB, và (f) 0 KB.

Bây giờ giả sử rằng các bộ định tuyến có thể nhận dữ liệu ở tốc độ cao nhất chỉ trong khoảng thời gian ngắn, cho đến khi bộ đệm của họ đầy lên. Kích thước bộ đệm là 9600 KB, nhỏ hơn so với

Băng thông bùng nổ. Với khoảng thời gian dài, các bộ định tuyến hoạt động tốt nhất với tốc độ không vượt quá 200 Mbps (ví dụ, bởi vì đây là tất cả băng thông được cung cấp cho khách hàng ). Hàm ý ở đây là nếu lưu lượng được gửi theo mô hình này, một số sẽ bị bỏ trong mạng vì nó không vừa với bộ đệm tại các bộ định tuyến.

Để tránh mất gói tin này, chúng ta có thể định hình lưu lượng truy cập tại máy chủ bằng một thùng token. Nếu chúng ta dùng một tỷ lệ,

/$R$
/
, 200 Mbps và dung lượng,

/$B$
/
, của 9600 KB, lưu lượng sẽ nằm trong phạm vi mà mạng có thể xử lý. Đầu ra của cái thùng mã thông báo này được hiển thị trong Hình 5-24 (b ). Máy chủ có thể gửi toàn bộ tốc độ ở 1000 Mbps trong một thời gian ngắn cho đến khi nó rút cạn hoàn toàn cái thùng. Sau đó nó phải giảm xuống còn 200 Mbps cho đến khi sự cố được gửi đi. Hiệu ứng là lan rộng sự cố theo thời gian vì nó quá lớn để xử lý tất cả cùng một lúc. Mức của cái thùng mã thông báo được hiển thị trong Hình 5-24 (e ). Nó bắt đầu đầy và bị cạn kiệt bởi sự cố ban đầu. Khi nó đạt đến 0, gói tin mới chỉ có thể được gửi với tốc độ mà bộ đệm đang lấp đầy; không thể có sự cố nào nữa cho đến khi cái thùng được phục hồi. Cái thùng lấp đầy khi không có lưu lượng được gửi đi và giữ nguyên khi lưu lượng được gửi với tốc độ lấp đầy.

Chúng ta cũng có thể định hình lưu lượng để giảm thiểu sự bùng nổ. Hình 5-24 (c) cho thấy đầu ra của một vùng mã hóa với R = 200 Mbps và dung lượng 0. Đây là trường hợp cực đoan trong đó lưu lượng truy cập đã được làm mịn hoàn toàn. Không có sự bùng nổ nào được cho phép, và lưu lượng truy cập vào mạng với tốc độ ổn định. Mức vùng tương ứng, được hiển thị trong Hình 5-24 (f), luôn trống rỗng. Lưu lượng truy cập đang được xếp hàng trên máy chủ để phát hành vào mạng và luôn có một gói tin chờ để được gửi đi khi nó được cho phép.

Cuối cùng, Hình 5-24 (d) minh họa mức độ xô cho một xô token với R = 200 Mbps và dung lượng B = 16,000 KB. Đây là xô token nhỏ nhất mà qua đó lưu lượng truyền đi không thay đổi. Nó có thể được sử dụng tại một bộ định tuyến trong mạng để kiểm soát lưu lượng mà máy chủ gửi đi. Tuy nhiên, nếu máy chủ gửi lưu lượng phù hợp với xô token mà nó đã thống nhất với mạng, lưu lượng sẽ phù hợp thông qua cùng một xô token chạy tại bộ định tuyến ở rìa mạng. Nếu máy chủ gửi với tốc độ nhanh hơn hoặc nhanh hơn, xô token sẽ hết nước. Nếu điều này xảy ra, một cảnh sát giao thông sẽ biết rằng lưu lượng truyền đi không như mô tả. Sau đó, nó sẽ bỏ qua các gói thừa hoặc giảm mức ưu tiên của chúng, tùy thuộc vào thiết kế của mạng. Trong ví dụ của chúng ta, xô chỉ trống trong chốc lát, vào cuối lần bùng phát đầu tiên, sau đó phục hồi đủ cho lần bùng phát tiếp theo.

Các xô thông báo và rò rỉ rất dễ thực hiện. Bây giờ chúng ta sẽ mô tả hoạt động của một xô thông báo. Mặc dù chúng ta đã mô tả nước chảy liên tục vào và ra khỏi xô, nhưng các thực hiện thực tế phải hoạt động với các số lượng riêng biệt. Một xô thông báo được thực hiện với một bộ đếm cho mức độ của xô. Bộ đếm được nâng cấp bởi

/$R/\Delta T$
/
đơn vị ở mỗi tích tắc đồng hồ

/$\Delta T$
/
giây. Điều này sẽ là 200 Kbit mỗi 1 msec trong ví dụ trên. Mỗi khi một đơn vị lưu lượng được gửi vào mạng, bộ đếm bị giảm, và lưu lượng có thể được gửi cho đến khi bộ đếm đạt đến 0.

Khi các gói tin có cùng kích cỡ, mức xô có thể được đếm trong gói tin (v. d. 200 Kbit là 20 gói tin có 1250 byte).

số lượng byte còn lại quá thấp để gửi một gói lớn, gói phải đợi đến dấu tích tiếp theo (hoặc thậm chí lâu hơn, nếu tỷ lệ lấp đầy nhỏ).

Tính toán độ dài của vụ nổ tối đa (cho đến khi xô rỗng) hơi khó khăn một chút. Nó dài hơn 9600 KB chia cho

/$125\mathrm{MB / sec}$
/
Bởi vì trong khi vụ nổ đang được phát ra, nhiều tín hiệu đến.

/$S$
/
giây, tốc độ đầu ra tối đa

/$M$
/
byte/giây, dung lượng nhóm mã thông báo

/$B$
/
byte và tốc độ đến của mã thông báo

/$R$
/
byte/giây, chúng ta có thể thấy rằng một burst đầu ra chứa tối đa của

/$B + RS$
/
byte. Chúng ta cũng biết rằng số lượng byte trong một vụ nổ tốc độ tối đa có độ dài

/$S$
/
giây là

/$MS$
/
. Do đó, chúng tôi có

$$B + R S = M S$$

Chúng ta có thể giải phương trình này để có được

/$S = B / (M - R)$
/
. Đối với các thông số của chúng tôi về

/$B = 9600$
/
KB,

/$M = 125$
/
MB/giây và

/$R = 25$
/
MB/giây, chúng ta có thời gian bùng nổ khoảng 94 msec.

Một vấn đề tiềm ẩn với thuật toán " bucket token " là nó giảm các vụ nổ lớn xuống mức tỷ lệ dài hạn R. Thường thì người ta muốn giảm tỷ lệ cao điểm, nhưng không giảm xuống mức tỷ lệ dài hạn (và cũng không tăng tỷ lệ dài hạn để cho phép nhiều lưu lượng truy cập vào mạng hơn ). Một cách để lưu lượng truy cập trôi chảy hơn là chèn một " bucket token " thứ hai sau " bucket token " đầu tiên. Tỷ lệ của " bucket token " thứ hai phải cao hơn nhiều so với " bucket " đầu tiên. Về cơ bản, " bucket token " đầu tiên mô tả lưu lượng truy cập, cố định tỷ lệ trung bình của nó nhưng cho phép một số vụ nổ. " bucket token " thứ hai sẽ giảm tỷ lệ cao điểm mà tại đó các vụ nổ được gửi vào mạng. Ví dụ: nếu tỷ lệ của " bucket token " thứ hai được đặt là 500 Mbps và dung lượng được đặt là 0, thì vụ nổ ban đầu sẽ vào mạng với tỷ lệ cao nhất là 500 Mbps, thấp hơn tỷ lệ 1000 Mbps trước đó.

Sử dụng tất cả các thùng này có thể hơi khó khăn. Khi các thùng hiệu bài được dùng để tạo hình lưu lượng tại máy chủ, các gói tin sẽ bị xếp hàng và trì hoãn cho đến khi thùng cho phép gửi. Khi các thùng hiệu bài được dùng để kiểm soát giao thông tại các bộ định tuyến trong mạng, thuật toán được mô phỏng để đảm bảo không có gói tin nào được gửi quá mức cho phép. Tuy nhiên, các công cụ này cung cấp cách tạo hình lưu lượng mạng thành các dạng dễ quản lý hơn, hỗ trợ đáp ứng yêu cầu chất lượng dịch vụ.

# Quản lý hàng đợi hoạt động

Trong Internet và nhiều mạng máy tính khác, người gửi điều chỉnh việc truyền tải để gửi càng nhiều lưu lượng truy cập càng tốt. Trong bối cảnh này, mạng sẽ hoạt động ngay trước khi bị nghẽn. Khi tình trạng tắc nghẽn sắp xảy ra, nó phải yêu cầu người gửi giảm tốc độ truyền tải và giảm tốc độ. Phản hồi này là bình thường chứ không phải là một tình huống ngoại lệ. Thuật ngữ tránh nghẽn đôi khi được sử dụng để so sánh điểm hoạt động này với điểm hoạt động mà mạng đã bị tắc nghẽn (quá mức).

Bây giờ chúng ta hãy xem xét một số phương pháp để hạn chế lưu lượng có thể được sử dụng trong cả mạng dữ liệuagram và mạng mạch ảo. Mỗi phương pháp phải giải quyết hai vấn đề. Đầu tiên, các bộ định tuyến phải xác định khi nào tắc nghẽn đang đến gần, và khi nào thì các bộ định tuyến phải xác định thời gian tắc nghẽn.

Để làm được điều này, mỗi bộ định tuyến phải liên tục theo dõi nguồn lực mà nó sử dụng. Có ba khả năng là sử dụng các liên kết đầu ra, đệm các gói tin xếp hàng bên trong bộ định tuyến và số lượng gói tin bị mất do không đủ khả năng đệm. Trong số các khả năng này, khả năng thứ hai là hữu ích nhất. Trung tâm sử dụng không trực tiếp chiếm tỷ lệ gián đoạn lưu lượng truy cập cao nhất-trung bình 50% có thể là thấp do lưu lượng truy cập thông suốt và quá cao do lưu lượng thay đổi. Số lượng gói tin bị mất đi quá muộn.

Độ trễ xếp hàng bên trong bộ định tuyến trực tiếp nắm bắt sự tắc nghẽn của gói tin. Nó nên thấp trong phần lớn thời gian, nhưng sẽ nhảy khi có sự bùng nổ lưu lượng tạo ra sự tồn đọng. Để duy trì một ước lượng tốt độ trễ xếp hàng, d, một mẫu độ dài hàng đợi tức thời, s, có thể được thực hiện định kỳ và d được cập nhật theo :

$$d _ {\mathrm{new}} = \alpha d _ {\mathrm{old}} + (1 - \alpha) s$$

trong đó hằng số

/$\alpha$
/
bộ định tuyến sẽ xác định tốc độ quên lịch sử gần đây của bộ định tuyến. Nó được gọi là EWMA (Exponentially Weighted Moving Average-Trung bình động có trọng số ). Nó làm mịn các dao động và tương đương với một bộ lọc thông qua thấp. Bất cứ khi nào d di chuyển trên một ngưỡng xác định trước, bộ định tuyến sẽ ghi chú sự bắt đầu của tắc nghẽn.

Vấn đề thứ hai là các bộ định tuyến phải phản hồi kịp thời cho những người gửi gây ra tắc nghẽn. Tắc nghẽn là điều xảy ra trong mạng lưới, nhưng để giải quyết tắc nghẽn, bộ định tuyến phải hành động thay mặt cho những người gửi đang sử dụng mạng. Để phản hồi, bộ định tuyến phải xác định được những người gửi thích hợp. Sau đó, bộ định tuyến phải cảnh báo họ cẩn thận, không gửi nhiều gói tin vào mạng lưới vốn đã bị tắc nghẽn. Các phương pháp khác nhau sử dụng các cơ chế phản hồi khác nhau, như chúng ta sẽ mô tả sau đây.

# Phát hiện sớm ngẫu nhiên

Xử lý tắc nghẽn khi nó bắt đầu đầu tiên là hiệu quả hơn so với để cho nó làm hỏng công việc và sau đó cố gắng để đối phó với nó. quan sát này dẫn đến một twist thú vị về giảm tải, đó là loại bỏ các gói trước khi tất cả các không gian đệm thực sự cạn kiệt.

Động lực cho ý tưởng này là hầu hết các máy chủ Internet chưa nhận được tín hiệu tắc nghẽn từ các bộ định tuyến dưới dạng một thông báo rõ ràng. Thay vào đó, dấu hiệu đáng tin cậy duy nhất của tắc nghẽn mà các máy chủ nhận được từ mạng là mất gói tin. Sau cùng, rất khó để xây dựng một bộ định tuyến mà không thả gói tin khi nó hoàn toàn quá tải. Các giao thức vận chuyển như TCP do đó được nối cứng để phản ứng với mất mát như tắc nghẽn, làm chậm nguồn để đáp ứng. Lý do đằng sau logic này là TCP được thiết kế cho mạng có dây và mạng có dây rất đáng tin cậy, vì vậy các gói tin bị mất chủ yếu là do chạy quá bộ đệm hơn là lỗi truyền dẫn. Các liên kết không dây phải phục hồi các lỗi truyền dẫn ở lớp liên kết (vì vậy chúng không được nhìn thấy ở lớp mạng) để hoạt động tốt với TCP.

Tình trạng này có thể được khai thác để giảm tắc nghẽn. Bằng cách để bộ định tuyến thả gói tin sớm, trước khi tình trạng trở nên vô vọng, có thời gian cho nguồn hành động trước khi quá trễ. Một thuật toán phổ biến để làm điều này được gọi là RED (Random Early Detection) ( Floyd và Jacobson, 1993 ). Để xác định khi nào bắt đầu loại bỏ, bộ định tuyến duy trì độ dài hàng đợi trung bình đang chạy. Khi độ dài hàng đợi trung bình trên một liên kết nào đó vượt quá ngưỡng, liên kết được cho là bị tắc và một phần nhỏ gói tin bị thả ngẫu nhiên. Chọn gói tin ngẫu nhiên làm cho những người gửi nhanh nhất sẽ thấy gói tin bị thả; đây là tùy chọn tốt nhất vì bộ định tuyến không thể nói nguồn nào gây ra nhiều rắc rối nhất trong mạng dữ liệuagram. Người gửi bị ảnh hưởng sẽ nhận ra sự mất mát khi không có sự xác nhận, và rồi giao thức truyền tải sẽ chậm lại. Gói tin bị mất do đó đang gửi cùng một thông điệp như gói tin thông báo, nhưng ngầm, không có bộ định tuyến gửi tín hiệu rõ ràng nào.

Bộ định tuyến RED cải thiện hiệu suất so với bộ định tuyến chỉ thả gói tin khi bộ đệm của chúng đầy, mặc dù chúng cần điều chỉnh để hoạt động tốt. Lấy thí dụ, số gói tin lý tưởng cần thả phụ thuộc vào số người gửi cần thông báo tắc nghẽn. Tuy nhiên, thông báo rõ ràng là tùy chọn tốt hơn nếu có sẵn. Nó hoạt động chính xác cùng cách, nhưng cung cấp tín hiệu tắc nghẽn rõ ràng hơn là mất mát; RED được dùng khi máy không thể nhận tín hiệu rõ ràng.

# Gói sặc

Cách trực tiếp nhất để thông báo cho người gửi về sự tắc nghẽn là thông báo nó một cách trực tiếp. Theo cách này, bộ định tuyến chọn gói tin bị tắc và gởi gói tin bị tắc về máy nguồn, cho nó đích đến được tìm trong gói tin. Gói tin gốc có thể được gắn thẻ (bít header được bật) để nó sẽ không tạo gói tin bị tắc nào nữa trên đường dẫn, và sau đó chuyển tiếp theo cách thông thường. Để tránh tăng tải trên mạng trong thời gian bị tắc nghẽn, bộ định tuyến có thể chỉ gởi gói tin bị tắc với tốc độ thấp.

Khi máy nguồn nhận gói tin bị kẹt, cần giảm lưu lượng gửi đến đích đã ghi rõ, v. d. 50 %. Trong mạng lưới dữ liệuagram, chọn gói tin ngẫu nhiên khi có tắc nghẽn có thể làm cho gói tin bị kẹt được gửi đến bộ gửi nhanh, vì chúng sẽ có nhiều gói tin nhất trong hàng đợi. Phản hồi được tạo bởi giao thức này có thể ngăn chặn tắc nghẽn, nhưng không làm tắc bất kỳ người gửi nào, trừ khi nó gây ra sự cố. Cũng vì lý do đó, nhiều gói tin bị kẹt sẽ được gửi đến một máy và đích đã cho. Máy nên bỏ qua những tắc nghẽn thêm này trong khoảng thời gian cố định, cho đến khi việc giảm lưu lượng có tác dụng. Sau khoảng thời gian đó, các gói tin bị kẹt thêm nữa cho thấy mạng vẫn còn bị tắc nghẽn.

Gói tin bị kẹt được sử dụng trong Internet thời kỳ đầu là tin nhắn NGUỒN QUENCH (Postel, 1981 ). Tuy nhiên, nó không bao giờ được biết đến, một phần vì hoàn cảnh tạo ra nó và hiệu ứng của nó không được chỉ rõ. Internet hiện đại sử dụng một thiết kế thông báo khác mà chúng ta sẽ mô tả tiếp theo.

# Thông báo tắc nghẽn rõ ràng

Thay vì tạo ra các gói tin bổ sung để cảnh báo tắc nghẽn, một bộ định tuyến có thể gắn thẻ cho bất kỳ gói tin nào nó chuyển tiếp (bằng cách đặt một bit trong tiêu đề của gói tin) để báo hiệu rằng nó đang bị tắc nghẽn.Khi mạng truyền gói tin, đích có thể lưu ý rằng có tắc nghẽn và thông báo cho người gửi khi nó gửi gói tin trả lời.Người gửi sau đó có thể điều chỉnh tốc độ truyền như trước.

Thiết kế này được gọi là ECN (Explicit Congestion Notification-Thông báo tắc nghẽn) và được sử dụng trên Internet (Ramakrishnan et al., 2001). 2 bit trong tiêu đề gói tin IP được dùng để ghi lại liệu gói tin có bị tắc nghẽn hay không. Gói tin không được đánh dấu khi được gửi đi, như hình 5-25. Nếu bất kỳ bộ định tuyến nào mà nó đi qua bị tắc nghẽn, bộ định tuyến đó sẽ đánh dấu gói tin bị tắc nghẽn khi nó được chuyển tiếp. Bộ đích sẽ lặp lại bất kỳ dấu hiệu nào nhận được cho người gửi như tín hiệu tắc nghẽn rõ ràng trong gói tin trả lời tiếp theo. Điều này được thể hiện bằng một đường gạch gạch trong hình để chỉ ra rằng nó xảy ra ở trên mức IP (ví dụ như trong TCP).

![](images/69f4dc6a3175f221dae432b86c7a1d19aea4a5973e08ecb7b9cd9d85e8775aac.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Máy chủ"] --> B["Gói"]
B --> C["Tín hiệu tắc nghẽn"]
C --> D["Bộ định tuyến bị tắc nghẽn"]
D --> E["Gói được đánh dấu"]
E --> F["Máy chủ"]
```
</details>

Hình 5-25. Thông báo tắc nghẽn rõ ràng

# Áp suất ngược từng bước

Ở tốc độ cao hay khoảng cách xa, nhiều gói tin mới có thể được truyền sau khi bị nghẽn do sự chậm trễ trước khi tín hiệu có hiệu lực. Ví dụ, hãy xem xét một máy chủ ở San Francisco (đường truyền A trong Hình 5-26) đang gửi lưu lượng đến một máy chủ ở New York (đường truyền D trong Hình 5-26) với tốc độ OC-3 155 Mbps. Nếu máy chủ ở New York bắt đầu hết bộ đệm, sẽ mất khoảng 40 msec để gói tin bị nghẽn quay trở lại San Francisco để yêu cầu nó giảm tốc. Một chỉ dẫn ECN sẽ mất nhiều thời gian hơn nữa vì nó được truyền qua điểm đến. Truyền gói tin bị nghẽn được minh họa bằng bước thứ 2, thứ 3, và thứ 4 trong Hình 5-26 (a ). Trong 40 msec đó, 6.2 megabits khác sẽ được gửi đi. Ngay cả khi máy chủ ở San Francisco tắt hoàn toàn ngay lập tức, 6.2 megabits trong đường ống sẽ tiếp tục tràn vào và phải được xử lý. Chỉ trong biểu đồ thứ 7 trong Hình 5-26 (a) bộ định tuyến New York mới nhận ra dòng chảy chậm hơn.

Một cách tiếp cận khác là để gói tin nghẹn có hiệu lực tại mỗi hop nó đi qua, như được hiển thị trong chuỗi của Fig. 5-26 (b).

/$F$
/
,

/$F$
/
được yêu cầu để giảm lưu lượng xuống

/$D$
/
. Làm như vậy sẽ yêu cầu

/$F$
/
để dành nhiều bộ đệm cho kết nối, kể từ khi nguồn vẫn còn gửi đi khi đầy đủ blast, nhưng nó cung cấp cho

/$D$
/
Trong bước tiếp theo, gói thuốc sẽ đạt đến mức " 100% ".

/$E$
/
, cho biết

/$E$
/
để giảm lưu lượng xuống

/$F$
/
. Hoạt động này đặt ra yêu cầu lớn hơn

/$E$
/
's bộ đệm nhưng cung cấp

/$F$
/
giảm đau ngay lập tức. Cuối cùng, gói sặc đến

/$A$
/
và dòng chảy thực sự chậm lại.

Hiệu quả thực sự của phương pháp nhảy từng bước này là giảm tắc nghẽn nhanh chóng, với cái giá là sử dụng nhiều bộ đệm hơn ngược dòng. Bằng cách này, tắc nghẽn có thể được cắt bỏ ngay từ đầu mà không làm mất bất kỳ gói nào. Ý tưởng này được Mishra và những người khác thảo luận chi tiết (1996).

# 5.4 CHẤT LƯỢNG DỊCH VỤ VÀ QOE ỨNG DỤNG

Các kỹ thuật chúng ta đã xem xét ở phần trước được thiết kế để giảm tắc nghẽn và cải thiện hiệu suất mạng. Tuy nhiên, có những ứng dụng (và khách hàng) đòi hỏi mạng phải đảm bảo hiệu suất mạnh hơn "điều tốt nhất có thể thực hiện trong tình huống này ", đôi khi được gọi là nỗ lực tốt nhất. Tuy nhiên, nhiều ứng dụng thường yêu cầu thông lượng tối thiểu để hoạt động và cũng không hoạt động tốt khi độ trễ vượt quá ngưỡng nào đó. Trong phần này, chúng ta sẽ tiếp tục nghiên cứu hiệu suất mạng, tập trung sắc bén hơn vào cách cung cấp chất lượng dịch vụ đáp ứng nhu cầu ứng dụng. Đây là lĩnh vực Internet đang được nâng cấp lâu dài. Gần đây, người ta cũng tăng cường tập trung vào Trải nghiệm chất lượng người dùng (QoE ), nhận ra rằng trải nghiệm người dùng mới là quan trọng, và các ứng dụng khác nhau có yêu cầu và ngưỡng rất khác nhau, xét về hiệu suất mạng. Ngày càng có nhiều lĩnh vực tập trung vào việc đánh giá QoE người dùng, với khả năng chỉ quan sát lưu lượng mạng được mã hóa.

# 5.4.1 Yêu cầu QoS của ứng dụng

Một luồng gói tin từ nguồn đến đích được gọi là dòng chảy (Clark, 1988 ). Một dòng chảy có thể là tất cả các gói tin của một kết nối trong mạng định hướng kết nối, hoặc tất cả các gói tin được gửi từ một tiến trình này đến một tiến trình khác trong mạng không kết nối. Nhu cầu của mỗi dòng chảy có thể được đặc trưng bởi bốn tham số chính: băng thông, độ trễ, jitter, và mất. Cùng nhau, chúng xác định QoS (Chất lượng dịch vụ) mà dòng chảy yêu cầu.

Một số ứng dụng phổ biến và tính bền của các yêu cầu mạng của chúng được liệt kê trong Hình 5-27. Lưu ý rằng các yêu cầu mạng ít đòi hỏi hơn các yêu cầu ứng dụng trong những trường hợp mà ứng dụng có thể cải thiện trên các yêu cầu mạng.

![](images/aa07e9b67adfcf4039b66231747c4596a956938870660b6c2ad8e5a5cc350ec5.jpg)  
Hình 5-26. (a) Gói tin bị kẹt chỉ ảnh hưởng đến nguồn. (b) Gói tin bị kẹt ảnh hưởng đến mỗi hop nó đi qua.

đặc biệt, các mạng không cần phải không mất gì để truyền tập tin đáng tin cậy, và chúng không cần phải gửi các gói tin với độ trễ giống hệt nhau để phát âm thanh và hình ảnh. Một số tổn thất có thể được sửa chữa bằng cách truyền lại, và một số jitter có thể được làm mịn bằng cách đệm các gói tin tại đầu thu. Tuy nhiên, không có ứng dụng nào có thể làm gì để khắc phục tình trạng nếu mạng cung cấp quá ít băng thông hoặc quá nhiều trễ.

<table><tr><td>Application</td><td>Bandwidth</td><td>Delay</td><td>Jitter</td><td>Loss</td></tr><tr><td>Email</td><td>Low</td><td>Low</td><td>Low</td><td>Medium</td></tr><tr><td>File sharing</td><td>High</td><td>Low</td><td>Low</td><td>Medium</td></tr><tr><td>Web access</td><td>Medium</td><td>Medium</td><td>Low</td><td>Medium</td></tr><tr><td>Remote login</td><td>Low</td><td>Medium</td><td>Medium</td><td>Medium</td></tr><tr><td>Audio on demand</td><td>Low</td><td>Low</td><td>High</td><td>Low</td></tr><tr><td>Video on demand</td><td>High</td><td>Low</td><td>High</td><td>Low</td></tr><tr><td>Telephony</td><td>Low</td><td>High</td><td>High</td><td>Low</td></tr><tr><td>Videoconferencing</td><td>High</td><td>High</td><td>High</td><td>Low</td></tr></table>

Hình 5-27. Yêu cầu nghiêm ngặt về chất lượng dịch vụ của ứng dụng.

Các ứng dụng khác nhau về nhu cầu băng thông của chúng, với email, âm thanh ở tất cả các dạng và đăng nhập từ xa không cần nhiều, nhưng chia sẻ tệp và video ở tất cả các dạng cần rất nhiều.

Thú vị hơn là yêu cầu về trễ. Các ứng dụng truyền tập tin, bao gồm thư điện tử và video, không nhạy về trễ. Nếu mọi gói tin bị trễ đồng loạt vài giây, thì không có hại gì. Các ứng dụng tương tác, như lướt Web và đăng nhập từ xa, nhạy về trễ hơn. Các ứng dụng thời gian thực, như điện thoại và hội nghị truyền hình, có yêu cầu trễ nghiêm ngặt. Nếu mọi từ trong cuộc gọi điện thoại bị trễ quá lâu, người dùng sẽ thấy kết nối không thể chấp nhận được. Mặt khác, phát tập tin âm thanh hoặc video từ máy chủ không cần trễ thấp.

Biến thể (tức là độ lệch chuẩn) trong thời gian trễ hay thời gian đến gói tin được gọi là jitter. Ba ứng dụng đầu tiên trong Hình 5-27 không nhạy với gói tin đến với khoảng thời gian bất thường giữa chúng. Đăng nhập từ xa hơi nhạy với điều đó, vì các cập nhật trên màn hình sẽ xuất hiện trong chớp nhỏ nếu kết nối bị jitter nhiều. Video và đặc biệt là âm thanh cực kỳ nhạy với jitter. Nếu người dùng đang xem video qua mạng và các khung hình đều bị trễ chính xác 2.000 giây, không có hại gì

Bốn ứng dụng đầu tiên có yêu cầu nghiêm ngặt về tổn thất hơn âm thanh và video vì tất cả các bit phải được phân phối chính xác.Mục tiêu này thường đạt được với việc truyền lại các gói tin bị mất trong mạng bởi lớp vận chuyển.Đây là công việc lãng phí; nó sẽ tốt hơn nếu mạng từ chối các gói tin

nó có khả năng bị mất ngay từ đầu.Các ứng dụng âm thanh và video có thể chịu đựng một số gói tin bị mất mà không truyền lại vì mọi người không nhận thấy các khoảng dừng ngắn hoặc các khung hình bị bỏ qua thường xuyên.

Để phù hợp với nhiều ứng dụng, các mạng có thể hỗ trợ các loại QoS khác nhau.Một ví dụ có ảnh hưởng đến từ các mạng ATM, từng là một phần của tầm nhìn lớn cho mạng nhưng từ đó đã trở thành một công nghệ thích hợp.Chúng hỗ trợ:

1. Tốc độ bit không đổi (ví dụ: điện thoại).   
2. Tốc độ bit thay đổi theo thời gian thực (ví dụ: hội nghị truyền hình nén).   
3. Bit rate biến đổi không thời gian thực (ví dụ: xem phim theo yêu cầu).
4. Tốc độ bit khả dụng (ví dụ: truyền tệp).

Những loại này cũng hữu ích cho mục đích khác và mạng khác. Tốc độ bit không đổi là một nỗ lực để mô phỏng một dây bằng cách cung cấp một băng thông và một độ trễ không đổi. Tốc độ bit biến đổi xảy ra khi video được nén, với một số khung nén nhiều hơn những cái khác. Gửi một khung có nhiều chi tiết trong đó có thể yêu cầu gửi nhiều bit, trong khi một bức tranh tường trắng có thể nén rất tốt. Phim theo yêu cầu không thực sự thời gian thực vì một vài giây video có thể dễ dàng được đệm tại đầu thu trước khi bắt đầu phát, vì vậy jitter trên mạng chỉ làm cho số lượng video được lưu trữ nhưng không được phát thay đổi. Bitrate sẵn có là cho các ứng dụng như thư điện tử không nhạy với độ trễ hoặc jitter và sẽ lấy băng thông mà họ có thể nhận được.

# 5.4.2 Cung cấp quá mức

Một giải pháp đơn giản để cung cấp dịch vụ chất lượng tốt là xây dựng một mạng lưới có đủ dung lượng cho bất kỳ lưu lượng nào. Giải pháp này có tên gọi là cung cấp quá mức. Kết quả là mạng lưới sẽ mang lại lưu lượng ứng dụng mà không bị mất đáng kể, và giả sử có một sơ đồ định tuyến tốt, sẽ cung cấp các gói tin với độ trễ thấp. Hiệu suất không tốt hơn thế này. Ở một mức độ nào đó, hệ thống điện thoại được cung cấp quá mức bởi vì rất hiếm khi nhấc điện thoại lên và không nhận được tín hiệu quay số ngay lập tức. Đơn giản là có quá nhiều dung lượng sẵn có đến nỗi hầu như nhu cầu của khách hàng luôn được đáp ứng.

Vấn đề với giải pháp này là nó đắt đỏ. Về cơ bản, nó giải quyết vấn đề bằng cách ném tiền vào nó. Cơ chế chất lượng dịch vụ cho phép mạng lưới với ít năng lực đáp ứng yêu cầu ứng dụng với chi phí thấp hơn. Hơn nữa, việc cung cấp quá mức dựa trên lưu lượng giao thông dự kiến. Tất cả sẽ không còn cơ hội nếu lưu lượng giao thông thay đổi quá nhiều. Với cơ chế chất lượng dịch vụ, mạng lưới có thể tôn trọng những đảm bảo về hiệu suất mà nó tạo ra ngay cả khi lưu lượng giao thông tăng vọt, với cái giá phải trả là từ chối một số yêu cầu.

Bốn vấn đề phải được giải quyết để đảm bảo chất lượng dịch vụ:

1. Những ứng dụng nào cần từ mạng.   
2. Điều tiết lưu lượng truy nhập mạng.
3. Cách thức dự trữ nguồn lực tại các tuyến để đảm bảo thực hiện.
4. Liệu mạng có thể chấp nhận lưu lượng truy cập nhiều hơn một cách an toàn hay không.

Không một kỹ thuật đơn lẻ nào giải quyết hiệu quả tất cả những vấn đề này. Thay vào đó, nhiều kỹ thuật khác nhau đã được phát triển để sử dụng ở tầng mạng (và vận chuyển ). Các giải pháp chất lượng dịch vụ thực tế kết hợp nhiều kỹ thuật. Để đạt được mục tiêu này, chúng tôi sẽ mô tả hai phiên bản chất lượng dịch vụ cho Internet gọi là Dịch vụ tích hợp và Dịch vụ phân biệt.

# 5.4.3 Lập kế hoạch gói

Có thể điều chỉnh hình dạng của lưu lượng được cung cấp là một khởi đầu tốt. Tuy nhiên, để đảm bảo hiệu suất, chúng ta phải dành đủ nguồn lực dọc theo tuyến đường mà các gói tin đi qua mạng. Để làm điều này, chúng ta giả định rằng các gói tin của dòng chảy đi theo cùng một tuyến đường. Việc phun chúng lên các bộ định tuyến một cách ngẫu nhiên sẽ khó đảm bảo bất cứ điều gì. Kết quả là, một thứ gì đó tương tự như mạch ảo phải được thiết lập từ nguồn đến đích, và tất cả các gói tin thuộc về dòng chảy phải đi theo tuyến đường này.

Các thuật toán phân bổ tài nguyên bộ định tuyến giữa các gói của một luồng và giữa các luồng cạnh tranh được gọi là thuật toán lập lịch gói.Ba loại tài nguyên khác nhau có khả năng được dành riêng cho các luồng khác nhau:

1. Băng thông.   
2. Không gian đệm.   
3. Chu kỳ CPU.

Thứ nhất, băng thông, là rõ ràng nhất. Nếu một luồng cần 1Mbps và dòng đi có dung lượng 2Mbps, cố điều khiển ba luồng qua dòng đó sẽ không hoạt động. Vì thế, dự trữ băng thông có nghĩa là không ghi đè lên dòng ra.

Tài nguyên thứ hai thường thiếu là vùng đệm. Khi gói tin đến, nó được đệm bên trong bộ định tuyến cho đến khi nó có thể được truyền đi trên đường dẫn đã chọn. Mục đích của vùng đệm là hấp thụ các luồng nhỏ khi luồng cạnh tranh với nhau. Nếu không có vùng đệm sẵn sàng, gói tin phải bị loại bỏ vì không có chỗ để cất nó. Để dịch vụ có chất lượng tốt, một số vùng đệm có thể được dành riêng cho luồng riêng, để luồng không phải cạnh tranh để có vùng đệm với luồng khác. Khi luồng cần vùng đệm, luôn luôn có sẵn một vùng đệm.

Cuối cùng, chu kỳ CPU cũng có thể là một nguồn khan hiếm. Cần thời gian CPU bộ định tuyến để xử lý một gói tin, nên bộ định tuyến chỉ có thể xử lý một số gói tin nhất định mỗi giây. Mặc dù bộ định tuyến hiện đại có thể xử lý hầu hết các gói tin một cách nhanh chóng, một số gói tin cần xử lý CPU lớn hơn, như gói tin ICMP mà chúng ta sẽ mô tả trong Mục 5.7.4. Cần đảm bảo rằng CPU không quá tải để xử lý kịp thời các gói tin này.

# Lập kế hoạch nhập trước xuất trước (FIFO)

Các thuật toán định thời gói phân bổ băng thông và các tài nguyên bộ định tuyến khác bằng cách xác định gói nào được đệm sẽ gửi trên dòng đầu ra kế tiếp. Chúng tôi đã mô tả bộ lập lịch đơn giản nhất khi giải thích cách hoạt động của bộ định tuyến. Mỗi bộ định tuyến đệm các gói trong hàng đợi cho mỗi dòng đầu ra cho đến khi chúng có thể được gửi đi, và chúng được gửi theo cùng thứ tự đến. Thuật toán này được gọi là FIFO (Ngọt trước-Xuất trước), hay tương đương với FCFS (Ngọt

Bộ định tuyến FIFO thường thả gói tin mới đến khi hàng đợi đầy. Vì gói tin mới đến sẽ được đặt ở cuối hàng đợi, hành vi này được gọi là thả đuôi. Nó có tính trực quan, và bạn có thể tự hỏi có lựa chọn nào khác. Thật ra, thuật toán RED mà chúng ta đã mô tả trong Mục 5.3.2 đã chọn một gói tin mới đến để thả ngẫu nhiên khi độ dài hàng đợi trung bình lớn. Các thuật toán lập lịch khác mà chúng ta sẽ mô tả cũng tạo cơ hội khác để quyết định gói tin nào nên thả khi bộ đệm đầy.

# Xếp hàng công bằng

Lập lịch FIFO rất đơn giản, nhưng không phù hợp để cung cấp chất lượng dịch vụ tốt vì khi có nhiều luồng, một luồng có thể dễ dàng ảnh hưởng đến hiệu suất của các luồng khác. Nếu luồng đầu tiên hung hăng và gửi nhiều gói tin, chúng sẽ bị xếp hàng. Xử lý các gói tin theo thứ tự đến có nghĩa là người gửi hung hăng có thể chiếm hầu hết dung lượng của các bộ định tuyến mà gói tin của nó đi qua, làm cạn kiệt các luồng khác và giảm chất lượng dịch vụ. Thêm vào đó, các gói tin của các luồng khác có thể bị trì hoãn vì chúng phải ngồi trong hàng đợi đằng sau nhiều gói tin từ người gửi hung hăng.

Nhiều thuật toán lập lịch gói tin đã được phát minh để cung cấp sự cách ly mạnh hơn giữa các luồng và ngăn cản các nỗ lực can thiệp (Bhatti và Crowcroft, 2000 ). Một trong những thuật toán đầu tiên là thuật toán xếp hàng công bằng do Nagle (1987) phát minh. Bản chất của thuật toán này là các bộ định tuyến có hàng đợi riêng, mỗi hàng đợi cho một dòng đầu ra nhất định. Khi dòng trở nên nhàn rỗi, bộ định tuyến quét vòng quanh hàng đợi, như trong Hình 5-28. Sau đó nó

![](images/5c13174a2d5f2b0651f5e89d1d4322d1f89886bf3a85e915ae61a51b3b887b5c.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Hàng đợi đầu vào"] --> B["Dịch vụ quay vòng"]
B --> C["Dòng đầu ra"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
```
</details>

Hình 5-28. Xếp hàng công bằng theo vòng tròn.

Mặc dù mới bắt đầu, thuật toán có một lỗi: nó cho phép các máy chủ sử dụng gói lớn băng thông nhiều hơn so với các máy chủ sử dụng gói nhỏ. Demers et al. (1990) đề xuất một cải tiến trong đó vòng tròn được thực hiện theo cách như mô phỏng vòng tròn byte-byte, thay vì vòng tròn gói-gói. Mẹo là tính thời gian ảo là số vòng mà mỗi gói sẽ hoàn thành việc gửi. Mỗi vòng rút một byte từ tất cả các hàng có dữ liệu để gửi. Các gói sau đó được sắp xếp theo thứ tự thời gian hoàn thành của chúng và gửi theo thứ tự đó.

Thuật toán này và một ví dụ về thời gian kết thúc gói tin đến trong ba luồng được minh hoạ trong Hình 5-29. Nếu gói tin có chiều dài L, vòng mà nó sẽ kết thúc đơn giản là vòng L sau thời gian bắt đầu. Thời gian bắt đầu hoặc là thời gian kết thúc của gói tin trước, hoặc là thời gian đến của gói tin, nếu hàng đợi rỗng khi nó đến.

![](images/05c6d55bdbdce688d2d79ceb24f4b6de6c98a09495752f105308e77b72f9dafe.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Đến muộn"] --> B["F"]
B --> C["A"]
D["H"] --> E["D"]
E --> F["B"]
G["G"] --> H["E"]
H --> I["C"]
J["Đến sau D nhưng đi trước"] --> K["F"]
K --> L["A"]
M["Hàng đợi đầu vào"] --> N["2X"]
N --> O["Xếp hàng công bằng"]
O --> P["Trọng lượng là 2"]
```
</details>

(a)

<table><tr><td>Packet</td><td>Arrival time</td><td>Length</td><td>Finish time</td><td>Output order</td></tr><tr><td>A</td><td>0</td><td>8</td><td>8</td><td>1</td></tr><tr><td>B</td><td>5</td><td>6</td><td>11</td><td>3</td></tr><tr><td>C</td><td>5</td><td>10</td><td>10</td><td>2</td></tr><tr><td>D</td><td>8</td><td>9</td><td>20</td><td>7</td></tr><tr><td>E</td><td>8</td><td>8</td><td>14</td><td>4</td></tr><tr><td>F</td><td>10</td><td>6</td><td>16</td><td>5</td></tr><tr><td>G</td><td>11</td><td>10</td><td>19</td><td>6</td></tr><tr><td>H</td><td>20</td><td>8</td><td>28</td><td>8</td></tr></table>

(b)   
Hình 5-29. (a) Hội chợ có trọng số xếp hàng. (b) Thời gian hoàn thành cho các gói.

Từ bảng 5-29 (b) và chỉ nhìn vào hai gói đầu tiên trong hai hàng đầu, các gói đến theo thứ tự A, B, D và F. Gói A đến ở vòng 0 và dài 8 byte, nên thời gian kết thúc gói là vòng 8. Tương tự, thời gian kết thúc gói B là 11. Gói D đến trong khi B đang được gửi đi. Thời gian kết thúc gói là 9 byte-vòng sau khi B kết thúc, tức là 20. Tương tự, thời gian kết thúc gói F là 16. Nếu không có gói mới đến, thứ

việc truyền gói tin đó chưa được khởi chạy. Việc xếp hàng hợp lệ không ngăn chặn trước các gói tin đang được truyền. Vì các gói tin được gửi toàn bộ, xếp hàng hợp lệ chỉ là xấp xỉ sơ đồ byte-byte lý tưởng. Nhưng nó là một xấp xỉ rất tốt, luôn luôn ở trong một lần truyền gói tin của sơ đồ lý tưởng.

# Xếp hàng công bằng có trọng số

Một nhược điểm của thuật toán này trong thực tế là nó cho tất cả các máy chủ cùng một mức ưu tiên. Trong nhiều tình huống, mong muốn là cho máy chủ video nhiều băng thông hơn, ví dụ, máy chủ tập tin. Điều này có thể dễ dàng bằng cách cho máy chủ video hai hoặc nhiều byte mỗi vòng. Thuật toán đã được sửa đổi này được gọi là WFQ (Weighted Fair Queueing).

$$F _ {i} = \max (A _ {i}, F _ {i - 1}) + L _ {i} / W$$

ở đâu

/$A_{i}$
/
là thời gian đến,

/$F_{i}$
/
là thời điểm kết thúc, và

/$L_{i}$
/
là độ dài của gói tin

/$i$
/
Hàng cuối cùng của Hình 5-29 (a) có trọng lượng là 2, do đó gói hàng sẽ được gửi nhanh hơn như bạn có thể thấy trong thời gian hoàn thành được đưa ra trong Hình 5-29 (b).

Một xem xét thực tế khác là độ phức tạp thực hiện. WFQ yêu cầu các gói được chèn vào thời gian hoàn thành của chúng vào hàng đợi đã sắp xếp. Với N dòng, điều này tốt nhất là một

/$O(\log N)$
/
thao tác trên mỗi gói tin, điều này rất khó đạt được đối với nhiều luồng trong bộ định tuyến tốc độ cao. Shreedhar và Varghese (1995) mô tả một phép tính gần đúng gọi là vòng tròn thâm hụt có thể được thực hiện rất hiệu quả, chỉ với

/$O(1)$
/
thao tác trên mỗi gói tin. WFQ được sử dụng rộng rãi với xấp xỉ này.

Cũng tồn tại các loại thuật toán lập lịch khác. Một ví dụ đơn giản là lập lịch ưu tiên, trong đó mỗi gói tin được đánh dấu ưu tiên. Gói tin ưu tiên cao luôn luôn được gửi trước bất cứ gói tin ưu tiên thấp nào được đệm. Trong một ưu tiên, các gói tin được gửi theo thứ tự FIFO. Tuy nhiên, lập lịch ưu tiên có một bất lợi là một loạt gói tin ưu tiên cao có thể làm đói các gói tin ưu tiên thấp, mà có thể phải đợi vô thời hạn. WFQ thường cung cấp một sự thay thế tốt hơn. Bằng cách cho hàng đợi ưu tiên cao một trọng lượng lớn, chẳng hạn 3, các gói tin ưu tiên cao thường sẽ đi qua một dòng ngắn (vì tương đối ít gói tin nên ưu tiên cao ), nhưng một phần nhỏ các gói tin ưu tiên thấp sẽ tiếp tục được gửi ngay cả khi có lưu lượng ưu tiên cao. Một hệ thống ưu tiên cao và ưu tiên thấp về cơ bản là một hệ thống WFQ hai thùng trong đó ưu tiên cao có trọng lượng vô hạn.

Một ví dụ cuối cùng của bộ lập lịch, các gói tin có thể mang dấu thời gian và được gửi theo thứ tự dấu thời gian. Clark và cộng sự (1992) mô tả một thiết kế trong đó dấu thời gian ghi lại khoảng cách gói tin bị chậm hoặc chậm so với lịch trình khi nó được gửi qua một chuỗi các bộ định tuyến trên đường dẫn. Gói tin đã được xếp hàng sau các gói tin khác tại bộ định tuyến sẽ có xu hướng chậm hơn lịch trình, và các gói tin đã được bảo trì trước sẽ có xu hướng sớm hơn lịch trình. Việc gửi các gói tin theo thứ tự dấu thời gian có tác dụng tăng tốc các gói tin chậm đồng thời giúp giảm thiểu thời gian gửi.

làm chậm các gói tin nhanh. Kết quả là tất cả các gói tin được gửi bởi mạng với độ trễ nhất quán hơn, đó rõ ràng là một điều tốt.

# Đặt nó lại với nhau

Giờ chúng ta đã thấy tất cả các yếu tố cần thiết cho QoS, nên đã đến lúc kết hợp chúng lại để thực sự cung cấp nó. Các bảo đảm QoS được thiết lập thông qua quá trình kiểm soát nhập học. Đầu tiên, chúng ta thấy kiểm soát nhập học được sử dụng để kiểm soát tắc nghẽn, một bảo đảm hiệu suất, mặc dù yếu. Các bảo đảm mà chúng ta đang xem xét bây giờ mạnh hơn, nhưng mô hình thì giống nhau. Người dùng đưa ra một dòng chảy kèm theo một yêu cầu QoS cho mạng. Sau đó, mạng quyết định chấp nhận hay từ chối dòng chảy dựa trên dung lượng của nó và các cam kết nó đã thực hiện với các dòng chảy khác. Nếu chấp nhận, mạng sẽ dự trữ trước dung lượng tại các bộ định tuyến để đảm bảo QoS khi lưu lượng được gửi trên dòng chảy mới.

Các sự bảo lưu phải được đặt ở mọi bộ định tuyến dọc theo đường đi của gói tin qua mạng. Bất kỳ bộ định tuyến nào trên đường dẫn không có sự bảo lưu có thể bị tắc nghẽn, và một bộ định tuyến bị tắc nghẽn có thể phá vỡ sự bảo đảm QoS. Nhiều thuật toán định tuyến tìm đường dẫn tốt nhất duy nhất giữa mỗi nguồn và mỗi đích và gửi lưu lượng qua đường dẫn đó. Điều này có thể làm cho một số luồng bị từ chối nếu không có đủ dung lượng dự trữ dọc theo đường dẫn tốt nhất. Sự bảo đảm QoS cho luồng mới vẫn có thể được cung cấp bằng cách chọn một đường dẫn khác cho luồng có dung lượng dư thừa. Điều này được gọi là định tuyến QoS. Chen và Nahrstedt (1998) đưa ra một cái nhìn tổng quan về các kỹ thuật này. Cũng có thể chia lưu lượng cho mỗi đích qua nhiều đường dẫn để dễ tìm dung lượng dư thừa hơn. Một phương pháp đơn giản là để các bộ định tuyến chọn các đường dẫn có giá bằng nhau và chia lưu lượng bằng nhau hoặc theo tỷ lệ dung lượng của các liên kết đi ra. Tuy nhiên, các thuật toán phức tạp hơn cũng sẵn sàng (Nelakuditi và Zhang, 2002).

Cho trước một đường dẫn, quyết định chấp nhận hay từ chối luồng không phải là vấn đề đơn giản so sánh tài nguyên (băng thông, bộ đệm và chu kỳ) mà luồng yêu cầu với dung lượng thừa của bộ định tuyến trong ba chiều đó. Nó phức tạp hơn một chút. Để bắt đầu, mặc dù một số ứng dụng có thể biết về yêu cầu băng thông của chúng, rất ít ứng dụng biết về bộ đệm hay chu kỳ CPU, vì thế ít nhất cần một cách khác để mô tả luồng và dịch mô tả này sang tài nguyên bộ định tuyến. Chúng ta sẽ nói về vấn đề này trong thời gian ngắn.

Tiếp theo, một số ứng dụng có khả năng chịu đựng được hạn chót thỉnh thoảng bị trễ hơn những ứng dụng khác. Các ứng dụng phải chọn trong số các kiểu bảo đảm mà mạng có thể thực hiện, cho dù bảo đảm cứng hay hành vi sẽ giữ hầu hết thời gian. Tất cả các cách khác đều như nhau, ai cũng muốn bảo đảm cứng, nhưng khó khăn là chúng đắt vì chúng hạn chế hành vi trong trường hợp xấu nhất. Bảo đảm cho hầu hết gói thường đủ cho ứng dụng, và nhiều luồng hơn với bảo đảm này có thể được hỗ trợ cho dung lượng cố định.

Cuối cùng, một số ứng dụng có thể sẵn sàng mặc cả về các tham số dòng chảy và những người khác có thể không sẵn sàng làm như vậy.Ví dụ, một người xem phim thường

chạy ở 30 khung hình/giây có thể sẵn sàng giảm xuống còn 25 khung hình/giây nếu không có đủ băng thông tự do để hỗ trợ 30 khung hình/giây.Tương tự, số lượng pixel trên mỗi khung hình, băng thông âm thanh và các thuộc tính khác có thể được điều chỉnh.

Vì nhiều bên có thể tham gia vào việc thương lượng luồng (người gửi, người nhận, và mọi bộ định tuyến dọc theo đường đi giữa chúng), luồng phải được mô tả chính xác theo các tham số riêng có thể được thương lượng. Một tập hợp các tham số như vậy được gọi là đặc tả luồng. Thông thường, người gửi (v. d. máy chủ video) tạo đặc tả luồng đề nghị các tham số muốn dùng. Khi đặc tả lan truyền dọc theo tuyến, mỗi bộ định tuyến kiểm tra nó và sửa đổi các tham số cần thiết. Việc sửa đổi chỉ có thể giảm luồng, không tăng luồng (v. d. tốc độ dữ liệu thấp hơn, không phải cao hơn).

Như một ví dụ về những gì có thể có trong một đặc tả dòng chảy, hãy xem xét ví dụ của Fig. 5-30. Điều này dựa trên RFC 2210 và RFC 2211 cho các dịch vụ tích hợp, một thiết kế QoS mà chúng ta sẽ đề cập trong phần tiếp theo. Nó có năm tham số. Hai tham số đầu tiên, tỷ lệ thùng phiếu thưởng và kích thước thùng phiếu thưởng, sử dụng một thùng phiếu thưởng để cung cấp tốc độ duy trì tối đa mà người gửi có thể truyền, trung bình trong một khoảng thời

<table><tr><td>Parameter</td><td>Unit</td></tr><tr><td>Token bucket rate</td><td>Bytes/sec</td></tr><tr><td>Token bucket size</td><td>Bytes</td></tr><tr><td>Peak data rate</td><td>Bytes/sec</td></tr><tr><td>Minimum packet size</td><td>Bytes</td></tr><tr><td>Maximum packet size</td><td>Bytes</td></tr></table>

Hình 5-30. Ví dụ về đặc tả luồng.

Tham số thứ ba, tốc độ dữ liệu đỉnh, là tốc độ truyền tối đa được dung nạp, ngay cả trong những khoảng thời gian ngắn. Người gửi không bao giờ được vượt quá tốc độ này ngay cả trong những vụ nổ ngắn.

Hai tham số cuối cùng xác định kích cỡ gói tin tối thiểu và tối đa, bao gồm phần đầu lớp mạng và lớp vận chuyển (v. d. TCP và IP).Kích cỡ tối thiểu hữu ích vì xử lý mỗi gói tin mất một thời gian cố định, dù ngắn đến đâu. Một bộ định tuyến có thể sẵn sàng xử lý 10.000 gói tin/giây, mỗi gói 1 KB, nhưng không sẵn sàng xử lý 100.000 gói tin/giây, mỗi gói 50 byte, dù điều này cho thấy tốc độ dữ liệu thấp hơn.Kích cỡ gói tin tối đa rất quan trọng vì những giới hạn mạng nội bộ không thể vượt quá. Lấy thí dụ, nếu một phần đường dẫn đi qua Ethernet, kích cỡ gói tin tối đa sẽ bị hạn chế không quá 1500 byte, dù phần còn lại của mạng có xử lý được gì.

Một câu hỏi thú vị là làm thế nào một bộ định tuyến chuyển một đặc điểm kỹ thuật dòng chảy thành một tập hợp các bảo lưu tài nguyên cụ thể. Thoạt nhìn, có vẻ như nếu một bộ định tuyến có một liên kết chạy ở, giả sử, 1 Gbps và gói trung bình là 1000 bit, nó có thể xử lý 1

triệu gói tin/giây. Tuy nhiên, quan sát này không đúng, bởi vì sẽ luôn luôn có những khoảng thời gian không tải trên liên kết do sự dao động thống kê trong tải. Nếu liên kết cần mọi dung lượng để hoàn thành công việc của nó, việc không tải chỉ vài bit cũng tạo ra một đống tồn đọng nó không bao giờ có thể thoát.

Ngay cả với một tải nhẹ hơn một chút so với khả năng lý thuyết, hàng đợi có thể tăng lên và sự chậm trễ có thể xảy ra. Hãy xem xét một tình huống trong đó các gói đến ngẫu nhiên với tỷ lệ đến trung bình là

/$\lambda$
/
gói tin/giây. Các gói tin có độ dài ngẫu nhiên và có thể được gửi trên liên kết với một tốc độ dịch vụ trung bình là

/$\mu$
/
gói tin/giây. Theo giả định rằng cả hai phân phối đến và phân phối dịch vụ đều là phân phối Poisson (được gọi là hệ thống xếp hàng M/M/1, trong đó "M" là viết tắt của Markov, tức là Poisson), có thể chứng minh bằng cách sử dụng lý thuyết xếp hàng rằng độ trễ trung bình mà một gói tin, T, trải qua là

$$T = \frac {1}{\mu} \times \frac {1}{1 - \lambda / \mu} = \frac {1}{\mu} \times \frac {1}{1 - \rho}$$

ở đâu

/$\rho = \lambda/\mu$
/
là việc sử dụng CPU. Yếu tố đầu tiên,

/$1/\mu$
/
Thời gian phục vụ là bao lâu nếu không có cạnh tranh. Yếu tố thứ hai là sự chậm lại do cạnh tranh với các dòng chảy khác. Ví dụ, nếu một công ty có thể cung cấp một lượng lớn sản phẩm, dịch vụ, thì thời gian phục vụ sẽ là bao lâu nếu không có cạnh tranh.

/$\lambda = 950,000$
/
packets/giây và

/$\mu = 1,000,000$
/
packets/giây, sau đó

/$\rho = 0.95$
/
và độ trễ trung bình của mỗi gói tin sẽ là

/$20 \mu sec$
/
thay vì

/$1 \mu sec$
/
. Thời gian này chiếm cả thời gian xếp hàng và thời gian phục vụ, như có thể thấy khi tải rất thấp (

/$\lambda/\mu \approx 0$
/
Nếu có 30 bộ định tuyến dọc theo tuyến dòng chảy, chỉ riêng sự chậm trễ xếp hàng cũng có thể giải thích cho sự chậm trễ này.

/$600 \mu sec$
/
của sự chậm trễ.

Một phương pháp liên quan đến thông số kỹ thuật dòng chảy đến tài nguyên bộ định tuyến tương ứng với bảo đảm hiệu suất băng thông và độ trễ được đưa ra bởi Parekh và Gallagher (1993, 1994). nó dựa trên các nguồn lưu lượng được định hình bởi

/$(R, B)$
/
Các thùng hiệu bài và WFQ tại các bộ định tuyến. Mỗi luồng được cho một trọng số WFQ W đủ lớn để rút tỷ lệ thùng hiệu bài R như trong Hình 5-31. Ví dụ, nếu luồng có tỷ lệ 1 Mbps và bộ định tuyến và liên kết đầu ra có dung lượng 1 Gbps, trọng số cho luồng phải lớn hơn 1/1000 tổng trọng số cho tất cả các luồng tại bộ định tuyến đó cho liên kết đầu ra. Điều này đảm bảo luồng có một băng thông tối thiểu. Nếu không thể cho nó một tỷ lệ đủ lớn, dòng chảy không thể được thừa nhận.

![](images/787e476427e0f4625d362bda2e3a3d5dc9c7674f8ec5541280b88cd05d90fcf2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["(R, B) Nguồn lưu lượng"] --> B["Bộ định tuyến"]
B - - > C ["R < W  C /  trọng số"]
B --> D["Hàng đợi công bằng có trọng số"]
B --> E["Dung lượng C"]
B --> F["Wi"]
B --> G["Wi"]
```
</details>

Hình 5-31. Băng thông và bảo đảm trễ bằng các xô mã thông báo và WFQ.

Độ trễ xếp hàng lớn nhất mà dòng chảy sẽ thấy là hàm của kích cỡ bùng nổ của thùng token. Hãy xem hai trường hợp cực đoan. Nếu giao thông trơn tru, không có sự cố nào xảy ra, thì có thể dùng một hàm khác để tính độ trễ.

nếu có bất kỳ chớp, gói tin sẽ được rút ra khỏi bộ phát Wi-Fi cũng nhanh như khi chúng đến. Sẽ không có trễ xếp hàng (bỏ qua hiệu ứng gói tin hóa ). Mặt khác, nếu lưu lượng được lưu trong chớp, thì chớp có kích cỡ tối đa, B, có thể đến bộ phát Wi-Fi cùng một lúc. Trong trường hợp này, trễ xếp hàng tối đa, D, sẽ là thời gian cần thiết để rút chớp này ở băng thông được bảo đảm, hoặc B/R (lại bỏ hiệu ứng gói tin hóa ). Nếu trễ này quá lớn, dòng chảy phải yêu cầu nhiều băng thông hơn từ mạng.

Những sự đảm bảo này rất khó. Những thùng token ràng buộc sự bùng nổ của nguồn, và việc xếp hàng công bằng cô lập băng thông được cấp cho các luồng khác nhau. Có nghĩa là luồng sẽ đáp ứng băng thông và sự đảm bảo trễ của nó, bất kể luồng cạnh tranh khác ở bộ định tuyến hoạt động ra sao. Những luồng khác không thể phá vỡ sự đảm bảo ngay cả bằng cách tiết kiệm lưu lượng và gửi tất cả cùng một lúc.

Hơn nữa, kết quả đúng cho một đường dẫn qua nhiều bộ định tuyến trong bất kỳ tô pô mạng nào. Mỗi luồng có băng thông tối thiểu, vì băng thông đó được đảm bảo ở mỗi bộ định tuyến. Lý do mỗi luồng có độ trễ tối đa thì khó hiểu hơn. Trong trường hợp xấu nhất, khi một luồng giao thông đổ vào bộ định tuyến đầu tiên và cạnh tranh với lưu lượng của các luồng khác, nó sẽ bị trễ đến độ trễ tối đa D. Tuy nhiên, độ trễ này cũng sẽ làm cho luồng bị đổ. Đổi lại, điều này có nghĩa là luồng bị đổ sẽ không bị trễ hàng đợi thêm nữa ở các bộ định tuyến sau. Độ trễ hàng đợi tổng thể sẽ nhiều nhất là D.

# 5.4.4 Dịch vụ tích hợp

Từ năm 1995 đến 1997, IETF đã nỗ lực rất nhiều để tạo ra kiến trúc phát đa phương tiện. Công việc này đã tạo ra hơn 20 RFC, bắt đầu từ RFC 2205 đến RFC 2212. Tên chung của công việc này là dịch vụ tích hợp. Nó nhắm đến cả hai ứng dụng unicast và multicast. Một ví dụ về ứng dụng unicast là một người dùng phát video clip từ một trang tin tức. Một ví dụ về ứng dụng multicast là tập hợp các đài truyền hình kỹ thuật số phát chương trình dưới dạng luồng dữ liệu IP đến nhiều người nhận tại nhiều địa điểm khác nhau. Dưới đây chúng ta sẽ tập trung vào multicast, vì unicast là trường hợp đặc biệt của multicast.

Trong nhiều ứng dụng đa dịch vụ, các nhóm có thể thay đổi thành viên một cách linh hoạt, ví dụ như khi mọi người tham gia một hội nghị video, sau đó cảm thấy chán và chuyển sang kênh phim truyền hình hoặc sân khấu croquet. Trong những điều kiện này, cách tiếp cận dự trữ băng thông của người gửi sẽ không hiệu quả, vì nó sẽ yêu cầu mỗi người gửi phải theo dõi tất cả các mục nhập và thoát của khán giả. Đối với một hệ thống được thiết kế để truyền hình với hàng triệu thuê bao, nó sẽ không hoạt động.

# RSVP—Giao thức dự trữ tài nguyên

Phần chính của kiến trúc dịch vụ tích hợp có thể thấy được đối với người dùng mạng là RSVP (Giao thức nguồn reSerVation ). Nó được mô tả trong RFC 2205 đến RFC 2210. Giao thức này được dùng để đặt chỗ; các giao thức khác

RSVP cho phép nhiều người gửi truyền đến nhiều nhóm máy thu, cho phép các máy thu riêng lẻ chuyển kênh tự do và cũng tối ưu hoá việc sử dụng băng thông đồng thời loại bỏ tắc nghẽn.

Ở dạng đơn giản nhất, giao thức dùng định tuyến multicast dùng cây bao trùm như đã thảo luận ở trên. Mỗi nhóm được gán một địa chỉ nhóm. Để gửi đến một nhóm, người gửi đặt địa chỉ nhóm trong gói tin của nó. Thuật toán định tuyến multicast chuẩn sau đó xây dựng cây bao trùm tất cả các thành viên trong nhóm. Thuật toán định tuyến không phải là một phần của RSVP. Khác biệt duy nhất với đa luồng thông thường là một ít thông tin thêm vào được đa luồng định kỳ cho nhóm để báo các bộ định tuyến dọc theo cây để duy trì cấu trúc dữ liệu nào đó trong bộ nhớ của họ.

Lấy ví dụ mạng của Fig. 5-32 (a ). Máy 1 và 2 là máy gửi đaast, máy 3, 4 và 5 là máy nhận đaast. Trong ví dụ này, máy gửi và máy nhận rời nhau, nhưng nói chung, hai bộ có thể chồng lên nhau. Cây đaast cho máy 1 và 2 được hiển thị tương ứng trong Fig. 5-32 (b) và Fig. 5-32 (c).

![](images/eda624d4f1f2993614425d5c073358926cdcc3144b34ba7b974cb716064eaa4e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
1["Người gửi"] --> A["A"]
1 --> B["B"]
2["Người gửi"] --> C["C"]
2 --> D["D"]
2 --> E["E"]
2 --> F["F"]
3["Gửi"] --> J["J"]
4["Gửi"] --> K["K"]
5["Gửi"] --> L["L"]
6["Gửi"] --> H["H"]
7["Gửi"] --> Tôi["Tôi"]
8["Gửi"] --> J["J"]
9["Gửi"] --> K["K"]
10["Gửi"] --> L["L"]
11["Gửi"] --> H["H"]
12["Gửi"] --> Tôi["Tôi"]
13["Gửi"] --> J["J"]
14["Gửi"] --> K["K"]
15["Gửi"] --> L["L"]
16["Gửi"] --> H["H"]
17["Gửi"] --> Tôi["Tôi"]
18["Gửi"] --> J["J"]
19["Gửi"] --> K["K"]
20["Gửi"] --> L["L"]
21["Gửi"] --> H["H"]
22["Gửi"] --> Tôi["Tôi"]
23["Gửi"] --> J["J"]
24["Gửi"] --> K["K"]
25["Gửi"] --> L["L"]
26["Gửi"] --> H["H"]
27["Gửi"] --> Tôi["Tôi"]
28["Gửi"] --> J["J"]
29["Gửi"] --> K["K"]
30["Gửi"] --> L["L"]
31["Gửi"] --> H["H"]
32["Gửi"] --> Tôi["Tôi"]
33["Gửi"] --> J["J"]
34["Gửi"] --> K["K"]
35["Gửi"] --> L["L"]
36["Gửi"] --> H["H"]
37["Gửi"] --> Tôi["Tôi"]
38["Gửi"] --> J["J"]
39["Gửi"] --> K["K"]
```
</details>

(a)

![](images/495c58cdd7d9b4d1bd820db63f24d16e8602fa990c29b7587863e4b8d5c92146.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["A"]
B --> E["E"]
E --> H["H"]
H --> J["J"]
H --> K["K"]
H --> L["L"]
J --> 3["3"]
K --> 4["4"]
L --> 5["5"]
B --> B
C["2"] --> F["F"]
D["D"] --> E
G["G"] --> H
Tôi["Tôi"] --> H
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#cfc,đột quỵ:#333
kiểu E điền:#fcc,đột quỵ:#333
kiểu F điền:#fcc,đột quỵ:#333
kiểu G điền:#fcc,đột quỵ:#333
kiểu H điền:#fcc,đột quỵ:#333
kiểu J điền:#cff,đột quỵ:#333
kiểu K điền:#cff,đột quỵ:#333
kiểu L điền:#cff,đột quỵ:#333
```
</details>

(b)

![](images/4b69adfda70a796e83e3ec4ad6b2f2654fd5dd988b2623d5086dc60894a2ad8f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
1 --> A
2 --> C
A --> E
B --> E
C --> E
D --> E
E --> H
F --> H
G --> H
H --> J
H --> K
H --> L
J --> 3
K --> 4
L --> 5
```
</details>

(c)   
Hình 5-32. (a) Một mạng lưới. (b) Cây bao quanh nhiều tấn cho vật chủ 1. (c) Cây bao quanh nhiều tấn cho vật chủ 2.

Để nhận được nhiều tín hiệu hơn và loại bỏ tắc nghẽn, bất kỳ người nhận nào trong nhóm cũng có thể gửi một tin nhắn đặt chỗ lên cây cho người gửi. Tin nhắn này là

được truyền đi bằng thuật toán chuyển tiếp đường dẫn ngược đã thảo luận trước đó. Mỗi bước, bộ định tuyến ghi chú việc đặt chỗ và dành riêng băng thông cần thiết. Chúng ta đã thấy trong phần trước cách sử dụng bộ lập lịch hàng đợi công bằng có trọng số để đặt chỗ này. Nếu không đủ băng thông, nó báo lỗi. Khi thông điệp trở về nguồn, băng thông đã được đặt riêng từ người gửi đến người nhận, yêu cầu đặt chỗ dọc theo cây bao trùm.

Một ví dụ về sự đặt chỗ như thế được hiển thị trong Hình 5-33 (a ). Ở đây máy 3 đã yêu cầu một kênh để đặt 1. Một khi nó đã được thiết lập, các gói tin có thể chảy từ 1 đến 3 mà không bị tắc nghẽn. Bây giờ hãy xem điều gì xảy ra nếu máy 3 tiếp theo đặt một kênh cho người gửi khác, máy 2, để người dùng có thể xem hai chương trình TV cùng một lúc. Đường dẫn thứ hai được đặt chỗ, như được minh hoạ trong Hình 5-33 (b ). Ghi chú rằng cần thiết hai kênh riêng biệt từ máy

![](images/4024ba5ee320686783957da7cc6bae4e646cd2351bff1518474b5cb1e1f02b6f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["1"] --> B["B"]
B --> C["C"]
D["D"] --> E["E"]
E --> F["F"]
G["G"] --> H["H"]
H --> I["I"]
J["J"] --> K["K"]
K --> L["L"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fff,đột quỵ:#333
kiểu E điền:#fff,đột quỵ:#333
kiểu F điền:#fff,đột quỵ:#333
kiểu G tô màu:#fff,đột quỵ:#333
kiểu H tô màu:#fff,đột quỵ:#333
kiểu tôi điền:#fff,đột quỵ:#333
lưu ý quyền H Bandwidth dành riêng cho nguồn 1
```
</details>

(a)

![](images/b066347e807b25f75d63089f7281bb99234170349263c61e6ece7f8c9ef6f48a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút A"] --> B["Nút B"]
B --> C["Nút C"]
C --> D["Nút D"]
D --> E["Nút E"]
E --> F["Nút F"]
F --> G["Nút G"]
G --> H["Nút H"]
H --> I["Nút I"]
Tôi --> J["Nút J"]
J --> K["Nút K"]
K --> L["Nút L"]
L --> M["Nút M"]
M --> N["Nút N"]
N --> O["Nút O"]
O --> P["Nút P"]
P --> Q["Nút Q"]
Q --> R["Nút R"]
R --> S["Nút S"]
S --> T["Nút T"]
T --> U["Nút U"]
U --> V["Nút V"]
V --> W["Nút W"]
W --> X["Nút X"]
X --> Y["Nút Y"]
Y --> Z["Nút Z"]
```
</details>

(b)

![](images/20caa09801ddb1e754498dc1189edeee9b73b267e25ee2ccbf1c5f2c2bea7bb0.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
1 --> A
2 --> C
A --> E
E --> H
H --> K
K --> L
L --> 4
4 --> 3
3 --> J
J --> G
G --> D
D --> B
B --> C
C --> F
F --> I
Tôi --> 5
```
</details>

(c)   
Hình 5-33. (a) Máy 3 yêu cầu một kênh để lưu trữ 1. (b) Máy 3 sau đó yêu cầu một kênh thứ hai để lưu trữ 2. (c) Máy 5 yêu cầu một kênh để lưu trữ 1.

Cuối cùng, trong Hình 5-33 (c), máy 5 quyết định xem chương trình được truyền bởi máy 1 và cũng đặt chỗ. Đầu tiên, băng thông chuyên dụng được dành riêng cho đến bộ định tuyến H. Tuy nhiên, bộ định tuyến này thấy nó đã có nguồn cấp dữ liệu từ máy 1, vì vậy nếu băng thông cần thiết đã được đặt chỗ, nó không phải đặt chỗ thêm nữa. Ghi chú rằng máy 3 và máy 5 có thể đã yêu cầu lượng băng thông khác nhau (ví dụ, nếu máy 3 đang chơi trên màn hình nhỏ và chỉ muốn thông tin có độ

Khi đặt chỗ, người nhận có thể (tuỳ chọn) chỉ định một hoặc nhiều nguồn mà nó muốn nhận từ.Nó cũng có thể chỉ định xem những lựa chọn này là

cố định trong thời gian đặt chỗ hay người nhận có muốn mở tùy chọn thay đổi nguồn sau này hay không. Các bộ định tuyến dùng thông tin này để tối ưu hóa kế hoạch băng thông. Đặc biệt, hai người nhận chỉ được thiết lập để chia sẻ đường dẫn nếu cả hai đều đồng ý không thay đổi nguồn sau này.

Lý do cho chiến lược này trong trường hợp hoàn toàn động là băng thông dự trữ được tách ra khỏi việc lựa chọn nguồn. Một khi người nhận đã dự trữ băng thông, nó có thể chuyển sang nguồn khác và giữ phần đường dẫn hiện có đó hợp lệ cho nguồn mới. Nếu máy chủ 2 đang truyền một số luồng video trong thời gian thực, ví dụ như một đài truyền hình có nhiều kênh, máy chủ 3 có thể chuyển đổi giữa chúng theo ý muốn mà không thay đổi sự dự trữ của nó: các bộ định tuyến không quan tâm chương trình mà người nhận đang xem.

# 5.4.5 Dịch vụ khác biệt

Các thuật toán dựa trên dòng chảy có tiềm năng cung cấp dịch vụ chất lượng tốt cho một hoặc nhiều luồng bởi chúng dự trữ bất kỳ nguồn lực nào cần thiết dọc theo tuyến đường. Tuy nhiên, chúng cũng có một nhược điểm. Chúng đòi hỏi thiết lập trước để thiết lập từng luồng, một điều không thể mở rộng quy mô khi có hàng nghìn hoặc hàng triệu luồng. Ngoài ra, chúng duy trì trạng thái nội bộ cho mỗi luồng trong bộ định tuyến, khiến chúng dễ bị hỏng hóc. Cuối cùng, các thay đổi cần thiết đối với mã bộ định tuyến là rất quan trọng và liên quan đến việc trao đổi giữa bộ định tuyến và bộ định tuyến phức tạp để thiết lập dòng chảy. Kết quả là, trong khi công việc tiếp tục thúc đẩy các dịch vụ tích hợp, thì vẫn còn rất ít triển khai nó hoặc bất kỳ thứ gì tương tự.

Vì những lý do này, IETF cũng đã nghĩ ra một cách tiếp cận đơn giản hơn đối với chất lượng dịch vụ, có thể được triển khai phần lớn cục bộ trong mỗi bộ định tuyến mà không cần thiết lập trước và không cần toàn bộ đường dẫn liên quan. Cách tiếp cận này được gọi là chất lượng dịch vụ dựa trên lớp (trái ngược với dòng chảy ). IETF đã tiêu chuẩn hóa kiến trúc cho nó, được gọi là dịch vụ phân biệt, được mô tả trong RFC 2474, RFC 2475 và nhiều thứ khác.

Dịch vụ phân biệt có thể được cung cấp bởi một tập hợp các bộ định tuyến tạo thành một miền quản trị (v. d. ISP hay telco ). Nhà quản trị định nghĩa một tập hợp các lớp dịch vụ với các quy tắc chuyển tiếp tương ứng. Nếu khách hàng đăng ký dịch vụ phân biệt, gói tin của khách hàng vào miền được đánh dấu bằng lớp mà họ thuộc về. Thông tin này được chuyển trong trường dịch vụ phân biệt của gói tin IPv4 và IPv6 (mô tả trong Mục 5.7.1 ). Các lớp được định nghĩa là hành vi theo mỗi lượt dịch vụ, vì chúng tương ứng với cách xử lý gói tin sẽ nhận tại mỗi bộ định tuyến, không phải là một bảo đảm trên toàn mạng. Dịch vụ tốt hơn được cung cấp cho gói tin có một số hành vi theo mỗi lượt dịch vụ (v. d. dịch vụ trả phí) hơn là cho gói khác (v. d. dịch vụ thường xuyên ). Lưu lượng trong một lớp có thể được yêu cầu phải phù hợp với một số hình dạng cụ thể, như xô rò rỉ với một số tỷ lệ thoát nước được chỉ định. Một nhà điều hành có khả năng kinh doanh tốt có thể tính thêm cho mỗi gói phí bảo hiểm được vận chuyển hoặc có thể cho phép tối đa N gói phí bảo hiểm mỗi tháng với một khoản phí cố định bổ sung hàng tháng. Ghi chú rằng chương trình này không cần thiết lập trước, không cần tài nguyên, và không cần thiết bị hỗ trợ.

bảo lưu và không đàm phán đầu cuối tốn thời gian cho từng luồng, như với các dịch vụ tích hợp.Điều này làm cho các dịch vụ khác biệt tương đối dễ thực hiện.

Dịch vụ theo hạng cũng xuất hiện trong các ngành công nghiệp khác. Ví dụ, các công ty giao hàng qua bưu điện thường cung cấp dịch vụ qua đêm, hai ngày và ba ngày. Các hãng hàng không cung cấp dịch vụ hạng nhất, hạng thương gia và hạng gia súc. Các chuyến tàu đường dài có nhiều hạng. Tàu điện ngầm Paris thậm chí có hai hạng với cùng chất lượng chỗ ngồi. Đối với gói hàng, các hạng có thể khác nhau về độ trễ, jitter và xác suất bị loại bỏ trong trường hợp bị tắc nghẽn cùng nhiều khả năng khác (nhưng có lẽ không phải là các khung Ethernet rộng hơn).

Để làm rõ sự khác biệt giữa chất lượng dịch vụ theo luồng và chất lượng dịch vụ theo nhóm, hãy xem ví dụ sau: Điện thoại Internet. Với mô hình dòng chảy, mỗi cuộc gọi điện thoại sẽ có nguồn lực và sự đảm bảo riêng. Với mô hình nhóm, tất cả các cuộc gọi điện thoại sẽ có nguồn lực dành riêng cho điện thoại nhóm. Những nguồn lực này không thể bị lấy đi bởi các gói dữ liệu từ lớp duyệt Web hoặc các lớp khác, nhưng không cuộc gọi điện thoại nào có nguồn lực riêng dành riêng cho nó.

# Chuyển tiếp nhanh

Việc chọn lớp dịch vụ tùy thuộc vào mỗi toán tử, nhưng vì gói tin thường được chuyển tiếp giữa các mạng chạy bởi các toán tử khác nhau, IETF đã xác định một số lớp dịch vụ độc lập với mạng. Lớp đơn giản nhất là được chuyển tiếp nhanh, nên hãy bắt đầu với lớp đó. Nó được mô tả trong RFC 3246.

Ý tưởng đằng sau quá trình chuyển tiếp được đẩy nhanh rất đơn giản. Có hai loại dịch vụ: thông thường và khẩn cấp. Phần lớn lưu lượng được dự kiến là thông thường, nhưng một phần giới hạn các gói tin được đẩy nhanh. Các gói tin được đẩy nhanh có thể đi qua mạng như thể không có gói tin nào khác. Bằng cách này, chúng sẽ có tổn thất thấp, độ trễ thấp và dịch vụ jitter thấp-chỉ cần thiết cho VoIP. Hình 5-34 minh họa một cách tượng trưng cho hệ thống " hai ống " này. Lưu ý rằng vẫn chỉ có một đường truyền vật lý. Hai đường ống logic được minh họa trong hình đại diện cho cách dự trữ băng thông cho các loại dịch vụ khác nhau, chứ không phải đường truyền vật lý thứ hai.

Một cách để thực hiện chiến lược này là như sau: Gói tin được phân loại theo cấp tốc hoặc định kỳ và được đánh dấu theo đó. Bước này có thể được thực hiện trên máy chủ gửi hoặc trong bộ định tuyến ingress (đầu tiên ). Ưu điểm của việc phân loại trên máy chủ gửi là có nhiều thông tin hơn về các gói tin thuộc về dòng nào. Nhiệm vụ này có thể được thực hiện bằng phần mềm mạng hoặc thậm chí bằng hệ điều hành, để tránh phải thay đổi các ứng dụng hiện có. Ví dụ, việc đánh dấu gói tin VoIP cho dịch vụ được đẩy nhanh bởi máy chủ đang trở nên phổ biến. Nếu gói tin đi qua mạng công ty hoặc nhà mạng hỗ trợ dịch vụ đẩy nhanh, chúng sẽ được ưu tiên. Nếu mạng không hỗ trợ dịch vụ đẩy nhanh, thì không có hại gì. Trong trường hợp đó, ít nhất hãy thử.

![](images/0a02a01b176845b34cb4411b7d01f092300a1b1c7a0bbe47bf2ee1cd7904c342.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Gói nhanh"] --> B["Gói thông thường"]
B --> C["Các hạt được phân bố trong cấu trúc hình trụ"]
```
</details>

Hình 5-34. Các gói gửi nhanh trải nghiệm mạng không có lưu lượng truy cập.

Tất nhiên, nếu việc đánh dấu được thực hiện bởi máy chủ, bộ định tuyến đường vào có khả năng sẽ kiểm soát lưu lượng để đảm bảo rằng khách hàng không gửi lưu lượng được đẩy nhanh hơn giá họ trả. Trong mạng, bộ định tuyến có thể có hai hàng đợi đầu ra cho mỗi dòng đi, một cho gói tin được đẩy nhanh và một cho gói tin thông thường. Khi gói tin đến, nó được xếp hàng tương ứng. Chẳng hạn, hàng đợi được đẩy nhanh được ưu tiên hơn hàng đợi thông thường bằng cách sử dụng bộ lên lịch ưu tiên. Bằng cách này, các gói tin được đẩy nhanh sẽ thấy một mạng không tải, ngay cả khi thực tế có một lượng lưu lượng thông thường lớn.

# Chuyển tiếp được đảm bảo

Một sơ đồ phức tạp hơn một chút để quản lý các lớp dịch vụ được gọi là chuyển tiếp đảm bảo. Nó được mô tả trong RFC 2597. Chuyển tiếp đảm bảo quy định rằng sẽ có bốn lớp ưu tiên, mỗi lớp có nguồn lực riêng. Ba lớp hàng đầu có thể được gọi là vàng, bạc và đồng. Ngoài ra, nó xác định ba lớp loại bỏ cho các gói đang gặp tắc nghẽn: thấp, trung bình và cao. Kết hợp lại, các yếu tố này xác định 12 lớp dịch vụ.

Hình 5-35 chỉ ra một cách xử lý gói tin khi chuyển tiếp được đảm bảo. Bước đầu tiên là phân loại gói tin thành một trong bốn lớp ưu tiên. Như trước, bước này có thể được thực hiện trên máy gửi (như trong hình) hay trong bộ định tuyến đường vào, và tỷ lệ gói tin ưu tiên cao hơn có thể bị nhà điều hành giới hạn như là một phần của dịch vụ.

Bước tiếp theo là xác định lớp loại bỏ cho mỗi gói tin. Việc này được thực hiện bằng cách đưa các gói tin của mỗi lớp ưu tiên qua một cảnh sát giao thông như một thùng token. Cảnh sát cho phép tất cả giao thông đi qua, nhưng nó nhận diện các gói tin vừa trong các chớp nhỏ là loại bỏ thấp, các gói tin vượt quá chớp nhỏ là loại bỏ trung bình, và các gói tin vượt quá chớp lớn là loại bỏ cao. Sự kết hợp giữa lớp ưu tiên và loại bỏ sau đó được mã hóa trong mỗi gói tin.

Cuối cùng, các gói tin được xử lý bởi các bộ định tuyến trong mạng với một bộ lập lịch gói tin phân biệt cẩn thận các lớp khác nhau.Một lựa chọn phổ biến là

![](images/5807539cf687203c48b03695460689763f79cdc1ecac20472cd11f649efb8166.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Nguồn gói"] --> B["Bộ phân loại"]
B --> C["Cảnh sát"]
C --> D["Mười hai lớp ưu tiên/loại bỏ"]
D --> E["Bộ định tuyến"]
E --> F["Hàng đợi công bằng có trọng số"]
G["Gói có dấu DiffServ"] --> E
H["Vàng"] --> E
I["Silver"] --> E
J["Đồng"] --> E
```
</details>

Hình 5-35. Có thể triển khai chuyển tiếp đảm bảo.

dùng xếp hàng công bằng có trọng số cho bốn lớp ưu tiên, với lớp cao hơn có trọng số cao hơn. Bằng cách này, lớp cao hơn sẽ có được hầu hết băng thông, nhưng lớp thấp hơn sẽ không bị thiếu băng thông hoàn toàn. Lấy thí dụ, nếu trọng số tăng gấp đôi từ lớp này sang lớp cao hơn tiếp theo, lớp cao hơn sẽ có được băng thông gấp đôi. Trong một lớp ưu tiên, gói tin có lớp loại bỏ cao hơn có thể được ưu tiên bỏ đi bằng cách chạy thuật toán như RED. RED sẽ bắt đầu bỏ gói tin khi tạo xung đột, nhưng trước khi bộ định tuyến hết không gian đệm. Ở giai đoạn này, vẫn còn không gian đệm để chấp nhận gói tin loại bỏ thấp trong khi bỏ gói tin loại bỏ cao.

# 5.5 INTERNETWORK

Cho đến nay, chúng ta đã ngầm giả định rằng có một mạng đồng nhất duy nhất, với mỗi máy sử dụng cùng một giao thức trong mỗi lớp. Thật không may, giả định này quá lạc quan. Có nhiều mạng khác nhau tồn tại, bao gồm PAN, LAN, MAN và WAN. Chúng ta đã mô tả Ethernet, Internet qua cáp, mạng điện thoại cố định và di động, 802.11, và nhiều hơn nữa. Nhiều giao thức đang được sử dụng rộng rãi trên các mạng này trong mọi lớp.

# 5.5.1 Internetworks: Tổng quan

Trong các phần sau, chúng ta sẽ xem xét cẩn thận các vấn đề phát sinh khi hai hoặc nhiều mạng được kết nối để tạo thành một mạng internet, hoặc đơn giản hơn là một internet.

Việc kết nối các mạng với nhau sẽ đơn giản hơn nhiều nếu mọi người đều sử dụng một công nghệ mạng duy nhất, và thường có trường hợp có một loại mạng thống trị, chẳng hạn như Ethernet. Một số chuyên gia suy đoán rằng sự đa dạng của các công nghệ sẽ biến mất ngay khi mọi người nhận ra sự tuyệt vời của nó. Đừng trông chờ vào điều đó. Lịch sử cho thấy đây chỉ là suy nghĩ hão huyền. Các loại mạng khác nhau vật lộn với các vấn đề khác nhau, vì vậy, ví dụ, Ethernet có thể là một công nghệ mạng tuyệt vời nhất.

Các mạng lưới vệ tinh và mạng dữ liệu luôn có khả năng khác nhau. Tái sử dụng các hệ thống hiện có, chẳng hạn như chạy các mạng dữ liệu trên cáp, mạng điện thoại và đường dây điện, thêm vào các ràng buộc khiến các tính năng của các mạng bị phân kỳ. Tính không đồng nhất vẫn tồn tại.

Nếu luôn có các mạng khác nhau, sẽ đơn giản hơn nếu chúng ta không cần phải kết nối chúng. Điều này cũng rất khó xảy ra. Bob Metcalfe đã mặc nhiên công nhận rằng giá trị của một mạng có N nút là số lượng kết nối có thể được thực hiện giữa các nút, hoặc

/$N^{2}$
/
(Gilder, 1993). điều này có nghĩa là các mạng lớn có giá trị hơn nhiều so với các mạng nhỏ bởi vì chúng cho phép nhiều kết nối hơn, vì vậy luôn luôn có một động lực để kết hợp các mạng nhỏ hơn.

Internet là ví dụ điển hình cho sự kết nối này. (Chúng ta sẽ viết Internet bằng chữ in hoa "I" để phân biệt nó với các mạng nội bộ khác, hoặc các mạng được kết nối.) Mục đích của việc tham gia tất cả các mạng này là cho phép người dùng trên bất kỳ mạng nào trong số đó giao tiếp với người dùng trên tất cả các mạng khác. Khi bạn trả tiền cho một nhà mạng Internet cho dịch vụ Internet, bạn có thể bị tính phí tùy thuộc vào băng thông của đường truyền, nhưng điều bạn thực sự trả tiền là khả năng trao đổi gói tin với bất kỳ máy chủ nào khác cũng được kết nối với Internet. Xét cho cùng, Internet sẽ không phổ biến nếu bạn chỉ có thể gửi gói tin đến các máy chủ khác trong cùng thành phố.

Vì các mạng thường khác nhau theo những cách quan trọng, việc truyền gói tin từ mạng này sang mạng khác không phải lúc nào cũng dễ dàng. Chúng ta phải giải quyết các vấn đề về tính không đồng nhất, và cả vấn đề quy mô khi mạng internet phát triển rất lớn. Chúng ta sẽ bắt đầu bằng cách xem các mạng có thể khác nhau như thế nào để xem chúng ta đang đối mặt với cái gì. Sau đó chúng ta sẽ thấy cách tiếp cận được IP, giao thức lớp mạng của Internet sử dụng thành công, bao gồm các kỹ thuật đào hầm qua mạng, định tuyến trong các mạng internet và phân mảnh gói tin.

# 5.5.2 Mạng khác nhau như thế nào

Mạng có thể khác nhau theo nhiều cách. Một số khác biệt, chẳng hạn như kỹ thuật điều chế khác nhau hoặc định dạng khung khác nhau, nằm bên trong các lớp liên kết vật lý và dữ liệu. Những khác biệt này sẽ không liên quan đến chúng ta ở đây. Thay vào đó, trong Hình 5-36, chúng ta liệt kê một số khác biệt có thể được phơi bày với lớp mạng. Việc phủ lên những khác biệt này khiến việc kết nối internet khó khăn hơn so với hoạt động trong một mạng duy nhất.

Khi các gói tin được gửi bởi một nguồn trên một mạng phải đi qua một hay nhiều mạng nước ngoài trước khi đến mạng đích, nhiều vấn đề có thể xảy ra ở các giao diện giữa các mạng. Trước hết, nguồn cần phải có khả năng định vị đích đến. Chúng ta làm gì nếu nguồn nằm trên mạng Ethernet còn đích đến nằm trên mạng điện thoại di động? Giả sử chúng ta có thể chỉ định đích đến di động từ mạng Ethernet, các gói tin sẽ đi từ mạng không kết nối đến mạng định hướng kết nối. Điều này có thể đòi hỏi phải thiết lập một kết nối mới trong thời gian ngắn, nó sẽ tạo ra một sự trễ nhịp, và nhiều chi phí nếu kết nối không được dùng cho nhiều gói tin hơn nữa.

<table><tr><td>Item</td><td>Some Possibilities</td></tr><tr><td>Service offered</td><td>Connectionless versus connection oriented</td></tr><tr><td>Addressing</td><td>Different sizes, flat or hierarchical</td></tr><tr><td>Broadcasting</td><td>Present or absent (also multicast)</td></tr><tr><td>Packet size</td><td>Every network has its own maximum</td></tr><tr><td>Ordering</td><td>Ordered and unordered delivery</td></tr><tr><td>Quality of service</td><td>Present or absent; many different kinds</td></tr><tr><td>Reliability</td><td>Different levels of loss</td></tr><tr><td>Security</td><td>Privacy rules, encryption, etc.</td></tr><tr><td>Parameters</td><td>Different timeouts, flow specifications, etc.</td></tr><tr><td>Accounting</td><td>By connect time, packet, byte, or not at all</td></tr></table>

Hình 5-36. Một số trong nhiều cách mạng có thể khác nhau.

Cũng cần có nhiều sự khác biệt riêng. Làm sao chúng ta có thể đa dịch gói tin cho một nhóm có vài thành viên trên mạng không hỗ trợ đa dịch? Kích cỡ gói tin tối đa khác nhau được dùng bởi các mạng khác nhau cũng có thể gây phiền toái lớn. Làm sao bạn chuyển một gói tin 8000 byte qua mạng có kích cỡ tối đa là 1500 byte? Nếu gói tin trên mạng định hướng kết nối đi qua mạng không kết nối, chúng có thể đến theo thứ tự khác với thứ tự được gửi đi. Có lẽ người gửi không ngờ đến điều này, và nó cũng có thể gây bất ngờ (khó chịu) cho người nhận.

Với nỗ lực, những khác biệt kiểu này có thể được khắc phục. Ví dụ, một cổng kết nối hai mạng có thể tạo ra các gói tin riêng biệt cho mỗi đích để mô phỏng multicast. Một gói tin lớn có thể được chia nhỏ, gửi thành từng phần và sau đó được kết nối lại với nhau. Người nhận có thể đệm các gói tin và phân phối chúng theo thứ tự.

Các mạng cũng khác nhau ở nhiều khía cạnh, khó hòa hợp hơn. Ví dụ rõ ràng nhất là chất lượng dịch vụ. Nếu một mạng có hệ điều hành QoS mạnh còn mạng kia cung cấp dịch vụ nỗ lực tốt nhất, sẽ không thể đảm bảo băng thông và độ trễ cho lưu lượng truy cập thời gian thực từ đầu đến cuối. Trên thực tế, chúng chỉ có thể được thực hiện khi mạng nỗ lực tốt nhất hoạt động ở mức sử dụng thấp, hoặc hầu như không được sử dụng, điều này khó có thể là mục tiêu của hầu hết các ISP. Cơ chế bảo mật có vấn đề, nhưng ít nhất mã hóa để bảo mật và toàn vẹn dữ liệu có thể được xếp trên các mạng không bao gồm nó. Cuối cùng, sự khác biệt trong kế toán có thể dẫn đến hóa đơn không mong muốn khi việc sử dụng bình thường đột nhiên trở nên đắt đỏ, như người dùng điện thoại di động chuyển vùng với gói dữ liệu đã phát hiện.

# 5.5.3 Kết nối các mạng không đồng nhất

Có hai lựa chọn cơ bản để kết nối các mạng khác nhau: chúng ta có thể xây dựng các thiết bị dịch hoặc chuyển đổi các gói tin từ mỗi loại mạng thành các gói tin cho mạng khác, hoặc như các nhà khoa học máy tính thường làm, chúng ta có thể cố gắng giải quyết

Trong cả hai trường hợp, các thiết bị được đặt tại ranh giới giữa các mạng; ban đầu, các thiết bị này được gọi là cổng.

Ngay từ đầu, Cerf và Kahn (1974) đã lập luận về một lớp chung để che giấu sự khác biệt của các mạng hiện có. Cách tiếp cận này đã rất thành công, và lớp mà họ đề xuất cuối cùng đã được tách thành các giao thức TCP và IP. Gần bốn thập kỷ sau, IP là nền tảng của Internet hiện đại. Vì thành tựu này, Cerf và Kahn đã được trao giải thưởng Turing năm 2004, được biết đến một cách không chính thức là Giải Nobel Khoa học Máy tính. IP cung cấp định dạng gói phổ quát mà tất cả các bộ định tuyến đều nhận ra và có thể được truyền qua hầu hết các mạng. IP đã mở rộng phạm vi từ các mạng máy tính để tiếp quản mạng điện thoại. Nó cũng chạy trên các mạng cảm biến và các thiết bị nhỏ khác từng được cho là quá hạn chế về tài nguyên để hỗ trợ nó.

Chúng ta đã thảo luận về một số thiết bị khác nhau để kết nối mạng, bao gồm bộ lặp, trung tâm, công tắc, cầu nối, bộ định tuyến và cổng. Bộ lặp và trung tâm chỉ di chuyển bit từ dây này sang dây khác. Chúng hầu hết là các thiết bị tương tự và không hiểu gì về các giao thức lớp cao hơn. Cầu nối và công tắc hoạt động ở lớp liên kết. Chúng có thể được dùng để xây dựng mạng, nhưng chỉ với một chút dịch giao thức trong quá trình, ví dụ, giữa các công tắc Ethernet 10-, 100-và 1000-Mbps. Trọng tâm của chúng ta trong phần này là các thiết bị kết nối hoạt động ở lớp mạng, gọi là các bộ định tuyến. Chúng ta sẽ để lại các cổng nối, vốn là các thiết bị kết nối lớp cao hơn, cho đến sau.

Trước hết chúng ta hãy khám phá ở mức độ cao cách kết nối với một lớp mạng chung có thể được dùng để kết nối các mạng không giống nhau như thế nào. Một mạng internet bao gồm các mạng 802.11, MPLS và Ethernet được minh họa trong Hình 5-37 (a ). Giả sử máy nguồn trên mạng 802.11 muốn gửi một gói tin đến máy đích trên mạng Ethernet. Vì các công nghệ này khác nhau, và chúng được phân cách thêm bằng một loại mạng khác (MPLS ), nên cần thêm một số xử lí

Vì các mạng khác nhau, nói chung, có thể có các dạng địa chỉ khác nhau, gói tin mang địa chỉ lớp mạng có thể nhận diện bất kỳ máy nào trên ba mạng. Ranh giới đầu tiên gói tin đạt được là khi nó chuyển tiếp từ mạng 802.11 sang mạng MPLS. Hãy nhớ, 802.11 cung cấp dịch vụ không kết nối, còn MPLS cung cấp dịch vụ hướng kết nối. Có nghĩa là phải thiết lập một mạch ảo để đi qua mạng đó. Một khi gói tin đã đi dọc theo mạch ảo, nó sẽ đến mạng Ethernet. Ở ranh giới này, gói tin có thể quá lớn để mang đi, vì 802.11 có thể hoạt động với khung lớn hơn Ethernet. Để xử lý vấn đề này, gói tin được chia thành các mảnh, và mỗi mảnh được gửi riêng. Khi các mảnh đến đích, chúng được ráp lại. Rồi gói tin đã hoàn tất hành trình của nó.

Xử lý giao thức cho hành trình này được hiển thị trong Hình 5-37 (b ). Nguồn chấp nhận dữ liệu từ lớp vận chuyển và tạo ra một gói tin với tiêu đề lớp mạng chung, là IP trong ví dụ này. Tiêu đề mạng chứa IP
