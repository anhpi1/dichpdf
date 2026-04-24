![](images/bb2830d573e14fd12ed4760b4f928595366dae33de2e43af4cf1f4a91bcc32d7.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
Nguồn -->|Gói| Bộ định tuyến1["Bộ định tuyến"]
Router1 -->|Mạch ảo| MPLS["MPLS"]
MPLS -->|Mạch ảo| Bộ định tuyến2["Bộ định tuyến"]
Router2 --> Ethernet["Ethernet"]
Ethernet --> Đích["Destination"]
Nguồn -->|802.11| Bộ định tuyến1
```
</details>

(a)

![](images/12be54a3dca027f84405b8e56370d0c78773b17b31a48f65fbf8770137287c52.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Dữ liệu từ lớp vận chuyển"] --> B["802.11 IP"]
B --> C["Vật lý"]
C --> D["MPLS IP"]
D --> E["802.11IP"]
E --> F["IP"]
F --> G["MPLS IP"]
G --> H["Eth IP"]
H --> I["IP"]
Tôi --> J["Eth IP"]
J --> K["Đầu Ra"]
```
</details>

(b)   
Hình 5-37. (a) Một gói tin đi qua các mạng khác nhau. (b) Xử lý giao thức lớp mạng và liên kết.

địa chỉ đích cuối cùng, được dùng để xác định gói tin nên được gửi qua bộ định tuyến đầu tiên. Vậy gói tin được đóng gói trong khung 802.11 có đích là bộ định tuyến đầu tiên và được truyền đi. Tại bộ định tuyến, gói tin được gỡ bỏ khỏi trường dữ liệu của khung và tiêu đề khung 802.11 bị loại bỏ. Bộ định tuyến bây giờ kiểm tra địa chỉ IP trong gói tin và tra tìm địa chỉ này trong bảng định tuyến của nó. Dựa vào địa chỉ này, nó quyết định gửi gói tin đến bộ định tuyến thứ hai kế tiếp. Đối với phần này của đường dẫn, một mạch ảo MPLS phải được thiết lập cho bộ định tuyến thứ hai và gói tin phải được đóng gói bằng các tiêu đề MPLS đi qua mạch này. Ở đầu xa, tiêu đề MPLS bị loại bỏ và địa chỉ mạng lại được tham khảo để tìm bước nhảy lớp mạng kế tiếp. Nó chính là đích đến. Khi một gói tin quá dài để gửi qua Ethernet, nó được chia thành hai phần. Mỗi phần này được đưa vào trường dữ liệu của một khung Ethernet và gửi đến địa chỉ Ethernet của đích đến. Tại đích đến, tiêu đề Ethernet bị tước khỏi mỗi khung, và nội dung được lắp ráp lại. Gói tin cuối cùng đã đến đích của nó.

Chú ý rằng có sự khác nhau cơ bản giữa trường hợp định tuyến và trường hợp chuyển đổi (hoặc bắc cầu ). Với bộ định tuyến, gói tin được tách ra từ khung và địa chỉ mạng trong gói tin được dùng để quyết định nơi gửi nó. Với bộ chuyển mạch (hoặc bắc cầu) thì toàn bộ khung được vận chuyển dựa vào địa chỉ MAC của nó. Bộ chuyển mạch không cần hiểu giao thức lớp mạng đang được dùng để chuyển gói tin. Bộ định tuyến thì có.

Thật không may, kết nối mạng không dễ dàng như chúng ta nghĩ. Trên thực tế, khi những cây cầu được giới thiệu, người ta dự định rằng chúng sẽ tham gia vào các loại mạng khác nhau, hoặc ít nhất là các loại mạng LAN khác nhau. Họ đã làm điều này bằng cách dịch các khung từ mạng LAN này sang các khung từ mạng LAN khác. Tuy nhiên, điều này không hoạt động tốt, vì lý do chính xác khiến kết nối mạng trở nên khó khăn:

Sự khác biệt trong các tính năng của mạng LAN, chẳng hạn như kích thước gói tin tối đa khác nhau và mạng LAN có và không có lớp ưu tiên, rất khó để che giấu.Ngày nay, các cầu chủ yếu được sử dụng để kết nối cùng loại mạng ở lớp liên kết và các bộ định tuyến kết nối các mạng khác nhau ở lớp mạng.

Việc kết nối Internet đã rất thành công trong việc xây dựng các mạng lớn, nhưng nó chỉ hoạt động khi có một lớp mạng chung. Trên thực tế, đã có rất nhiều giao thức mạng theo thời gian. Việc khiến mọi người đồng ý về một định dạng duy nhất là rất khó khăn khi các công ty nhận thấy lợi thế thương mại của họ là có một định dạng độc quyền mà họ kiểm soát. Ngoài IP, hiện là giao thức mạng gần như phổ biến, còn có IPX, SNA và AppleTalk. Không có giao thức nào trong số này vẫn được sử dụng rộng rãi, nhưng sẽ luôn có các giao thức khác. Ví dụ thích hợp nhất hiện nay có lẽ là IPv4 và IPv6. Mặc dù cả hai đều là các phiên bản của IP, nhưng chúng không tương thích (hoặc không cần thiết phải tạo ra IPv6).

Bộ định tuyến có thể xử lý nhiều giao thức mạng được gọi là bộ định tuyến đa giao thức. Nó phải dịch giao thức, hoặc để lại kết nối cho lớp giao thức cao hơn. Không phương pháp nào hoàn toàn thoả đáng. Kết nối ở lớp cao hơn, ví dụ, bằng cách sử dụng TCP, yêu cầu tất cả các mạng thực hiện TCP (có thể không phải như vậy).

Cách khác là dịch gói tin giữa các mạng. Tuy nhiên, trừ khi các định dạng gói tin có quan hệ gần gũi với cùng trường thông tin, việc chuyển đổi như vậy sẽ luôn không hoàn chỉnh và thường thất bại. Ví dụ, địa chỉ IPv6 dài 128 bit. Chúng không khớp với trường địa chỉ IPv4 32 bit, dù bộ định tuyến có cố gắng đến đâu. Việc chạy IPv4 và IPv6 trong cùng mạng đã trở thành trở ngại lớn cho việc triển khai IPv6. (Công bằng mà nói, việc khiến khách hàng hiểu tại sao họ nên muốn IPv6 ngay từ đầu cũng vậy ). Có thể có nhiều vấn đề hơn khi dịch giữa các giao thức rất khác nhau, chẳng hạn như giao thức mạng không kết nối và hướng kết nối. Với những khó khăn này, việc chuyển đổi hiếm khi được thực hiện. Có thể cho rằng, ngay cả IP cũng chỉ hoạt động tốt khi đóng vai trò là mẫu số chung thấp nhất. Nó không đòi hỏi nhiều mạng lưới để chạy, nhưng kết quả là chỉ cung cấp dịch vụ với nỗ lực tốt nhất.

# 5.5.4 Kết nối điểm cuối trên các mạng không đồng nhất

Xử lý trường hợp chung là tạo ra hai mạng khác nhau làm việc với nhau là cực kỳ khó khăn. Tuy nhiên, có một trường hợp đặc biệt chung có thể xử lý được ngay cả đối với các giao thức mạng khác nhau. Trường hợp này là khi các máy chủ nguồn và máy chủ đích nằm trên cùng một loại mạng, nhưng có một mạng khác ở giữa. Ví dụ, hãy nghĩ đến một ngân hàng quốc tế có mạng IPv6 ở Paris, mạng IPv6 ở London và kết nối giữa các văn phòng thông qua Internet IPv4. Tình huống này được minh họa trong

Giải pháp cho vấn đề này là một kỹ thuật gọi là đường hầm. Để gửi một gói tin IP đến một máy chủ trong văn phòng London, một máy chủ trong văn phòng Paris xây dựng các

![](images/b511477337afb0eebce05489e91411210e5dfc63467a3280ccf69d973e55ca39.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Paris"] -->|IPv6| B["Bộ định tuyến"]
B -->|IPv4| C["Bộ định tuyến"]
C -->|IPv6| D["Luân Đôn"]
B -->|Đường hầm| E["Gói IPv4 IPv4"]
C -->|Đường hầm| F["Gói IPv6"]
E --> G["Gói IPv6"]
F --> H["Gói IPv6"]
```
</details>

Hình 5-38. Chuyển gói tin từ Paris tới London.

gói tin chứa một địa chỉ IPv6 ở London, và gửi nó đến bộ định tuyến đa giao thức kết nối mạng Paris IPv6 với Internet IPv4. Khi bộ định tuyến này nhận được gói tin IPv6, nó gói gói tin với một tiêu đề IPv4 được gửi đến phía IPv4 của bộ định tuyến đa giao thức kết nối với mạng London IPv6. Có nghĩa là, bộ định tuyến đặt một gói tin (IPv6) bên trong một gói tin (IPv4 ). Khi gói tin được bao bọc này đến, bộ định tuyến London gỡ bỏ gói tin IPv6 ban đầu và gửi nó tiếp tục đến máy chủ đích.

Đường dẫn qua Internet IPv4 có thể được xem như một đường hầm lớn kéo dài từ một bộ định tuyến đa giao thức này sang bộ định tuyến khác. Gói tin IPv6 chỉ đi từ một đầu của đường hầm này sang đầu kia, gọn gàng trong hộp đẹp đẽ của nó. Nó không phải lo lắng về xử lý với IPv4 chút nào. Cả các máy chủ ở Paris hay London cũng vậy. Chỉ các bộ định tuyến đa giao thức phải hiểu cả hai gói tin IPv4 và IPv6. Trong thực tế, toàn bộ chuyến đi từ một bộ định tuyến đa giao thức này sang bộ định tuyến khác giống như một bước nhảy qua một liên kết duy nhất.

Một ví dụ tương tự có thể giúp việc đào hầm trở nên rõ ràng hơn. Hãy xem xét một người lái xe từ Paris đến London. Ở Pháp, chiếc xe di chuyển bằng sức mạnh của chính nó, nhưng khi nó đâm vào eo biển Anh, nó được chất lên một chuyến tàu cao tốc và được vận chuyển đến Anh qua eo biển Chunnel (ô tô không được phép lái xe qua eo biển Chunnel ). Thực tế, chiếc xe được vận chuyển như hàng hóa, như mô tả trong Hình 5-39. Ở đầu kia, chiếc xe được thả lỏng trên đường bộ Anh và một lần nữa tiếp tục di chuyển bằng sức mạnh của chính nó. Việc đào hầm các gói hàng thông qua một mạng lưới nước ngoài cũng hoạt động theo cách tương tự.

Đường hầm được dùng rộng rãi để kết nối các máy chủ và mạng riêng lẻ bằng các mạng khác. Mạng dẫn đến kết quả là một lớp phủ vì nó đã được phủ lên mạng cơ sở một cách hiệu quả. Triển khai một giao thức mạng với tính năng mới là một lý do phổ biến, như ví dụ "IPv6 trên IPv4" của chúng tôi cho thấy. Nhược điểm của đường hầm là không thể tiếp cận được máy chủ nào trên mạng bị đường hầm, vì các gói tin không thể thoát ra giữa đường hầm. Tuy nhiên, giới hạn này của đường hầm được biến thành

![](images/9f35be5af3ab362f153045251710eb7ba75d5d1da88443467a331ef66bba4c0b.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Ô tô"] --> B["Paris"]
B --> C["Kênh Tiếng Anh"]
C --> D["Toa xe lửa"]
D --> E["London"]
E --> F["Đường ray"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
```
</details>

Hình 5-39. Đào hầm một chiếc ô tô từ Pháp sang Anh.

# 5.5.5 Định tuyến Internetwork: Định tuyến qua nhiều mạng

Định tuyến qua mạng Internet đặt ra vấn đề cơ bản giống như định tuyến trong một mạng, nhưng có thêm một số phức tạp. Để bắt đầu, các mạng có thể sử dụng các thuật toán định tuyến khác nhau trong nội bộ. Ví dụ, một mạng có thể sử dụng định tuyến trạng thái liên kết và định tuyến vector khoảng cách khác. Vì các thuật toán trạng thái liên kết cần biết tô pô nhưng các thuật toán vector khoảng cách thì không, chỉ riêng sự khác biệt này thôi cũng khiến ta không rõ làm thế nào tìm ra đường ngắn nhất trên mạng.

Mạng được điều hành bởi nhiều nhà điều hành khác nhau dẫn đến những vấn đề lớn hơn. Đầu tiên, các nhà điều hành có thể có những ý tưởng khác nhau về một đường dẫn tốt trong mạng. Một nhà điều hành có thể muốn một đường dẫn có độ trễ thấp nhất, trong khi một nhà điều hành khác có thể muốn một đường dẫn rẻ nhất. Điều này sẽ khiến các nhà điều hành sử dụng các đại lượng khác nhau để đặt chi phí đường dẫn ngắn nhất (ví dụ, mili giây độ trễ so với chi phí tiền tệ).

Tệ hơn nữa, một nhà điều hành có thể không muốn một nhà điều hành khác thậm chí biết chi tiết về các đường dẫn trong mạng của mình, có lẽ vì trọng số và đường dẫn có thể phản ánh thông tin nhạy cảm (như chi phí tiền tệ) thể hiện lợi thế kinh doanh cạnh tranh.

Cuối cùng, internet có thể lớn hơn nhiều so với bất kỳ mạng nào bao gồm nó.Do đó, nó có thể yêu cầu các thuật toán định tuyến có quy mô tốt bằng cách sử dụng hệ thống phân cấp, ngay cả khi không có mạng riêng lẻ nào cần sử dụng hệ thống phân cấp.

Tất cả những điều này dẫn đến thuật toán định tuyến hai cấp. Trong mỗi mạng, một giao thức miền nội bộ hoặc cổng nội bộ được sử dụng để định tuyến. ("Gateway " là thuật ngữ cũ hơn của "router.") Nó có thể là giao thức trạng thái liên kết kiểu như chúng ta đã mô tả. Trên các mạng tạo nên internet, một giao thức miền liên kết hoặc cổng ngoài được sử dụng. Các mạng có thể sử dụng các giao thức miền nội bộ khác nhau, nhưng chúng phải sử dụng cùng một giao thức miền liên kết. Trên Internet, giao thức

Có một thuật ngữ quan trọng hơn để giới thiệu. Vì mỗi mạng được vận hành độc lập với tất cả các mạng khác, nó thường được gọi là AS hoặc Autonomous

Hệ thống. Một mô hình tốt cho hệ thống an ninh mạng là mạng ISP. Trên thực tế, một mạng ISP có thể bao gồm nhiều hệ thống an ninh mạng nếu nó được quản lý, hoặc được mua lại, như nhiều mạng. Nhưng sự khác biệt thường không đáng kể.

Hai cấp độ thường không phân cấp chặt chẽ, vì những đường dẫn dưới tối ưu cao có thể xảy ra nếu một mạng quốc tế lớn và một mạng khu vực nhỏ đều được trừu tượng hóa thành một mạng duy nhất. Tuy nhiên, tương đối ít thông tin về các tuyến trong mạng được phơi bày để tìm các tuyến trên mạng internet. Điều này giúp giải quyết mọi phức tạp. Nó cải thiện quy mô và cho phép các nhà khai thác tự do chọn các tuyến trong mạng của họ bằng giao thức do họ chọn. Nó cũng không yêu cầu các trọng số được so sánh giữa các mạng hoặc phơi bày thông

Tuy nhiên, chúng ta đã nói rất ít về cách xác định các tuyến đường xuyên mạng Internet. Trong Internet, một nhân tố quyết định lớn là sự thỏa thuận kinh doanh giữa các ISP. Mỗi ISP có thể tính phí hoặc nhận tiền từ các ISP khác để lưu lượng truy cập. Một nhân tố khác là nếu định tuyến mạng Internet đòi hỏi phải vượt qua biên giới quốc tế, nhiều luật khác nhau có thể đột ngột được áp dụng, chẳng hạn như luật bảo mật nghiêm ngặt của Thụy Điển về việc xuất dữ liệu cá nhân của công dân Thụy Điển từ Thụy Điển. Tất cả các yếu tố phi kỹ thuật này đều được gói gọn trong khái niệm chính sách định tuyến chi phối cách các mạng tự trị chọn các tuyến đường họ sử dụng. Chúng ta sẽ quay lại với chính sách định tuyến khi mô tả BGP.

# 5.5.6 Hỗ trợ các kích cỡ gói khác nhau: Phân mảnh gói

Mỗi mạng hoặc liên kết áp đặt một số kích thước tối đa trên các gói của nó.Những giới hạn này có nhiều nguyên nhân khác nhau, trong đó có

1. Phần cứng (ví dụ: kích thước của khung Ethernet).   
2. Hệ điều hành (ví dụ: tất cả bộ đệm là 512 byte).   
3. Nghị định thư (ví dụ: số bit trong trường độ dài gói tin).
4. Tuân thủ một số tiêu chuẩn quốc gia (quốc tế).   
5. Mong muốn giảm việc truyền lại do lỗi ở một mức độ nào đó.   
6. Mong muốn ngăn chặn một gói tin chiếm kênh quá lâu.

Kết quả của tất cả các yếu tố này là các nhà thiết kế mạng không được tự do chọn bất kỳ kích thước gói tối đa nào mà họ muốn. Tải trọng tối đa cho một số công nghệ phổ biến là 1500 byte cho Ethernet và 2272 byte cho 802.11. IP rộng rãi hơn, cho phép các gói tin lớn tới 65.515 byte.

Các máy chủ thường thích truyền các gói lớn vì điều này làm giảm chi phí gói như băng thông bị lãng phí trên các byte đầu.Một vấn đề giao tiếp internet rõ ràng xuất hiện khi một gói lớn muốn đi qua một mạng có

kích cỡ gói tin tối đa quá nhỏ. Sự phiền toái này là một vấn đề dai dẳng, và các giải pháp cho nó đã tiến triển cùng với nhiều kinh nghiệm thu được trên Mạng.

Một giải pháp là đảm bảo rằng vấn đề không xảy ra ngay từ đầu. Tuy nhiên, nói thì dễ hơn làm. Một nguồn thường không biết đường dẫn gói tin sẽ đi qua mạng đến đích, vì vậy chắc chắn nó không biết gói tin phải nhỏ đến đâu để đến đích. Kích cỡ gói tin này được gọi là Path MTU (Đơn vị truyền tải tối đa đường dẫn ). Ngay cả nếu nguồn biết đường dẫn MTU, gói tin được định tuyến độc lập trong mạng không kết nối như Mạng. Việc định tuyến này có nghĩa là đường dẫn có thể thay đổi đột ngột, mà có thể thay đổi đột ngột đường dẫn MTU.

Giải pháp thay thế cho vấn đề này là cho phép các bộ định tuyến chia gói tin thành các mảnh nhỏ, gửi từng mảnh như một gói tin lớp mạng riêng biệt. Tuy nhiên, như mọi bậc cha mẹ của một đứa trẻ đều biết, chuyển đổi một vật lớn thành các mảnh nhỏ dễ dàng hơn nhiều so với quá trình ngược lại. (Các nhà vật lý thậm chí còn đặt tên cho hiệu ứng này: định luật thứ hai của nhiệt động lực học ). Các mạng chuyển gói tin cũng gặp khó khăn trong việc ghép các mảnh lại với nhau.

Có hai chiến lược đối lập nhau để tái tổ hợp các mảnh vào gói tin gốc. Chiến lược đầu tiên là làm cho mọi sự phân mảnh gây ra bởi mạng " gói nhỏ " trong suốt đối với mọi mạng tiếp theo mà qua đó gói tin phải đi qua để đến đích cuối cùng. Tùy chọn này được hiển thị trong Hình 5-40 (a ). Theo cách tiếp cận này, khi một gói tin quá khổ đến nơi cần đến, nó sẽ bị mất đi.

/$G_{1}$
/
Bộ định tuyến sẽ phân mảnh nó thành nhiều mảnh. Mỗi mảnh được gửi đến cùng một bộ định tuyến thoát, và bộ định tuyến sẽ được gửi đến bộ định tuyến đó.

/$G_{2}$
/
Bằng cách này, các đường đi qua mạng lưới các gói nhỏ được làm trong suốt. Các mạng lưới sau đó thậm chí không nhận ra rằng sự phân mảnh đã xảy ra.

Sự phân mảnh trong suốt rất dễ hiểu nhưng có vài vấn đề. Thứ nhất, bộ định tuyến thoát phải biết khi nào nó nhận được mọi mảnh, nên hoặc là một trường đếm hoặc một bit " kết thúc gói " phải được cung cấp. Hơn nữa, vì mọi gói phải thoát qua cùng bộ định tuyến để chúng có thể được lắp ráp lại, các tuyến bị hạn chế. Bằng cách không cho phép vài mảnh đi theo một tuyến đến đích cuối cùng và những mảnh khác đi theo một tuyến rời, một số hiệu suất có thể bị mất. Quan trọng hơn là số lượng công việc bộ định tuyến có thể phải làm. Nó có thể cần phải đệm các mảnh khi chúng đến, và quyết định khi nào nên vứt bỏ chúng nếu không phải tất cả các mảnh đều đến. Một số công việc này cũng có thể lãng phí, vì gói có thể đi qua một loạt các mạng gói nhỏ và cần phải được phân mảnh và lắp ráp lại nhiều lần.

Chiến lược phân mảnh khác là kiềm chế tái kết hợp các mảnh ở bất kỳ bộ định tuyến trung gian nào. Khi một gói tin đã bị phân mảnh, mỗi mảnh được xử lý như thể nó là một gói tin gốc. Các bộ định tuyến chuyển các mảnh, như trong Hình 5-40 (b), và việc tái kết hợp chỉ được thực hiện tại máy chủ đích.

Ưu điểm chính của phân mảnh không trong suốt là nó đòi hỏi bộ định tuyến phải làm ít việc hơn. IP hoạt động theo cách này. Một thiết kế hoàn chỉnh đòi hỏi các mảnh được đánh số theo cách mà luồng dữ liệu gốc có thể được xây dựng lại.

![](images/81d9ae4f0212f1f4df995e1d9b75982b1ae55d0e09d2d979534197bab2823618.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Gói"] --> B["Mạng 1"]
B --> C["G1 phân mảnh một gói lớn"]
C --> D["G2"]
D --> E["Mạng 2"]
E --> F["Lại mảnh G3"]
F --> G["G4"]
G --> H["Tái hợp"]
kiểu B điền:#f9f,đột quỵ:#333
kiểu E điền:#ccf,đột quỵ:#333
```
</details>

(a)   
![](images/c9039725a61669faf4787c3e8613cf4d6ddcbaf51524c65a49de46ce5c23f133.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Gói"] --> B["G1 phân mảnh một gói lớn"]
B --> C["G2"]
C --> D["G3"]
D --> E["G4"]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
ghi chú bên phải của B: Các mảnh vỡ không được lắp ráp lại cho đến khi đạt được đích cuối cùng (một máy chủ)
```
</details>

(b)   
Hình 5-40. ( a ) Phân mảnh trong suốt. (b) Phân mảnh không trong suốt.

Thiết kế được IP dùng để cho mỗi mảnh một số gói tin (mang theo mọi gói tin) một khoảng bù byte tuyệt đối bên trong gói tin, và một cờ chỉ ra nó có phải là kết thúc gói tin hay không. Một ví dụ được hiển thị trong Hình 5-41. Mặc dù đơn giản, thiết kế này có vài tính chất hấp dẫn. Mảnh có thể được đặt trong bộ đệm tại đích đến, ở đúng nơi để lắp ráp lại, ngay cả khi chúng đến không đúng thứ tự. Mảnh cũng có thể bị phân mảnh nếu chúng đi qua mạng có MTU còn nhỏ hơn. Điều này được hiển thị trong Hình 5-41 (c ). Việc truyền lại gói tin (nếu mọi mảnh không được nhận) có thể bị phân mảnh thành nhiều mảnh khác nhau. Cuối cùng, các mảnh có thể có kích cỡ tùy ý, xuống đến một byte đơn cộng với tiêu đề gói tin. Trong mọi trường hợp, đích đến đơn giản dùng số gói tin và khoảng bù mảnh để đặt dữ liệu vào đúng vị trí, và cờ kết thúc gói tin để xác định khi nào nó có gói tin hoàn chỉnh.

Không may là thiết kế này vẫn còn có vấn đề. Chi phí có thể cao hơn so với phân mảnh trong suốt vì các tiêu đề phân mảnh hiện nay được mang qua một số liên kết mà chúng có thể không cần thiết. Nhưng vấn đề thực sự là sự tồn tại của các mảnh ngay từ đầu. Kent and Mogul (1987) lập luận rằng phân mảnh gây bất lợi cho hiệu suất bởi vì, cũng như các tiêu đề, toàn bộ gói bị mất nếu bất kỳ mảnh nào của nó bị mất, và bởi vì phân mảnh là một gánh nặng cho các máy chủ hơn là ban đầu được thực hiện.

Điều này dẫn chúng ta trở lại với giải pháp ban đầu là loại bỏ sự phân mảnh trong mạng-chiến lược được sử dụng trong Internet hiện đại. Quá trình này được gọi là " path MTU discovery " (Mogul và Deering, 1990).

Số của đoạn cơ bản đầu tiên trong gói này

![](images/3e3d27810d52c9ff61d97cc5d5b231ae8f0516ca3c4ceca65546752566fef374.jpg)

<chi tiết>
<summary>text_image</summary>

Số gói
Kết thúc
bit gói
27 0 1 A B C D E F G H I J
Tiêu đề
1 byte
</details>

(a)

![](images/489f98b262969c44114bc59d82c7a7f42d224c08bc5171b1040f1868ff71c05e.jpg)

<chi tiết>
<summary>text_image</summary>

27 0 0 A B C D E F G H
Tiêu đề
</details>

![](images/4f2af5117965fa243b8f4b6b1a1ec1f03f620adb44f027cf17a426c32bd57ca9.jpg)

<chi tiết>
<summary>text_image</summary>

27 8 1 I J
Tiêu đề
</details>

(b)   
![](images/4c0cbc35013147ee2d9a3580f2e47382d0a1df0a34df997f6814a7e64987c8a7.jpg)

<chi tiết>
<summary>text_image</summary>

27 0 0 A B C D E
Tiêu đề
</details>

![](images/33d278d73d54add71dc2a84c4cdca36c1f296bb02d41b504bf81a0bb8d1a01ca.jpg)

<chi tiết>
<summary>text_image</summary>

27 5 0 F G H
Tiêu đề
</details>

![](images/99e5b7ee74cedf7b2d5f69b7a52157289139b5a3a9295d723f4b3ee6cb19f8f1.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

27 8 1 I J
Tiêu đề
</details>

(c)   
Hình 5-41. Phân mảnh khi kích cỡ dữ liệu cơ bản là 1 byte. (a) Gói gốc, chứa 10 byte dữ liệu. (b) Phân mảnh sau khi đi qua mạng có kích cỡ gói tối đa là 8 byte tải trọng cộng với tiêu đề. (c) Phân mảnh sau khi đi qua cổng kích cỡ 5.

trả lại nó cho nguồn, và thả gói tin. Điều này được hiển thị trong Hình 5-42. Khi nguồn nhận gói tin lỗi, nó dùng thông tin bên trong để phân mảnh gói tin thành các mảnh đủ nhỏ để bộ định tuyến xử lý. Nếu bộ định tuyến ở xa hơn trên đường dẫn có MTU còn nhỏ hơn, quá trình này được lặp lại.

![](images/ac990078343ac985fbc8a1ce339097cf4706d990e224f3104e960216e7ba5efb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Nguồn"] --> B["Gói 1400 (có độ dài)"]
B --> C["Mạng 1200"]
C --> D["900 Đích"]
D --> E["Thử 1200"]
E --> F["Thử 900"]
F --> G["Destination"]
```
</details>

Hình 5-42. Đường dẫn khám phá MTU.

Ưu điểm của việc khám phá đường dẫn MTU là nguồn biết được gói tin có độ dài nào cần gửi. Nếu các đường dẫn và lộ trình MTU thay đổi, các gói tin lỗi mới sẽ được kích hoạt và nguồn sẽ thích ứng với đường dẫn mới. Tuy nhiên, vẫn cần phân mảnh giữa nguồn và đích trừ khi các lớp cao hơn tìm hiểu đường dẫn MTU và gửi đúng lượng dữ liệu cho IP. TCP và IP thường là

được thực hiện cùng nhau (như "TCP/IP") để có thể truyền loại thông tin này.Ngay cả khi điều này không được thực hiện cho các giao thức khác, phân mảnh vẫn được chuyển ra khỏi mạng và vào các máy chủ.

Bất lợi của việc khám phá MTU đường dẫn là có thể thêm các trễ khởi động đơn giản để gửi gói tin. Có thể cần nhiều hơn một trễ khứ hồi để thăm dò đường dẫn và tìm MTU trước khi bất kỳ dữ liệu nào được gửi đến đích. Điều này đặt ra câu hỏi liệu có thiết kế tốt hơn hay không. Câu trả lời có lẽ là "Đúng." Hãy xem xét thiết kế trong đó mỗi bộ định tuyến chỉ cắt ngắn các gói tin vượt quá MTU của nó. Điều này sẽ đảm bảo rằng đích nhận MTU càng nhanh càng tốt (từ lượng dữ liệu được gửi) và nhận một số dữ liệu.

# 5.6 MẠNG ĐƯỢC XÁC ĐỊNH PHẦN MỀM

Trong lịch sử, quản lý và kỹ thuật giao thông là một thách thức rất lớn: nó đòi hỏi các nhà khai thác mạng phải điều chỉnh các tham số cấu hình của các giao thức định tuyến, sau đó tính toán lại các tuyến đường. Giao thông chảy dọc theo các đường mới và dẫn đến việc tái cân bằng giao thông. Thật không may, cơ chế kiểm soát giao thông theo cách này là gián tiếp: thay đổi cấu hình định tuyến dẫn đến thay đổi định tuyến cả trong mạng lẫn giữa các mạng, và các giao thức này có thể tương tác theo những cách không thể đoán trước. Mạng SD

# 5.6.1 Tổng quan

Theo một cách nào đó, mạng luôn được "định nghĩa bằng phần mềm", nghĩa là phần mềm có thể định cấu hình chạy trên bộ định tuyến chịu trách nhiệm tìm kiếm thông tin trong gói tin và đưa ra quyết định chuyển tiếp. Tuy nhiên, phần mềm chạy thuật toán định tuyến và thực hiện logic khác về chuyển tiếp gói tin đã được tích hợp theo chiều dọc với phần cứng mạng. Một nhà điều hành mua bộ định tuyến của Cisco hoặc Juniper, theo một nghĩa nào đó, bị mắc kẹt với công nghệ phần mềm mà nhà cung cấp đi kèm với phần cứng. Ví dụ, thay đổi cách OSPF hoặc BGP hoạt động đơn giản là không thể. Một trong những khái niệm chính thúc đẩy SDN là nhận ra mặt phẳng điều khiển, phần mềm và logic chọn đường và quyết định phải làm gì với lưu lượng chuyển tiếp, chạy trong phần mềm và có thể hoạt động hoàn toàn tách biệt với mặt phẳng dữ liệu, công nghệ dựa trên phần cứng chịu trách nhiệm thực hiện tra cứu gói tin và quyết định phải làm gì với chúng. Hai mặt phẳng này được minh họa trong Hình 5-43.

Với sự tách biệt kiến trúc của mặt phẳng điều khiển và mặt phẳng dữ liệu, bước logic tự nhiên tiếp theo là nhận ra rằng mặt phẳng điều khiển không cần chạy trên phần cứng mạng! Trên thực tế, một khởi tạo phổ biến của SDN liên quan đến một

Một trong những bộ điều khiển SDN đầu tiên sử dụng BGP như một mặt phẳng điều khiển (Feamster et al., 2003); sau đó, các công nghệ như OpenFlow, NETCONF và YANG đã nổi lên như những cách linh hoạt hơn để truyền đạt thông tin về mặt phẳng điều khiển với các thiết bị mạng. Theo một nghĩa nào đó, SDN là sự tái hiện của một ý tưởng đã được thiết lập tốt (tức là điều khiển tập trung) vào thời điểm khi nhiều tác nhân khác nhau (các API chipset mở, điều khiển phần mềm của các hệ thống phân tán) cũng đã đạt đến mức độ trưởng thành để cho phép các ý tưởng kiến trúc cuối cùng cũng có được chỗ đứng.

![](images/106dd7c02e9c96442b68ff38d5c9f5c1887682d09d69659c680f5df1ca673399.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Mặt phẳng điều khiển"] --> B["Mặt phẳng dữ liệu"]
B --> C["Công tắc phần cứng"]
D["Bộ điều khiển phần mềm"] --> B
E["Giao thức điều khiển được tiêu chuẩn hóa (ví dụ: OpenFlow)"] --> B
```
</details>

Hình 5-43. Phân tách mặt phẳng điều khiển và dữ liệu trong SDN.

Trong khi công nghệ SDN tiếp tục phát triển nhanh chóng, nguyên lý trung tâm của việc phân tách dữ liệu và máy bay điều khiển vẫn là bất biến. Công nghệ SDN đã phát triển trong nhiều năm; độc giả nào muốn tìm hiểu lịch sử đầy đủ của SDN có thể đọc thêm để hiểu nguồn gốc của công nghệ ngày càng phổ biến này (Feamster et al., 2013).

# 5.6.2 SDN Control Plane: Kiểm soát phần mềm tập trung một cách logic

Một trong những ý tưởng kỹ thuật chính làm nền tảng cho SDN là một mặt phẳng điều khiển chạy riêng biệt với các bộ định tuyến, thường là một chương trình tập trung hợp lý. Theo một nghĩa nào đó, SDN luôn thực sự tồn tại: các bộ định tuyến có thể cấu hình được và nhiều chương trình có thể được thiết kế để sử dụng.

Các mạng lớn thậm chí thường tự động tạo cấu hình bộ định tuyến của họ từ một cơ sở dữ liệu tập trung, giữ nó trong kiểm soát phiên bản, và đẩy các cấu hình đó đến các bộ định tuyến bằng các tập lệnh.Trong khi, theo nghĩa thông thường, loại thiết lập này có thể được gọi là SDN, về mặt kỹ thuật nói loại thiết lập này chỉ cho phép các nhà khai thác kiểm soát hạn chế về cách lưu lượng được chuyển tiếp qua mạng.Thông thường hơn, các chương trình điều khiển SDN (đôi khi được gọi là " bộ điều khiển ") chịu trách nhiệm cho nhiều logic điều khiển hơn, chẳng hạn như tính toán các đường dẫn qua mạng thay mặt cho các bộ định tuyến, và chỉ đơn giản là cập nhật các bảng chuyển tiếp kết quả từ xa.

Công việc ban đầu trong mạng được định nghĩa bằng phần mềm nhằm giúp các nhà khai thác mạng dễ dàng thực hiện các nhiệm vụ kỹ thuật giao thông bằng cách trực tiếp kiểm soát các tuyến mà mỗi bộ định tuyến trong mạng chọn, thay vì dựa vào điều chỉnh gián tiếp các tham số cấu hình mạng. Sự ra đời ban đầu của SDN nhằm làm việc trong giới hạn của các giao thức định tuyến Internet hiện có để sử dụng chúng để kiểm soát trực tiếp các tuyến. Một ví dụ là RCP (Routing Control Platform) ( Feamster et al., 2003), sau đó được triển khai trong các mạng xương sống để cân bằng tải giao thông và chống lại các cuộc tấn công từ chối dịch vụ. Những phát triển tiếp theo bao gồm một hệ thống tên Ethane (Casado et al., 2007), sử dụng kiểm soát phần mềm tập trung để xác thực máy chủ trong mạng. Tuy nhiên, một trong những vấn đề của Ethane là nó yêu cầu các công tắc tùy chỉnh để hoạt động, điều này hạn chế việc triển khai trong thực tế.

Sau khi chứng minh những lợi ích của SDN trong quản lý mạng, các nhà khai thác mạng và nhà cung cấp bắt đầu chú ý. Thêm vào đó, có một cửa sau thuận tiện để làm cho các công tắc linh hoạt hơn thông qua một mặt phẳng điều khiển có thể lập trình được: nhiều công tắc mạng dựa vào một chipset Broadcom phổ biến, có giao diện cho phép ghi trực tiếp vào bộ nhớ chuyển mạch. Một nhóm các nhà nghiên cứu đã làm việc với các nhà cung cấp chuyển mạch để đưa giao diện này vào các chương trình phần mềm, cuối cùng phát triển một giao thức gọi là OpenFlow (McKeown et al, 2008). giao thức OpenFlow đã được nhiều nhà cung cấp chuyển mạch tiếp cận, những người đang cố gắng cạnh tranh với nhà cung cấp chuyển mạch hiện tại, Cisco. Ban đầu, giao thức hỗ trợ một giao diện rất đơn giản: ghi vào bộ nhớ địa chỉ nội dung hoạt động như một bảng hành động khớp đơn giản. Bảng hành động khớp này cho phép một công tắc xác định gói tin khớp với một hoặc nhiều trường trong tiêu đề gói tin (ví dụ, địa chỉ MAC, địa chỉ IP) và thực hiện một trong những hành động có thể, bao gồm chuyển gói tin đến một cổng cụ thể, thả nó xuống, hoặc gửi nó đến bộ điều khiển phần mềm ngoài đường dẫn.

Có nhiều phiên bản của chuẩn giao thức OpenFlow.Một phiên bản đầu tiên của OpenFlow, phiên bản 1.0, có một bảng hành động khớp, trong đó các mục trong bảng có thể đề cập đến các khớp chính xác trên sự kết hợp của các trường header gói tin (ví dụ: địa chỉ MAC, địa chỉ IP) hoặc mục wildcard (ví dụ: địa chỉ IP hoặc tiền tố địa chỉ MAC). các phiên bản sau của OpenFlow (phiên bản nổi bật nhất là OpenFlow 1.3) thêm các thao tác phức tạp hơn, bao gồm chuỗi bảng, nhưng rất ít nhà cung cấp từng thực hiện các tiêu chuẩn này.

Vì vậy, một số công nghệ đã xuất hiện để giúp lập trình viên dễ dàng thể hiện sự kết hợp phức tạp hơn của các điều kiện (Foster et al., 2011), và thậm chí kết hợp thời gian và các khía cạnh khác vào các quyết định chuyển tiếp (Kim et al., 2015).

Cuối cùng, OpenFlow hóa ra lại là một giao diện rất hạn chế. Nó không được thiết kế với sự điều khiển mạng linh hoạt, mà là một sản phẩm của sự tiện lợi: các thiết bị mạng đã có bảng tra cứu dựa trên TCAM trong các công tắc và OpenFlow, hơn bất kỳ thứ gì khác, là một sáng kiến được định hướng bởi thị trường nhằm mở giao diện cho các bảng này để các chương trình phần mềm bên ngoài có thể viết lên đó. Không lâu sau, các nhà nghiên cứu mạng bắt đầu suy nghĩ liệu có cách nào tốt hơn để thiết kế phần cứng, cho phép điều khiển linh hoạt hơn trên mặt phẳng dữ liệu hay không. Phần tiếp theo sẽ bàn về những tiến bộ trong phần cứng có thể lập trình, và cuối cùng sẽ khiến các công tắc dễ lập trình hơn.

Trong khi đó, việc kiểm soát phần mềm có thể lập trình được, chủ yếu tập trung vào các mạng trung tâm dữ liệu và trung chuyển, cũng đang bắt đầu tìm đường vào mạng di động. Ví dụ, dự án Tái kiến trúc Văn phòng Trung tâm như một Trung tâm dữ liệu (CORD) nhằm phát triển mạng 5G từ các thành phần phần cứng hàng hóa không phân tách và phần mềm mã nguồn mở (Peterson et al., 2019).

# 5.6.3 Mặt phẳng dữ liệu SDN: Phần cứng có thể lập trình

Nhận ra những hạn chế của chipset OpenFlow, một phát triển tiếp theo trong SDN là làm cho phần cứng có thể lập trình được.Một số phát triển trong phần cứng có thể lập trình được, trong cả card giao diện mạng (NIC) và công tắc đã làm cho nó có thể tuỳ chỉnh mọi thứ từ định dạng gói tin đến hành vi chuyển tiếp.

Kiến trúc chung đôi khi được gọi là kiến trúc chuyển mạch độc lập với giao thức. Kiến trúc này liên quan đến một tập hợp cố định các đường ống xử lý, mỗi đường ống có bộ nhớ cho các bảng hành động khớp, một số bộ nhớ thanh ghi, và các thao tác đơn giản như phép cộng (Bosshart et al., 2013 ). Mô hình chuyển tiếp thường được gọi là RMT (Reconfigurable Match Tables), một kiến trúc đường ống lấy cảm hứng từ kiến trúc RISC. Mỗi giai đoạn của đường ống xử lý có thể

đầu trang dựa vào các phép toán số học đơn giản, và ghi lại giá trị vào gói tin. Đường ống xử lý như trong Hình 5-44. Kiến trúc chip bao gồm một bộ phân tích cú pháp có thể lập trình được, một tập hợp các giai đoạn khớp, có trạng thái và có thể thực hiện các tính toán số học trên gói tin, cũng như thực hiện các quyết định chuyển tiếp và thả đơn giản, và một "bộ giải mã", ghi lại giá trị kết quả vào gói tin. Mỗi giai đoạn đọc/sửa đổi có thể sửa đổi cả trạng thái được duy trì

![](images/0df0bd46553108ff7045d166a97620ec552138605fafb1d4af7bd88ab22634e9.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A["Trong gói"] --> B["Trình phân tích cú pháp có thể lập trình"]
B --> C["Trạng thái"]
C --> D["Đọc/Sửa đổi"]
D --> E["Trạng thái"]
E --> F["Đọc/Sửa đổi"]
F --> G["Trạng thái"]
G --> H["Đọc/Sửa đổi"]
H --> I["Bộ phân tích cú pháp có thể lập trình"]
I --> J["Gói Ra"]
```
</details>

Hình 5-44. Đường ống hoạt động khớp có thể cấu hình lại cho mặt phẳng dữ liệu có thể lập trình được.

Mô hình RMT cũng cho phép tuỳ chỉnh định dạng phần đầu gói tin, do đó có thể lưu trữ thông tin bổ sung, ngoài thông tin đơn giản trong tiêu đề giao thức chuẩn, trong mỗi gói tin. RMT cho phép lập trình viên thay đổi các khía cạnh của mặt phẳng dữ liệu phần cứng, mà không cần sửa đổi phần cứng. Lập trình viên có thể chỉ định nhiều bảng khớp với kích thước tuỳ ý, tùy thuộc vào giới hạn tài nguyên tổng thể. Nó cũng cho phép một toán tử đủ linh hoạt để sửa đổi các trường phần đầu tuỳ ý.

Các chipset hiện đại, như Barefoot Tofino chipset, cho phép thực hiện xử lý gói tin tùy chỉnh độc lập với giao thức trên cả đường vào và đường ra gói tin. Như trong Hình 5-45. Khả năng thực hiện xử lý tùy chỉnh trên cả đường vào và đường ra giúp thực hiện phân tích thời gian hàng đợi (ví dụ, gói tin riêng lẻ tốn bao nhiêu thời gian xếp hàng), cũng như đóng gói và dỡ đóng gói tùy chỉnh. Nó cũng cho phép thực hiện quản lý hàng đợi chủ động (ví dụ, RED) trên hàng đợi

Mức độ lập trình này nói chung đã chứng minh hữu ích nhất trong các mạng trung tâm dữ liệu, mà kiến trúc của chúng có thể được hưởng lợi từ mức độ tuỳ biến cao.Mặt khác, mô hình cũng cho phép một số cải tiến và tính năng chung.Ví dụ, mô hình làm cho các gói tin có thể mang thông tin về trạng thái của chính mạng, cho phép các ứng dụng như cái gọi là

![](images/4bf85bcc6b71e9bef411ce1ab7f6b18aa71c76b507c4eb857e46d298888c0640.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Đường ống đi vào"] --> B["Thanh ngang"]
B --> C["Đang xếp hàng"]
C --> D["Đường ống đi ra"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

Hình 5-45. Các đường ống hoạt động khớp nối có thể cấu hình lại ở cả hai hướng vào và ra.

INT (In-band Network Telemetry), một công nghệ cho phép các gói tin mang thông tin về, ví dụ, độ trễ dọc theo mỗi bước nhảy trong đường dẫn mạng.

Các NIC có thể lập trình, các thư viện như Bộ phát triển Mặt phẳng Dữ liệu (DPDK) của Intel, và sự xuất hiện của các đường ống xử lý linh hoạt hơn, như chipset Barefoot Tofino, có thể lập trình bằng ngôn ngữ P4 (Bosshart et al., 2014), giờ đây giúp các nhà khai thác mạng phát triển các giao thức tùy chỉnh và xử lý gói rộng hơn trong chính phần cứng chuyển mạch. P4 là ngôn ngữ cấp cao để lập trình các bộ xử lý gói tin độc lập với giao thức,

# 5.6.4 Đo từ xa mạng có thể lập trình

Một trong những lợi ích quan trọng hơn của SDN là khả năng hỗ trợ đo lường mạng có thể lập trình được.Trong nhiều năm, phần cứng mạng chỉ cho thấy một lượng thông tin hạn chế về lưu lượng mạng, chẳng hạn như tổng hợp

thống kê về lưu lượng mà bộ chuyển mạch mạng thấy (ví dụ, thông qua các tiêu chuẩn như IPFIX). mặt khác, hỗ trợ cho việc bắt giữ mọi gói tin mạng cũng có thể bị cấm, với số lượng lưu trữ và băng thông cần thiết để bắt lưu lượng, cũng như số lượng xử lý cần thiết để phân tích dữ liệu tại một điểm sau đó.Đối với nhiều ứng dụng, cần phải cân bằng giữa độ chi tiết của dấu vết gói tin với khả năng mở rộng của tập hợp IPFIX Cân bằng này là cần thiết để hỗ trợ các nhiệm vụ quản lý mạng như đo hiệu suất ứng dụng và cho các nhiệm vụ quản lý tắc nghẽn mà chúng ta đã thảo luận trước đó.

Phần cứng có thể lập trình như phần cứng chúng ta đã thảo luận ở phần trước có thể cho phép đo lường từ xa linh hoạt hơn. Ví dụ, một xu hướng là cho phép các nhà khai thác thể hiện các truy vấn về lưu lượng mạng bằng các ngôn ngữ lập trình cấp cao bằng các khung như MapReduce (Dean và Ghemawat, 2008 ). Mô hình như vậy, ban đầu được thiết kế để xử lý dữ liệu trên các cụm lớn, cũng tự nhiên cho phép các truy vấn về lưu lượng mạng, ví dụ, bao nhiêu byte hoặc gói được gửi

Một trong những thách thức cuối cùng đối với đo lường từ xa có thể lập trình trong những năm tới là sự phổ biến ngày càng tăng của lưu lượng được mã hóa trên Internet. Một mặt, mã hóa cải thiện tính riêng tư bằng cách khiến những kẻ nghe trộm mạng khó nhìn thấy nội dung lưu lượng người dùng. Tuy nhiên, các nhà khai thác mạng cũng khó quản lý mạng của mình hơn khi họ không thể nhìn thấy nội dung lưu lượng. Một ví dụ như vậy liên quan đến việc theo dõi chất lượng của các luồng video trên Internet. Khi không có mã hóa, nội dung lưu lượng làm cho

# 5.7 LỚP MẠNG TRÊN INTERNET

Giờ là lúc thảo luận chi tiết về lớp mạng Internet. Nhưng trước khi đi vào chi tiết, chúng ta nên xem xét các nguyên tắc đã dẫn dắt việc thiết kế Internet trong quá khứ và khiến nó thành công như ngày nay. Ngày nay, mọi người thường xuyên tìm hiểu về các nguyên tắc và các phương pháp để xây dựng một mạng Internet.

Các nguyên tắc này được liệt kê và thảo luận trong tài liệu RFC 1958, rất đáng để đọc (và nên là bắt buộc đối với tất cả các nhà thiết kế giao thức-với một bài kiểm tra cuối cùng vào cuối khóa ). Tài liệu này dựa rất nhiều vào các ý tưởng được đưa ra bởi Clark (1988) và Saltzer et al. (1984 ). Bây giờ chúng ta sẽ tóm tắt những gì chúng ta cho là 10 nguyên tắc hàng đầu (từ quan trọng nhất đến ít quan trọng nhất).

1. Đảm bảo rằng nó hoạt động. Không hoàn thiện thiết kế hoặc tiêu chuẩn cho đến khi nhiều nguyên mẫu đã giao tiếp thành công với nhau. Thông thường, các nhà thiết kế sẽ viết một tiêu chuẩn dài 1.000 trang, sau đó phê duyệt, sau đó phát hiện ra nó có nhiều lỗi nghiêm trọng và không hoạt động. Sau đó, họ viết phiên bản 1.1 của tiêu chuẩn. Đây không phải là cách làm.
2. Đơn giản hóa. Khi nghi ngờ, hãy sử dụng giải pháp đơn giản nhất. William xứ Occam đã phát biểu nguyên tắc này (dao cạo Occam) vào thế kỷ 14. Sử dụng thuật ngữ hiện đại: các đặc điểm chiến đấu. Nếu một đặc điểm không thực sự cần thiết, hãy loại bỏ nó, đặc biệt nếu có thể đạt được hiệu quả tương tự bằng cách kết hợp các đặc điểm khác.
3. Hãy đưa ra những lựa chọn rõ ràng. Nếu có nhiều cách để thực hiện cùng một việc thì hãy chọn một cách. Nếu có hai hoặc nhiều cách để thực hiện cùng một việc thì sẽ gặp rắc rối. Các tiêu chuẩn thường có nhiều lựa chọn hoặc chế độ hoặc thông số bởi vì nhiều bên có quyền lực nhất định cho rằng cách của họ là tốt nhất. Nhà thiết kế nên kiên quyết chống lại xu hướng này. Chỉ cần nói không.
4. Tận dụng tính mô đun. Nguyên tắc này trực tiếp dẫn đến ý tưởng có các ngăn giao thức, mỗi ngăn có các lớp độc lập với các ngăn khác. Bằng cách này, nếu tình huống đòi hỏi thay đổi một mô đun hoặc một lớp thì các ngăn khác sẽ không bị ảnh hưởng.
5. Dự kiến tính không đồng nhất. Trên bất kỳ mạng lớn nào cũng có thể xuất hiện nhiều loại phần cứng, phương tiện truyền dẫn, ứng dụng khác nhau. Để xử lý được các loại phần cứng, phương tiện truyền dẫn, ứng dụng này, thiết kế mạng phải đơn giản, tổng quát và linh hoạt.
6. Tránh các tuỳ chọn và tham số tĩnh. Nếu các tham số là không thể tránh khỏi (ví dụ: kích thước gói tối đa), tốt nhất là để người gửi và người nhận thoả thuận một giá trị thay vì xác định các tuỳ chọn cố định.
7. Hãy tìm kiếm một thiết kế tốt; nó không cần phải hoàn hảo. Thông thường, các nhà thiết kế có một thiết kế tốt nhưng nó không thể giải quyết được một số trường hợp đặc biệt kỳ lạ nào đó. Thay vì làm hỏng thiết kế, các nhà thiết kế nên chọn thiết kế tốt và đặt gánh nặng làm việc xung quanh nó lên những người có yêu cầu kỳ lạ.
8. Khi gửi phải nghiêm ngặt, khi nhận phải khoan dung. Nói cách khác, chỉ gửi những gói tin tuân thủ nghiêm ngặt các tiêu chuẩn, nhưng phải lường trước được những gói tin có thể không hoàn toàn phù hợp và phải cố gắng xử lý.

9. Hãy nghĩ đến khả năng mở rộng. Nếu hệ thống có thể xử lý hiệu quả hàng triệu máy chủ và hàng tỷ người dùng thì không có cơ sở dữ liệu tập trung nào có thể chấp nhận được và tải phải được phân tán đều nhất có thể trên các nguồn lực sẵn có.
10. Cân nhắc hiệu quả và chi phí. Nếu một mạng lưới hoạt động kém hoặc có chi phí cao, sẽ không ai sử dụng nó.

Bây giờ chúng ta hãy tạm dừng ở những nguyên tắc chung và bắt đầu xem xét chi tiết về lớp mạng của Internet. Trong lớp mạng, Internet có thể được xem như một tập hợp các mạng hoặc Hệ thống tự trị (AS) được kết nối với nhau. Không có cấu trúc thực sự, nhưng có một số xương sống chính tồn tại. Chúng được xây dựng từ các đường băng thông rộng và các bộ định tuyến nhanh.

Mạng lớn nhất trong số các mạng này, nơi mọi người đều kết nối để tiếp cận phần còn lại của Internet, được gọi là mạng Tier 1. Gắn với các mạng này là các ISP (nhà cung cấp dịch vụ Internet) cung cấp truy cập Internet cho gia đình và doanh nghiệp, trung tâm dữ liệu và cơ sở dữ liệu tập trung đầy máy chủ, và các mạng khu vực (cấp trung ). Các trung tâm dữ liệu phục vụ phần lớn nội dung được gửi qua Internet. Gắn với các mạng khu vực là nhiều ISP, mạng LAN tại nhiều trường đại học và công ty và các mạng lân cận khác. Sơ lược về tổ chức bán phân cấp này được trình bày trong Hình 5-46.

![](images/6688481b5430d25bc575b42d265c14a285da037f151b08f66923f89e287b351b.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Xương sống của Hoa Kỳ"] --> B["Các tuyến xuyên Đại Tây Dương được thuê"]
A --> C["Xương sống châu Âu"]
D["Mạng khu vực"] --> E["Cáp"]
D --> F["Mạng gia đình"]
G["5G"] --> H["Mạng di động"]
I["Bộ định tuyến IP"] --> J["Mạng công ty"]
K["Ethernet"] --> L["Mạng"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#ccf,đột quỵ:#333
kiểu D điền:#cfc,đột quỵ:#333
kiểu E điền:#fcc,đột quỵ:#333
kiểu F điền:#fcc,đột quỵ:#333
kiểu G điền:#cff,đột quỵ:#333
kiểu H điền:#ffc,đột quỵ:#333
kiểu tôi điền:#ffc,đột quỵ:#333
kiểu J điền:#ffc,đột quỵ:#333
kiểu K điền:#ffc,đột quỵ:#333
```
</details>

Hình 5-46. Internet là một tập hợp các mạng kết nối với nhau.

Keo gắn toàn bộ Internet với nhau là giao thức lớp mạng, IP (Giao thức Internet). không giống như hầu hết các giao thức lớp mạng cũ hơn, IP là

Một cách tốt để nghĩ về lớp mạng là: công việc của nó là cung cấp một cách vận chuyển tốt nhất (tức là không được đảm bảo) để vận chuyển các gói tin từ nguồn đến đích, không quan tâm đến việc các máy này có trên cùng một mạng hay có các mạng khác ở giữa chúng.

Giao tiếp trên Internet hoạt động như sau. Lớp vận chuyển lấy các luồng dữ liệu và chia chúng ra để chúng có thể được gửi dưới dạng các gói tin IP. Về lý thuyết, mỗi gói tin có thể lên tới 64 KB, nhưng trong thực tế chúng thường không quá 1500 byte (nên chúng vừa với một khung Ethernet ). Các bộ định tuyến IP chuyển tiếp mỗi gói tin qua Internet, theo một đường đi từ bộ định tuyến này sang bộ định tuyến khác, cho đến khi đến đích. Tại điểm đích, lớp mạng chuyển dữ liệu cho lớp vận chuyển, và lớp này chuyển dữ liệu cho quá trình nhận. Khi tất cả các bộ phận cuối cùng đến được máy đích, chúng được lớp mạng lắp ráp lại thành một dữ liệuagram ban đầu. Dữ liệuagram này sau đó được chuyển cho lớp vận chuyển.

Trong ví dụ của Hình 5-46, một gói tin có nguồn gốc từ một máy chủ trên mạng gia đình phải đi qua bốn mạng và một số lượng lớn các bộ định tuyến IP trước khi đến mạng công ty nơi đặt máy chủ đích. Điều này không phải là hiếm trong thực tế, và có nhiều đường dẫn dài hơn. Cũng có nhiều kết nối dư thừa trong Internet, với các xương sống và ISP kết nối với nhau ở nhiều vị trí. Điều này có nghĩa là có nhiều đường dẫn khả thi giữa hai máy chủ. Công việc của các giao thức định tuyến IP là quyết định nên sử dụng đường dẫn nào.

# 5.7.1 Giao thức IP Phiên bản 4

Một điểm thích hợp để bắt đầu nghiên cứu về lớp mạng trên Internet là định dạng của bản thân biểu đồ IP. Biểu đồ IPv4 bao gồm phần đầu trang và phần thân hoặc phần tải trọng. Phần đầu trang có phần cố định 20 byte và phần tùy chọn có độ dài thay đổi. Định dạng phần đầu trang được minh họa trong Hình 5-47. Các bit được truyền từ trái sang phải và từ trên xuống dưới, với bit thứ tự cao của trường Phiên bản đi đầu. (Đây là thứ tự byte mạng " lớn về cuối ". Trên các máy có ít về cuối, chẳng hạn như máy tính Intel x86, cần phải chuyển đổi phần mềm trên cả truyền và nhận.) Nhìn lại, ít về cuối có lẽ là lựa chọn tốt hơn, nhưng vào thời điểm IP được thiết kế, không ai biết nó sẽ thống trị ngành điện toán.

Trường Version theo dõi phiên bản giao thức nào mà dữ liệu này thuộc về. Phiên bản 4 thống trị Internet ngày nay, và đó là nơi chúng ta bắt đầu thảo luận. Bằng cách thêm phiên bản vào đầu mỗi dữ liệu, có thể chuyển đổi giữa các phiên bản trong một thời gian dài. Trên thực tế, IPv6, phiên bản IP tiếp theo, đã được xác định hơn một thập kỷ trước, nhưng chỉ mới bắt đầu được triển khai. Chúng tôi sẽ mô tả nó sau trong phần này. Việc sử dụng nó cuối cùng sẽ bị buộc khi mỗi quốc gia Trung Quốc gần như không còn sử dụng nó nữa.

/$2^{31}$
/
mọi người có một máy tính để bàn, một máy tính xách tay, và một điện thoại IP.Một bên về đánh số, IPv5 là một giao thức luồng thời gian thực thử nghiệm mà không bao giờ được sử dụng rộng rãi.

![](images/3dd7f0f7ed657809d4596131406da533ae6f5c690bcb6955875b800e6e5b1afa.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Phiên bản"] --> B["IHL"]
B --> C["Dịch vụ khác biệt"]
C --> D["Tổng chiều dài"]
E["Identification"] --> F["Fragment offset"]
G["Thời gian tồn tại"] --> H["Giao thức"]
H --> I["Tổng kiểm tra tiêu đề"]
J["Địa chỉ nguồn"] --> K["Địa chỉ đích"]
L["Tùy chọn (0 từ trở lên)"] --> M["..."]
```
</details>

Hình 5-47. Tiêu đề IPv4 (Giao thức Internet phiên bản 4).

Vì độ dài phần đầu không phải là hằng số, cung cấp một trường trong phần đầu, IHL, để cho biết phần đầu dài bao nhiêu, bằng từ 32-bit. Giá trị nhỏ nhất là 5, được áp dụng khi không có tùy chọn nào. Giá trị lớn nhất của trường 4-bit này là 15, giới hạn phần đầu là 60 byte, và trường Tùy chọn là 40 byte. Đối với một số tùy chọn, như ghi lưu lộ trình gói tin đã đi, 40 byte là quá nhỏ, làm cho những tùy chọn đó vô ích.

Trường dịch vụ phân biệt là một trong số ít trường dịch vụ thay đổi (một chút) ý nghĩa trong nhiều năm. Ban đầu, nó được gọi là Loại trường dịch vụ. Nó đã và vẫn được dùng để phân biệt các loại dịch vụ khác nhau. Có thể có nhiều sự kết hợp giữa độ tin cậy và tốc độ. Đối với giọng nói số hóa, giao hàng nhanh hơn giao hàng chính xác. Đối với truyền tập tin, truyền không lỗi quan trọng hơn truyền nhanh. Loại trường dịch vụ cung cấp 3 bit để báo hiệu ưu tiên và 3 bit để báo hiệu liệu máy chủ có quan tâm nhiều hơn đến độ trễ, thông lượng hay độ tin cậy hay không. Tuy nhiên, không ai thực sự biết phải làm gì với các bit này ở bộ định tuyến, nên chúng không được sử dụng trong nhiều năm. Khi các dịch vụ phân biệt được thiết kế, IETF đã bỏ cuộc và tái sử dụng trường này. Giờ, 6 bit trên cùng được dùng để đánh dấu gói tin với loại dịch vụ của nó; chúng ta đã mô tả các dịch vụ được đẩy nhanh và đảm bảo trước đó trong chương này. 2 bit dưới cùng được dùng để mang thông tin thông báo tắc nghẽn rõ ràng, chẳng hạn liệu gói tin có bị tắc nghẽn hay không; chúng ta đã mô tả thông báo tắc nghẽn rõ ràng như một phần của kiểm soát tắc nghẽn trước đó trong chương này.

Tổng chiều dài bao gồm mọi thứ trong dữ liệu-cả tiêu đề và dữ liệu. Chiều dài tối đa là 65.535 byte. Hiện tại, giới hạn trên này có thể chấp nhận được, nhưng với các mạng trong tương lai, có thể cần đến các dữ liệu lớn hơn.

Cần trường Nhận diện để cho phép máy đích xác định gói tin nào mà mảnh mới đến thuộc về. Mọi mảnh của gói tin chứa cùng giá trị Nhận diện.

Tiếp theo là một bit không sử dụng, điều này thật đáng ngạc nhiên, vì bất động sản có sẵn trong tiêu đề IP là cực kỳ khan hiếm. Như một trò đùa Cá tháng Tư, Bellovin (2003) đề xuất sử dụng bit này để phát hiện lưu lượng truy cập độc hại. Điều này sẽ đơn giản hóa đáng kể bảo mật, vì các gói tin có bit " xấu xa " sẽ được biết là đã được gửi bởi kẻ tấn công và có thể bị loại bỏ. Thật không may, bảo mật mạng không đơn giản như vậy, nhưng đó là một thử nghiệm tốt.

Sau đó đến hai trường 1 bit liên quan đến phân mảnh.

/$DF$
/
là viết tắt của Don't Fragment (Đừng phân mảnh ). Nó là lệnh cho bộ định tuyến không được phân mảnh gói tin. Ban đầu, nó được dùng để hỗ trợ các máy chủ không có khả năng ghép các mảnh lại với nhau. Giờ nó được dùng như một phần của quá trình tìm đường đi MTU, gói tin lớn nhất có thể di chuyển dọc theo một đường đi mà không bị phân mảnh. Bằng cách đánh dấu dữ liệuagram bằng dấu ngoặc đơn, nó sẽ được dùng để tìm đường đi của gói tin.

/$DF$
/
bit, người gửi biết nó sẽ đến một trong hai, hoặc một thông báo lỗi sẽ được trả về cho người gửi.

MF là viết tắt của More Fragments (Nhiều mảnh vỡ hơn ). Tất cả các mảnh vỡ trừ mảnh cuối cùng đều có bit này. Cần biết khi nào tất cả các mảnh vỡ của một dữ liệuagram đã đến.

Khoảng bù mảnh cho biết mảnh này thuộc về đâu trong gói hiện tại. Tất cả các mảnh trừ mảnh cuối cùng trong một dữ liệuagram phải là bội số của 8 byte-đơn vị mảnh cơ bản. Vì có 13 bit được cung cấp, có tối đa 8192 mảnh trong mỗi dữ liệuagram, hỗ trợ độ dài gói tối đa lên đến giới hạn của trường Tổng chiều dài. Làm việc cùng nhau, các trường nhận dạng, MF và khoảng bù mảnh được dùng để thực hiện phân mảnh như mô tả trong Mục 5.5.6.

Trường TTL (Thời gian sống) là bộ đếm được dùng để giới hạn thời gian sống của gói tin. Nó được cho là đếm thời gian theo giây, cho phép thời gian sống tối đa là 255 giây. Nó phải được giảm dần mỗi bước nhảy, và được cho là giảm dần nhiều lần khi gói tin được xếp hàng trong một thời gian dài trong bộ định tuyến. Trong thực tế, nó chỉ đếm bước nhảy. Khi nó đạt đến số không, gói tin bị bỏ đi, và gói tin cảnh báo được gởi lại cho máy nguồn. Tính năng này ngăn cản gói tin đi lang thang mãi, nếu không thì có thể xảy ra nếu bảng định tuyến bị hỏng.

Khi lớp mạng đã lắp một gói tin hoàn chỉnh, nó cần biết phải làm gì với nó. Trường Giao thức cho nó biết tiến trình vận chuyển nào cần đưa gói tin vào. TCP là một khả năng, nhưng UDP và vài cái khác cũng vậy. Việc đánh số giao thức là toàn cục trên toàn bộ Mạng. Giao thức và các số được gán khác trước đây được liệt kê trong RFC 1700, nhưng ngày nay chúng được chứa trong một cơ sở dữ liệu trực tuyến đặt tại www.iana.org.

Vì đầu trang chứa thông tin quan trọng như địa chỉ, nó đánh giá tổng kiểm của riêng nó để bảo vệ, tổng kiểm Đầu trang. Thuật toán này cộng tất cả các nửa-từ 16-bit của đầu trang khi đến, dùng số học bổ sung của một người, và lấy bổ sung của kết quả. Vì mục đích của thuật toán này, tổng kiểm Đầu trang được giả định là số không khi đến. Tổng kiểm như thế rất hữu ích để phát hiện lỗi trong khi gói tin đi qua mạng. Ghi chú rằng nó phải được tính lại mỗi bước, vì ít nhất một trường luôn luôn thay đổi (trường Thời gian sống); nhưng mẹo có thể được dùng để tăng tốc độ tính toán.

Địa chỉ nguồn và địa chỉ đích cho biết địa chỉ IP của giao diện mạng nguồn và đích. Chúng ta sẽ thảo luận địa chỉ Mạng trong phần tiếp theo.

Trường Tùy chọn được thiết kế để cung cấp một lối thoát cho phép các phiên bản giao thức tiếp theo thêm vào thông tin không có trong thiết kế gốc, cho phép người thử nghiệm thử ý tưởng mới, và tránh cấp phát các bit đầu vào thông tin ít cần thiết. Các tùy chọn có độ dài thay đổi. Mỗi tùy chọn bắt đầu bằng một mã 1 byte nhận diện tùy chọn đó. Một số tùy chọn được theo sau bởi một trường độ dài tùy chọn 1 byte, và sau đó một hay nhiều byte dữ liệu. Trường Tùy chọn được độn thành bội số của 4 byte. Ban đầu, năm tùy chọn được liệt kê trong Hình 5-48 đã được xác định.

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Security</td><td>Specifies how secret the datagram is</td></tr><tr><td>Strict source routing</td><td>Gives the complete path to be followed</td></tr><tr><td>Loose source routing</td><td>Gives a list of routers not to be missed</td></tr><tr><td>Record route</td><td>Makes each router append its IP address</td></tr><tr><td>Timestamp</td><td>Makes each router append its address and timestamp</td></tr></table>

Hình 5-48. Một số tùy chọn IP.

Tuỳ chọn Security cho biết thông tin bí mật như thế nào.Trên lý thuyết, một bộ định tuyến quân sự có thể sử dụng trường này để chỉ định không định tuyến gói tin qua một số quốc gia nhất định mà quân đội coi là "kẻ xấu." Trên thực tế, tất cả các bộ định tuyến đều bỏ qua nó, vì vậy chức năng thực tế duy nhất của nó là giúp gián điệp tìm thấy những thứ tốt hơn dễ dàng hơn.

Tùy chọn định tuyến nguồn Strict (nguyên gốc Strict) cho đường dẫn hoàn chỉnh từ nguồn đến đích dưới dạng một dãy địa chỉ IP. Cần thiết dữ liệuagram theo đúng tuyến đó. Nó rất hữu ích cho quản lý hệ thống cần gửi gói tin khẩn cấp khi bảng định tuyến bị hỏng, hoặc để đo thời gian hay hiệu suất.

Tùy chọn định tuyến nguồn lỏng lẻo yêu cầu gói tin đi qua danh sách các bộ định tuyến đã ghi rõ, theo thứ tự đã ghi rõ, nhưng nó được phép đi qua các bộ định tuyến khác trên đường đi. Bình thường, tùy chọn này sẽ chỉ cung cấp vài bộ định tuyến, để ép buộc một đường dẫn riêng. Lấy thí dụ, để ép buộc gói tin từ London đến Sydney đi về hướng tây thay vì hướng đông, tùy chọn này có thể chỉ định các bộ định tuyến ở New York, Los Angeles, và Honolulu. Tùy chọn này hữu ích nhất khi các cân nhắc về chính trị hay kinh tế buộc phải đi qua hay tránh một số nước.

Tùy chọn tuyến Ghi nhớ cho mỗi bộ định tuyến dọc theo đường dẫn thêm địa chỉ IP của nó vào trường Tùy chọn. Điều này cho phép quản lý hệ thống tìm lỗi trong thuật toán định tuyến, như: "Tại sao gói tin từ Houston đến Dallas thăm Tokyo trước?" Khi ARPANET được thiết lập đầu tiên, không gói tin nào đi qua hơn chín bộ định tuyến, nên 40 byte tùy chọn là nhiều. Như đã đề cập ở trên, bây giờ nó quá nhỏ.

Cuối cùng, tùy chọn Dấu vết thời gian cũng giống như tùy chọn Tuyến Ghi, ngoại trừ việc ghi địa chỉ IP 32-bit, mỗi bộ định tuyến cũng ghi dấu vết thời gian 32-bit. Tùy chọn này cũng rất hữu ích cho việc đo lường mạng.

Ngày nay, tùy chọn IP không còn được ưa thích. Nhiều bộ định tuyến bỏ qua chúng hoặc xử lý chúng không hiệu quả, nên gạt chúng sang một bên như một trường hợp không phổ biến. Tức là, chúng chỉ được hỗ trợ một phần và hiếm khi được dùng.

# 5.7.2 Địa chỉ IP

Một tính năng xác định của IPv4 là địa chỉ 32-bit của nó. Mọi máy chủ và bộ định tuyến trên Mạng có địa chỉ IP có thể dùng trong trường địa chỉ nguồn và địa chỉ đích của gói tin IP. Cần chú ý rằng địa chỉ IP không thật sự chỉ máy chủ. Nó thật sự chỉ giao diện mạng, nên nếu máy chủ ở trên hai mạng, nó phải có hai địa chỉ IP. Tuy nhiên, trong thực tế, phần lớn máy chủ ở trên một mạng, nên có một địa chỉ IP. Ngược lại, bộ định tuyến có nhiều giao diện nên có nhiều địa chỉ IP.

# Tiền tố

Địa chỉ IP có thứ bậc, không giống địa chỉ Ethernet. Mỗi địa chỉ 32-bit bao gồm một phần mạng có độ dài thay đổi trong các bit trên cùng và một phần máy trong các bit dưới cùng. Phần mạng có cùng giá trị cho mọi máy trên một mạng, như mạng LAN Ethernet. Điều này có nghĩa là một mạng tương ứng với một khối không gian địa chỉ IP liền kề. Khối này được gọi là tiền tố.

Địa chỉ IP được ghi bằng ký hiệu thập phân chấm. Trong định dạng này, mỗi byte trong 4 được ghi bằng số thập phân, từ 0 đến 255. Lấy thí dụ, địa chỉ thập lục phân 32-bit 80D00297 được ghi là 128.208.2.151. Tiền tố được ghi bằng cách ghi địa chỉ IP thấp nhất trong khối và kích cỡ của khối. Kích cỡ được xác định bằng số bit trong phần mạng; các bit còn lại trong phần máy có thể thay đổi. Có nghĩa là kích cỡ phải là lũy thừa hai. Theo quy ước, nó được ghi sau địa chỉ IP tiền tố dưới dạng dấu gạch chéo theo sau là độ dài theo bit của phần mạng. Trong ví dụ của chúng ta, nếu tiền tố chứa một ký tự dấu chấm, thì nó sẽ được ghi sau địa chỉ IP tiền tố.

/$2^8$
/
địa chỉ và do đó để lại 24 bit cho phần mạng, nó được viết là 128.208.2.0/24.

Vì độ dài tiền tố không thể suy ra chỉ từ địa chỉ IP, giao thức định tuyến phải mang tiền tố này đến bộ định tuyến. Đôi khi tiền tố được mô tả đơn giản bằng độ dài của chúng, như trong "/16" được phát âm là "slash 16." Độ dài của tiền tố tương ứng với một mặt nạ nhị phân gồm 1s trong phần mạng. Khi viết ra theo cách này, nó được gọi là mặt nạ mạng con. Nó có thể được VÀ với địa chỉ IP để trích xuất chỉ phần mạng. Đối với ví dụ của chúng ta,

Địa chỉ phân cấp có những ưu điểm và nhược điểm đáng kể. Ưu điểm chính của tiền tố là bộ định tuyến có thể chuyển tiếp gói tin chỉ dựa trên phần mạng của địa chỉ, miễn là mỗi mạng có một khối địa chỉ duy nhất. Phần máy chủ không quan trọng gì với bộ định tuyến vì tất cả máy chủ trên mạng đều có một khối địa chỉ duy nhất.

![](images/66d2b11c41941e761f8af7c2f9af265de643f7fa91056d01ade09c9dba1ef079.jpg)

<chi tiết>
<summary>text_image</summary>

32 bit
Độ dài tiền tố = L bit
32 - L bit
Máy chủ mạng
Mạng con
mặt nạ 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0
</details>

Hình 5-49. Tiền tố IP và mặt nạ mạng con.

Khi các gói tin được gửi đi đến mạng mà chúng được gửi đến, chúng sẽ được chuyển tiếp đến đúng máy chủ. Điều này làm cho các bảng định tuyến nhỏ hơn nhiều so với khi chúng được gửi đến. Hãy xem số máy chủ trên Internet đang tiến gần đến một tỷ. Đó sẽ là một bảng rất lớn cho mỗi bộ định tuyến giữ lại. Tuy nhiên, bằng cách sử dụng hệ thống phân cấp, các bộ định tuyến chỉ cần giữ các tuyến cho khoảng 300.000 tiền tố.

Mặc dù dùng hệ thống phân cấp cho phép quy mô định tuyến Internet, nó có hai nhược điểm. Thứ nhất, địa chỉ IP của máy chủ phụ thuộc vào vị trí của nó trong mạng. Địa chỉ Ethernet có thể được dùng ở bất cứ đâu trên thế giới, nhưng mỗi địa chỉ IP thuộc về một mạng riêng, và các bộ định tuyến sẽ chỉ có khả năng chuyển các gói tin đến địa chỉ đó vào mạng. Cần thiết các thiết kế như địa chỉ IP di động để hỗ trợ các máy chủ di chuyển giữa các mạng nhưng muốn giữ nguyên địa chỉ IP.

Nhược điểm thứ hai là hệ thống phân cấp này lãng phí rất nhiều địa chỉ, trừ khi được quản lý cẩn thận. Nếu các địa chỉ được gán cho mạng trong những khối (quá) lớn, sẽ có (nhiều) địa chỉ được gán nhưng không được sử dụng. Việc gán địa chỉ này sẽ không quan trọng lắm nếu có nhiều địa chỉ để gán. Tuy nhiên, hơn hai thập kỷ trước, người ta nhận ra rằng sự phát triển vượt bậc của Internet đã nhanh chóng làm cạn kiệt không gian địa chỉ tự do. IPv6 là giải pháp cho sự thiếu hụt này, nhưng cho đến khi nó được triển khai rộng rãi, sẽ có áp lực rất lớn trong việc gán địa chỉ IP để chúng được sử dụng rất hiệu quả.

# Mạng con

Số hiệu mạng được quản lý bởi một tập đoàn phi lợi nhuận có tên ICANN (Internet Corporation for Assigned Names and Numbers) để tránh xung đột. Đổi lại, ICANN đã ủy quyền một phần không gian địa chỉ cho các cơ quan chức năng khu vực khác nhau, nơi phân phát địa chỉ IP cho các nhà mạng và các công ty khác. Đây là quá trình một công ty được phân bổ một khối địa chỉ IP.

Tuy nhiên, quá trình này chỉ là khởi đầu của câu chuyện, vì việc gán địa chỉ IP đang diễn ra khi các công ty phát triển. Chúng ta đã nói rằng định tuyến theo tiền tố đòi hỏi tất cả các máy chủ trong mạng phải có cùng số mạng. Đặc tính này có thể gây ra vấn đề khi mạng phát triển. Ví dụ, hãy xem xét một trường đại học bắt đầu với tiền tố /16 của chúng ta để Bộ Khoa học Máy tính sử dụng cho các công ty.

Một năm sau, Bộ Kỹ thuật Điện muốn truy cập Internet. Bộ Nghệ thuật cũng sớm làm theo. Các phòng ban này nên sử dụng địa chỉ IP nào? Để có thêm các khối, đòi hỏi phải đi ra ngoài trường đại học và có thể tốn kém hoặc bất tiện. Hơn nữa, /16 đã được phân bổ có đủ địa chỉ cho hơn 60.000 máy chủ. Nó có thể được dự định để cho phép tăng trưởng đáng kể, nhưng cho đến khi điều đó xảy ra, sẽ lãng phí nếu phân bổ thêm các khối địa chỉ IP cho cùng một trường đại học. Một tổ chức khác là cần thiết.

Giải pháp là cho phép khối địa chỉ được chia thành nhiều phần để sử dụng nội bộ như nhiều mạng, trong khi vẫn hoạt động như một mạng duy nhất với thế giới bên ngoài.Điều này được gọi là subnetting và các mạng (như mạng LAN Ethernet) là kết quả của việc chia một mạng lớn hơn được gọi là subnets.Như chúng tôi đã đề cập trong Chương 1, bạn nên biết rằng cách sử dụng thuật ngữ mới này mâu thuẫn với cách sử dụng cũ của " subnet ", có nghĩa là tập hợp tất cả các bộ định tuyến và đường truyền thông trong mạng.

Hình 5-50 cho thấy mạng con có thể giúp ích như thế nào trong ví dụ của chúng ta. Khối đơn /16 đã được chia thành nhiều phần. Sự chia này không cần phải chẵn lẻ, nhưng mỗi phần phải được căn chỉnh sao cho bất kỳ bit nào cũng có thể được sử dụng ở phần máy chủ thấp hơn. Trong trường hợp này, một nửa khối (a /17) được phân bổ cho Bộ Khoa học Máy tính, một phần tư được phân bổ cho Bộ Kỹ thuật Điện (a /18) và một phần tám còn lại (a /19) được phân bổ cho Bộ Nghệ thuật. Phần tám còn lại không được phân bổ. Một cách khác để xem khối được phân chia như thế nào là nhìn vào các tiền tố thu được khi viết bằng ký hiệu nhị phân:

<table><tr><td>Computer Science:</td><td>10000000</td><td>11010000</td><td>1|xxxxxxxx</td><td>xxxxxxxx</td></tr><tr><td>Electrical Eng.:</td><td>10000000</td><td>11010000</td><td>00|xxxxxxxx</td><td>xxxxxxxx</td></tr><tr><td>Art:</td><td>10000000</td><td>11010000</td><td>011|xxxxx</td><td>xxxxxxxx</td></tr></table>

Ở đây, thanh dọc (l) cho thấy ranh giới giữa số mạng con và phần máy chủ.

![](images/5edd8b8bfb0b05af49398f219a709226932ec84060306b777fa363d6d6baa9be.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
EE["EE"] -->|128.208.0.0/18| R["Bộ định tuyến"]
CS["CS"] -->|128.208.128.0/17| R
Nghệ thuật["Nghệ thuật"] -->|128.208.96.0/19| R
R -->|128.208.0.0/16 (đến Internet)| Internet
```
</details>

Hình 5-50. Chia một tiền tố IP thành các mạng riêng với việc netting con.

Khi một gói tin đi vào bộ định tuyến chính, làm thế nào bộ định tuyến biết được mạng con nào để gửi nó đến? Đây là nơi chi tiết của tiền tố của chúng tôi đến. Một cách

Nhưng điều này sẽ làm suy yếu lợi ích mở rộng quy mô chính mà chúng ta nhận được từ việc sử dụng hệ thống phân cấp. Thay vào đó, các bộ định tuyến chỉ cần biết mặt nạ mạng con cho các mạng trong khuôn viên trường.

Khi gói tin đến, bộ định tuyến xem địa chỉ đích của gói tin và kiểm tra nó thuộc về mạng con nào. Bộ định tuyến có thể làm điều này bằng cách VÀ dùng mặt nạ cho địa chỉ đích cho mỗi mạng con và kiểm tra xem kết quả có phải là tiền tố tương ứng. Lấy thí dụ, xem xét gói tin dành cho địa chỉ IP 128.208.2.151. Để xem nó có dành cho Bộ Khoa học Máy tính hay không, chúng tôi VÀ với 255.255.128.0 lấy 17 bit đầu tiên (là 128.208.0.0) và xem chúng có khớp với địa chỉ tiền tố (là 128.208.128.0) hay không. Chúng không khớp. Kiểm tra 18 bit đầu tiên cho Bộ Kỹ thuật Điện, chúng tôi nhận được 128.208.0.0 khi VÀ dùng mặt nạ mạng con. Điều này khớp với địa chỉ tiền tố, vậy gói tin được chuyển tiếp vào giao diện dẫn đến mạng Kỹ thuật Điện.

Các phân chia mạng con có thể được thay đổi sau này nếu cần thiết, bằng cách cập nhật tất cả mặt nạ mạng con tại các bộ định tuyến bên trong trường đại học.Bên ngoài mạng, không nhìn thấy mạng con, vì vậy phân bổ một mạng con mới không yêu cầu liên hệ với ICANN hoặc thay đổi bất kỳ cơ sở dữ liệu bên ngoài nào.

# CIDR—Định tuyến giữa các miền không phân loại

Ngay cả khi các khối địa chỉ IP được phân bổ để các địa chỉ được sử dụng hiệu quả, vẫn còn một vấn đề tồn tại: bùng nổ bảng định tuyến.

Các bộ định tuyến trong các tổ chức nằm ở rìa mạng, chẳng hạn như trường đại học, cần có một mục cho mỗi mạng con, cho phép bộ định tuyến sử dụng đường dẫn nào để đến mạng đó. Đối với các tuyến đến các điểm đến bên ngoài tổ chức, chúng có thể sử dụng quy tắc mặc định đơn giản là gửi các gói tin trên đường dẫn đến nhà cung cấp dịch vụ Internet, nơi kết nối tổ chức với phần còn lại của Internet. Các địa chỉ đích đến khác phải ở đâu đó ngoài kia.

Các bộ định tuyến lõi trong các ISP và các xương sống ở giữa Internet không có thứ xa xỉ như vậy. Chúng phải biết đường đi đến mọi mạng và không có mặc định đơn giản nào có thể hoạt động. Những bộ định tuyến lõi này được cho là nằm trong vùng không mặc định của Internet. Không ai thực sự biết có bao nhiêu mạng được kết nối với Internet, nhưng con số này là một con số lớn, có lẽ ít nhất là một triệu. Điều này có thể tạo ra một bảng rất lớn. Nó có thể không lớn theo tiêu chuẩn máy tính, nhưng bạn biết rằng các bộ định tuyến phải thực hiện tra cứu trong bảng này để chuyển tiếp mọi gói tin, và các bộ định tuyến ở các ISP lớn có thể chuyển tiếp hàng triệu gói tin mỗi giây. Phần cứng chuyên dụng và bộ nhớ nhanh là cần thiết để xử lý gói tin ở tốc độ này, chứ không phải là một máy tính đa năng.

Thêm vào đó, thuật toán định tuyến yêu cầu mỗi bộ định tuyến trao đổi thông tin về địa chỉ nó có thể tới với bộ định tuyến khác. Bảng càng lớn, càng cần truyền đạt và xử lý nhiều thông tin hơn. Việc xử lý tăng ít nhất theo tuyến tính với kích cỡ bảng. Truyền đạt nhiều hơn làm tăng khả năng

Một số bộ phận sẽ bị mất, ít nhất là tạm thời, có thể dẫn đến sự mất ổn định định tuyến.

Vấn đề bảng định tuyến có thể được giải quyết bằng cách đi đến một hệ thống phân cấp sâu hơn, như mạng điện thoại. Ví dụ, mỗi địa chỉ IP chứa một quốc gia, tiểu bang/tỉnh, thành phố, mạng và trường máy chủ có thể hoạt động. Sau đó mỗi bộ định tuyến sẽ chỉ cần biết cách đến từng quốc gia, tiểu bang hoặc tỉnh trong nước của mình, thành phố trong tiểu bang hoặc tỉnh của mình và các mạng trong thành phố của mình. Thật không may, giải pháp này sẽ yêu cầu nhiều hơn 32 bit cho địa chỉ IP và sẽ sử dụng địa chỉ không hiệu quả (và Liechtenstein sẽ có nhiều bit trong địa chỉ của mình như Hoa Kỳ).

May mắn thay, có một điều chúng ta có thể làm để giảm kích thước bảng định tuyến. Chúng ta có thể áp dụng cách nhìn tương tự như mạng con: các bộ định tuyến ở các vị trí khác nhau có thể biết về một địa chỉ IP nhất định thuộc về các tiền tố có kích thước khác nhau. Tuy nhiên, thay vì chia khối địa chỉ thành các mạng con, ở đây chúng ta kết hợp nhiều tiền tố nhỏ thành một tiền tố lớn hơn. Quá trình này được gọi là kết tập tuyến. Tiền tố lớn hơn thu được đôi khi được gọi là siêu mạng, trái ngược với mạng con là sự phân chia các khối địa chỉ.

Với tập hợp, địa chỉ IP được chứa trong các tiền tố có kích thước khác nhau.Địa chỉ IP tương tự mà một bộ định tuyến xử lý như một phần của / 22 (một khối chứa

/$2^{10}$
/
địa chỉ) có thể được xử lý bởi một bộ định tuyến khác như là một phần của / 20 lớn hơn (có chứa

/$2^{12}$
/
địa chỉ) Tùy thuộc vào mỗi bộ định tuyến có thông tin tiền tố tương ứng. Thiết kế này hoạt động với việc lưới phụ và được gọi là CIDR (Định tuyến liên miền không hạng), được phát âm là "máy bay lượn", như trong đồ uống. Phiên bản gần đây nhất của nó được chỉ định trong RFC 4632 (Fuller và Li, 2006). Tên làm nổi bật sự tương phản với các địa chỉ mã hoá cấp bậc với các lớp, mà chúng tôi sẽ mô tả ngắn gọn.

Để làm cho CIDR dễ hiểu hơn, chúng ta hãy xem xét một ví dụ trong đó một khối 8192 địa chỉ IP có sẵn bắt đầu từ 194.24.0.0. Giả sử Đại học Cambridge cần 2048 địa chỉ và được gán các địa chỉ từ 194.24.0.0 đến 194.24.7.255, cùng với mặt nạ 255.255.248.0. Đây là tiền tố /21. Tiếp theo, Đại học Oxford yêu cầu 4096 địa chỉ. Vì một khối 4096 địa chỉ phải nằm chính xác trên ranh giới 4096 byte, nên không thể cho Oxford địa chỉ bắt đầu từ 194.24.8.0. Thay vào đó, nó được gán 194.24.16.0 đến 194.24.31.255, cùng với mặt nạ 255.255.240.0. Cuối cùng, Đại học Edinburgh yêu cầu 1024 địa chỉ và sau đó được gán địa chỉ từ 194.24.8.0 đến 194.24.11.255 và cả mặt nạ 255.255.252.0. Các phép gán này được tóm tắt trong Hình 5-51.

Tất cả các bộ định tuyến trong vùng không mặc định bây giờ được thông báo về địa chỉ IP trong ba mạng. Các bộ định tuyến gần các trường đại học có thể cần gửi trên một đường đi khác nhau cho mỗi tiền tố, vì vậy chúng cần một mục cho mỗi tiền tố trong bảng định tuyến của chúng. Một ví dụ là bộ định tuyến ở London trong Hình 5-52.

Bây giờ chúng ta hãy xem xét ba trường đại học này từ quan điểm của một bộ định tuyến xa ở New York. Tất cả các địa chỉ IP trong ba tiền tố nên được gửi từ New York (hoặc Hoa Kỳ nói chung) đến London. Quá trình định tuyến ở London

<table><tr><td>University</td><td>First address</td><td>Last address</td><td>How many</td><td>Prefix</td></tr><tr><td>Cambridge</td><td>194.24.0.0</td><td>194.24.7.255</td><td>2048</td><td>194.24.0.0/21</td></tr><tr><td>Edinburgh</td><td>194.24.8.0</td><td>194.24.11.255</td><td>1024</td><td>194.24.8.0/22</td></tr><tr><td>(Available)</td><td>194.24.12.0</td><td>194.24.15.255</td><td>1024</td><td>194.24.12.0/22</td></tr><tr><td>Oxford</td><td>194.24.16.0</td><td>194.24.31.255</td><td>4096</td><td>194.24.16.0/20</td></tr></table>

Hình 5-51. Một tập hợp các bài tập địa chỉ IP.

![](images/62f57134610b2eb5428397ab73334ef3fa292da1c4d2cbb01bdc360fe78dc56a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["New York\n192.24.0.0/19 (1 tiền tố tổng hợp)"] --> B["London\n(3 tiền tố)"]
B --> C["192.24.0.0/21"] --> D["Cambridge"]
B --> E["192.24.16.0/20"] --> F["Oxford"]
B --> G["192.24.8.0/22"] --> H["Edinburgh"]
```
</details>

Hình 5-52. Tổng hợp các tiền tố IP.

nhận thấy điều này và kết hợp ba tiền tố thành một mục nhập tổng hợp duy nhất cho tiền tố 194.24.0.0/19 mà nó chuyển đến bộ định tuyến New York. Tiền tố này chứa 8K địa chỉ và bao gồm ba trường đại học và 1024 địa chỉ chưa được phân phối. Bằng cách sử dụng tập hợp, ba tiền tố đã được giảm xuống còn một, giảm các tiền tố mà bộ định tuyến New York phải được thông báo và các mục bảng định tuyến trong bộ định tuyến New York.

Khi sự tập hợp được bật, nó là một tiến trình tự động. Nó phụ thuộc vào tiền tố nào được đặt ở đâu trên Mạng, không phụ thuộc vào hành động của quản trị viên gán địa chỉ cho mạng. Sự tập hợp được dùng nhiều trên Mạng, có thể giảm kích cỡ của bảng bộ định tuyến xuống khoảng 200.000 tiền tố.

Thêm một thay đổi nữa, các tiền tố được phép chồng lên nhau. Quy tắc là gói tin được gửi theo hướng của tuyến đường riêng nhất, hay tiền tố khớp dài nhất có địa chỉ IP ít nhất. Định tuyến tiền tố khớp dài nhất cung cấp một mức độ linh hoạt hữu ích, như đã thấy trong hành vi của bộ định tuyến ở New York trong Hình 5-53. Bộ định tuyến này vẫn còn dùng một tiền tố tổng hợp duy nhất để gửi lưu lượng cho ba trường đại học đến London. Tuy nhiên, khối địa chỉ sẵn có trước đây bên trong tiền tố này hiện nay đã được phân bổ cho một mạng ở San Francisco. Một khả năng là bộ định tuyến New York giữ bốn tiền tố, gửi gói tin cho ba trong số chúng đến một nhà cung cấp dịch vụ mạng ở New York.

Luân Đôn và gói tin thứ tư đến San Francisco. Thay vào đó, định tuyến tiền tố khớp dài nhất có thể xử lý chuyển tiếp này với hai tiền tố được hiển thị. Một tiền tố tổng thể được dùng để điều hướng lưu lượng cho toàn bộ khối đến Luân Đôn. Một tiền tố đặc trưng hơn cũng được dùng để điều hướng một phần của tiền tố lớn hơn đến San Francisco. Với quy tắc tiền tố khớp dài nhất, địa chỉ IP trong mạng San Francisco sẽ được gửi trên đường dẫn đi đến San Francisco, và mọi địa chỉ IP khác trong tiền tố lớn hơn sẽ được gửi đến Luân Đôn.

![](images/69129ad2a07060d1b07d3317d0dd62796b832d8a2ac90fd669ee17e105fb1ad6.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["San Francisco"] -->|192.24.12.0/22| B["New York"]
B -->|192.24.0.0/19| C["Luân Đôn"]
C -->|192.24.8.0/22| D["Kết thúc"]
A -->|192.24.12.0/22| A
B -->|192.24.0.0/19| B
C -->|192.24.0.0/21| C
D -->|192.24.16.0/20| D
```
</details>

Hình 5-53. Tiền tố định tuyến khớp dài nhất tại bộ định tuyến New York.

Về mặt khái niệm, CIDR hoạt động như sau. Khi một gói tin được đưa vào, bảng định tuyến được quét để xác định xem đích đến có nằm trong tiền tố hay không. Có thể nhiều mục nhập với độ dài tiền tố khác nhau sẽ khớp, trong trường hợp đó mục nhập có tiền tố dài nhất được sử dụng. Do đó, nếu có sự khớp với mặt nạ /20 và mặt nạ /24, mục nhập /24 được dùng để tra cứu dòng đi cho gói tin. Tuy nhiên, quá trình này sẽ tẻ nhạt nếu bảng thực sự được quét mục nhập bằng

# Địa chỉ phân loại và đặc biệt

Để giúp bạn hiểu rõ hơn tại sao CIDR lại hữu ích đến vậy, chúng ta sẽ liên hệ ngắn gọn với thiết kế có trước nó. Trước năm 1993, địa chỉ IP được chia thành năm loại được liệt kê trong Hình 5-54. Sự phân bổ này được gọi là địa chỉ học thuật.

Định dạng lớp A, B, và C cho phép lên đến 128 mạng với mỗi máy 16 triệu, 16.384 mạng với mỗi máy lên đến 65.536, và 2 triệu mạng (v. d. mạng LAN) với mỗi máy lên đến 256 (mặc dù một vài trong số này là đặc biệt). Cũng được hỗ trợ là multicast (định dạng lớp D), trong đó một dữ liệuagram được hướng đến nhiều máy. Địa chỉ bắt đầu với 1111 được dành riêng để dùng trong tương lai. Chúng có giá trị để dùng bây giờ, nếu không còn không gian địa chỉ IPv4. Không may là nhiều máy sẽ không chấp nhận địa chỉ này là hợp lệ, vì chúng đã bị cấm quá lâu, và khó dạy các máy cũ mẹo mới.

Đây là một thiết kế phân cấp, nhưng không giống như CIDR kích thước của các khối địa chỉ là cố định. Hơn 2 tỷ địa chỉ 21 bit tồn tại, nhưng tổ chức không gian địa chỉ

![](images/a1c3d0df85579b6b48a3f71b0ade2e2fcf3bdad05d5052bdb566254a3c56d2ac.jpg)

<chi tiết>
<tóm tắt>khác</tóm tắt>

| Lớp | 0 | Mạng | Máy chủ |
|-------|---|----------|------|
| A | 0 | Mạng | Máy chủ |
| B | 10 | Mạng | Máy chủ |
| C | 110 | Mạng | Máy chủ |
| D | 1110 | Địa chỉ đa đường | 224.0.0.0 đến 239.255.255.255 |
| E | 1111 | Dành cho việc sử dụng trong tương lai | 240.0.0.0 to 255.255.255.255 |
</details>

Hình 5-54. Các định dạng địa chỉ IP.

Trong một số trường hợp, mạng lưới loại B có thể tiêu tốn hàng triệu địa chỉ. Đặc biệt, kẻ xấu thực sự là mạng lưới loại B. Đối với hầu hết các tổ chức, một mạng lưới loại A với 16 triệu địa chỉ là quá lớn, và một mạng lưới loại C với 256 địa chỉ là quá nhỏ. Một mạng lưới loại B với 65.536 địa chỉ là vừa đủ. Trong văn hóa Internet, tình huống này được gọi là vấn đề ba con gấu như trong Goldilocks and the Three Bears (Southey, 1848).

Tuy nhiên, trên thực tế, một địa chỉ lớp B là quá lớn đối với hầu hết các tổ chức. Các nghiên cứu đã chỉ ra rằng hơn một nửa số mạng lớp B có ít hơn 50 máy chủ. Một mạng lớp C có thể đã làm được việc đó, nhưng chắc chắn mọi tổ chức yêu cầu một địa chỉ lớp B đều nghĩ rằng một ngày nào đó nó sẽ vượt xa trường máy chủ 8-bit. Nhìn lại, có lẽ tốt hơn là để các mạng lớp C sử dụng 10 bit thay vì 8 bit cho số máy chủ, cho phép 1022 máy chủ trên một mạng. Nếu điều này xảy ra, hầu hết các tổ chức có lẽ sẽ quyết định sử dụng một mạng lớp C, và sẽ có nửa triệu mạng như vậy (so với chỉ 16.384 mạng lớp B).

Khó có thể trách các nhà thiết kế Internet vì đã không cung cấp nhiều địa chỉ lớp B (và nhỏ hơn ). Vào thời điểm quyết định tạo ra ba lớp học, Internet là mạng lưới nghiên cứu kết nối các trường đại học nghiên cứu lớn ở Mỹ (cộng với một số lượng rất nhỏ các công ty và trang web quân sự đang nghiên cứu mạng lưới).

"Tại sao họ không đưa số hành tinh vào số điện thoại?" Nhưng vào thời điểm đó, nó dường như không cần thiết.

Để giải quyết những vấn đề này, mạng con được giới thiệu để gán linh hoạt các khối địa chỉ trong một tổ chức. Sau đó, CIDR được thêm vào để giảm kích thước của bảng định tuyến toàn cục. Ngày nay, các bit chỉ ra liệu một địa chỉ IP thuộc về mạng lớp A, B hay C không còn được sử dụng, mặc dù các tài liệu tham khảo về các lớp này vẫn còn phổ biến.

Để thấy việc bỏ lớp làm cho chuyển tiếp phức tạp hơn như thế nào, hãy xem nó đơn giản như thế nào trong hệ thống lớp cũ. Khi một gói tin đến bộ định tuyến, một bản sao địa chỉ IP được dịch sang phải 28 bit để cho ra một lớp số 4-bit. Một nhánh 16 chiều sau đó sắp xếp gói tin vào lớp A, B, C (và D và E ), với tám trường hợp cho lớp A, bốn trường hợp cho lớp B, và hai trường hợp cho lớp C. Mã cho mỗi lớp sau đó che dấu số mạng 8-, 16-, hay 24-bit và căn chỉnh nó sang phải thành một từ 32-bit. Số mạng sau đó được tra trong bảng A, B, hay C, thường bằng cách lập chỉ mục cho mạng A và B và băm cho mạng C. Khi tìm thấy mục nhập, dòng đi có thể được tra và gói tin được chuyển tiếp. Việc này đơn giản hơn nhiều so với thao tác tiền tố khớp dài nhất, không còn có thể dùng tra tìm bảng đơn giản nữa, vì địa chỉ IP có thể có tiền tố có độ dài bất kỳ.

Địa chỉ lớp D tiếp tục được sử dụng trong Internet cho multicast. Trên thực tế, có thể chính xác hơn để nói rằng chúng đang bắt đầu được sử dụng cho multicast, vì Internet multicast đã không được triển khai rộng rãi trong quá khứ.

Ngoài ra còn có một số địa chỉ khác có ý nghĩa đặc biệt, như được minh hoạ trong Hình 5-55. Địa chỉ IP 0.0.0.0, địa chỉ thấp nhất, được sử dụng bởi các máy chủ khi chúng được khởi động. Nó có nghĩa là " mạng này " hoặc " máy chủ này ". Địa chỉ IP với 0 là số mạng tham chiếu đến mạng hiện tại. Những địa chỉ này cho phép các máy tính tham chiếu đến mạng của chính chúng mà không cần biết số của nó (nhưng chúng phải biết mặt nạ mạng để biết bao nhiêu 0 được bao gồm).

# NAT—Dịch địa chỉ mạng

Địa chỉ IP rất hiếm. Một ISP có thể có địa chỉ /16, cho nó 65.534 số máy chủ có thể sử dụng. Nếu nó có nhiều khách hàng hơn thế, nó gặp vấn đề. Trên thực tế, với địa chỉ 32-bit, chỉ có

/$2^{32}$
/
trong số họ và tất cả đều biến mất.

![](images/294379529524f8e0f5103c80c2018bd37a124d64e7f0ddb59292f7ac78087d98.jpg)

<chi tiết>
<summary>text_image</summary>

0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
Chủ nhà này
0 0... 0 0 Máy chủ Một máy chủ trên mạng này
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
Phát sóng trên
mạng cục bộ
Mạng 1 1 1 1... 1 1 1 1 Phát sóng trên một
mạng xa
127 (Bất cứ thứ gì) Vòng lặp ngược
</details>

Hình 5-55. Địa chỉ IP đặc biệt.

Sự khan hiếm này đã dẫn đến các kỹ thuật sử dụng địa chỉ IP một cách tiết kiệm.Một cách tiếp cận là tự động gán địa chỉ IP cho một máy tính khi nó đang hoạt động và sử dụng mạng, và lấy lại địa chỉ IP khi máy chủ trở nên không hoạt động.Địa chỉ IP sau đó có thể được gán cho một máy tính khác trở nên hoạt động.Theo cách này, một địa chỉ / 16 duy nhất có thể xử lý tới 65.534 người dùng đang hoạt động.

Chiến lược này có hiệu quả trong một số trường hợp, ví dụ như đối với mạng quay số, điện thoại di động và các máy tính khác tạm thời không hoạt động hoặc bị tắt nguồn. Tuy nhiên, nó không hiệu quả đối với khách hàng doanh nghiệp. Nhiều máy tính trong doanh nghiệp được dự kiến sẽ hoạt động liên tục. Một số là máy của nhân viên, được sao lưu vào ban đêm, và một số là máy chủ có thể phải phục vụ yêu cầu từ xa ngay lập tức. Các doanh nghiệp này có đường truy cập luôn cung cấp kết nối với phần còn lại của Internet.

Tình trạng này càng ngày càng áp dụng cho những người dùng gia đình đăng ký ADSL hay Internet qua cáp, vì không có phí kết nối theo giờ (như trước đây) mà chỉ có phí cố định hàng tháng ). Nhiều người trong số những người này có hai hoặc nhiều máy tính ở nhà, thường là mỗi người trong gia đình một máy và họ đều muốn được trực tuyến mọi lúc. Giải pháp là kết nối tất cả các máy tính vào mạng lưới gia đình thông qua mạng LAN và gắn một bộ định tuyến (không dây ). Bộ định tuyến sau đó kết nối với ISP. Từ quan điểm của ISP, gia đình giờ đây cũng giống như một doanh nghiệp nhỏ với một số ít máy tính. Chào mừng đến với Jones, Inc. Với những kỹ thuật chúng ta đã thấy cho đến nay, mỗi máy tính phải có địa chỉ IP riêng cả ngày. Đối với một ISP với hàng nghìn khách hàng, đặc biệt là khách hàng doanh nghiệp và gia đình giống như các doanh nghiệp nhỏ, nhu cầu về địa chỉ IP có thể nhanh chóng vượt quá khối lượng có sẵn.

Vấn đề hết địa chỉ IP không phải là vấn đề lý thuyết có thể xảy ra ở một thời điểm nào đó trong tương lai xa. Nó đang xảy ra ngay tại đây và ngay bây giờ. Giải pháp lâu dài là để toàn bộ Internet chuyển sang IPv6, có địa chỉ 128 bit. Quá trình chuyển đổi này diễn ra chậm chạp, nhưng sẽ mất nhiều năm trước khi hoàn tất. Để vượt qua, cần phải sửa nhanh. Sửa nhanh được sử dụng rộng rãi ngày nay dưới dạng NAT (Network Address).

Dịch), được mô tả trong RFC 3022 và chúng tôi sẽ tóm tắt dưới đây. Để biết thêm thông tin, xem Dutcher (2001).

Ý tưởng cơ bản đằng sau NAT là để ISP chỉ định cho mỗi gia đình hoặc doanh nghiệp một địa chỉ IP duy nhất (hoặc nhiều nhất là một số ít) cho lưu lượng Internet. Trong mạng khách hàng, mỗi máy tính đều có một địa chỉ IP duy nhất, được sử dụng để định tuyến lưu lượng nội bộ. Tuy nhiên, ngay trước khi một gói tin thoát khỏi mạng khách hàng và đi đến ISP, một bản dịch địa chỉ từ địa chỉ IP nội bộ duy nhất sang địa chỉ IP chung được chia sẻ sẽ diễn ra. Bản dịch này sử dụng ba phạm vi địa chỉ IP đã được tuyên bố là riêng tư. Mạng có thể sử dụng chúng trong nội bộ như họ muốn. Quy tắc duy nhất là không gói tin nào chứa các địa chỉ này có thể xuất hiện trên chính Internet. Ba phạm vi dành riêng là:

$$\begin{array}{l} 1 0. 0. 0. 0 \quad - 1 0. 2 5 5. 2 5 5. 2 5 5 / 8 \quad (1 6, 7 7 7, 2 1 6 \text {   hosts }) \\ 1 7 2. 1 6. 0. 0 - 1 7 2. 3 1. 2 5 5. 2 5 5 / 1 2 \quad (1, 0 4 8, 5 7 6 \text {   hosts }) \\ 1 9 2. 1 6 8. 0. 0 - 1 9 2. 1 6 8. 2 5 5. 2 5 5 / 1 6 \quad (6 5, 5 3 6 \text {   hosts }) \\ \end{array}$$

Phạm vi đầu tiên cung cấp 16.777.216 địa chỉ (ngoại trừ tất cả các 0 và tất cả các 1, như thường lệ) và là lựa chọn thông thường, ngay cả khi mạng không lớn.

Hoạt động của NAT được minh họa trong Hình 5-56. Trong cơ sở khách hàng, mỗi máy đều có một địa chỉ duy nhất dạng 10.x.y.z. Tuy nhiên, trước khi gói tin rời khỏi cơ sở khách hàng, nó đi qua hộp NAT để chuyển đổi địa chỉ IP nguồn nội bộ 10.0.0.1 trong hình thành địa chỉ IP thực sự của khách hàng, 198.60.42.12 trong ví dụ này. Hộp NAT thường được kết hợp trong một thiết bị duy nhất có tường lửa, giúp bảo mật bằng cách kiểm soát cẩn thận những gì đi vào mạng khách hàng và những gì ra khỏi đó. Chúng tôi sẽ nghiên cứu tường lửa trong Chương 8. Cũng có thể tích hợp hộp NAT vào bộ định tuyến hoặc modem ADSL.

![](images/ce87aca994947c51edfa5f951b1f451eec6035400ce793a5ea2c9362dbb87c36.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Người dùng"] --> B["IP = 10.0.0.1 cổng = 5544"]
B --> C["IP = 198.60.42.12 cổng = 3344"]
C --> D["Hộp NAT/tường lửa"]
D --> E["Bộ định tuyến ISP"]
E --> F["(vào Internet)"]
B --> G["Bộ định tuyến và mạng LAN của khách hàng"]
G --> H["Ranh giới cơ sở khách hàng"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
kiểu G tô:#cfc,đột quỵ:#333
kiểu H tô màu:#fcc,đột quỵ:#333
```
</details>

Hình 5-56. Vị trí và hoạt động của hộp NAT.

Cho đến nay, chúng tôi đã bỏ qua một chi tiết nhỏ nhưng quan trọng: khi nhận được phản hồi (ví dụ từ máy chủ Web), nó được định địa chỉ 198.60.42.12, vậy làm thế nào hộp NAT biết địa chỉ nội bộ nào để thay thế nó? Vấn đề nằm ở đây. Nếu có một trường dự phòng trong tiêu đề IP, trường đó có thể được sử dụng để theo dõi ai là người gửi thực, nhưng chỉ có 1 bit vẫn chưa được sử dụng. Trong phần này, chúng tôi sẽ xem xét các trường

Về nguyên tắc, một tùy chọn mới có thể được tạo để giữ địa chỉ nguồn thật, nhưng làm như vậy sẽ cần thay đổi mã IP trên tất cả các máy trên toàn bộ Internet để xử lý tùy chọn mới. Đây không phải là một thay thế hứa hẹn cho một sửa chữa nhanh.

Những gì thực sự xảy ra như sau. Các nhà thiết kế NAT quan sát thấy rằng hầu hết các gói IP mang hoặc tải trọng TCP hoặc UDP. Khi chúng ta nghiên cứu TCP và UDP trong Chap. 6, chúng ta sẽ thấy rằng cả hai đều có tiêu đề chứa một cổng nguồn và một cổng đích. Dưới đây chúng ta sẽ chỉ thảo luận về các cổng TCP, nhưng chính xác cùng một câu chuyện cho các cổng UDP. Các cổng là số nguyên 16 bit cho biết nơi kết nối TCP bắt đầu và kết thúc. Các cổng này cung cấp trường cần thiết để làm cho NAT hoạt động.

Khi một tiến trình muốn thiết lập kết nối TCP với tiến trình ở xa, nó tự gắn vào một cổng TCP không dùng trên máy riêng của nó. Cái này được gọi là cổng nguồn và cho mã TCP biết nơi gửi gói tin đến thuộc về kết nối này. Tiến trình cũng cung cấp một cổng đích để cho biết ai sẽ gửi gói tin đến phía xa. Cổng 0-1023 được dành riêng cho dịch vụ nổi tiếng. Lấy thí dụ, cổng 80 là cổng được dùng bởi máy phục vụ Mạng, để máy khách ở xa có thể tìm thấy chúng. Mỗi thư TCP đi có chứa cả cổng nguồn và cổng đích. Các cổng này cùng nhau phục vụ để nhận diện tiến trình bằng kết nối ở cả hai đầu.

Sự tương đồng có thể giúp việc sử dụng cổng trở nên rõ ràng hơn. Hãy tưởng tượng một công ty chỉ có một số điện thoại chính. Khi mọi người gọi đến số chính, họ sẽ gặp một nhân viên tổng đài, người này sẽ hỏi họ muốn dùng số nội bộ nào và sau đó sẽ chuyển họ đến số nội bộ đó. Số chính tương tự như địa chỉ IP của khách hàng và các số nội bộ ở cả hai đầu đều tương tự như các cổng. Các cổng là một địa chỉ bổ sung gồm 16 bit để xác định quy trình nào nhận được gói tin nào.

Dùng trường cổng nguồn, chúng ta có thể giải quyết vấn đề ánh xạ. Mỗi khi gói tin gửi đi vào hộp NAT, địa chỉ nguồn 10.x.y.z được thay thế bằng địa chỉ IP thật của khách hàng. Thêm vào đó, trường cổng nguồn TCP được thay thế bằng chỉ mục vào bảng dịch 65.536 của hộp NAT. Mục nhập bảng này chứa địa chỉ IP gốc và cổng nguồn gốc. Cuối cùng, cả hai tổng kiểm IP và tổng kiểm TCP được tính lại và chèn vào gói tin. Cần phải thay thế cổng nguồn, vì các kết nối từ máy 10.0.0.1 và 10.0.0.2 có thể đều sử dụng cổng 5000, v. d. , vì vậy chỉ cổng nguồn thôi không đủ để nhận diện tiến trình gửi.

Khi gói tin đến từ nhà mạng đến hộp NAT, cổng đích trong tiêu đề TCP được tách ra và dùng như chỉ mục vào bảng ánh xạ của hộp NAT. Từ mục nhập được đặt, địa chỉ IP nội bộ và cổng TCP gốc được tách ra và chèn vào gói tin. Sau đó cả hai tổng kiểm tra IP và TCP được tính lại và chèn vào gói tin. Gói tin sau đó được gửi cho bộ định tuyến của khách hàng để phân phối bình thường dùng địa chỉ 10.x.y.z.

Mặc dù kế hoạch này đã giải quyết được vấn đề, nhưng những người theo chủ nghĩa thuần túy trong cộng đồng IP có xu hướng coi nó như một thứ ghê tởm trên mặt đất. Tóm tắt ngắn gọn, đây là một số phản đối. Đầu tiên, NAT vi phạm các quy định của Hiệp hội IP.

Trong một số trường hợp, các nhà quản lý Internet có thể sử dụng một mô hình kiến trúc của IP, trong đó nói rằng mỗi địa chỉ IP xác định duy nhất một máy tính trên toàn thế giới. Toàn bộ cấu trúc phần mềm của Internet được xây dựng trên thực tế này. Với NAT, hàng ngàn máy tính có thể (và đang) sử dụng địa chỉ 10.0.0.1.

Thứ hai, NAT phá vỡ mô hình kết nối đầu-cuối của Internet, mô hình này nói rằng bất kỳ máy chủ nào cũng có thể gửi gói tin đến bất kỳ máy chủ nào khác bất cứ lúc nào. Vì ánh xạ trong hộp NAT được thiết lập bởi các gói tin đi, các gói tin đến không thể được chấp nhận cho đến khi một gói tin đi được gửi đi. Trong thực tế, điều này có nghĩa là người dùng gia đình với NAT có thể kết nối TCP/IP đến một máy chủ Web từ xa, nhưng người dùng từ xa không thể kết nối đến một máy chủ trò chơi trên mạng gia đình. Cần có cấu hình đặc biệt hoặc kỹ thuật đi qua NAT để hỗ trợ tình trạng này.

Thứ ba, NAT thay đổi Internet từ một mạng không kết nối thành một loại mạng hướng kết nối rất lạ. Vấn đề là hộp NAT phải duy trì trạng thái (tức là ánh xạ) cho mỗi kết nối đi qua nó. Có mạng duy trì trạng thái kết nối là một thuộc tính của mạng hướng kết nối, không phải là mạng không kết nối. Nếu hộp NAT bị hỏng và bảng ánh xạ của nó bị mất, tất cả các kết nối TCP của nó bị phá hủy. Không có NAT, bộ định tuyến có thể bị hỏng và khởi động lại mà không ảnh hưởng lâu dài đến các kết nối TCP. Quá trình gửi chỉ lặp lại trong vòng vài giây và truyền lại tất cả các gói tin không được biết đến. Với NAT, Internet trở nên dễ bị tổn thương như một mạng chuyển mạch.

Thứ tư, NAT vi phạm quy tắc cơ bản nhất của giao thức phân lớp: lớp k có thể không thực hiện bất kỳ giả định về lớp nào

/$k + 1$
/
đã đưa vào trường trọng tải. Nguyên tắc cơ bản này là để giữ cho các lớp độc lập.Nếu TCP sau đó được nâng cấp lên TCP-2, với một bố trí tiêu đề khác (ví dụ, cổng 32-bit), NAT sẽ thất bại. Toàn bộ ý tưởng của giao thức lớp là để đảm bảo rằng những thay đổi trong một lớp không yêu cầu thay đổi trong các lớp khác.NAT phá huỷ sự độc lập này.

Thứ năm, các tiến trình trên Internet không bắt buộc phải sử dụng TCP hoặc UDP.Nếu một người dùng trên máy A quyết định sử dụng một số giao thức truyền tải mới để nói chuyện với một người dùng trên máy B (ví dụ, đối với một ứng dụng đa phương tiện), việc giới thiệu hộp NAT sẽ khiến ứng dụng bị lỗi vì hộp NAT sẽ không thể định vị cổng nguồn TCP một cách chính xác.

Vấn đề thứ sáu và có liên quan là một số ứng dụng dùng nhiều kết nối TCP/IP hay cổng UDP theo cách đã định. Lấy thí dụ, FTP, Giao thức truyền tập tin chuẩn, chèn địa chỉ IP vào thân gói tin để người nhận trích xuất và sử dụng. Vì NAT không biết gì về cách sắp xếp này, nó không thể viết lại địa chỉ IP hay giải thích cho chúng. Sự thiếu hiểu biết này có nghĩa là FTP và các ứng dụng khác như giao thức điện thoại Internet H.323 (mà chúng ta sẽ nghiên cứu trong Chương 7) sẽ thất bại khi có NAT trừ khi có sự đề phòng đặc biệt. Thường thì có thể vá NAT trong trường hợp này, nhưng phải vá mã trong hộp NAT cho mỗi ứng dụng mới không phải là một ý hay.

Cuối cùng, vì trường cổng nguồn TCP là 16 bit, nhiều nhất 65.536 máy có thể được ánh xạ vào một địa chỉ IP. Thật ra, con số này ít hơn một chút vì 4096 cổng đầu tiên được dành riêng cho những mục đích đặc biệt. Tuy nhiên, nếu có nhiều địa chỉ IP, mỗi cái có thể xử lý tới 61.440 máy.

Một cái nhìn về những vấn đề này và các vấn đề khác với NAT được đưa ra trong RFC 2993. Mặc dù có vấn đề, NAT được dùng rộng rãi trong thực tế, đặc biệt cho mạng gia đình và doanh nghiệp nhỏ, như là kỹ thuật thiết thực duy nhất để giải quyết sự thiếu hụt địa chỉ IP. Nó đã được bao bọc bởi tường lửa và sự riêng tư, vì mặc định nó chặn các gói tin đến không được yêu cầu. Vì lý do này, nó khó có thể biến mất ngay cả khi IPv6 được triển khai rộng

# 5.7.3 IP Phiên bản 6

IP đã được sử dụng rộng rãi trong nhiều thập kỷ. Nó đã hoạt động cực kỳ hiệu quả, như được chứng minh bằng sự tăng trưởng theo cấp số nhân của Internet. Thật không may, IP đã trở thành nạn nhân của sự phổ biến của chính nó: nó gần như hết địa chỉ. Ngay cả khi CIDR và NAT sử dụng địa chỉ ít hơn, địa chỉ IPv4 cuối cùng đã được phân bổ vào ngày 25 tháng 11 năm 2019. Thảm họa đang lù lù hiện ra đã được nhận ra gần hai thập kỷ trước,

Trong phần này, chúng tôi sẽ mô tả vấn đề và một số giải pháp được đề xuất. Giải pháp lâu dài duy nhất là chuyển sang địa chỉ lớn hơn. IPv6 (IP phiên bản 6) là một thiết kế thay thế có thể làm được điều đó. Nó sử dụng địa chỉ 128 bit; không có khả năng thiếu địa chỉ này trong tương lai gần. Tuy nhiên, IPv6 tỏ ra rất khó triển khai. Nó là một giao thức lớp mạng khác, không thực sự tương thích với IPv4, mặc dù có nhiều điểm tương đồng. Ngoài ra, các công ty và người dùng không chắc chắn tại sao họ nên muốn IPv6 trong bất kỳ trường hợp nào. Kết quả là IPv6 chỉ được triển khai và sử dụng trong một phần nhỏ Internet (ước tính là 25% ) mặc dù đã là một chuẩn Internet từ năm 1998. Vài năm tới sẽ là một thời điểm thú vị. Mỗi địa chỉ IPv4 giờ đây có giá trị bằng \

/$19. In 2019, a man was convicted of stockpiling 750,000 IP addresses (worth about \$
/
14 triệu) và bán chúng trên thị trường chợ đen.

Ngoài vấn đề địa chỉ, còn có những vấn đề khác xuất hiện. Trong những năm đầu, Internet được sử dụng rộng rãi bởi các trường đại học, các ngành công nghệ cao và Chính phủ Mỹ (đặc biệt là Bộ Quốc phòng ). Với sự bùng nổ quan tâm đến Internet bắt đầu từ giữa những năm 1990, nó bắt đầu được sử dụng bởi một nhóm người khác, thường với những yêu cầu khác nhau. Một mặt, rất nhiều người sử dụng điện thoại thông minh để liên lạc với căn cứ của họ. Mặt khác, với sự hội tụ sắp xảy ra của ngành công nghiệp máy tính, truyền thông và giải trí, có thể không lâu nữa mọi điện thoại và tivi trên thế giới sẽ trở thành một nút Internet, dẫn đến hàng tỷ máy được sử dụng để nghe và xem video theo yêu cầu. Trong những trường hợp này, rõ ràng IP phải phát triển và trở nên linh hoạt hơn.

Nhìn thấy những vấn đề này trong tầm nhìn, vào năm 1990, IETF bắt đầu làm việc trên một phiên bản IP mới, một phiên bản sẽ không bao giờ hết địa chỉ, sẽ giải quyết nhiều vấn đề khác, linh hoạt và hiệu quả hơn.Mục tiêu chính của nó là:

1. Hỗ trợ hàng tỷ máy chủ, ngay cả khi phân bổ địa chỉ không hiệu quả.
2. Giảm kích thước của bảng định tuyến.   
3. Đơn giản hóa giao thức, cho phép các bộ định tuyến xử lý gói tin nhanh hơn.
4. Cung cấp bảo mật tốt hơn (xác thực và quyền riêng tư).   
5. Chú ý nhiều hơn đến loại hình dịch vụ, đặc biệt đối với dữ liệu thời gian thực.
6. Hỗ trợ phát đa hướng bằng cách cho phép chỉ định phạm vi.   
7. Tạo điều kiện cho chủ thể đi lang thang mà không thay đổi địa chỉ.
8. Cho phép giao thức phát triển trong tương lai.   
9. Cho phép giao thức cũ và giao thức mới cùng tồn tại trong nhiều năm.

Thiết kế của IPv6 đã mở ra một cơ hội lớn để cải thiện tất cả các tính năng trong IPv4 vốn không đạt được mong muốn hiện tại. Để phát triển một giao thức đáp ứng tất cả các yêu cầu này, IETF đã đưa ra một lời kêu gọi đề xuất và thảo luận trong RFC 1550. Ban đầu, 21 phản hồi đã được nhận. Đến tháng 12 năm 1992, bảy đề xuất nghiêm túc đã được đưa ra. Chúng trải dài từ việc tạo ra các bản vá nhỏ cho đến IP, cho đến

Một đề xuất là chạy TCP qua CLNP, giao thức lớp mạng được thiết kế cho OSI.Với địa chỉ 160 bit của nó, CLNP sẽ cung cấp đủ không gian địa chỉ mãi mãi vì nó có thể cung cấp cho mọi phân tử nước trong đại dương đủ địa chỉ (khoảng 160-bit).

/$2^{5}$
/
Tuy nhiên, nhiều người cảm thấy rằng đây sẽ là một sự thừa nhận rằng một điều gì đó trong thế giới OSI thực sự đã được thực hiện đúng đắn, một tuyên bố được coi là Sai lầm Chính trị trong giới Internet. CLNP được mô hình hóa chặt chẽ về IP, vì vậy hai giao thức này không thực sự khác nhau đến vậy. Trên thực tế, giao thức cuối cùng được chọn khác với IP nhiều hơn nhiều so với CLNP. Một cuộc phản công khác chống lại CLNP là sự hỗ trợ kém cho các loại dịch vụ, một điều cần thiết để truyền tải đa phương tiện một cách hiệu quả.

Ba trong số các đề xuất tốt hơn đã được xuất bản trong IEEE Network (Deering, 1993; Francis, 1993; và Katz and Ford, 1993). sau nhiều thảo luận, sửa đổi, và tranh giành vị trí, một phiên bản kết hợp sửa đổi của đề xuất Deering và Francis, bây giờ được gọi là SIPP (Simple Internet Protocol Plus) đã được chọn và được chỉ định IPv6 (Internet Protocol version 6).

IPv6 đáp ứng khá tốt các mục tiêu của IETF. Nó duy trì các tính năng tốt của IP, loại bỏ hoặc nhấn mạnh các tính năng xấu, và thêm các tính năng mới khi cần thiết. Nhìn chung, IPv6 không tương thích với IPv4, nhưng nó tương thích với các giao thức Internet phụ trợ khác, bao gồm TCP, UDP, ICMP, IGMP, OSPF, BGP và DNS, với các sửa đổi nhỏ cần thiết để xử lý các địa chỉ dài hơn

Đầu tiên và quan trọng nhất, IPv6 có địa chỉ dài hơn IPv4. Chúng dài 128 bit, giải quyết vấn đề mà IPv6 đặt ra để giải quyết: cung cấp một nguồn cung cấp địa chỉ Internet không giới hạn một cách hiệu quả. Chúng tôi sẽ có nhiều hơn để nói về địa chỉ trong thời gian ngắn.

Cải tiến lớn thứ hai của IPv6 là đơn giản hóa tiêu đề. Nó chỉ chứa bảy trường (so với 13 trong IPv4 ). Sự thay đổi này cho phép bộ định tuyến xử lý gói tin nhanh hơn, và do đó cải thiện thông lượng và độ trễ. Chúng ta cũng sẽ thảo luận ngắn gọn về tiêu đề.

Cải tiến lớn thứ ba là hỗ trợ tốt hơn tùy chọn. Thay đổi này rất cần thiết với tiêu đề mới, vì trường đã yêu cầu trước đây giờ là tùy chọn (vì chúng không được dùng thường xuyên ). Thêm vào đó, cách biểu diễn tùy chọn khác, làm cho bộ định tuyến dễ dàng bỏ qua tùy chọn không dành cho chúng. Tính năng này tăng tốc độ xử lý gói tin.

Lĩnh vực thứ tư mà IPv6 đại diện cho một bước tiến lớn là về an ninh. IETF đầy những câu chuyện trên báo về những đứa trẻ 12 tuổi sớm trưởng thành sử dụng máy tính cá nhân của mình để đột nhập vào ngân hàng và căn cứ quân sự trên Internet. Có một cảm giác mạnh mẽ rằng cần phải làm gì đó để cải thiện an ninh. Xác thực và riêng tư là những tính năng chính của IP mới. Tuy nhiên, sau đó chúng được trang bị thêm IPv4, vì vậy trong lĩnh vực an ninh, sự khác biệt không còn lớn nữa.

Cuối cùng, người ta đã chú ý nhiều hơn đến chất lượng dịch vụ. Nhiều nỗ lực nửa vời để cải thiện QoS đã được thực hiện trong quá khứ, nhưng bây giờ, với sự phát triển của đa phương tiện trên Internet, cảm giác khẩn cấp lớn hơn.

# Tiêu đề IPv6 chính

Tiêu đề IPv6 được hiển thị trong Hình 5-57. Trường Phiên bản luôn luôn là 6 cho IPv6 (và 4 cho IPv4 ). Trong thời gian chuyển tiếp từ IPv4, đã mất hơn một thập kỷ, các bộ định tuyến sẽ có khả năng kiểm tra trường này để biết loại gói tin nào chúng có. Ngoài ra, việc kiểm tra này lãng phí vài câu lệnh trong đường dẫn quan trọng, vì tiêu đề liên kết dữ liệu thường ngụ ý giao thức mạng để tách kênh, nên một số bộ định tuyến có thể bỏ qua việc kiểm tra. Chẳng

Trường dịch vụ phân biệt (ban đầu gọi là lớp Traffic) được dùng để phân biệt lớp dịch vụ cho gói tin với yêu cầu phân phối thời gian thực khác nhau.Nó được dùng với kiến trúc dịch vụ phân biệt cho chất lượng dịch vụ theo cách tương tự như trường cùng tên trong gói tin IPv4.Ngoài ra, bit 2 thứ tự thấp được dùng để báo hiệu chỉ dẫn tắc nghẽn rõ ràng, một lần nữa theo cách tương tự như với IPv4.

Trường nhãn lưu lượng cung cấp một cách để nguồn và đích đánh dấu các nhóm gói tin có cùng yêu cầu và nên được xử lý trong

![](images/b437e43f9b02836ff555e150fd32ac438ca3da255f20d2d68de86a7b2d82c4f9.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

32 Bit
Phiên bản khác biệt. nhãn luồng dịch vụ
Độ dài tải trọng Tiêu đề tiếp theo Giới hạn bước nhảy
Địa chỉ nguồn
(16 byte)
Địa chỉ đích
(16 byte)
</details>

Hình 5-57. Tiêu đề cố định IPv6 (bắt buộc).

Các gói tin được kết nối với nhau theo cùng một cách như mạng, tạo thành một kết nối giả. Ví dụ, một luồng gói tin từ một tiến trình trên một máy chủ nguồn nhất định đến một tiến trình trên một máy chủ đích cụ thể có thể có yêu cầu trễ nghiêm ngặt và do đó cần có băng thông dự trữ. Luồng có thể được thiết lập trước và đưa ra một định danh. Khi một gói tin có nhãn Luồng khác không xuất hiện, tất cả các bộ định tuyến có thể tra cứu nó trong các bảng nội bộ để xem nó cần xử lý đặc biệt như thế nào. Trên thực tế, luồng là một nỗ lực nhằm đạt được cả hai cách: tính linh hoạt của mạng lưới dữ liệuagram và sự đảm bảo của mạng mạch ảo.

Mỗi dòng chảy cho chất lượng của mục đích dịch vụ được chỉ định bởi địa chỉ nguồn, địa chỉ đích và số dòng chảy. Thiết kế này có nghĩa là cho đến khi

/$2^{20}$
/
Luồng có thể được kích hoạt cùng một lúc giữa một cặp địa chỉ IP nhất định. Điều đó cũng có nghĩa là ngay cả khi hai luồng đến từ các máy chủ khác nhau nhưng với cùng một nhãn luồng đi qua cùng một bộ định tuyến, bộ định tuyến sẽ có thể phân biệt chúng bằng cách sử dụng địa chỉ nguồn và đích. Người ta mong đợi rằng các nhãn luồng sẽ được chọn ngẫu nhiên, thay vì được chỉ định tuần tự bắt đầu từ 1, vì vậy các bộ định tuyến được mong đợi sẽ băm chúng.

Trường độ dài Payload cho biết có bao nhiêu byte theo đầu trang 40 byte của Hình 5-57. Tên đã được thay đổi từ trường độ dài tổng thể IPv4 vì ý nghĩa đã được thay đổi một chút: byte đầu trang 40 không còn được tính là một phần của độ dài (như chúng đã từng).

Trường tiêu đề kế tiếp cho phép con mèo ra khỏi túi. Lý do tiêu đề có thể được đơn giản hóa là có thể thêm (tùy chọn) tiêu đề mở rộng. Trường này cho biết sáu tiêu đề mở rộng (hiện thời) nào theo sau tiêu đề này. Nếu có, trường này sẽ cho bạn biết tiêu đề mở rộng nào theo sau tiêu đề mở rộng này.

dòng đầu này là dòng đầu IP cuối cùng, trường dòng đầu tiếp theo cho biết bộ xử lý giao thức vận chuyển nào (ví dụ: TCP, UDP) để chuyển gói tin đến.

Trường giới hạn Hop được dùng để giữ cho gói tin không tồn tại mãi mãi. Trên thực tế, nó giống với trường Thời gian sống trong IPv4, cụ thể là trường bị giảm dần trên mỗi hop. Về lý thuyết, trong IPv4 nó là một thời gian tính bằng giây, nhưng không có bộ định tuyến nào sử dụng nó theo cách đó, vì vậy tên đã được thay đổi để phản ánh cách nó được sử dụng thực sự.

Tiếp theo là trường địa chỉ nguồn và địa chỉ đích. Đề xuất ban đầu của Deering, SIP, dùng địa chỉ 8 byte, nhưng trong quá trình xem xét, nhiều người cảm thấy với địa chỉ 8 byte, IPv6 sẽ hết địa chỉ trong vài thập kỷ, trong khi với địa chỉ 16 byte nó sẽ không bao giờ hết. Những người khác cho rằng 16 byte là quá nhiều, trong khi những người khác thích dùng địa chỉ 20 byte để tương thích với giao thức datagram OSI. Một nhóm khác muốn địa chỉ có kích cỡ thay đổi. Sau nhiều tranh luận và nhiều từ không thể in trong sách giáo khoa, người ta quyết định rằng địa chỉ 16 byte có độ dài cố định là sự thỏa hiệp tốt nhất.

Một ký hiệu mới đã được đưa ra để viết địa chỉ 16 byte. Chúng được viết thành tám nhóm gồm bốn chữ số thập lục phân với các dấu hai chấm giữa các nhóm, như sau:

8000:0000:0000:0000:0123:4567:89AB:CDEF

Vì nhiều địa chỉ sẽ có nhiều số không bên trong, ba sự tối ưu hóa đã được chấp nhận. Thứ nhất, các số không đầu trong một nhóm có thể bị bỏ qua, vì thế 0123 có thể được viết là 123. Thứ hai, một hay nhiều nhóm 16 bit số không có thể được thay thế bằng một cặp dấu hai chấm. Như vậy, địa chỉ trên bây giờ trở thành

8000::123:4567:89AB:CDEF

Cuối cùng, địa chỉ IPv4 có thể được viết dưới dạng một cặp dấu hai chấm và một số thập phân chấm, ví dụ:

::192.31.20.46

Có lẽ không cần thiết phải nói rõ điều này, nhưng có rất nhiều địa chỉ 16 byte, cụ thể là

/$2^{128}$
/
trong số đó, xấp xỉ

/$3 \times 10^{38}$
/
Nếu toàn bộ trái đất, đất và nước được bao phủ bởi các máy tính, IPv6 sẽ cho phép

/$7 \times 10^{23}$
/
Địa chỉ IP trên một mét vuông. Sinh viên hóa học sẽ nhận thấy con số này lớn hơn số Avogadro. Mặc dù nó không phải là ý định để cung cấp cho mọi phân tử trên bề mặt trái đất địa chỉ IP riêng của nó, chúng ta không xa lắm.

Trên thực tế, không gian địa chỉ sẽ không được sử dụng hiệu quả, cũng như không gian địa chỉ số điện thoại thì không (mã vùng của Manhattan, 212, gần như đầy, nhưng của Wyoming, 307, gần như trống rỗng).

Tóm lại, có vẻ như chúng ta sẽ không hết trong tương lai gần.

Cần thiết so sánh phần đầu IPv4 (Hình 5-47) với phần đầu IPv6 (Hình 5-57) để xem có gì bị bỏ ra trong IPv6. Trường IHL bị mất vì phần đầu IPv6 có độ dài cố định. Trường Giao thức bị gỡ bỏ vì trường Phần đầu Tiếp theo cho biết điều gì theo sau phần đầu IP cuối cùng (v. d. đoạn UDP hay TCP).

Mọi trường liên quan đến phân mảnh đã bị gỡ bỏ, vì IPv6 có cách tiếp cận khác với phân mảnh. Trước hết, mọi máy phục vụ IPv6 được mong đợi tự động xác định kích cỡ gói tin cần dùng. Họ làm việc này bằng cách dùng thủ tục dò tìm đường dẫn MTU đã mô tả trong Mục 5.5.6. Tóm lại, khi máy gửi gói tin IPv6 quá lớn, thay vì phân mảnh nó, bộ định tuyến không thể chuyển tiếp sẽ thả gói tin và gởi thông báo lỗi về máy gửi. Thông báo này bảo máy chia nhỏ mọi gói tin trong tương lai đến đích đó. Việc máy gửi gói tin có kích cỡ đúng ngay từ đầu sẽ hiệu quả hơn nhiều so với việc bộ định tuyến phân mảnh chúng khi đang bay. Cũng vậy, gói tin có kích cỡ tối thiểu mà bộ định tuyến phải chuyển tiếp được tăng từ 576 lên 1280 byte để cho phép 1024 byte dữ liệu và nhiều tiêu đề.

Cuối cùng, trường Kiểm soát tổng đã biến mất vì việc tính toán làm giảm hiệu suất. Với các mạng đáng tin cậy hiện nay, kết hợp với lớp liên kết dữ liệu và lớp vận chuyển thường có tổng kiểm soát riêng, giá trị của một tổng kiểm soát khác được cho là không xứng đáng với giá hiệu suất mà nó trích xuất. Loại bỏ tất cả các tính năng này sẽ dẫn đến một giao thức lớp mạng trung bình và tinh gọn. Do đó, mục tiêu của IPv6-một giao thức nhanh nhưng linh hoạt với nhiều không gian địa chỉ-đều được đáp ứng bởi thiết kế

# Tiêu đề mở rộng

Một số trường IPv4 còn thiếu đôi khi vẫn cần thiết, vì thế IPv6 giới thiệu khái niệm tiêu đề mở rộng (tùy chọn ). Những tiêu đề này có thể được cung cấp để cung cấp thông tin thêm, nhưng được mã hóa một cách hiệu quả. Hiện tại có sáu loại tiêu đề mở rộng được định nghĩa, như được liệt kê trong Hình 5-58. Mỗi loại không bắt buộc, nhưng nếu có nhiều hơn một, chúng phải xuất hiện trực tiếp sau tiêu đề cố định, và tốt nhất là theo thứ tự được liệt kê.

Một số tiêu đề có định dạng cố định; số khác chứa một số tùy chọn có độ dài khác nhau. Mỗi mục được mã hóa thành một bộ ba (Loại, Chiều dài, Giá trị ). Kiểu là trường 1 byte cho biết tùy chọn này là gì. Giá trị kiểu đã được chọn để cho các bộ định tuyến không biết xử lý tùy chọn này làm gì. Các tùy chọn là: bỏ qua tùy chọn này; bỏ gói tin; bỏ gói tin và gửi lại gói tin ICMP; và bỏ gói tin nhưng không gửi gói tin ICMP cho địa chỉ multicast (để ngăn ngừa một gói tin multicast sai tạo ra hàng triệu thông báo ICMP).

Chiều dài cũng là trường 1 byte. Nó cho biết giá trị là bao lâu (0 đến 255 byte ). Giá trị là bất cứ thông tin nào cần thiết, lên đến 255 byte.

<table><tr><td>Extension header</td><td>Description</td></tr><tr><td>Hop-by-hop options</td><td>Miscellaneous information for routers</td></tr><tr><td>Destination options</td><td>Additional information for the destination</td></tr><tr><td>Routing</td><td>Loose list of routers to visit</td></tr><tr><td>Fragmentation</td><td>Management of datagram fragments</td></tr><tr><td>Authentication</td><td>Verification of the sender&#x27;s identity</td></tr><tr><td>Encrypted security payload</td><td>Information about the encrypted contents</td></tr></table>

Hình 5-58. Tiêu đề mở rộng IPv6.

Phần đầu từng bước được dùng cho thông tin mà mọi bộ định tuyến dọc theo đường dẫn phải kiểm tra. Cho đến nay, một tùy chọn đã được xác định: hỗ trợ sơ đồ dữ liệu vượt quá 64 KB. Định dạng của phần đầu này được hiển thị trong Hình 5-59. Khi nó được dùng, trường độ dài Payload trong phần đầu cố định được đặt thành 0.

<table><tr><td>Next header</td><td>0</td><td>194</td><td>4</td></tr><tr><td colspan="4">Jumbo payload length</td></tr></table>

Hình 5-59. Tiêu đề mở rộng từng bước cho biểu đồ lớn (jumbogram).

Giống như mọi phần đầu mở rộng, cái này bắt đầu với một byte cho biết kiểu đầu tiếp theo. Theo sau byte này là một byte cho biết đầu đề nhảy-theo-chặng-theo-chặng dài bao nhiêu byte, trừ 8 byte đầu tiên, bắt buộc. Mọi phần mở rộng bắt đầu theo cách này.

2 byte tiếp theo cho biết tùy chọn này xác định kích cỡ dữ liệu (mã 194) và kích cỡ là một số 4 byte. 4 byte cuối cùng cho kích cỡ của dữ liệu. Không cho phép kích cỡ nhỏ hơn 65.536 byte, và sẽ làm cho bộ định tuyến đầu tiên bỏ gói tin và gởi lại thông điệp lỗi ICMP. Các dữ liệu biểu thức sử dụng phần mở rộng tiêu đề này được gọi là biểu thức chính quy. Việc sử dụng biểu thức chính quy rất quan trọng cho các ứng dụng siêu máy tính phải truyền GB dữ liệu một cách hiệu quả qua Mạng.

Phần đầu tùy chọn đích dành cho trường chỉ cần được giải thích tại máy đích. Trong phiên bản đầu tiên của IPv6, chỉ có tùy chọn được định nghĩa là tùy chọn rỗng để đệm phần đầu này thành bội số của 8 byte, vì vậy nó sẽ không được dùng. Nó được đưa vào để chắc chắn rằng bộ định tuyến mới và phần mềm máy có thể xử lý nó, trong trường hợp có người nghĩ đến tùy chọn đích vào một ngày nào đó.

Phần đầu định tuyến liệt kê một hay nhiều bộ định tuyến cần phải truy cập trên đường đến đích. Nó rất giống với định tuyến nguồn lỏng IPv4 ở chỗ mọi địa chỉ được liệt kê phải được truy cập theo thứ tự, còn các bộ định tuyến khác không được liệt kê có thể được truy cập ở giữa. Định dạng của phần đầu định tuyến được hiển thị trong Hình 5-60.

![](images/56fe0c3a7edd5b542efcbfe0eccf619dc482863b60cf228025a9d34e514c6092.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tiêu đề tiếp theo"] --> B["Độ dài phần mở rộng tiêu đề"]
B --> C["Loại định tuyến"]
C --> D["Còn đoạn"]
```
</details>

Hình 5-60. Tiêu đề mở rộng để định tuyến.

4 byte đầu tiên của phần đầu mở rộng định tuyến chứa bốn số nguyên 1 byte. Các trường tiếp theo của phần đầu và phần mở rộng Phần đầu đã được mô tả ở trên. Trường kiểu định tuyến cho định dạng của phần còn lại của phần đầu. Kiểu 0 nói rằng một từ 32-bit được dành riêng theo sau từ đầu tiên, theo sau là một số địa chỉ IPv6 nào đó. Các kiểu khác có thể được phát minh trong tương lai, khi cần thiết. Cuối cùng, trường còn lại Phân đoạn theo dõi có bao nhiêu địa chỉ trong danh sách chưa được truy cập. Nó bị giảm đi mỗi lần người ta được truy cập. Khi nó chạm 0, gói tin tự động chạy mà không có hướng dẫn nào về đường dẫn cần theo. Bình thường, tại thời điểm này nó quá gần đích đến đến nỗi đường dẫn tốt nhất hiển nhiên.

Phần đầu mảnh liên quan đến sự phân mảnh giống như cách IPv4 làm. Phần đầu chứa định danh dữ liệu, số mảnh, và một ít nói cho biết có thêm mảnh nào theo sau hay không. Trong IPv6, không như trong IPv4, chỉ có máy nguồn mới có thể phân mảnh gói tin. Các bộ định tuyến trên đường đi có lẽ không làm thế. Thay đổi này là một sự phá vỡ triết lý lớn với IP gốc, nhưng vẫn còn phù hợp với thông lệ hiện thời cho IPv4. Hơn nữa, nó đơn giản hóa công việc của bộ định tuyến và làm cho việc định tuyến nhanh hơn. Như đã nói trên, nếu bộ định tuyến gặp gói tin quá lớn, nó bỏ gói tin và gửi gói tin lỗi ICMP về nguồn. Thông tin này cho phép máy nguồn phân mảnh gói tin thành những mảnh nhỏ hơn bằng phần đầu này, rồi thử lại.

Phần đầu xác thực cung cấp một cơ chế mà theo đó người nhận gói tin có thể chắc chắn ai đã gửi nó. Trọng tải bảo mật được mã hóa giúp có thể mã hóa nội dung của gói tin để chỉ người nhận dự định mới có thể đọc nó. Những phần đầu này dùng các kỹ thuật mật mã mà chúng ta sẽ mô tả trong Chương 8 để hoàn thành nhiệm vụ của chúng.

# Tranh cãi

Với quá trình thiết kế mở và ý kiến mạnh mẽ của nhiều người liên quan, không có gì ngạc nhiên khi nhiều lựa chọn được đưa ra cho IPv6 đã gây tranh cãi cao, ít nhất là vậy. Chúng tôi sẽ tóm tắt một vài trong số này ngắn gọn dưới đây. Đối với tất cả các chi tiết đẫm máu, xem RFCs.

Chúng ta đã đề cập đến lập luận về độ dài địa chỉ. Kết quả là một thỏa hiệp: địa chỉ có độ dài cố định 16 byte.

Một cuộc chiến khác diễn ra trên độ dài của trường giới hạn Hop. Một trại cảm thấy mạnh mẽ rằng giới hạn số bước nhảy tối đa xuống còn 255 (ngầm khi sử dụng trường 8-bit) là một sai lầm nghiêm trọng. Xét cho cùng, con đường 32 bước nhảy hiện nay đã phổ biến, và 10 năm nữa, những con đường dài hơn nhiều có thể sẽ phổ biến. Những người này lập luận rằng sử dụng kích thước địa chỉ khổng lồ là viễn thị, nhưng sử dụng số bước nhảy nhỏ là cận thị. Theo quan điểm của họ, tội lỗi lớn nhất mà một nhà khoa học máy tính có thể mắc phải là cung cấp quá ít bit ở đâu đó.

Phản hồi là có thể tạo ra các lập luận để tăng mỗi trường, dẫn đến một tiêu đề phồng lên. Ngoài ra, chức năng của trường giới hạn Hop là giữ cho các gói tin không đi lang thang quá lâu, và 65.535 bước nhảy là quá, quá lâu. Cuối cùng, khi Internet phát triển, ngày càng nhiều liên kết đường dài được xây dựng, giúp có thể đi từ bất kỳ quốc gia nào đến bất kỳ quốc gia nào trong vòng nhiều nhất là nửa tá bước nhảy. Nếu phải mất hơn 125 bước nhảy để đi từ nguồn và đích đến đến cổng quốc tế tương ứng, thì có gì đó không ổn với các xương sống quốc gia. Nhóm 8 người nhảy thắng.

Một củ khoai tây nóng khác là kích thước gói tin tối đa. Cộng đồng siêu máy tính muốn gói tin vượt quá 64 KB. Khi một siêu máy tính bắt đầu truyền tải, nó thực sự có nghĩa là kinh doanh và không muốn bị gián đoạn mỗi 64 KB. Lập luận chống lại gói tin lớn là nếu một gói 1-MB truy cập vào dòng 1,5-Mbps T1, gói tin đó sẽ buộc dòng trong hơn 5 giây, tạo ra một sự chậm trễ rất đáng chú ý cho người dùng tương tác chia sẻ dòng. Một sự thỏa hiệp đã đạt được ở đây: các gói tin bình thường bị giới hạn ở 64 KB, nhưng phần mở rộng hop-by-hop có thể được sử dụng để cho phép jumbogram.

Chủ đề nóng thứ ba là loại bỏ tổng kiểm tra IPv4. Một số người ví động thái này như loại bỏ phanh từ một chiếc xe hơi. Làm như vậy làm cho chiếc xe nhẹ hơn để nó có thể đi nhanh hơn, nhưng nếu một sự kiện bất ngờ xảy ra, bạn có một vấn đề.

Lập luận chống lại checksums là bất kỳ ứng dụng nào thực sự quan tâm đến tính toàn vẹn dữ liệu đều phải có một checksum lớp vận chuyển, vì vậy có một kiểm tra lớp khác trong IP (ngoài kiểm tra lớp liên kết dữ liệu) là quá mức cần thiết.Hơn nữa, kinh nghiệm cho thấy rằng tính toán kiểm tra IP là một chi phí lớn trong IPv4. Phe chống checksum đã thắng, và IPv6 không có một checksum.

Máy chủ di động cũng là một điểm gây tranh cãi. Nếu một máy tính di động bay nửa vòng trái đất, liệu nó có thể tiếp tục hoạt động ở đó với cùng một địa chỉ IPv6, hay nó phải sử dụng một kế hoạch với các đại lý tại nhà? Một số người muốn xây dựng hỗ trợ rõ ràng cho máy chủ di động vào IPv6. Nỗ lực đó đã thất bại khi không có sự đồng thuận nào cho bất kỳ đề xuất cụ thể nào.

Có lẽ cuộc chiến lớn nhất là về vấn đề bảo mật. Mọi người đều đồng ý rằng nó là thiết yếu. Cuộc chiến là ở chỗ đặt nó vào đâu. Lập luận cho việc đặt nó vào lớp mạng là nó sẽ trở thành một dịch vụ chuẩn mà tất cả các ứng dụng có thể sử dụng mà không cần bất kỳ kế hoạch trước nào. Lập luận chống lại nó là các ứng dụng thực sự an toàn thường không muốn gì hơn ngoài mã hóa đầu-cuối, nơi ứng dụng nguồn thực hiện mã hóa và ứng dụng đích sẽ xóa nó. Với bất cứ thứ gì, chúng ta có thể sử dụng nó để giải quyết các vấn đề về bảo mật.

Ít hơn, người dùng phải chịu sự kiểm soát của các triển khai lớp mạng có khả năng gây lỗi mà anh ta không có quyền kiểm soát. Đáp trả cho lập luận này là các ứng dụng này chỉ có thể kiềm chế việc sử dụng các tính năng bảo mật IP và tự thực hiện công việc. Đáp lại là những người không tin tưởng mạng sẽ làm đúng sẽ không muốn trả giá cho các triển khai IP chậm chạp, cồng kềnh có khả năng này, ngay cả khi nó bị vô hiệu hoá.

Một khía cạnh khác của vấn đề an ninh liên quan đến thực tế là nhiều quốc gia (nhưng không phải tất cả) có luật xuất khẩu rất nghiêm ngặt liên quan đến mật mã và dữ liệu được mã hóa, đặc biệt là dữ liệu cá nhân. Một số quốc gia, đặc biệt là Pháp và Iraq, cũng hạn chế sử dụng nó trong nước, để mọi người không thể có bí mật từ chính phủ. Kết quả là, bất kỳ triển khai IP nào sử dụng hệ thống mật mã đủ mạnh để có giá trị lớn đều không thể được xuất khẩu từ Hoa Kỳ (và nhiều quốc gia khác) sang khách hàng trên toàn thế giới. Phải duy trì hai bộ phần mềm, một để sử dụng trong nước và một để xuất khẩu, là điều mà hầu hết các nhà cung cấp máy tính đều phản đối mạnh mẽ.

Một điểm không gây tranh cãi là không ai mong đợi Internet IPv4 sẽ bị tắt vào tối Chủ nhật và trở lại thành Internet IPv6 vào sáng thứ Hai. Thay vào đó, các " hòn đảo " bị cô lập của IPv6 sẽ được chuyển đổi, ban đầu giao tiếp thông qua các đường hầm, như chúng ta đã chỉ ra ở Mục 5.5.4. Khi các đảo IPv6 phát triển, chúng sẽ sáp nhập thành các đảo lớn hơn. Cuối cùng, tất cả các đảo sẽ sáp nhập và Internet sẽ được chuyển đổi hoàn toàn.

Ít nhất, đó là kế hoạch. Việc triển khai đã chứng minh được điểm yếu của IPv6. Việc sử dụng nó vẫn còn xa với việc sử dụng toàn cầu, mặc dù tất cả các hệ điều hành lớn đều hỗ trợ nó và đã hỗ trợ nó trong hơn một thập kỷ. Hầu hết các triển khai là những tình huống mới, trong đó một nhà điều hành mạng-ví dụ, một nhà điều hành điện thoại di động-cần một số lượng lớn địa chỉ IP. Tuy nhiên, nó đang dần dần tiếp quản. Trên Comcast, hầu hết lưu lượng truy cập hiện nay là IPv6 và một phần tư của Google cũng là IPv6, vì vậy có tiến bộ.

Nhiều chiến lược đã được định nghĩa để giúp dễ dàng chuyển đổi. Trong số đó có cách tự động cấu hình các đường hầm mang IPv6 qua Internet IPv4, và cách cho các máy chủ tự động tìm các điểm cuối đường hầm. Các máy chủ hai chồng có một triển khai IPv4 và IPv6 để họ có thể chọn giao thức nào để sử dụng tùy thuộc vào đích đến của gói tin. Những chiến lược này sẽ hợp lý hóa việc triển khai đáng kể mà dường như không thể tránh khỏi khi các địa chỉ IPv4 cạn kiệt. Để biết thêm thông

# 5.7.4 Giao thức điều khiển Internet

Ngoài IP, được dùng để truyền dữ liệu, Internet có một số giao thức điều khiển đồng hành được dùng trong lớp mạng. Chúng bao gồm ICMP, ARP, và DHCP. Trong phần này, chúng ta sẽ lần lượt xem xét từng giao thức, mô tả các phiên bản tương ứng với IPv4 vì chúng là các giao thức được sử dụng phổ biến. ICMP và DHCP có các phiên bản tương tự cho IPv6; tương đương với ARP được gọi là NDP (Neighbor Discovery Protocol) cho IPv6.

# ICMP—Giao thức thông báo điều khiển Internet

Hoạt động của Mạng được các bộ định tuyến theo dõi chặt chẽ. Khi có gì bất thường xảy ra trong quá trình xử lý gói tin tại bộ định tuyến, sự kiện này được ICMP (Giao thức thông điệp kiểm soát Mạng) báo cáo cho người gửi. ICMP cũng được dùng để kiểm tra Mạng. Có khoảng một chục loại thông điệp ICMP được xác định. Mỗi loại thông điệp ICMP được gói gọn trong một gói IP. Những loại quan trọng nhất được liệt kê trong Hình 5-61.

<table><tr><td>Message type</td><td>Description</td></tr><tr><td>Destination unreachable</td><td>Packet could not be delivered</td></tr><tr><td>Time exceeded</td><td>Time to live field hit 0</td></tr><tr><td>Parameter problem</td><td>Invalid header field</td></tr><tr><td>Source quench</td><td>Choke packet</td></tr><tr><td>Redirect</td><td>Teach a router about geography</td></tr><tr><td>Echo and echo reply</td><td>Check if a machine is alive</td></tr><tr><td>Timestamp request/reply</td><td>Same as Echo, but with timestamp</td></tr><tr><td>Router advertisement/solicitation</td><td>Find a nearby router</td></tr></table>

Hình 5-61. Các loại bản tin ICMP chính

Thông báo KHÔNG GIỮA DESTINATION được sử dụng khi bộ định tuyến không thể xác định được đích đến hoặc khi một gói tin có bit DF không thể được phân phối vì mạng "gói nhỏ" cản trở.

Thông điệp THỜI GIAN TRỞ LẠI được gửi khi gói tin bị bỏ vì bộ đếm TtL (Thời gian sống) của nó đã đạt đến số không. Sự kiện này là một triệu chứng cho thấy gói tin đang lặp lại, hoặc giá trị bộ đếm được đặt quá thấp.

Một cách sử dụng thông điệp lỗi này rất thông minh là tiện ích traceroute được Van Jacobson phát triển vào năm 1987. Traceroute tìm các bộ định tuyến dọc theo đường dẫn từ máy chủ đến địa chỉ IP đích. Nó tìm thông tin này mà không cần bất kỳ hỗ trợ mạng đặc quyền nào. Phương pháp này chỉ đơn giản là gửi một chuỗi gói tin đến đích, đầu tiên là một TtL là 1, sau đó là một TtL là 2, 3, v. v. Bộ đếm trên các gói tin này sẽ đạt 0 tại các bộ định tuyến tiếp theo dọc theo đường dẫn. Mỗi bộ định tuyến này sẽ ngoan ngoãn gửi một thông điệp THỜI GIAN TRỞ LẠI về máy chủ. Từ những thông điệp này, máy chủ có thể xác định địa chỉ IP của các bộ định tuyến dọc theo đường dẫn, cũng như lưu trữ thống kê và thời gian trên các phần của đường dẫn. Thông điệp THỜI GIAN TRỞ LẠI không dành cho mục đích này, nhưng có lẽ nó là công cụ gỡ lỗi mạng hữu ích nhất mọi thời đại.

Thông điệp THƯ-MỤC THUỘC cho biết một giá trị không hợp lệ đã được phát hiện trong trường dòng đầu. Vấn đề này ngụ ý một lỗi trong phần mềm IP của máy gửi, hoặc có lẽ trong phần mềm của bộ định tuyến đã đi qua.

Thông điệp NGUỒN QUENCH từ lâu đã được dùng để bóp nghẹt các máy chủ gửi quá nhiều gói tin. Khi một máy chủ nhận được thông điệp này, nó được mong đợi sẽ

Giảm tốc độ. Hiện nay, phương pháp này ít được sử dụng hơn bởi khi xảy ra tắc nghẽn, các gói dữ liệu này thường làm tăng nhiên liệu và không rõ cách thức phản ứng với chúng. Hiện nay, việc kiểm soát tắc nghẽn trên Internet chủ yếu được thực hiện thông qua hoạt động trong lớp vận chuyển, sử dụng tổn thất gói dữ liệu làm tín hiệu tắc nghẽn. Chúng ta sẽ tìm hiểu chi tiết cách thức thực hiện điều này trong Chương 6.

Thông điệp TRẢ LỜI được dùng khi bộ định tuyến nhận ra gói tin có vẻ đã định tuyến không đúng. Nó được bộ định tuyến dùng để báo máy gửi có cập nhật đường dẫn tốt hơn.

Các thông điệp ECHO và ECHO REPLY được gửi bởi máy chủ để xem có thể tiếp cận đích đến nào và nó đang còn sống hay không. Khi nhận được thông điệp ECHO, đích đến dự kiến sẽ gửi lại một thông điệp ECHO REPLY. Những thông điệp này được dùng trong tiện ích ping để kiểm tra xem máy chủ đã sẵn sàng và trên Mạng chưa.

Các tin nhắn YÊU CẦU THỜI GIAN và THỜI GIAN TRẢ LỜI đều giống nhau, ngoại trừ thời gian đến của tin nhắn và thời gian đi của trả lời được ghi lại trong trả lời. Cơ sở này có thể được dùng để đo hiệu suất mạng.

Thông điệp QUẢNG CÁO TUYẾN ĐƯỜNG BỘ và BIẾN ĐỔI TUYẾN ĐƯỜNG BỘ được dùng để cho máy tính tìm bộ định tuyến gần đó. Máy tính cần tìm địa chỉ IP của ít nhất một bộ định tuyến để có khả năng gửi gói tin ra mạng cục bộ.

Ngoài những thông điệp này, những thông điệp khác đã được xác định. Danh sách trực tuyến hiện được lưu tại www.iana.org/assignments/icmp-parameters.

# ARP—Giao thức phân giải địa chỉ

Mặc dù mọi máy trên Mạng đều có một hay nhiều địa chỉ IP, những địa chỉ này không đủ để gửi gói tin. Các NIC (thẻ giao diện mạng) lớp liên kết dữ liệu, như thẻ Ethernet, không hiểu địa chỉ Mạng. Trong trường hợp Ethernet, mọi NIC từng được sản xuất đều được trang bị một địa chỉ Ethernet 48-bit duy nhất. Các nhà sản xuất NIC Ethernet yêu cầu một khối địa chỉ Ethernet từ IEEE để bảo đảm không có hai NIC có cùng địa chỉ (để tránh xung đột nếu hai NIC cùng xuất hiện trên cùng mạng LAN). Các NIC gửi và nhận frame dựa vào địa chỉ Ethernet 48-bit. Chúng không biết gì về địa chỉ IP 32-bit.

Câu hỏi đặt ra bây giờ là, làm thế nào để các địa chỉ IP được ánh xạ lên các địa chỉ lớp liên kết dữ liệu, như Ethernet? Để giải thích cách thức hoạt động này, chúng ta hãy dùng ví dụ trong Hình 5-62, trong đó minh họa một trường đại học nhỏ có hai mạng/24. Một mạng (CS) là một Ethernet đã chuyển mạch trong Bộ Khoa học Máy tính. Nó có tiền tố 192.32.65.0/24. Một mạng LAN khác (EE) cũng là Ethernet đã chuyển mạch, thuộc ngành Kỹ thuật Điện và có tiền tố 192.32.63.0/24. Hai mạng LAN được kết nối bằng một bộ định tuyến IP. Mỗi máy trên Ethernet và mỗi giao diện trên bộ định tuyến có một địa chỉ Ethernet duy nhất, được dán nhãn từ E1 đến E6, và một địa chỉ IP duy nhất trên mạng CS hoặc EE.

Chúng ta hãy bắt đầu bằng cách xem cách một người dùng trên máy chủ 1 gửi một gói tin đến một người dùng trên máy chủ 2 trên mạng CS. Giả sử người gửi biết tên của người dự định

![](images/c1326f9c31ff9abd3e9483f8972336ac697b90b8db9ee9aa2a4cecf807df1e24.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["IP1 = 192.32.65.7"] --> B["E1"]
B --> C["Máy chủ 1"]
C --> D["Mạng CS 192.32.65.0/24"]
D --> E["E2"]
E --> F["Máy chủ 2"]
F --> G["IP2 = 192.32.65.5"]
G --> H["E3"]
H --> I["E4"]
Tôi --> J["Bộ định tuyến"]
J --> K["Mạng CS 192.32.63.1"]
K --> L["E5"]
L --> M["Host 3"]
M --> N["EE Mạng 192.32.63.0/24"]
N --> O["E6"]
O --> P["Host 4"]
P --> Q["IP3 = 192.32.63.3"]
Q --> R["IP4 = 192.32.63.8"]
```
</details>

<table><tr><td>Frame</td><td>Source IP</td><td>Source Eth.</td><td>Destination IP</td><td>Destination Eth.</td></tr><tr><td>Host 1 to 2, on CS net</td><td>IP1</td><td>E1</td><td>IP2</td><td>E2</td></tr><tr><td>Host 1 to 4, on CS net</td><td>IP1</td><td>E1</td><td>IP4</td><td>E3</td></tr><tr><td>Host 1 to 4, on EE net</td><td>IP1</td><td>E4</td><td>IP4</td><td>E6</td></tr></table>

Hình 5-62. Hai mạng LAN Ethernet đã được chuyển đổi nối với một bộ định tuyến.

bộ nhận, có thể là cái gì đó như eagle.cs.uni.edu. Bước đầu tiên là tìm địa chỉ IP cho máy chủ 2. Việc tra cứu này được thực hiện bởi DNS, mà chúng ta sẽ nghiên cứu trong Chương 7. Tạm thời, chúng ta sẽ chỉ giả định rằng DNS trả về địa chỉ IP cho máy chủ 2 (192.32.65.5).

Phần mềm lớp trên của máy chủ 1 giờ đây xây dựng một gói tin với 192.32.65.5 trong trường địa chỉ đích và đưa nó cho phần mềm IP để truyền. Phần mềm IP có thể nhìn vào địa chỉ và thấy đích nằm trên mạng CS (tức là mạng của chính nó ). Tuy nhiên, nó vẫn cần một cách nào đó để tìm địa chỉ Ethernet của đích để gửi frame. Một giải pháp là có một tập tin cấu hình đâu đó trong hệ thống để ánh xạ địa chỉ IP vào địa chỉ Ethernet. Dù giải pháp này chắc chắn khả thi, nhưng với các tổ chức có hàng ngàn máy tính, cập nhật tất cả các tập tin này là một công việc dễ gây lỗi và tốn thời gian.

Một giải pháp tốt hơn là để máy chủ 1 xuất một gói tin phát đi vào Ethernet, hỏi ai sở hữu địa chỉ IP 192.32.65.5. Phát đi sẽ đến mọi máy trên CS Ethernet, và mỗi máy sẽ kiểm tra địa chỉ IP của nó. Chỉ riêng máy chủ 2 sẽ trả lời bằng địa chỉ Ethernet (E2 ). Bằng cách này, máy chủ 1 biết rằng địa chỉ IP 192.32.65.5 nằm trên máy chủ có địa chỉ Ethernet E2. Giao thức dùng để hỏi câu hỏi này và nhận đáp ứng được gọi là ARP (Address Resolution Protocol ). Hầu hết mọi máy trên Mạng đều chạy giao thức này. ARP được định nghĩa trong RFC 826.

Ưu điểm của việc sử dụng ARP hơn các tập tin cấu hình là tính đơn giản.Người quản lý hệ thống không phải làm nhiều ngoại trừ gán cho mỗi máy một địa chỉ IP và quyết định về mặt nạ mạng con.ARP làm phần còn lại.

Tại thời điểm này, phần mềm IP trên máy chủ 1 xây dựng một frame Ethernet được gán cho E2, đặt gói tin IP (ghi địa chỉ 192.32.65.5) trong trường payload, và bỏ nó

vào Ethernet. Địa chỉ IP và Ethernet của gói tin này được đưa ra trong Hình 5-62. NIC Ethernet của máy chủ 2 phát hiện frame này, nhận ra nó là frame cho chính nó, mổ xẻ nó và gây ra ngắt. Trình điều khiển Ethernet trích xuất packet IP từ trọng tải và chuyển nó cho phần mềm IP, phần mềm này thấy nó được xử lý đúng và xử lý nó.

Có thể tối ưu hóa nhiều cách để làm cho ARP hoạt động hiệu quả hơn. Trước hết, một khi máy đã chạy ARP, nó lưu trữ kết quả trong trường hợp cần liên lạc với cùng máy đó trong thời gian ngắn. Lần tới nó sẽ tìm ánh xạ trong bộ nhớ tạm của chính nó, do đó loại bỏ nhu cầu phát sóng thứ hai. Trong nhiều trường hợp, máy chủ 2 sẽ cần gửi trả lời, buộc nó cũng phải chạy ARP để xác định địa chỉ Ethernet của người gửi. Phát sóng ARP này có thể tránh được bằng cách để máy chủ 1 bao gồm ánh xạ IP-to-Ethernet của nó trong gói ARP. Khi phát sóng ARP đến máy chủ 2, cặp (192.32.65.7, E1) được nhập vào bộ nhớ tạm ARP của máy chủ 2. Thật ra, mọi máy trên Ethernet đều có thể nhập ánh xạ này vào bộ nhớ tạm ARP của chúng.

Để cho phép thay đổi ánh xạ, ví dụ, khi một máy được cấu hình để dùng địa chỉ IP mới (nhưng giữ địa chỉ Ethernet cũ), các mục nhập trong bộ nhớ tạm ARP sẽ hết thời sau vài phút. Một cách thông minh để giúp giữ thông tin lưu trữ hiện thời và tối ưu hóa hiệu suất là cho mọi máy phát sóng ánh xạ của nó khi nó được cấu hình. Việc phát sóng này thường được thực hiện dưới dạng một ARP tìm địa chỉ IP của nó. Không nên có đáp ứng, nhưng một tác dụng phụ của việc phát sóng là tạo hay cập nhật một mục nhập trong bộ nhớ tạm ARP của mọi máy. Đây được gọi là ARP vô cớ. Nếu một đáp ứng (bất ngờ) đến, hai máy đã được gán cùng địa chỉ IP. Lỗi này phải được quản lý mạng xử lý trước khi cả hai máy có thể dùng mạng.

Bây giờ chúng ta xem lại Hình 5-62, chỉ lần này giả định rằng máy 1 muốn gửi gói tin cho máy 4 (192.32.63.8) trên mạng EE. Máy 1 sẽ thấy địa chỉ IP đích không nằm trên mạng CS. Nó biết gửi mọi lưu lượng ngoài mạng như thế đến bộ định tuyến, còn được gọi là cổng mặc định. Theo quy ước, cổng mặc định là địa chỉ thấp nhất trên mạng (198.32.65.1 ). Để gửi một khung đến bộ định tuyến, máy 1 phải biết địa chỉ Ethernet của giao diện bộ định tuyến trên mạng CS. Nó phát hiện ra điều này bằng cách gửi một phát thanh ARP cho 198.32.65.1, từ đó nó biết được địa chỉ của nó.

/$E3$
/
. Sau đó nó gửi khung. Cơ chế tra cứu tương tự được sử dụng để gửi một gói tin từ bộ định tuyến này sang bộ định tuyến khác qua một chuỗi các bộ định tuyến trong đường dẫn Internet.

Khi NIC Ethernet của bộ định tuyến có khung này, nó đưa gói tin cho phần mềm IP. Từ mặt nạ mạng, nó biết gói tin nên được gởi vào mạng EE nơi nó sẽ đến máy 4. Nếu bộ định tuyến không biết địa chỉ Ethernet cho máy 4, nó sẽ dùng ARP để tìm lại. Bảng trong Hình 5-62 liệt kê địa chỉ IP và Ethernet nguồn và đích có mặt trong khung như đã quan sát trên mạng CS và EE. Xin quan sát rằng địa chỉ Ethernet thay đổi theo khung trên mỗi mạng, còn địa chỉ IP vẫn không đổi (vì chúng chỉ ra điểm cuối trên mọi mạng đã kết nối).

Cũng có thể gửi gói tin từ máy 1 đến máy 4 mà không cho máy 1 biết máy 4 ở trên mạng khác. Giải pháp là để bộ định tuyến trả lời ARP trên mạng CS cho máy 4 và đưa địa chỉ Ethernet của nó, E3, làm đáp ứng. Không thể để máy 4 trả lời trực tiếp, vì nó sẽ không thấy yêu cầu ARP (vì bộ định tuyến không chuyển tiếp các phát sóng cấp Ethernet ). Bộ định tuyến sẽ nhận các khung được gửi đến 192.32.63.8 và chuyển tiếp chúng lên mạng EE. Giải pháp này được gọi là ARP ủy nhiệm. Nó được dùng trong trường hợp đặc biệt, trong đó máy tính muốn xuất hiện trên mạng, mặc dù nó thật sự nằm trên mạng khác. Lấy thí dụ, một tình huống thường gặp là một máy tính di động muốn một nút nào khác nhận gói tin cho nó, khi nó không ở trên mạng riêng của nó.

# DHCP—Giao thức cấu hình máy chủ động

ARP (cũng như các giao thức Mạng khác) giả định rằng các máy được cấu hình với một số thông tin cơ bản, như địa chỉ IP của riêng chúng. Làm thế nào để các máy nhận được thông tin này? Có thể cấu hình thủ công mỗi máy tính, nhưng điều đó là tẻ nhạt và dễ gây lỗi. Có một cách tốt hơn, và nó được gọi là DHCP (Dynamic Host Configuration Protocol).

Với DHCP, mọi mạng phải có một máy phục vụ DHCP chịu trách nhiệm cấu hình. Khi máy tính khởi chạy, nó có địa chỉ lớp liên kết Ethernet hay khác được nhúng trong NIC, nhưng không có địa chỉ IP. Cũng giống ARP, máy tính phát đi một yêu cầu địa chỉ IP trên mạng của nó. Nó làm điều này bằng gói tin DISCOVER DHCP. Gói tin này phải đến máy phục vụ DHCP. Nếu máy phục vụ đó không được gắn trực tiếp vào mạng, bộ định tuyến sẽ được cấu hình để nhận các phát đi DHCP và chuyển tiếp chúng đến máy phục vụ DHCP, bất cứ nơi nào nó nằm.

Khi máy phục vụ nhận yêu cầu, nó phân bổ một địa chỉ IP tự do và gởi nó cho máy trong gói tin CHÀO DHCP (mà một lần nữa có thể được chuyển tiếp qua bộ định tuyến). Để có thể làm việc này ngay cả khi máy không có địa chỉ IP, máy phục vụ nhận diện máy bằng địa chỉ Ethernet của nó (được mang trong gói tin DISCOVER DHCP).

Một vấn đề nảy sinh khi tự động gán địa chỉ IP từ một vùng chứa, là nên gán địa chỉ IP trong bao lâu. Nếu máy chủ rời mạng và không trả lại địa chỉ IP cho máy phục vụ DHCP, địa chỉ đó sẽ bị mất vĩnh viễn. Sau một thời gian, nhiều địa chỉ có thể bị mất. Để ngăn cản điều đó xảy ra, gán địa chỉ IP có thể trong một thời gian cố định, một kỹ thuật gọi là thuê. Ngay trước khi hết hạn thuê, máy chủ phải yêu cầu gia hạn DHCP. Nếu nó không yêu cầu hoặc yêu cầu bị từ chối, máy chủ có thể không còn sử dụng địa chỉ IP đã đưa ra trước đó nữa.

DHCP được mô tả trong RFC 2131 và RFC 2132. Nó được sử dụng rộng rãi trong Internet để cấu hình tất cả các loại tham số ngoài việc cung cấp địa chỉ IP cho máy chủ. Cũng như trong mạng doanh nghiệp và gia đình, DHCP được các nhà mạng ISP sử dụng để thiết lập các thông số của thiết bị qua liên kết truy cập Internet, do đó khách hàng không cần phải gọi điện thoại cho nhà mạng ISP của họ để có được thông tin này. Ví dụ điển hình của loại

thông tin được cấu hình bao gồm mặt nạ mạng, địa chỉ IP của cổng kết nối mặc định, và địa chỉ IP của DNS và máy chủ thời gian.DHCP đã thay thế phần lớn các giao thức trước đó (gọi là RARP và BOOTP) với chức năng hạn chế hơn.

# 5.7.5 Chuyển mạch nhãn và MPLS

Cho đến nay, trong chuyến tham quan lớp mạng của Internet, chúng tôi chỉ tập trung vào các gói tin dưới dạng biểu đồ dữ liệu được chuyển tiếp bởi các bộ định tuyến IP. Ngoài ra, còn có một loại công nghệ khác đang được sử dụng rộng rãi, đặc biệt là bởi các nhà mạng ISP, để di chuyển lưu lượng Internet qua mạng của họ. Công nghệ này được gọi là MPLS (MultiProtocol Label Switching-Chuyển mạch nhãn đa giao thức) và nó gần gũi một cách nguy hiểm với chuyển mạch. Mặc dù nhiều người trong cộng đồng Internet rất ghét các mạng định hướng kết nối, nhưng ý tưởng này dường như vẫn tiếp tục quay trở lại. Như Yogi Berra đã từng nói, nó giống như một ảo giác lặp đi lặp lại. Tuy nhiên, có những khác biệt cơ bản giữa cách Internet xử lý việc xây dựng tuyến và cách các mạng định hướng kết nối thực hiện, vì vậy kỹ thuật này chắc chắn không phải là chuyển mạch truyền thống.

MPLS thêm nhãn trước mỗi gói tin, và chuyển tiếp dựa vào nhãn chứ không phải địa chỉ đích. Tạo nhãn thành chỉ mục trong bảng nội bộ sẽ giúp tìm đường ra đúng chỉ là tìm kiếm bảng. Dùng kỹ thuật này, chuyển tiếp có thể được thực hiện rất nhanh. Lợi thế này là động lực ban đầu đằng sau MPLS, vốn bắt đầu như công nghệ độc quyền được biết đến với nhiều tên khác nhau, bao gồm chuyển thẻ. Cuối cùng, IETF bắt đầu chuẩn hóa ý tưởng này. Nó được mô tả trong RFC 3031 và nhiều RFC khác. Lợi ích chính theo thời gian là định tuyến linh hoạt và chuyển tiếp phù hợp với chất lượng dịch vụ cũng như tốc độ.

Câu hỏi đầu tiên là nhãn đi đâu? Vì gói IP không được thiết kế cho mạch ảo, không có trường nào cho số mạch ảo trong phần đầu IP. Vì lý do này, một phần đầu MPLS mới phải được thêm vào trước phần đầu IP. Trên đường dẫn từ bộ định tuyến đến bộ định tuyến sử dụng PPP làm giao thức khung, định dạng khung, bao gồm các phần đầu PPP, MPLS, IP và TCP, như trong Hình 5-63.

Phần đầu chung của MPLS dài 4 byte và có bốn trường. Quan trọng nhất là trường Nhãn, chứa chỉ mục. Trường QoS chỉ ra lớp dịch vụ. Trường S liên quan đến xếp chồng nhiều nhãn (được thảo luận bên dưới ). Trường TtL chỉ ra gói tin có thể được chuyển tiếp nhiều lần hơn. Nó bị giảm tại mỗi bộ định tuyến, và nếu nó đạt 0, gói tin bị bỏ đi. Tính năng này ngăn cản vòng lặp vô hạn trong trường hợp định tuyến không ổn định.

MPLS nằm giữa giao thức lớp mạng IP và giao thức lớp liên kết PPP. Nó không phải là giao thức lớp 3 vì nó phụ thuộc vào địa chỉ lớp mạng IP hoặc khác để thiết lập đường dẫn nhãn. Nó không phải là giao thức lớp 2 vì nó chuyển tiếp gói tin qua nhiều bước nhảy, không phải một liên kết duy nhất. Vì lý do này,

![](images/f693759b2999435aafcc498f68f29f6d80c56704944c3b976724cd76174b1095.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tiêu đề"] --> B["PPP"]
A --> C["MPLS"]
A --> D["IP"]
A --> E["TCP"]
A --> F["Dữ liệu người dùng"]
A --> G["CRC"]
H["Bits"] --> I["Label"]
Tôi --> J["20"]
Tôi --> K["3"]
Tôi --> L["1"]
Tôi --> M["8"]
N["QoS"] --> O["S"]
P["TtL"] --> Q["S"]
kiểu nét gạch ngang H: 5 5
kiểu I đột quỵ-dasharray: 5 5
kiểu nét gạch ngang kiểu J: 5 5
kiểu nét gạch ngang kiểu K: 5 5
kiểu nét gạch ngang kiểu L: 5 5
kiểu M đột quỵ-dasharray: 5 5
```
</details>

Hình 5-63. Truyền một đoạn TCP dùng IP, MPLS, và PPP.

MPLS đôi khi được mô tả như là một giao thức lớp 2.5. Nó là một minh họa rằng các giao thức thực tế không phải lúc nào cũng phù hợp gọn gàng trong mô hình giao thức lớp lý tưởng của chúng tôi.

Mặt sáng hơn, bởi vì các tiêu đề MPLS không phải là một phần của gói lớp mạng hoặc khung lớp liên kết dữ liệu, MPLS ở mức độ lớn độc lập với cả hai lớp.Trong số những thứ khác, tính chất này có nghĩa là có thể xây dựng các công tắc MPLS có thể chuyển tiếp cả gói tin IP và không IP, tuỳ thuộc vào những gì hiển thị.Đặc điểm này là nơi "giao thức đa phương thức" trong tên MPLS xuất phát.MPLS cũng có thể mang gói tin IP qua các mạng không phải IP.

Khi gói tin được tăng cường MPLS đến bộ định tuyến chuyển mạch nhãn, nhãn được dùng như chỉ mục trong bảng để xác định đường đi cần dùng và nhãn mới cần dùng. Việc hoán đổi nhãn này được dùng trong mọi mạng mạch ảo. Nhãn chỉ có ý nghĩa cục bộ và hai bộ định tuyến khác nhau có thể đưa các gói tin không liên quan có cùng nhãn vào một bộ định tuyến khác để truyền trên cùng một đường đi. Để phân biệt ở đầu kia, nhãn phải được ánh xạ lại ở mỗi bước. Chúng ta đã thấy cơ chế này trong Hình 5-3. MPL

Một số người khác phân biệt chuyển tiếp và chuyển đổi. Chuyển tiếp là quá trình tìm sự khớp nhất cho địa chỉ đích trong bảng để quyết định nơi gửi gói tin. Một ví dụ là thuật toán tiền tố khớp dài nhất được dùng để chuyển tiếp IP. Ngược lại, chuyển đổi dùng nhãn lấy từ gói tin như chỉ mục vào bảng chuyển tiếp. Nó đơn giản và nhanh hơn. Tuy nhiên, những định nghĩa này không phải là chung.

Vì hầu hết các máy chủ và bộ định tuyến không hiểu MPLS, chúng ta cũng nên hỏi nhãn được gắn vào gói tin khi nào và như thế nào. Điều này xảy ra khi gói tin IP đến rìa của mạng MPLS. Bộ định tuyến nhãn cạnh (Label Edge Router) kiểm tra địa chỉ IP đích và các trường khác để xem gói tin sẽ đi theo đường dẫn MPLS nào, và đặt nhãn đúng ở phía trước gói tin. Trong mạng MPLS, nhãn này được dùng để chuyển tiếp gói tin. Ở rìa khác của mạng M

![](images/65f351c43e9400a89c2cae23e9e31603fe9564a5865206d2cabbc30417f42c1f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["IP"] --> B["Nhãn"]
B --> C["Bộ định tuyến biên nhãn"]
C --> D["Bộ định tuyến chuyển nhãn"]
D --> E["Bộ định tuyến chuyển nhãn"]
E --> F["Nhãn"]
F --> G["Xóa nhãn"]
G --> H["Nhãn"]
H --> I["(sang mạng tiếp theo)"]
B --> J["Thêm nhãn"]
D --> K["Chỉ chuyển đổi nhãn"]
```
</details>

Hình 5-64. Chuyển tiếp gói tin IP qua mạng MPLS.

để mỗi luồng có một bộ nhãn riêng thông qua mạng MPLS. Tuy nhiên, thông thường hơn đối với bộ định tuyến nhóm nhiều luồng kết thúc tại một bộ định tuyến hay mạng LAN và dùng một nhãn riêng cho chúng. Luồng được nhóm lại với nhau dưới một nhãn riêng được gọi là thuộc cùng một FEC (Lớp Tương đương Chuyển tiếp ). Lớp này không chỉ bao gồm nơi các gói tin đang đi, mà còn cả lớp dịch vụ của chúng (theo nghĩa dịch vụ phân biệt) bởi vì tất cả các gói tin được xử lý theo cùng một cách để chuyển tiếp mục đích.

Với định tuyến mạch ảo truyền thống, không thể nhóm nhiều đường dẫn riêng biệt với các điểm cuối khác nhau vào cùng một định danh mạch ảo vì sẽ không có cách nào để phân biệt chúng tại đích cuối cùng. Với MPLS, các gói vẫn chứa địa chỉ đích cuối cùng của chúng, ngoài nhãn. Ở cuối đường dẫn được dán nhãn, phần đầu nhãn có thể được gỡ bỏ và chuyển tiếp có thể tiếp tục theo cách thông thường, sử dụng địa chỉ đích của lớp mạng.

Thực ra, MPLS còn đi xa hơn nữa. Nó có thể hoạt động nhiều cấp cùng lúc bằng cách thêm nhiều nhãn vào trước gói tin. Lấy thí dụ, giả sử có nhiều gói tin đã có nhãn khác nhau (vì chúng ta muốn xử lý gói tin khác nhau ở đâu đó trong mạng) mà đi theo một đường dẫn chung đến một đích nào đó. Thay vì thiết lập nhiều đường dẫn chuyển đổi nhãn, mỗi nhãn cho một nhãn khác nhau, chúng ta có thể thiết lập một đường dẫn duy nhất. Khi các gói tin đã có nhãn đi đến điểm bắt đầu của đường dẫn này, một nhãn khác được thêm vào trước. Đây được gọi là một chồng nhãn. Nhãn ngoài cùng dẫn các gói tin dọc theo đường dẫn. Nó được gỡ bỏ ở cuối đường dẫn, và các nhãn được hiển thị, nếu có, được dùng để chuyển tiếp gói tin xa hơn. Bít S trong Hình 5-63 cho phép bộ định tuyến gỡ bỏ nhãn để biết còn nhãn nào không. Nó được đặt thành 1 cho nhãn dưới cùng và 0 cho tất cả các nhãn khác.

Câu hỏi cuối cùng chúng ta sẽ hỏi là bảng chuyển tiếp nhãn được thiết lập như thế nào để gói tin theo chúng. Đây là một vùng khác biệt lớn giữa thiết kế MPLS và thiết kế mạch ảo thông thường. Trong mạng mạch ảo truyền thống, khi người dùng muốn thiết lập kết nối, gói tin thiết lập được chạy vào mạng để tạo đường dẫn và ghi mục bảng chuyển tiếp. MPLS không liên quan đến người dùng trong giai đoạn thiết lập. Yêu cầu người dùng làm gì khác hơn gửi một bảng dữ liệu sẽ phá hỏng quá nhiều phần mềm Internet sẵn có.

Thay vào đó, thông tin chuyển tiếp được thiết lập bởi các giao thức kết hợp giữa giao thức định tuyến và giao thức thiết lập kết nối. Những giao thức điều khiển này được tách ra khỏi chuyển tiếp nhãn, cho phép sử dụng nhiều giao thức điều khiển khác nhau. Một trong các biến thể hoạt động như thế này. Khi bộ định tuyến được khởi động, nó kiểm tra xem đường nào là đích cuối cùng (ví dụ, tiền tố nào thuộc về giao diện của nó). sau đó nó tạo một hoặc nhiều FEC cho chúng, phân bổ nhãn cho mỗi cái, và chuyển nhãn cho các bộ phận lân cận. Chúng, đến lượt chúng, nhập nhãn vào bảng chuyển tiếp và gửi nhãn mới cho các bộ phận lân cận, cho đến khi tất cả bộ định tuyến đã có đường dẫn. Tài nguyên cũng có thể được dành riêng khi đường dẫn được xây dựng để đảm bảo chất lượng dịch vụ thích hợp. Các biến thể khác có thể thiết lập các đường dẫn khác nhau, như đường dẫn kỹ thuật giao thông có tính đến khả năng không sử dụng, và tạo đường dẫn theo yêu cầu để hỗ trợ các dịch vụ như chất lượng dịch vụ.

Mặc dù ý tưởng cơ bản đằng sau MPLS là đơn giản, các chi tiết là phức tạp, với nhiều biến thể và trường hợp sử dụng đang được phát triển tích cực. Để biết thêm thông tin, xem Davie và Farrel (2008) và Davie và Rekhter (2000).

# 5.7.6 OSPF—Giao thức định tuyến cổng nội bộ

Chúng ta đã hoàn thành nghiên cứu về cách các gói tin được chuyển tiếp trên Internet. Giờ là lúc chuyển sang chủ đề tiếp theo: định tuyến trên Internet. Như đã đề cập, Internet được tạo thành từ một số lượng lớn các mạng độc lập hoặc hệ thống tự động (Autonomous Systems-ASes ), được điều hành bởi nhiều tổ chức khác nhau, thường là công ty, trường đại học hoặc nhà mạng ISP. Trong mạng riêng, một tổ chức có thể sử dụng thuật toán riêng để định tuyến nội bộ, hay định tuyến nội miền, như thường được biết đến. Tuy nhiên, chỉ có một số ít các giao thức chuẩn phổ biến. Trong phần này, chúng ta sẽ nghiên cứu vấn đề định tuyến nội miền và xem xét giao thức OSPF được sử dụng rộng rãi trong thực tế. Giao thức định tuyến nội miền còn được gọi là IGP (Interior Gateway Protocol ). Trong phần tiếp theo, chúng ta sẽ nghiên cứu vấn đề định tuyến giữa các mạng độc lập, hay định tuyến liên miền. Trong trường hợp đó, tất cả các mạng phải sử dụng cùng một giao thức định tuyến liên miền hoặc giao thức ngoài cổng. Giao thức được sử dụng trên Internet là BGP (Border Gateway Protocol ). Điều này sẽ được đề cập trong Mục 5.7.7.

Các giao thức định tuyến nội miền ban đầu sử dụng thiết kế vector khoảng cách, dựa trên thuật toán Bellman-Ford phân tán được thừa hưởng từ ARPANET. RIP (Giao thức thông tin định tuyến) là ví dụ chính được sử dụng cho đến ngày nay. Nó hoạt động tốt trong các hệ thống nhỏ, nhưng kém hiệu quả hơn khi các mạng lớn hơn. Nó cũng gặp vấn đề từ đếm đến vô cực và hội tụ chậm. ARPANET chuyển sang giao thức trạng thái liên kết vào tháng 5/1979 vì những vấn đề này, và năm 1988 IETF bắt đầu nghiên cứu giao thức trạng thái liên kết để định tuyến nội miền. Giao thức đó, được gọi là OSPF (Con đường ngắn nhất), trở thành tiêu chuẩn vào năm 1990. Nó dựa trên một giao thức gọi là IS-IS (Hệ thống trung gian đến Hệ thống trung gian), trở thành tiêu chuẩn ISO. Vì di sản chung, hai giao thức giống nhau hơn là khác nhau. Để biết thêm chi tiết, xem RFC 2328.

Chúng là giao thức định tuyến nội miền chiếm ưu thế, và hầu hết các nhà cung cấp bộ định tuyến hiện nay đều hỗ trợ cả hai. OSPF được sử dụng rộng rãi hơn trong mạng công ty, và IS-IS được sử dụng rộng rãi hơn trong mạng ISP. Trong hai giao thức này, chúng tôi sẽ phác thảo cách OSPF hoạt động.

Với kinh nghiệm lâu năm với các giao thức định tuyến khác, nhóm thiết kế OSPF có một danh sách dài các yêu cầu phải đáp ứng. Đầu tiên, thuật toán phải được công bố trên các tài liệu mở, do đó chữ "O" trong OSPF sẽ không được sử dụng. Thứ hai, giao thức mới phải hỗ trợ nhiều số liệu khoảng cách, bao gồm khoảng cách vật lý, độ trễ, v. v. Thứ ba, nó phải là một thuật toán động, một thuật toán thích ứng với những thay đổi trong cấu trúc liên kết một cách tự động và nhanh chóng

Thứ tư, mới đối với OSPF, nó phải hỗ trợ định tuyến dựa trên loại dịch vụ. Giao thức mới phải có khả năng định tuyến lưu lượng thời gian thực theo một cách và lưu lượng khác theo một cách khác. Vào thời điểm đó, IP có Trường Loại Dịch vụ, nhưng không có giao thức định tuyến nào sử dụng nó. Trường này đã được đưa vào OSPF nhưng vẫn không ai sử dụng nó, và cuối cùng nó đã bị loại bỏ. Có lẽ yêu cầu này đi trước thời đại, vì nó đi trước công việc của IETF về các dịch vụ khác biệt, đã trẻ hóa các lớp dịch vụ.

Thứ năm, và liên quan đến các trên, OSPF đã phải làm cân bằng tải, chia nhỏ tải qua nhiều dòng. Hầu hết các giao thức trước đây gửi tất cả các gói tin trên một tuyến đường tốt nhất duy nhất, ngay cả khi có hai tuyến đường tốt như nhau. Tuyến đường khác đã không được sử dụng ở tất cả. Trong nhiều trường hợp, chia nhỏ tải qua nhiều tuyến cho hiệu suất tốt hơn.

Thứ sáu, hỗ trợ cho các hệ thống phân cấp là cần thiết.By 1988, một số mạng đã phát triển lớn đến nỗi không có bộ định tuyến nào có thể được mong đợi để biết toàn bộ cấu trúc liên kết.OSPF đã được thiết kế để không có bộ định tuyến nào phải làm điều đó.

Thứ bảy, một số biện pháp an ninh được yêu cầu để ngăn các sinh viên vui tính đánh lừa các bộ định tuyến bằng cách gửi thông tin định tuyến sai. Cuối cùng, cần có điều khoản để xử lý các bộ định tuyến được kết nối với Internet thông qua đường hầm. Các giao thức trước đây không xử lý tốt việc này.

OSPF hỗ trợ cả hai liên kết điểm-điểm (ví dụ, SONET) và mạng phát sóng (ví dụ, hầu hết các mạng LAN). thực tế, nó có thể hỗ trợ các mạng với nhiều bộ định tuyến, mỗi trong số đó có thể giao tiếp trực tiếp với các mạng khác (gọi là mạng đa truy cập) ngay cả khi chúng không có khả năng phát sóng. các giao thức trước đó đã không xử lý trường hợp này tốt.

Một ví dụ về mạng hệ thống tự trị được đưa ra trong Hình 5-65 (a ). Các máy bị bỏ qua vì chúng thường không đóng vai trò trong OSPF, trong khi các bộ định tuyến và mạng (có thể chứa máy chủ) thì có. Hầu hết các bộ định tuyến trong Hình 5-65 (a) được kết nối với các bộ định tuyến khác bằng các liên kết điểm-điểm, và với các mạng để đến được các máy chủ trên các mạng đó. Tuy nhiên, các bộ định tuyến R3, R4, và R5 được kết nối bằng

OSPF hoạt động bằng cách trừu tượng hoá tập hợp các mạng, bộ định tuyến và liên kết thực tế thành một đồ thị trực tiếp trong đó mỗi cung được gán một trọng số (khoảng cách, độ trễ, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài, độ dài,

![](images/483e15fee5f1b80f7a23fc3aaaf00d3b4b37218b55c46b0c60849343cce50424.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
LAN1["LAN 1"] --> R1["R1"]
LAN2["LAN 2"] --> R2["R2"]
R1 --> R3["R3"]
R2 --> R3
R3 --> R4["R4"]
R4 --> LAN3["LAN 3"]
R5["R5"] --> LAN4["LAN 4"]
```
</details>

![](images/47c17b26972e48f3e74782abf35b3815bac92eabbda2e7688db05cf71d1d07c9.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
LAN1["LAN 1"] --|1| R1["R1"]
LAN2["LAN 2"] --|1| R2["R2"]
R1 -->|5| R3["R3"]
R2 -->|4| R1
R2 -->|8| R3
R3 -->|3| LAN3["LAN 3"]
R3 --|0| R5["R5"]
R4["R4"] --|3| LAN3
R4 --|0| LAN3
R5 -->|4| LAN4["LAN 4"]
R5 --|0| LAN3
```
</details>

Hình 5-65. (a) Một hệ thống tự hành. (b) Một biểu diễn đồ thị của (a).

v. v.) Một kết nối điểm-điểm giữa hai bộ định tuyến được biểu thị bằng một cặp cung, mỗi cung theo một hướng. Trọng số của chúng có thể khác nhau. Một mạng phát sóng được biểu thị bằng một nút cho chính mạng đó, cộng với một nút cho mỗi bộ định tuyến. Các cung từ nút mạng đó đến các bộ định tuyến có trọng số 0. Tuy nhiên, chúng quan trọng, vì không có chúng thì không có đường dẫn qua mạng. Các mạng khác, chỉ có máy chủ, chỉ có một cung đi đến chúng, không có cung trở về. Cấu trúc này cho các tuyến cho máy chủ, nhưng không đi qua chúng.

Hình 5-65 (b) cho thấy biểu diễn mạng bằng đồ thị của Hình 5-65 (a ). Về cơ bản, OSPF biểu diễn mạng thực tế dưới dạng đồ thị như thế này, rồi dùng phương pháp trạng thái liên kết để mọi bộ định tuyến tính đường đi ngắn nhất từ chính nó đến mọi nút khác. Có thể tìm thấy nhiều đường đi ngắn như nhau. Trong trường hợp này, OSPF nhớ tập hợp các đường đi ngắn nhất, và trong khi chuyển tiếp gói tin, lưu lượng được chia cho chúng. Điều này giúp cân bằng tải. Nó

Nhiều AS trong Internet có quy mô lớn và không tầm thường. Để hoạt động ở quy mô này, OSPF cho phép phân chia AS thành các khu vực được đánh số, trong đó một khu vực là mạng hoặc một tập hợp các mạng liền kề. Các khu vực không chồng chéo lên nhau nhưng không cần phải đầy đủ, nghĩa là một số bộ định tuyến có thể không thuộc khu vực nào. Các bộ định tuyến nằm hoàn toàn trong một khu vực được gọi là bộ định tuyến nội bộ. Một khu vực là sự khái quát hóa của một mạng riêng lẻ. Bên ngoài khu vực, các điểm đến của nó có thể nhìn thấy nhưng không phải cấu trúc liên kết của nó. Đặc điểm này giúp quy hoạch các đường dẫn.

Mỗi AS có một vùng xương sống, được gọi là vùng 0. Các bộ định tuyến trong khu vực này được gọi là bộ định tuyến xương sống. Tất cả các khu vực được kết nối với xương sống, có thể bằng đường hầm, vì vậy có thể đi từ bất kỳ khu vực nào trong AS đến bất kỳ khu vực nào khác trong AS thông qua

Đường trục. Đường hầm được biểu diễn trên đồ thị chỉ là một vòng cung khác với chi phí. Cũng như các khu vực khác, cấu trúc liên kết của đường trục không thể nhìn thấy bên ngoài đường trục.

Mỗi bộ định tuyến kết nối đến hai hay nhiều vùng được gọi là bộ định tuyến biên vùng. Nó cũng phải là một phần của xương sống. Công việc của bộ định tuyến biên vùng là tóm tắt các điểm đến trong vùng này và chèn tóm tắt này vào các vùng khác mà nó kết nối. Tóm tắt này bao gồm thông tin chi phí nhưng không phải mọi chi tiết của tô pô trong vùng. Chuyển thông tin chi phí cho phép máy chủ ở vùng khác tìm bộ định tuyến biên vùng tốt nhất để vào vùng. Không chuyển thông tin tô pô làm giảm lưu lượng và đơn giản hóa tính toán đường ngắn nhất của bộ định tuyến ở vùng khác. Tuy nhiên, nếu chỉ có một bộ định tuyến biên ngoài vùng, ngay cả tóm tắt cũng không cần phải được chuyển. Các đường đến điểm đến ngoài vùng luôn luôn bắt đầu với câu lệnh "Đến bộ định tuyến biên." Kiểu vùng này được gọi là vùng mẩu.

Loại bộ định tuyến cuối cùng là bộ định tuyến biên AS. Nó chèn các tuyến đến điểm đến bên ngoài trên các AS khác vào khu vực. Các tuyến bên ngoài sau đó xuất hiện dưới dạng điểm đến có thể đạt được thông qua bộ định tuyến biên AS với một số chi phí. Một tuyến bên ngoài có thể được chèn vào một hoặc nhiều bộ định tuyến biên AS. Mối quan hệ giữa các AS, khu vực và các loại bộ định tuyến khác nhau được hiển thị trong Hình 5-66. Một bộ định tuyến có thể đóng nhiều vai trò, ví dụ, một bộ

![](images/d0d48882a23606d9b5fab9738bfd7efc7c7b96c606931d2ab2d79449328e1af8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Một hệ thống tự trị"] --> B["Khu vực 0 (xương sống)"]
A --> C["Khu 1"]
A --> D["Khu vực 2 (sơ khai)"]
B --> E["Bộ định tuyến đường trục"]
B --> F["Bộ định tuyến ranh giới AS"]
C --> G["Bộ định tuyến nội bộ"]
D --> H["Bộ định tuyến biên giới khu vực"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#ffc,đột quỵ:#333
kiểu F điền:#cfc,đột quỵ:#333
kiểu G điền:#cfc,đột quỵ:#333
kiểu H điền:#cfc,đột quỵ:#333
```
</details>

Hình 5-66. Mối liên quan giữa các vùng xương cùng, xương sống và các vùng trong OSPF.

Trong khi hoạt động bình thường, mỗi bộ định tuyến trong một vùng có cùng cơ sở dữ liệu trạng thái liên kết và chạy cùng thuật toán đường dẫn ngắn nhất. Công việc chính của nó là tính đường dẫn ngắn nhất từ chính nó đến mọi bộ định tuyến và mạng khác trong toàn bộ hệ thống. Một bộ định tuyến biên vùng cần cơ sở dữ liệu cho mọi vùng được kết nối và phải chạy thuật toán đường dẫn ngắn nhất cho mỗi vùng riêng.

Đối với nguồn và đích trong cùng một vùng, tuyến đường nội bộ tốt nhất (hoàn toàn nằm trong vùng) được chọn. Đối với nguồn và đích trong vùng khác nhau, tuyến đường liên vùng phải đi từ nguồn đến trục, qua trục đến vùng đích, và sau đó đến đích. Thuật toán này ép buộc một ngôi sao

Cấu hình trên OSPF, với trục là trục chính và các khu vực khác là các nan hoa.Bởi vì các lộ trình với chi phí thấp nhất được chọn, các bộ định tuyến ở các phần khác nhau của mạng có thể sử dụng các bộ định tuyến biên khu vực khác nhau để đi vào vùng trục chính và đích.Gói tin được định tuyến từ nguồn đến đích "như hiện tại." Chúng không được đóng gói hoặc định tuyến (trừ khi đi đến một khu vực mà kết nối duy nhất với trục chính là đường hầm).

Khi bộ định tuyến khởi động, nó gửi thông điệp HELLO trên tất cả các đường điểm đến điểm của nó và đa cổng trên mạng LAN cho nhóm bao gồm tất cả các bộ định tuyến khác. Từ các phản hồi, mỗi bộ định tuyến biết những người lân cận của nó là ai. Các bộ định tuyến trên cùng một mạng LAN đều là người lân cận.

OSPF hoạt động bằng cách trao đổi thông tin giữa các bộ định tuyến liền kề, không giống như giữa các bộ định tuyến lân cận. Đặc biệt, không hiệu quả khi mỗi bộ định tuyến trên mạng LAN nói chuyện với mọi bộ định tuyến khác trên mạng LAN. Để tránh tình trạng này, một bộ định tuyến được chọn làm bộ định tuyến được chỉ định. Nó được cho là liền kề với mọi bộ định tuyến khác trên mạng LAN của nó, và trao đổi thông tin với chúng. Thực tế, nó hoạt động như nút đơn đại diện cho mạng LAN. Các bộ định tuyến liền kề không liền kề không trao đổi thông tin với nhau. Bộ định tuyến được chỉ định dự phòng luôn luôn được cập nhật để dễ dàng chuyển đổi nếu bộ định tuyến chính được chỉ định bị lỗi và cần phải thay thế ngay lập tức.

Trong khi hoạt động bình thường, mỗi bộ định tuyến định kỳ gửi thông điệp LIÊN KẾT CẬP NHÀ NƯỚC vào mỗi bộ định tuyến lân cận nó. Những thông điệp này cho biết trạng thái của nó và cung cấp chi phí được dùng trong cơ sở dữ liệu tôpô. Những thông điệp bị tràn được nhận biết, để làm cho chúng đáng tin. Mỗi thông điệp có một số thứ tự, để bộ định tuyến có thể xem một thông điệp LIÊN KẾT NHÀ NƯỚC đến có cũ hơn hay mới hơn những gì nó đang có. Bộ định tuyến cũng gửi những thông điệp này khi liên kết đi lên hay xuống hay chi phí thay đổi.

Thông điệp MÔ TẢ CƠ SỞ DỮ LIỆU cung cấp số thứ tự của mọi mục nhập trạng thái liên kết hiện thời của người gửi. Bằng cách so sánh giá trị của nó với giá trị của người gửi, người nhận có thể xác định ai có giá trị gần đây nhất. Thông điệp này được dùng khi đưa ra liên kết.

Một trong hai đối tác có thể yêu cầu thông tin trạng thái liên kết từ đối tác kia bằng cách sử dụng các tin nhắn LIÊN KẾT NHÀ NƯỚC YÊU CẦU. Kết quả của thuật toán này là mỗi cặp bộ định tuyến liền kề kiểm tra xem ai có dữ liệu gần đây nhất, và thông tin mới được lan truyền khắp khu vực theo cách này. Tất cả các tin nhắn này được gửi trực tiếp trong các gói IP. Năm loại tin nhắn được tóm tắt trong Hình 5-67.

Cuối cùng, chúng ta có thể ghép tất cả các phần lại với nhau. Sử dụng ngập, mỗi bộ định tuyến thông báo cho tất cả các bộ định tuyến khác trong khu vực của nó về các liên kết của nó với các bộ định tuyến và mạng khác và chi phí của các liên kết này. Thông tin này cho phép mỗi bộ định tuyến xây dựng biểu đồ cho khu vực của nó và tính toán các đường ngắn nhất. Vùng trục cũng làm điều này. Ngoài ra, các bộ định tuyến trục chấp nhận thông tin từ các bộ định tuyến biên khu vực để tính toán tuyến đường tốt nhất từ mỗi bộ định tuyến trục đến mọi bộ định tuyến khác.

<table><tr><td>Message type</td><td>Description</td></tr><tr><td>Hello</td><td>Used to discover who the neighbors are</td></tr><tr><td>Link state update</td><td>Provides the sender&#x27;s costs to its neighbors</td></tr><tr><td>Link state ack</td><td>Acknowledges link state update</td></tr><tr><td>Database description</td><td>Announces which updates the sender has</td></tr><tr><td>Link state request</td><td>Requests information from the partner</td></tr></table>

Hình 5-67. Năm loại thông báo OSPF.

Thông tin này được truyền lại cho bộ định tuyến biên trong khu vực, mà quảng cáo nó trong khu vực của họ. Sử dụng thông tin này, bộ định tuyến nội bộ có thể chọn đường tốt nhất đến điểm đích bên ngoài khu vực của họ, bao gồm bộ định tuyến thoát tốt nhất đến xương sống.

# 5.7.7 BGP—Giao thức định tuyến cổng bên ngoài

Trong một AS, OSPF và IS-IS là các giao thức thường được dùng. Giữa các AS, một giao thức khác, gọi là BGP (Border Gateway Protocol ), được dùng. Một giao thức khác cần thiết vì mục đích của giao thức miền nội bộ và giao thức miền liên miền không giống nhau. Tất cả các giao thức miền nội bộ phải làm là di chuyển gói tin càng hiệu quả càng tốt từ nguồn đến đích. Nó không phải lo lắng về chính trị.

Ngược lại, giao thức định tuyến liên miền lại rất quan tâm đến chính trị (Metz, 2001 ). Ví dụ, một AS của công ty có thể muốn có khả năng gửi gói tin đến bất kỳ trang web Internet nào và nhận gói tin từ bất kỳ trang web Internet nào. Tuy nhiên, nó có thể không muốn mang các gói tin quá cảnh có nguồn gốc từ một AS nước ngoài và kết thúc ở một AS nước ngoài khác, ngay cả khi AS của chính nó nằm trên con đường ngắn nhất giữa hai AS nước ngoài (" Đó là vấn đề của họ, không phải của chúng ta " ). Mặt khác, nó có thể sẵn sàng mang lưu lượng quá cảnh cho các AS lân cận, hoặc thậm chí cho các AS khác đã trả tiền cho dịch vụ này. Ví dụ, các công ty điện thoại có thể sẵn sàng đóng vai trò là nhà mạng cho khách hàng của họ, nhưng không phải cho những người khác. Các giao thức cổng bên ngoài nói chung, và BGP nói riêng, được thiết kế để cho phép nhiều loại chính sách định tuyến được thực thi trong lưu lượng liên AS.

Các chính sách điển hình liên quan đến các cân nhắc chính trị, an ninh hoặc kinh tế. Một vài ví dụ về các ràng buộc định tuyến có thể là:

1. Không được kinh doanh lưu lượng trên mạng lưới cơ sở giáo dục.
2. Không bao giờ được cho giao thông từ Lầu Năm Góc đi qua Iraq.
3. Sử dụng TeliaSonera thay cho Verizon vì giá thành rẻ hơn.
4. Không sử dụng A T&T ở Úc vì hiệu suất kém.
5. Lưu lượng bắt đầu hoặc kết thúc tại Apple không nên quá cảnh Google.

Như bạn có thể hình dung từ danh sách này, các chính sách định tuyến có thể mang tính cá nhân cao. Chúng thường mang tính độc quyền vì chứa đựng thông tin kinh doanh nhạy cảm. Tuy nhiên, chúng ta có thể mô tả một số mô hình nắm bắt được lý lẽ của các công ty trên và thường được sử dụng làm điểm khởi đầu.

Chính sách định tuyến được thực hiện bằng cách quyết định lưu lượng có thể chảy qua đường dẫn nào giữa các AS. Một chính sách phổ biến là ISP của khách hàng trả tiền cho một ISP khác để chuyển gói tin đến bất kỳ điểm đến nào khác trên Internet và nhận gói tin gửi từ bất kỳ điểm đến nào khác. ISP của khách hàng được cho là mua dịch vụ chuyển tiếp từ ISP của nhà cung cấp. Điều này rất giống với việc khách hàng ở nhà mua dịch vụ truy cập Internet từ ISP. Để hoạt động, nhà cung cấp nên quảng cáo các tuyến đường đến tất cả các điểm đến trên Internet cho khách hàng qua đường dẫn kết nối chúng. Bằng cách này, khách hàng sẽ có một tuyến đường để gửi gói tin đi bất kỳ đâu. Ngược lại, khách hàng chỉ nên quảng cáo các tuyến đường đến các điểm đến trên mạng cho nhà cung cấp. Điều này sẽ cho phép nhà cung cấp gửi lưu lượng đến khách hàng chỉ cho những địa chỉ đó; khách hàng không muốn xử lý lưu lượng dành cho các điểm đến khác.

Chúng ta có thể thấy một ví dụ về dịch vụ quá cảnh trong Hình 5-68. Có bốn AS được kết nối. Kết nối thường được thực hiện bằng một đường dẫn tại IXP (Internet eXchange Points ), nơi mà nhiều ISP có một đường dẫn để kết nối với các ISP khác. AS2, AS3, và AS4 là khách hàng của AS1. Họ mua dịch vụ quá cảnh từ AS1. Do đó, khi nguồn A gửi đến đích C, các gói tin sẽ đi từ AS2 đến AS1 và cuối cùng đến AS4. Các quảng cáo định tuyến đi theo hướng ngược lại với các gói tin. AS4 quảng cáo C là đích đến cho nhà cung cấp dịch vụ quá cảnh AS1, để các nguồn đến C thông qua AS1. Sau đó, AS1 quảng cáo một tuyến đến C cho các khách hàng khác, bao gồm AS2, để khách hàng biết họ có thể gửi lưu lượng đến C thông qua AS1.

![](images/488092632dc7b0a7b927dad8b0d297f67616756f2e8109724c05cd495f54d534.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["AS1"] -->|CU| AS2["AS2"]
A -->|TR| AS3["AS3"]
A -->|CU| AS4["AS4"]
AS2 -->|PE| A
AS3 -->|PE| B["B"]
AS4 -->|C| C["C"]
AS2 -.->|Đường dẫn của gói IP (rắn)| A
AS3 -.->|Đường dẫn quảng cáo định tuyến BGP (dấu gạch ngang)| AS2
AS4 -.->|Chính sách định tuyến: TR = Quá cảnh CU = Khách hàng PE = Ngang hàng| AS1
```
</details>

Hình 5-68. Chính sách định tuyến giữa bốn hệ thống tự trị.

Trong Hình 5-68, tất cả các AS khác đều mua dịch vụ vận chuyển từ AS1. Điều này cung cấp cho họ kết nối để họ có thể tương tác với bất kỳ máy chủ nào trên Internet. Tuy nhiên, các AS khác có thể không có kết nối Internet.

Họ phải trả tiền cho đặc quyền này. Giả sử rằng AS2 và AS3 trao đổi rất nhiều lưu lượng truy cập. Giả sử mạng của họ đã được kết nối, nếu họ muốn, họ có thể sử dụng một chính sách khác-họ có thể gửi lưu lượng trực tiếp cho nhau miễn phí. Điều này sẽ giảm lượng lưu lượng truy cập mà họ phải có AS1 cung cấp thay mặt họ, và hy vọng nó sẽ giảm hóa đơn của họ. Chính sách này được gọi là kết nối không thanh toán hoặc kết nối không thanh toán.

Để thực hiện việc xem xét không thanh toán, hai AS gửi quảng cáo định tuyến cho nhau để tìm địa chỉ nằm trong mạng của chúng. Làm như vậy có khả năng cho AS2 gửi gói tin AS3 từ A đến B và ngược lại. Tuy nhiên, chú ý rằng xem xét không thanh toán không phải là bắc cầu. Trong Hình 5-68, AS3 và AS4 cũng ngang hàng với nhau. Sắp xếp này cho phép lưu lượng từ C đến B được gửi trực tiếp đến AS4. Nếu C gửi gói tin đến A thì sao? AS3 chỉ quảng cáo một tuyến đến B đến AS4. Nó không quảng cáo một tuyến đến A. Hệ quả là lưu lượng sẽ không đi qua từ AS4 đến AS3 đến AS2, dù có một đường dẫn vật lý. Hạn chế này đúng như AS3 muốn. Nó ngang hàng với AS4 để trao đổi lưu lượng, nhưng không muốn mang lưu lượng từ AS4 đến phần khác của Mạng vì nó không được trả tiền để làm như vậy. Thay vào đó, AS4 nhận dịch vụ trung chuyển từ AS1. Như vậy, chính AS1 sẽ mang gói tin từ C đến A.

Giờ chúng ta đã biết về việc không có quá cảnh và thanh toán, chúng ta cũng có thể thấy A, B và C có các thỏa thuận quá cảnh. Ví dụ, A phải mua quyền truy cập Internet từ AS2. A có thể là một máy tính gia đình hoặc một mạng lưới công ty với nhiều mạng LAN. Tuy nhiên, nó không cần chạy BGP vì nó là một mạng nhỏ được kết nối với phần còn lại của Internet chỉ bằng một liên kết. Vì vậy, nơi duy nhất để nó gửi gói tin được gửi ra ngoài mạng là qua liên kết đến AS2. Không còn nơi nào khác để đi. Đường dẫn này có thể được sắp xếp đơn giản bằng cách thiết lập một lộ trình mặc định. Vì lý do này, chúng ta không hiển thị A, B và C là các AS tham gia định tuyến liên miền.

Thỏa thuận kinh doanh theo dõi và giao thông không thanh toán được thực hiện thông qua kết hợp các chính sách định tuyến (1) ưu tiên nhiều tuyến đến một điểm đến, (2) lọc cách quảng cáo các tuyến đến mạng lân cận. Nói chung, ưu tiên hoạt động như sau: bộ định tuyến sẽ ưu tiên các tuyến được học từ khách hàng trả tiền trước, tiếp theo là các tuyến được học từ các nhà cung cấp không thanh toán, và cuối cùng là các tuyến được học từ mạng lưới nhà cung cấp. Lý do đơn giản: AS sẽ muốn gửi lưu lượng dọc theo các tuyến được trả tiền, thay vì gửi lưu lượng trên các tuyến phải trả tiền để sử dụng. Vì lý do tương tự, AS sẽ quảng cáo tất cả các tuyến cho khách hàng, nhưng sẽ không quảng cáo lại các tuyến được học từ nhà cung cấp không thanh toán hoặc nhà cung cấp dịch vụ đi lại cho các nhà cung cấp khác. Ngoài hai thỏa thuận kinh doanh này, AS còn có các thỏa thuận khác, bao gồm cả theo dõi có trả tiền, theo đó AS trả tiền cho AS khác để truy cập các tuyến được học từ khách hàng AS đó. Theo dõi có trả tiền tương tự như theo dõi không thanh toán, ngoại trừ việc tiền đổi tay. Cuối cùng, cũng có thể có các thỏa thuận đi lại một phần, theo đó AS có thể trả tiền cho AS khác để đi đến một số điểm đến Internet.

Một số mạng công ty được kết nối với nhiều ISP.Kỹ thuật này được dùng để tăng độ tin cậy, vì nếu đường dẫn qua một ISP bị lỗi, công ty có thể sử dụng đường dẫn qua ISP khác.Kỹ thuật này được gọi là đa kết nối.Trong trường hợp này, mạng công ty có thể chạy một giao thức định tuyến liên miền (ví dụ BGP) để cho các AS khác biết địa chỉ nào nên được truy cập qua các liên kết ISP.

Có rất nhiều biến thể của các chính sách này, nhưng chúng đã minh họa cách các mối quan hệ kinh doanh và kiểm soát nơi quảng cáo tuyến đường có thể thực hiện các loại chính sách khác nhau. Bây giờ chúng ta sẽ xem xét chi tiết hơn cách các bộ định tuyến chạy BGP quảng cáo các tuyến đường với nhau và chọn các đường dẫn để chuyển tiếp các gói tin.

BGP là một dạng giao thức véc tơ khoảng cách, nhưng nó không giống giao thức véc tơ khoảng cách nội miền như RIP. Chúng ta đã thấy chính sách này, thay vì khoảng cách tối thiểu, được dùng để chọn đường dẫn cần dùng. Một khác biệt lớn khác là thay vì chỉ duy trì chi phí của đường dẫn đến mỗi đích, mỗi bộ định tuyến BGP theo dõi đường dẫn được dùng. Cách tiếp cận này được gọi là giao thức véc tơ đường dẫn. Đường dẫn bao gồm bộ định tuyến hop kế tiếp (có thể ở phía bên kia của ISP, không kề nhau) và chuỗi AS, hay đường dẫn AS, mà đường dẫn đã theo (được cho theo thứ tự ngược lại ). Cuối cùng, các cặp bộ định tuyến BGP giao tiếp với nhau bằng cách thiết lập kết nối TCP. Hoạt động theo cách này cung cấp sự giao tiếp đáng tin cậy và cũng che giấu mọi chi tiết của mạng đang được truyền qua.

Một ví dụ về cách quảng cáo tuyến BGP được hiển thị trong Hình 5-69. Có ba AS và một trong những trung gian cung cấp quá cảnh cho các ISP bên trái và bên phải. Một quảng cáo tuyến đường để tiền tố C bắt đầu bằng AS3. Khi nó được lan truyền qua liên kết đến R2c ở đầu hình, nó có đường dẫn AS đơn giản là AS3 và bộ định tuyến tiếp theo là R3a. Ở dưới cùng, nó có cùng đường dẫn AS nhưng một bước tiếp theo khác vì nó đã gặp một liên kết khác. Quảng cáo này tiếp tục lan truyền và vượt qua ranh giới thành AS1. Tại bộ định tuyến R1a, ở đầu hình, đường dẫn AS là AS2, AS3 và bước tiếp theo là R2a.

Mang theo đường dẫn hoàn chỉnh với đường dẫn sẽ dễ dàng cho bộ định tuyến nhận phát hiện và phá vòng lặp định tuyến. Nguyên tắc là mỗi bộ định tuyến gửi một đường dẫn bên ngoài AS sẽ thêm số AS riêng của nó vào đường dẫn đó. (Đó là lý do tại sao danh sách này theo thứ tự ngược lại.) Khi bộ định tuyến nhận một đường dẫn, nó kiểm tra xem số AS riêng của nó đã ở trong đường dẫn AS chưa. Nếu có, một vòng lặp đã được phát hiện và quảng cáo bị bỏ đi. Tuy nhiên, hơi trớ trêu, cuối những năm 1990 người ta đã nhận ra rằng mặc dù sự đề phòng này, BGP vẫn bị một phiên bản của bài toán đếm đến vô cực (Labovitz et al. , 2001 ). Không có vòng lặp tồn tại lâu, nhưng các đường dẫn đôi khi có thể hội tụ chậm và có vòng lặp tạm thời.

Đưa ra danh sách các AS là một cách thô sơ để chỉ định đường dẫn. Một AS có thể là một công ty nhỏ, hoặc một mạng lưới xương sống quốc tế. Không có cách nào để chỉ ra từ tuyến đường. BGP thậm chí không thử vì các AS khác nhau có thể sử dụng các giao thức nội miền khác nhau mà chi phí không thể so sánh được. Ngay cả khi có thể so sánh chúng, một AS có thể không muốn tiết lộ các số liệu nội bộ của mình. Đây là một trong những cách mà các giao thức định tuyến liên miền khác với các giao thức nội miền.

![](images/161fdfa37c03c406a4cfffc71dc19e969e0eb79d90959bc8e1a11c7b50884b27.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
đồ thị con AS1
A1["AS1"] -->|C, AS2, AS3, R1a| R1a["R1a"]
B1["AS1"] -->|C, AS2, AS3, R1b| R1b["R1b"]
A1 -.->|R1a| R2a["R2a"]
B1 -.->|R1b| R2b["R2b"]
A1 -.->|R1a| R2c["R2c"]
B1 -.->|R1b| R2d["R2d"]
A1 -.->|R2a| R3a["R3a"]
B1 -.->|R2b| R3b["R3b"]
A1 -.->|R2c| R3a
B1 -.->|R2d| R3b
kết thúc
đồ thị con AS2
A2["AS2"] -->|C, AS2, AS3, R2a| R2a["R2a"]
B2["AS2"] -->|C, AS2, AS3, R2b| R2b["R2b"]
A2 -.->|R2a| R3a["R3a"]
B2 -.->|R2b| R3b["R3b"]
A2 -.->|R2c| R3a
B2 -.->|R2d| R3b
kết thúc
đồ thị con AS3
A3["AS3"] -->|C, AS3, R3a| R3a["R3a"]
B3["AS3"] -->|C, AS3, R3b| R3b["R3b"]
A3 -.->|Đường dẫn của gói tin| Kết thúc
kết thúc
bên phải ghi chú của đường dẫn AS: Tiền tố; Bước kế tiếp; Đường dẫn gói tin; Nhãn đường dẫn: Tiền tố, Bước kế tiếp, Đường dẫn gói tin
```
</details>

Hình 5-69. Tuyên truyền quảng cáo tuyến đường BGP.

Cho đến nay chúng ta đã thấy cách gửi quảng cáo tuyến đường qua liên kết giữa hai ISP. Chúng ta vẫn cần một số cách để truyền bá các tuyến BGP từ một bên của ISP sang bên kia, để chúng có thể được gửi đến ISP tiếp theo. Nhiệm vụ này có thể được xử lý bằng giao thức miền nội bộ, nhưng vì BGP rất tốt trong việc mở rộng quy mô đến các mạng lớn, một biến thể của BGP thường được sử dụng. Nó được gọi là iBGP (BGP nội bộ) để phân biệt nó với việc sử dụng BGP thường xuyên như eBGP (BGP bên ngoài).

Quy tắc để truyền các tuyến bên trong ISP là mọi bộ định tuyến tại biên của ISP tìm hiểu tất cả các tuyến được nhìn thấy bởi mọi bộ định tuyến biên khác, để có tính nhất quán. Nếu một bộ định tuyến biên trên ISP tìm hiểu một tiền tố cho IP 128.208.0.0/16, mọi bộ định tuyến khác sẽ tìm hiểu tiền tố này. Tiền tố này sẽ có thể được truy cập từ mọi phần của ISP, bất kể gói tin nhập vào ISP từ các AS khác như thế nào.

Chúng tôi đã không hiển thị sự lan truyền này trong Hình 5-69 để tránh lộn xộn, nhưng, ví dụ, bộ định tuyến R2b sẽ biết rằng nó có thể đến C thông qua bộ định tuyến R2c ở trên hoặc bộ định tuyến R2d ở dưới cùng. Bước tiếp theo được cập nhật khi tuyến đường đi qua trong ISP để các bộ định tuyến ở phía bên kia của ISP biết nên sử dụng bộ định tuyến nào để thoát khỏi ISP ở phía bên kia. Điều này có thể được nhìn thấy trong các tuyến xa nhất bên trái, trong đó

Bây giờ chúng ta có thể mô tả phần còn thiếu chính, đó là cách các bộ định tuyến BGP chọn đường đi cho mỗi đích. Mỗi bộ định tuyến BGP có thể học một đường đi cho một đích nhất định từ bộ định tuyến mà nó được kết nối với ISP tiếp theo và từ tất cả các bộ định tuyến biên khác (những bộ đã nghe các đường đi khác nhau từ các bộ định tuyến mà chúng được kết nối với các ISP khác ). Mỗi bộ định tuyến phải quyết định đường nào trong tập hợp các đường đi này là đường tốt nhất để sử dụng. Cuối cùng, câu trả lời là tùy thuộc vào ISP để viết một số chính sách để chọn đường đi thích hợp. Tuy nhiên, cách giải thích này rất chung chung và không thỏa đáng, vì vậy ít nhất chúng ta có thể mô tả một số chiến lược chung.

Chiến lược đầu tiên là các tuyến đường thông qua mạng lưới được lựa chọn thay vì các tuyến đường thông qua các nhà cung cấp dịch vụ vận tải. Các tuyến đường này miễn phí, các tuyến đường khác tốn tiền. Một chiến lược tương tự là các tuyến đường của khách hàng được ưu tiên cao nhất. Chỉ có doanh nghiệp tốt mới gửi lưu lượng trực tiếp đến khách hàng trả tiền.

Một loại chiến lược khác là quy tắc mặc định rằng đường dẫn AS ngắn hơn sẽ tốt hơn.Điều này còn gây tranh cãi vì một AS có thể là một mạng có kích thước bất kỳ, vì vậy một đường dẫn qua ba AS nhỏ thực sự có thể ngắn hơn một đường dẫn qua một AS lớn.Tuy nhiên, ngắn hơn có xu hướng tốt hơn trên trung bình, và quy tắc này là một tiebreaker phổ biến.

Chiến lược cuối cùng là chọn lộ trình có chi phí thấp nhất trong ISP. Đây là chiến lược được thực hiện trong Hình 5-69. Gói tin gửi từ A đến C thoát khỏi AS1 ở bộ định tuyến trên cùng, R1a. Gói tin gửi từ B thoát khỏi bộ định tuyến dưới cùng, R1b. Lý do là cả A và B đều đi theo con đường có chi phí thấp nhất hoặc nhanh nhất ra khỏi AS1. Bởi vì chúng được đặt ở các phần khác nhau của ISP, lối thoát nhanh nhất cho mỗi phần là khác nhau. Điều tương tự xảy ra khi gói tin đi qua AS2. Ở chặng cuối cùng, AS3 phải mang gói tin từ B qua mạng riêng của nó.

Chiến lược này được gọi là thoát sớm hay định tuyến khoai tây nóng. Nó có tác dụng phụ lạ lùng là làm cho các tuyến không đối xứng. Lấy thí dụ, xem xét đường dẫn được thực hiện khi C gửi gói tin trở lại B. Gói tin sẽ thoát AS3 nhanh, ở đầu bộ định tuyến, để tránh lãng phí tài nguyên của nó. Tương tự, nó sẽ ở đầu khi AS2 chuyển nó đến AS1 nhanh nhất có thể. Sau đó gói tin sẽ có một hành trình dài hơn trong AS1. Đây là hình ảnh phản chiếu của đường dẫn được thực hiện từ B đến C.

Phần thảo luận trên cần làm rõ rằng mỗi bộ định tuyến BGP chọn đường tốt nhất của nó từ những khả năng đã biết. Không phải như người ta tưởng, BGP chọn đường dẫn theo cấp độ AS và OSPF chọn đường dẫn bên trong mỗi AS. BGP và giao thức cổng bên trong được tích hợp sâu hơn nhiều. Có nghĩa là BGP có thể tìm điểm thoát tốt nhất từ ISP này sang ISP khác, và điểm này sẽ khác nhau giữa các ISP, như trong chính sách khoai tây nóng. Cũng có nghĩa là các bộ định tuyến BGP trong các phần khác nhau của một AS có thể chọn các đường dẫn AS khác nhau để đến cùng đích. Nhà mạng phải cẩn thận cấu hình mọi bộ định tuyến BGP để đưa ra các lựa chọn tương thích với mọi quyền tự do này, nhưng điều này có thể được thực hiện trong thực tế.

Các chính sách trên được thực hiện với nhiều cấu hình và cài đặt giao thức khác nhau. Khía cạnh chính của cơ chế đáng hiểu là quá trình lựa chọn tuyến, cho phép bộ định tuyến chọn một tuyến đến đích Internet, với nhiều tuỳ chọn. Lựa chọn tuyến tiến hành theo các bước sau:

1. Lựa chọn tuyến đường có giá trị ưu tiên cao nhất của địa phương.
2. Lựa chọn tuyến đường có chiều dài đường AS ngắn nhất.
3. Ưu tiên các tuyến được học qua kết nối bên ngoài (ví dụ, qua eBGP) hơn là các tuyến được học từ kết nối nội bộ (ví dụ, qua iBGP).
4. Trong các tuyến học từ cùng một AS lân cận, ưu tiên các tuyến có giá trị MED (Multiple exit discriminator-hệ thống phân biệt lối ra đa dạng) thấp nhất.

5. Ưu tiên lựa chọn các tuyến có chi phí đường dẫn IGP thấp nhất để sử dụng địa chỉ IP tiếp theo trong các tuyến BGP (trong đó địa chỉ IP tiếp theo thường là địa chỉ IP của bộ định tuyến biên giới).

Các bước chọn tuyến này tiến hành theo trình tự cho đến khi bộ định tuyến chọn một tuyến cho mỗi tiền tố IP. Bộ định tuyến thực hiện tiến trình trên cho mỗi tiền tố IP trong bảng định tuyến của nó. Mặc dù việc sắp xếp này có vẻ dài dòng và phức tạp, nó khá trực quan. Giá trị ưu tiên cục bộ cho mỗi tuyến là giá trị mà nhà điều hành mạng cục bộ có thể đặt, và nó vẫn còn nội bộ với AS đó. Vì nó có ưu tiên cao nhất trong các quy tắc chọn tuyến, nó cho phép nhà điều hành thực hiện các kiểu ưu tiên và ưu tiên tuyến đã thảo luận trước trong phần này (v. d. ưu tiên tuyến học được từ khách hàng hơn tuyến không thanh toán) Sau quy tắc này, những quy tắc khác thường liên quan đến việc chọn các tuyến ngắn, cũng như cách thực hiện định tuyến thoát sớm, như đã mô tả. Lấy thí dụ, ưu tiên tuyến học được từ AS bên ngoài hơn là bộ định tuyến nội bộ là một cố gắng thoát sớm. Tương tự, ưu tiên tuyến có chi phí đường dẫn IGP ngắn nhất đến bộ định tuyến biên giới cũng là một cố gắng thoát sớm.

Thật ngạc nhiên, chúng ta chỉ mới làm trầy xước bề mặt của BGP. Để biết thêm thông tin, xem đặc điểm kỹ thuật của BGP phiên bản 4 trong RFC 427 và các RFC liên quan. Tuy nhiên, hãy nhận ra rằng phần lớn sự phức tạp của nó nằm ở các chính sách, không được mô tả trong đặc điểm kỹ thuật của giao thức BGP.

# Kỹ thuật lưu lượng truy cập liên miền

Như đã mô tả trong chương này, các nhà khai thác mạng thường cần điều chỉnh các tham số và cấu hình của các giao thức mạng để quản lý việc sử dụng và tắc nghẽn.Các kỹ thuật giao thông như vậy rất phổ biến với BGP, nơi một nhà khai thác có thể muốn kiểm soát cách BGP chọn các tuyến để kiểm soát cách lưu lượng truy cập vào mạng (kỹ thuật giao thông đi) hoặc cách nó rời khỏi mạng (kỹ thuật giao thông đi)

Cách phổ biến nhất để thực hiện kỹ thuật lưu thông nội địa là điều chỉnh cách các bộ định tuyến đặt thuộc tính ưu tiên cục bộ cho từng tuyến. Ví dụ, bằng cách đặt giá trị ưu tiên cục bộ cao hơn cho tất cả các tuyến được học từ một AS khách hàng cụ thể, nhà điều hành có thể đảm bảo rằng các tuyến của khách hàng được chọn thay vì một tuyến quá cảnh bất cứ khi nào có tuyến khách hàng. Kỹ thuật lưu thông nội địa phức tạp hơn, vì BGP không cho phép AS này chỉ dẫn AS khác cách chọn tuyến (do đó tên gọi, tự động ). Tuy nhiên, nhà điều hành có thể gửi tín hiệu gián tiếp đến các bộ định tuyến trong mạng lân cận để kiểm soát cách các bộ định tuyến chọn tuyến. Một cách phổ biến để làm điều này là thổi phồng chiều dài đường dẫn AS bằng cách lặp lại AS của mạng nhiều lần trong phần thông báo tuyến, một cách gọi là tính trước đường dẫn AS. Một cách khác là tận dụng sự phù hợp của tiền tố dài nhất và đơn giản chia tiền tố thành nhiều tiền tố nhỏ hơn (dài hơn ), để các bộ định tuyến ngược dòng thích các tuyến có tiền tố dài hơn. Ví dụ, một tuyến cho tiền tố /20

có thể được chia thành các tuyến cho hai tiền tố / 21, bốn tiền tố / 22, v.v. Cách tiếp cận này có một số chi phí, tuy nhiên, vì nó có thể làm cho các bảng định tuyến lớn hơn và vượt quá một độ dài nhất định, các bộ định tuyến sẽ lọc các thông báo.

# 5.7.8 Internet đa tuyến

Thông tin liên lạc IP bình thường là giữa một người gửi và một người nhận.Tuy nhiên, đối với một số ứng dụng, nó rất hữu ích cho một quá trình có thể gửi đến một số lượng lớn người nhận cùng một lúc.Ví dụ như phát trực tiếp một sự kiện thể thao trực tiếp cho nhiều người xem, cung cấp cập nhật chương trình cho một nhóm các máy chủ được sao chép và xử lý các cuộc gọi hội nghị kỹ thuật số (nghĩa là đa bên).

IP hỗ trợ giao tiếp một-nhiều, hay đa luồng, sử dụng địa chỉ IP lớp D. Mỗi địa chỉ lớp D nhận diện một nhóm máy chủ. Có sẵn 28 bit để nhận diện các nhóm, vì thế hơn 250 triệu nhóm có thể tồn tại cùng lúc. Khi một tiến trình gửi gói tin đến địa chỉ lớp D, nỗ lực tốt nhất được thực hiện để gửi nó đến tất cả các thành viên của nhóm có địa chỉ, nhưng không có gì đảm bảo. Một số thành viên có thể không nhận được gói tin.

Vùng địa chỉ IP 224.0.0.0/24 được dành riêng cho đa địa chỉ trên mạng cục bộ. Trong trường hợp này, không cần giao thức định tuyến. Gói tin là đa địa chỉ bằng cách phát chúng trên mạng LAN với địa chỉ đa địa chỉ. Mọi máy trên mạng LAN nhận phát, và máy là thành viên của nhóm xử lý gói tin. Bộ định tuyến không chuyển tiếp gói tin ra khỏi mạng LAN. Một số ví dụ về địa chỉ đa địa chỉ cục bộ là:

224.0.0.1 Tất cả hệ thống trên mạng LAN

224.0.0.2 Tất cả các bộ định tuyến trên mạng LAN

224.0.0.5 Tất cả các bộ định tuyến OSPF trên mạng LAN

224.0.0.251 Tất cả máy chủ DNS trên mạng LAN

Địa chỉ đa dịch vụ khác có thể có thành viên trên mạng khác. Trong trường hợp này cần thiết giao thức định tuyến. Nhưng trước tiên, bộ định tuyến đa dịch vụ cần biết máy nào là thành viên của nhóm. Một tiến trình yêu cầu máy chủ của nó tham gia vào một nhóm riêng. Nó cũng có thể yêu cầu máy chủ rời khỏi nhóm. Mỗi máy chủ theo dõi nhóm nào của tiến trình nó đang thuộc về. Khi tiến trình cuối cùng trên máy chủ rời khỏi nhóm, máy chủ không còn là thành viên của nhóm đó nữa. Khoảng một phút mỗi bộ định tuyến đa dịch vụ gửi gói truy vấn cho mọi máy chủ trên mạng LAN của nó (dĩ nhiên dùng địa chỉ đa dịch vụ cục bộ 224.0.0.1 ), yêu cầu chúng thông báo lại về nhóm mà chúng đang thuộc về. Bộ định tuyến đa dịch vụ có thể hoặc không được định vị chung với bộ định tuyến chuẩn. Mỗi máy chủ gửi trả lời lại cho mọi địa chỉ lớp D mà nó quan tâm. Gói truy vấn và trả lời này dùng giao thức có tên  Giao thức quản lý nhóm Mạng  (Internet Group Management Protocol ). Nó được mô tả trong RFC 3376. Do not translate the keyword between brackets (e. g. ServerName, ServerAdmin, etc. )

Bất kỳ giao thức định tuyến multicast nào cũng có thể được sử dụng để xây dựng cây bao trùm multicast cung cấp đường dẫn từ người gửi đến tất cả các thành viên của nhóm.

Thuật toán được dùng là thuật toán đã mô tả trong Mục 5.2.8. Trong một AS, giao thức chính được dùng là PIM (Protocol Independent Multicast ). PIM có nhiều hương vị. Trong PIM Chế độ dày đặc, một cây chuyển tiếp đường dẫn ngược đã cắt tỉa được tạo ra. Nó thích hợp với tình huống thành viên ở mọi nơi trong mạng, như phân phối tập tin cho nhiều máy chủ trong mạng trung tâm dữ liệu. Trong PIM Chế độ thưa thớt, cây trải rộng được tạo ra tương tự như cây lõi. Nó thích hợp với tình huống như một nhà cung cấp nội dung đa luồng cho thuê bao trên mạng IP của nó. Một biến thể của thiết kế này, gọi là PIM Đa luồng đặc trưng cho nguồn, được tối ưu hóa cho trường hợp chỉ có một người gửi cho nhóm. Cuối cùng, cần dùng phần mở rộng đa luồng cho BGP hay đường hầm để tạo các tuyến đa luồng khi các thành viên nhóm ở nhiều AS.

# 5.8 CHÍNH SÁCH TẠI LỚP MẠNG

Quản lý lưu lượng đã trở thành một chủ đề liên quan đến chính sách trong những năm gần đây, khi lưu lượng video trực tuyến đã trở thành một phần chủ đạo trong lưu lượng tổng thể và kết nối Internet ngày càng trở nên trực tiếp giữa các nhà cung cấp nội dung và mạng truy cập. Hai khía cạnh của lớp mạng liên quan đến chính sách là tranh chấp và ưu tiên lưu lượng (đôi khi liên quan đến tính trung lập của mạng lưới ). Chúng ta sẽ thảo luận từng khía cạnh dưới đây.

# 5.8.1 Tranh chấp ngang hàng

Mặc dù BGP là một tiêu chuẩn kỹ thuật, nhưng kết nối cuối cùng cũng chỉ là tiền định tuyến. Lưu lượng giao thông chảy theo những con đường khiến nhà cung cấp dịch vụ và mạng vận chuyển nhận được nhiều tiền nhất; trả tiền vận chuyển được xem là giải pháp cuối cùng. Việc tìm kiếm giải pháp không cần giải quyết dĩ nhiên phụ thuộc vào việc cả hai bên đồng ý rằng kết nối có lợi cho nhau. Khi một mạng cảm thấy mình đang bị thua thiệt, nó có thể yêu cầu mạng kia trả tiền. Mạng kết nối kia có thể đồng ý hoặc từ chối, nhưng nếu đàm phán đổ vỡ, điều này dẫn đến một cuộc tranh cãi gọi là tìm kiếm giải pháp.

Một cuộc tranh cãi về độ quan tâm cao đã xảy ra vài năm trước. Trong những năm gần đây, các nhà cung cấp nội dung lớn đã cung cấp đủ lưu lượng để kết nối bất kỳ đường truyền nào. Năm 2013, các nhà cung cấp video lớn đã làm nghẽn các đường truyền kết nối giữa các nhà cung cấp dịch vụ trung chuyển và mạng truy cập dân cư. Cuối cùng, lưu lượng video phát trực tuyến đã lấp đầy dung lượng của các đường truyền này, tạo ra sự lợi dụng cao đối với các đường truyền kết nối, khiến các mạng truy cập khó có thể giảm thiểu nếu không cung cấp thêm dung lượng. Vấn đề này trở thành một trong những vấn đề: ai nên trả tiền để tăng dung lượng mạng. Cuối cùng, trong nhiều trường hợp, các nhà cung cấp nội dung lớn đã trả tiền cho các mạng truy cập để kết nối trực tiếp, một cách thu phí như đã thảo luận ở chương trước. Nhiều người đã hiểu sai.

Trong thực tế, các sự cố này là kết quả của các tranh chấp kinh doanh liên quan đến việc mạng nào phải chịu trách nhiệm trả tiền cho các điểm kết nối. Để biết thêm thông tin về các tranh chấp và cách xử lý chúng, xem The Peering Playbook (Norton, 2012).

Tranh chấp về quan sát cũng tồn tại từ lâu như Internet thương mại. Tuy nhiên, khi lưu lượng truy cập Internet cao hơn vào kết nối riêng tư, bản chất của tranh chấp này có thể sẽ phát triển. Ví dụ, các mạng truy cập dân cư hiện đang gửi một phần lưu lượng truy cập rất lớn vào cùng một đám mây phân tán, nơi lưu trữ nội dung khác. Do đó, kết nối với các nền tảng đám mây phân tán đó không có lợi ích gì. Gần đây, một số nhà khai thác đã đi xa đến mức dự đoán kết nối quá cảnh sẽ chết hoàn toàn (Huston

# 5.8.2 Ưu tiên lưu lượng truy cập

Ưu tiên lưu lượng truy cập, thuộc các loại mà chúng ta đã thảo luận ở đầu chương này, là một chủ đề phức tạp, đôi khi đi sâu vào lĩnh vực chính sách. Một mặt, khía cạnh cốt lõi của quản lý lưu lượng là ưu tiên lưu lượng nhạy cảm với độ trễ (ví dụ như chơi game và video tương tác) để việc sử dụng cao các loại lưu lượng khác (ví dụ như truyền tải tập tin lớn) không dẫn đến trải nghiệm người dùng kém. Một số ứng dụng như truyền tải tập tin không yêu cầu tính tương tác, trong khi các ứng dụng tương tác

Để đạt hiệu suất tốt cho việc kết hợp lưu lượng ứng dụng, các nhà khai thác mạng thường thiết lập nhiều hình thức ưu tiên lưu lượng, bao gồm các phương pháp như phương pháp xếp hàng công bằng có trọng số được mô tả ở đầu chương này. Ngoài ra, như đã thảo luận trước đây, các phiên bản DOCSIS mới hơn sẽ hỗ trợ đặt lưu lượng ứng dụng tương tác vào hàng đợi có độ trễ thấp. Việc xử lý khác nhau giữa các loại lưu lượng ứng dụng khác nhau trên thực tế có thể cải thiện chất lượng trải nghiệm cho một số ứng dụng nhất định mà

Tuy nhiên, ưu tiên hoá sẽ trở nên phức tạp hơn khi tiền đổi chủ. Rào cản thứ ba trong chính sách Internet là ưu tiên hoá trả tiền, theo đó một bên có thể trả tiền cho nhà cung cấp dịch vụ Internet để lưu lượng truy cập của họ được ưu tiên hơn so với lưu lượng truy cập cạnh tranh khác cùng loại ứng dụng. Ưu tiên hoá trả tiền có thể được xem là hành vi chống cạnh tranh. Trong các trường hợp khác, một mạng lưới trung chuyển với một dịch vụ cụ thể (ví dụ, video hoặc voice over IP) có thể ưu tiên dịch vụ của chính mình đối với dịch vụ của đối thủ cạnh tranh. Ví dụ, A T&T bị phát hiện chặn các cuộc gọi video FaceTime. Vì những lý do này, ưu tiên hoá thường là điểm nóng trong các cuộc thảo luận về tính trung lập của mạng lưới hoặc tính trung lập của mạng lưới. Khái niệm tính trung lập của mạng lưới có chính sách và luật pháp phức tạp.

các hàm ý vượt ra ngoài phạm vi của một sách giáo khoa mạng kỹ thuật, nhưng các quy tắc đường sáng thường được đồng ý là:

1. Không chặn.
2. Không điều tiết.   
3. Không ưu tiên trả phí.   
4. Tiết lộ bất kỳ thực hành ưu tiên nào.

Bất kỳ chính sách trung lập mạng nào cũng thường cho phép các trường hợp ngoại lệ đối với các phương pháp quản lý mạng hợp lý (ví dụ, ưu tiên hoá để cải thiện hiệu quả mạng, chặn hoặc lọc vì lý do an ninh mạng).

# 5.9 TÓM TẮT

Lớp mạng cung cấp dịch vụ cho lớp vận chuyển. Nó có thể dựa vào sơ đồ dữ liệu hoặc mạch ảo. Trong cả hai trường hợp, công việc chính của nó là định tuyến gói tin từ nguồn đến đích. Trong mạng sơ đồ dữ liệu, quyết định định tuyến được đưa ra trên mỗi gói tin. Trong mạng mạch ảo, quyết định được đưa ra khi mạch ảo được thiết lập.

Nhiều thuật toán định tuyến được dùng trong mạng máy tính. Tràn là một thuật toán đơn giản để gửi một gói tin dọc theo mọi đường dẫn. Hầu hết các thuật toán tìm đường ngắn nhất và thích nghi với những thay đổi trong tô pô mạng. Các thuật toán chính là định tuyến vectơ khoảng cách và định tuyến trạng thái liên kết. Hầu hết các mạng thực tế dùng một trong hai thuật toán này. Các chủ đề định tuyến quan trọng khác là sử dụng hệ thống phân cấp trong mạng lớn, định tuyến cho máy chủ di động, và định tuyến broadcast, multicast, và anycast

Mạng có thể dễ dàng bị nghẽn, dẫn đến tăng độ trễ và mất gói tin.Các nhà thiết kế mạng cố gắng tránh tắc nghẽn bằng cách thiết kế mạng có đủ dung lượng, cấu hình các giao thức để thích các tuyến không bị nghẽn, từ chối chấp nhận lưu lượng truy cập nhiều hơn, các nguồn tín hiệu để làm chậm lại và giảm tải.

Bước tiếp theo ngoài việc giải quyết tắc nghẽn là cố gắng đạt được chất lượng dịch vụ như đã hứa. Một số ứng dụng quan tâm nhiều hơn đến thông lượng trong khi những ứng dụng khác quan tâm nhiều hơn đến độ trễ và jitter. Các phương pháp có thể được sử dụng để cung cấp các chất lượng dịch vụ khác nhau bao gồm kết hợp định dạng giao thông, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu, định dạng dữ liệu

1. Phương pháp tiếp cận được thiết kế để cung cấp dịch vụ chất lượng tốt bao gồm các dịch vụ tích hợp IETF (bao gồm RSVP) và các dịch vụ phân biệt.

Mạng khác nhau theo nhiều cách khác nhau, nên khi nhiều mạng được kết nối với nhau, vấn đề có thể xảy ra. Khi các mạng khác nhau có kích thước gói tối đa khác nhau, có thể cần phân mảnh. Các mạng khác nhau có thể chạy các giao thức định tuyến khác nhau bên trong, nhưng cần chạy một giao thức chung bên ngoài. Đôi khi vấn đề có thể bị rối loạn bằng cách đào hầm một gói tin qua một mạng thù địch, nhưng nếu mạng nguồn và mạng đích sử dụng các công nghệ khác nhau, cách tiếp cận này thất bại.

Internet có nhiều giao thức liên quan đến lớp mạng. Chúng bao gồm giao thức dữ liệuagram, IP và các giao thức điều khiển liên quan như ICMP, ARP và DHCP. Một giao thức định hướng kết nối được gọi là MPLS mang các gói IP trên một số mạng. Một trong những giao thức định tuyến chính được sử dụng trong mạng là OSPF, và giao thức định tuyến được sử dụng trên các mạng là BGP. Internet đang nhanh chóng hết địa chỉ IP, vì vậy một phiên bản IP mới, IP

Một số khía cạnh của kỹ thuật giao thông và quản lý liên quan đến các vấn đề liên quan đến chính sách.Hai vấn đề phổ biến là tranh chấp, nơi các mạng không thể đồng ý về các điều khoản kinh doanh kết nối; và ưu tiên giao thông, thường được áp dụng để giảm thiểu tác động bất lợi của tắc nghẽn nhưng có thể chạm đến các vấn đề liên quan đến tính trung lập của mạng nếu nó được áp dụng theo cách chống cạnh tranh.

# VẤN ĐỀ

1. Đưa ra hai ví dụ về các ứng dụng máy tính mà dịch vụ hướng kết nối là phù hợp. Bây giờ đưa ra hai ví dụ về dịch vụ không kết nối là tốt nhất.
2. Mạng lưới dữ liệu định tuyến mỗi gói tin như một đơn vị riêng, độc lập với tất cả các gói tin khác. Mạng mạch ảo không phải làm điều này, vì mỗi gói tin dữ liệu đi theo một lộ trình đã định trước. Liệu quan sát này có nghĩa là mạng mạch ảo không cần khả năng định tuyến các gói tin bị cô lập từ một nguồn bất kỳ đến một đích đến bất kỳ? Hãy giải thích câu trả lời của bạn.
3. Đưa ra ba ví dụ về các tham số giao thức có thể đàm phán khi thiết lập kết nối.
4. Giả sử rằng tất cả các bộ định tuyến và máy chủ đều hoạt động tốt và tất cả phần mềm trong cả hai đều không có lỗi, liệu có khả năng nào, dù nhỏ, một gói tin sẽ được chuyển đến sai địa chỉ?
5. Cho thấy bài toán đếm đến vô cực được trình bày trong Hình 5-10 (b) có thể được giải bằng cách thêm liên kết đi cho mỗi cặp đích và chi phí vào các bộ định tuyến. Ví dụ: Trong Hình 5-10 (a), nút C không chỉ quảng cáo một lộ trình đến A với khoảng cách 2, mà còn thông báo rằng đường dẫn này đi qua nút B. Cho thấy khoảng cách

từ tất cả bộ định tuyến đến A sau mỗi lần trao đổi véc tơ khoảng cách, cho đến khi tất cả bộ định tuyến nhận ra A không còn có thể với tới.

6. Vẽ một cấu trúc liên kết mạng khác với cấu trúc liên kết mạng trong Hình 5-10, trong đó bước tiếp theo không giải được bài toán đếm đến vô cực nếu nút A không thành công.

7. Xem xét mạng lưới trong Hình 5-12 (a ). Định tuyến vector khoảng cách được sử dụng, và các gói tin trạng thái liên kết sau đây vừa đến bộ định tuyến D: từ A: (B: 5, E: 4); từ B: (A: 4, C: 1, F: 5); từ C: (B: 3, D: 4, E: 3); từ E: (A: 2, C: 2, F: 2); từ F: (B: 1, D: 2, E: 3).

8. Tìm kiếm một heuristic đơn giản để tìm hai đường dẫn qua mạng từ một nguồn nhất định đến một đích nhất định có thể tồn tại khi mất bất kỳ đường liên lạc nào (giả sử có hai đường dẫn như vậy ). Các bộ định tuyến được coi là đủ tin cậy, nên không cần lo lắng về khả năng bộ định tuyến bị treo.

9. Xem xét mạng lưới của Hình 5-12 (a ). Sử dụng định tuyến vector khoảng cách, và các vector sau đây vừa được đưa vào bộ định tuyến

/$C$
/
: từ

/$B$
/
: (5, 0, 8, 12, 6, 2); từ

/$D$
/
: (16, 12, 6, 0, 9, 10); và từ

/$E$
/
( 7, 6, 3, 9, 0, 4) Chi phí liên kết từ

/$C$
/
đến

/$B$
/
,

/$D$
/
, và

/$E$
/
, lần lượt là 6, 3 và 5. cái gì là

/$C$
/
Bảng định tuyến mới? Đưa ra cả đường dây đi để sử dụng và chi phí.

10. Nếu chi phí được ghi lại dưới dạng số 8-bit trong mạng 50-đường-dẫn và các vector khoảng cách được trao đổi hai lần mỗi giây, thì bao nhiêu băng thông trên mỗi đường dây (đầy-duplex) bị thuật toán định tuyến phân tán chi phối? Giả sử mỗi bộ định tuyến có ba đường dẫn đến các bộ định tuyến khác.

11. Giải thích sự khác biệt giữa định tuyến, chuyển tiếp và chuyển mạch.

12. Trong Hình 5-13, OR Boolean của hai bộ

/$ACF$
/
bit là 111 trên mỗi hàng. Đây chỉ là một sự tình cờ, hay nó đúng với mọi mạng trong mọi trường hợp?

13. Xem xét chi phí mạng và liên kết như hình 5-12. Mạng này sử dụng định tuyến trạng thái liên kết. Nút (node) là một trong những chi phí được tính toán để tạo ra một kết nối liên kết.

/$F$
/
broadcasts một thông điệp bằng cách chuyển tiếp đường dẫn ngược. Vẽ cây broadcast được dùng trong kịch bản này.

14. Đối với định tuyến phân cấp với 4800 bộ định tuyến, nên chọn kích thước vùng và cụm nào để giảm thiểu kích thước của bảng định tuyến cho một hệ thống phân cấp ba lớp? Một xuất phát điểm tốt là giả thuyết rằng một giải pháp với 4800 bộ định tuyến sẽ có hiệu quả.

/$k$
/
cụm của

/$k$
/
vùng của

/$k$
/
routers gần đạt mức tối ưu, có nghĩa là

/$k$
/
Sử dụng phép thử và sai số để kiểm tra các tổ hợp trong đó cả ba tham số đều nằm trong khoảng 16.

15. Trong văn bản, người ta nói rằng khi một máy chủ di động không ở nhà, các gói tin gửi đến mạng LAN tại nhà của nó sẽ bị chặn bởi các đại lý tại nhà trên mạng LAN đó. Đối với một mạng IP trên mạng LAN 802.3, làm thế nào để đại lý tại nhà thực hiện được việc chặn này?

16. Nhìn vào mạng lưới của Hình 5-6, có bao nhiêu gói tin được tạo ra bởi một phát sóng từ

/$B$
/
, sử dụng

(a) chuyển tiếp đường dẫn ngược?   
(b) cây chìm?

17. Hãy xem xét mạng lưới hình 5-15 (a ). Tưởng tượng rằng một đường thẳng mới được thêm vào giữa hai đường thẳng.

/$F$
/
và

/$G$
/
Hình 5-15 (b) vẫn giữ nguyên hình dạng ban đầu. Những thay đổi nào đã xảy ra với hình 5-15 (c)?

18. Tính toán cây bao trùm multicast cho bộ định tuyến

/$C$
/
trong mạng sau cho một nhóm với các thành viên tại các bộ định tuyến

/$A, B, C, D, E, F, I$
/
, và

/$K$
/
.

![](images/f3f5d13844adfabbcd62f20b9c1caa07959d588c13d533d8e846d8deaf05755e.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

A
B
C
D
E
F
K
G
H
Tôi
J
L
</details>

19. Hãy xem xét hai máy chủ kết nối với nhau thông qua một bộ định tuyến. Giải thích sự tắc nghẽn có thể xảy ra như thế nào, ngay cả khi cả máy chủ và bộ định tuyến đều sử dụng kiểm soát dòng chảy, nhưng không có kiểm soát dòng chảy. Sau đó giải thích cách thức mà bộ nhận có thể bị quá tải, ngay cả khi sử dụng kiểm soát tắc nghẽn, nhưng không có kiểm soát dòng chảy.
20. Như một cơ chế kiểm soát tắc nghẽn có thể có trong mạng sử dụng mạch ảo nội bộ, bộ định tuyến có thể không nhận gói tin đã nhận cho đến khi (1) nó biết lần truyền cuối cùng của nó dọc theo mạch ảo đã nhận thành công, và (2) nó có bộ đệm tự do. Để đơn giản, giả sử các bộ định tuyến dùng giao thức dừng-và-chờ, và mỗi mạch ảo có một bộ đệm dành riêng cho nó cho mỗi hướng lưu lượng. Nếu cần thiết, bộ định tuyến có thể nhận một gói tin đã nhận, và có thể gửi nó đến bộ định tuyến khác.

/$T$
/
sec để truyền một gói tin (dữ liệu hoặc ghi nhận) và có

/$n$
/
bộ định tuyến trên đường dẫn, tốc độ mà gói tin được chuyển đến máy đích là bao nhiêu? Giả sử rằng lỗi truyền rất hiếm và kết nối máy-dẫn-tuyến là vô hạn, vì thế nó không phải là một nút cổ chai.
21. Mô tả hai điểm khác biệt chính giữa phương pháp ECN và phương pháp tránh tắc nghẽn RED.
22. Sơ đồ " Nhóm đồng tiền quy ước " được sử dụng để định hình giao thông. Mỗi lần nhóm đồng tiền quy ước được đặt vào một nhóm đồng tiền quy ước mới.

/$5\mu \mathrm{sec}$
/
Mỗi thẻ bài chỉ phù hợp với một gói ngắn, chứa 48 byte dữ liệu. Tỷ lệ dữ liệu bền vững tối đa là bao nhiêu?
23. Giải thích cách thức chuyển tập tin với dung lượng lớn có thể làm giảm độ trễ của cả ứng dụng trò chơi và việc chuyển tập tin với dung lượng nhỏ.
24. Một giải pháp khả thi cho vấn đề trên liên quan đến việc định hình lưu lượng truyền tập tin sao cho nó không bao giờ vượt quá một tỷ lệ nhất định. Bạn quyết định định hình lưu lượng sao cho tỷ lệ gửi không bao giờ vượt quá 20 Mbps. Bạn có nên sử dụng một " bucket " mã thông báo hay một " bucket " bị rò rỉ để thực hiện việc định hình này, hay sẽ không có hiệu quả? Tỷ lệ thoát nước của " bucket " nên là bao nhiêu?

25. Với một người gửi đang gửi 100 Mbps, bạn cũng muốn tự động giảm lưu lượng truy cập (cảnh sát) từ người gửi sau 1 giây. Bạn nên tạo một vùng chứa lớn đến mức nào theo byte?
26. Một máy tính trên mạng 6Mbps được điều khiển bởi một " bucket token " (hộp token).
Một máy tính sử dụng một thùng token có dung lượng 500 megabyte (MB) và tốc độ 5 MB/giây. Máy tính bắt đầu tạo ra 15 MB/giây khi thùng chứa 300 MB. Mất bao lâu để gửi 1000 MB?
28. Hãy xem xét hàng đợi gói tin được minh họa trong Hình 5-29. Thời gian hoàn thành và thứ tự xuất của gói tin là bao nhiêu nếu hàng đợi ở giữa, thay vì hàng đợi ở dưới, có trọng số là 2? Sắp xếp các gói tin với cùng thời gian hoàn thành theo thứ tự bảng chữ cái.
( 200) Mạng hình 5-32 dùng RSVP với cây đa cột cho máy chủ 1 và 2 như đã trình bày. Giả sử máy chủ 3 yêu cầu một kênh băng thông 2 MB/giây cho một luồng từ máy chủ 1 và một kênh băng thông khác 1 MB/giây cho một luồng từ máy chủ 2. Đồng thời, máy chủ 4 yêu cầu một kênh băng thông 2 MB/giây cho một luồng từ máy chủ 1 và máy chủ 5 yêu cầu một kênh băng thông 1 MB/giây cho một luồng từ máy chủ 2. Tổng băng thông sẽ được dành cho các yêu cầu này ở các bộ định tuyến A, B, C, E, H, J, K và L là bao nhiêu? '
30. Một bộ định tuyến có thể xử lý 2 triệu gói tin/giây. Trọng tải trung bình cho nó là 1,5 triệu gói tin/giây. Nếu một đường đi từ nguồn đến đích có chứa 10 bộ định tuyến, bộ định tuyến sẽ phải chờ đợi và bảo trì bao lâu?
31. Hãy xem xét người sử dụng các dịch vụ khác biệt có khả năng chuyển tiếp nhanh. Có đảm bảo rằng các gói tin được chuyển tiếp sẽ có độ trễ ngắn hơn các gói tin thông thường không? Tại sao lại như vậy?
32. Bộ định tuyến đang bắn ra các gói tin IP có tổng chiều dài (dữ liệu cộng với tiêu đề) là 1024 byte. Giả sử các gói tin tồn tại trong 10 giây, tốc độ đường truyền tối đa mà bộ định tuyến có thể hoạt động là bao nhiêu mà không có nguy cơ bị vòng qua không gian ID dữ liệu IP?
33. Một dữ liệu IP dùng tùy chọn định tuyến nguồn nghiêm ngặt phải được phân mảnh. Bạn có nghĩ tùy chọn này được sao chép vào mỗi mảnh, hay chỉ cần đặt nó vào mảnh đầu tiên là đủ? Hãy giải thích câu trả lời của bạn.
34. Giả sử thay vì dùng 16 bit cho phần mạng của một địa chỉ lớp B ban đầu, người ta đã dùng 20 bit. Sẽ có bao nhiêu mạng lớp B?
35. Chuyển đổi địa chỉ IP có ký hiệu thập lục phân C22F1582 sang ký hiệu thập phân chấm.
36. Hai thiết bị có hỗ trợ IPv6 muốn giao tiếp qua Internet. Đáng tiếc là đường dẫn giữa hai thiết bị này bao gồm một mạng chưa triển khai IPv6. Thiết kế một cách thức để hai thiết bị giao tiếp.
37. Mạng trên Internet có mặt nạ mạng con là 255.255.240.0. Số lượng chủ tối đa mà nó có thể xử lý là bao nhiêu?
38. Trong khi địa chỉ IP được thử cho các mạng cụ thể, địa chỉ Ethernet thì không. Bạn có thể nghĩ ra một lý do chính đáng nào giải thích tại sao chúng không được như vậy không?

39. Một bộ định tuyến vừa nhận được các địa chỉ IP mới sau: 57.6.96.0/21, 57.6.104.0/21, 57.6.112.0/21, và 57.6.120.0/21. Nếu tất cả chúng đều sử dụng cùng một đường đi, liệu có thể gộp chúng lại? Nếu có, thì để làm gì? Nếu không, tại sao không?

40. Bộ định tuyến có các mục sau (CIDR) trong bảng định tuyến của nó:

<table><tr><td>Address/mask</td><td>Next hop</td></tr><tr><td>135.46.56.0/22</td><td>Interface 0</td></tr><tr><td>135.46.60.0/22</td><td>Interface 1</td></tr><tr><td>192.53.40.0/23</td><td>Router 1</td></tr><tr><td>default</td><td>Router 2</td></tr></table>

Với mỗi địa chỉ IP sau, bộ định tuyến sẽ làm gì nếu một gói tin với địa chỉ đó đến?

(a) 135.46.63.10   
(b) 135.46.57.14   
(c) 135.46.52.2   
(d) 192.53.40.7   
(e) 192.53.56.7

41. Tổng hợp ba dải địa chỉ sau:

37.60.64.0/18   
37.60.96.0/19   
37.60.128.0/17

42. Nhiều công ty có chính sách có hai (hoặc nhiều) bộ định tuyến kết nối công ty với Internet để dự phòng trường hợp một trong hai bộ định tuyến bị hỏng. Liệu chính sách này có còn áp dụng được với NAT không? Hãy giải thích câu trả lời của bạn.

43. Hai máy trên cùng một mạng cố gắng sử dụng cùng một số cổng để liên lạc với một máy chủ trên một mạng khác. Có khả năng này không? Hãy giải thích tại sao (không).

44. Bạn vừa giải thích giao thức ARP cho một người bạn. Khi bạn đã hoàn thành, anh ta nói: "Tôi đã hiểu rồi. ARP cung cấp một dịch vụ cho lớp mạng, vì vậy nó là một phần của lớp liên kết dữ liệu." Bạn nói gì với anh ta?

45. Bạn kết nối điện thoại của bạn với mạng không dây tại nhà. Mạng không dây này được tạo ra bởi bộ điều giải lấy từ nhà cung cấp dịch vụ Internet của bạn. Sử dụng DHCP, điện thoại của bạn có địa chỉ IP 192.168.0.103. Địa chỉ IP nguồn có thể có của thông điệp DHCP CHÀO BÁN là gì?

46. Mô tả cách thức lắp ghép lại các đoạn IP tại điểm đến.

47. Trong IP, tổng kiểm chỉ bao gồm phần tiêu đề chứ không phải dữ liệu. Bạn cho rằng thiết kế này đã được chọn để làm gì?

48. Một người sống ở Boston đi đến Minneapolis, mang theo máy tính xách tay. Trước sự ngạc nhiên của cô, mạng LAN tại Minneapolis là mạng LAN IP không dây, vì vậy cô không phải cắm điện. Liệu có cần thiết phải đi qua toàn bộ công việc với các đại lý ở nhà và ở nước ngoài để gửi email và các giao dịch khác đến đúng nơi?

49. IPv6 dùng địa chỉ 16 byte. Nếu một khối 1 triệu địa chỉ được cấp phát mỗi pico giây, thì địa chỉ đó sẽ tồn tại trong bao lâu?
50. Một trong những giải pháp mà các ISP sử dụng để giải quyết tình trạng thiếu địa chỉ IPv4 là tự động phân bổ chúng cho khách hàng của họ. Một khi IPv6 được triển khai đầy đủ, không gian địa chỉ sẽ đủ lớn để cung cấp cho mọi thiết bị một địa chỉ duy nhất. Để giảm sự phức tạp của hệ thống, các địa chỉ IPv6 có thể được chỉ định cho các thiết bị vĩnh viễn. Hãy giải thích tại sao đây không phải là một ý tưởng hay.
51. Trường giao thức được dùng trong phần đầu IPv4 không có mặt trong phần đầu IPv6 cố định. Tại sao không?
52. Khi giới thiệu giao thức IPv6, giao thức ARP có cần phải thay đổi không? Nếu có, những thay đổi đó là về mặt khái niệm hay kỹ thuật?
53. Viết một chương trình để mô phỏng định tuyến bằng cách dùng ngập. Mỗi gói tin nên chứa một bộ đếm bị giảm đi trên mỗi hop. Khi bộ đếm xuống 0, gói tin sẽ bị loại bỏ. Thời gian là rời rạc, với mỗi dòng xử lý một gói tin trong mỗi khoảng thời gian. Tạo ba phiên bản của chương trình: tất cả các dòng đều ngập, tất cả các dòng trừ dòng đầu vào đều ngập, và chỉ dòng tốt nhất (được chọn tĩnh).

/$k$
/
đường bị ngập. So sánh việc tràn ngập với định tuyến xác định (

/$k = 1$
/
) về cả độ trễ và băng thông được sử dụng.
54. Viết một chương trình mô phỏng mạng máy tính sử dụng thời gian riêng. Gói tin đầu tiên trên mỗi hàng đợi bộ định tuyến tạo một hop trong mỗi khoảng thời gian. Mỗi bộ định tuyến chỉ có một số hữu hạn bộ đệm. Nếu một gói tin đến mà không còn chỗ cho nó, nó bị loại bỏ và không được truyền lại. Thay vào đó, có một giao thức từ đầu đến cuối, hoàn thành với các gói tin tạm dừng và xác nhận, cuối cùng tái tạo gói tin từ bộ định tuyến nguồn. Vẽ đồ thị thông lượng của mạng như là một hàm của khoảng thời gian tạm dừng từ đầu đến cuối, được tham số hóa bằng tỷ lệ lỗi.
55. Ghi một hàm chuyển tiếp trong bộ định tuyến IP. Thủ tục này có một tham số, một địa chỉ IP. Nó cũng có quyền truy cập vào bảng toàn cục gồm một dãy ba số. Mỗi ba số chứa ba số nguyên: một địa chỉ IP, một mặt nạ mạng con, và đường phác thảo cần dùng. Hàm tìm địa chỉ IP trong bảng bằng CIDR và trả về đường để dùng làm giá trị của nó.
56. Sử dụng chương trình định tuyến (traceroute-UNIX) hoặc định tuyến (tracert-Windows) để theo dõi đường đi từ máy tính của bạn đến các trường đại học trên các lục địa khác. Lập danh sách các liên kết xuyên đại dương mà bạn đã phát hiện. Một số trang web để thử là

www.berkeley.edu (California)

www.mit.edu (Massachusetts)

www.vu.nl (Amsterdam)

www.ucl.ac.uk (London)

www.usyd.edu.au (Sydney)

www.u-tokyo.ac.jp (Tokyo)

www.uct.ac.za (Cape Town)

# 6

# LỚP VẬN CHUYỂN

Cùng với lớp mạng, lớp vận chuyển là trung tâm của hệ thống phân cấp giao thức. Lớp mạng cung cấp việc phân phối gói tin đầu cuối bằng sơ đồ dữ liệu hoặc mạch ảo. Lớp vận chuyển được xây dựng trên lớp mạng để cung cấp việc vận chuyển dữ liệu từ một quá trình trên máy nguồn đến một quá trình trên máy đích với độ tin cậy mong muốn, độc lập với các mạng vật lý đang được sử dụng. Nó cung cấp những khái niệm trừu tượng mà các ứng dụng cần sử dụng mạng. Không có lớp vận chuyển, toàn bộ khái niệm giao thức phân lớp sẽ không có ý

# 6.1 DỊCH VỤ VẬN TẢI

Trong các phần tiếp theo, chúng tôi sẽ giới thiệu về dịch vụ vận tải. Chúng tôi sẽ xem xét loại dịch vụ nào được cung cấp cho lớp ứng dụng. Để làm rõ vấn đề dịch vụ vận tải hơn, chúng tôi sẽ kiểm tra hai bộ nguyên thủy của lớp vận tải. Đầu tiên là một bộ đơn giản (nhưng mang tính giả thuyết) để thể hiện những ý tưởng cơ bản. Sau đó là giao diện thường được sử dụng trên Internet.

# 6.1.1 Dịch vụ được cung cấp cho các lớp trên

Mục đích cuối cùng của lớp vận chuyển là cung cấp dịch vụ truyền dữ liệu hiệu quả, đáng tin cậy và tiết kiệm cho người dùng, thông thường các quá trình được thực hiện trong lớp ứng dụng. Để đạt được điều này, lớp vận chuyển sử dụng các dịch vụ do lớp mạng cung cấp. Phần mềm và/hoặc phần cứng trong lớp vận chuyển thực hiện công việc được gọi là thực thể vận chuyển. Thực thể vận chuyển có thể được đặt trong nhân hệ điều hành, trong gói thư viện được ràng buộc vào các ứng dụng mạng, trong một quy trình người dùng riêng biệt, hoặc thậm chí

![](images/21f5574e786886d559befbdbb746e7b9fed9621f89cd745d90de2d6625dcb9e5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
subgraph_Host1["Host 1"]
A["Lớp ứng dụng (hoặc phiên)"] --> B["Thực thể vận chuyển"]
B --> C["Lớp mạng"]
D["Địa chỉ mạng"] --> B
E["Địa chỉ vận chuyển"] --> B
kết thúc

subgraph_Host2["Host 2"]
F["Lớp ứng dụng (hoặc phiên)"] --> G["Thực thể vận chuyển"]
G --> H["Lớp mạng"]
I["Giao thức vận chuyển"] --> G
kết thúc

B --> J["Đoạn"]
J --> G
kiểu Host1 điền:#f9f,đột quỵ:#333
kiểu Host2 điền:#bbf,đột quỵ:#333
```
</details>

Hình 6-1. Các lớp mạng, vận chuyển và ứng dụng.

Cũng như có hai loại hình dịch vụ mạng, dịch vụ hướng kết nối và dịch vụ không kết nối, dịch vụ vận tải cũng có hai loại hình dịch vụ. Dịch vụ vận tải hướng kết nối tương tự như dịch vụ mạng hướng kết nối theo nhiều cách. Trong cả hai trường hợp, kết nối có ba giai đoạn: thiết lập, truyền dữ liệu và giải phóng.

Việc giải quyết và kiểm soát luồng cũng tương tự ở cả hai lớp. Hơn nữa, dịch vụ vận chuyển không kết nối cũng rất giống với dịch vụ mạng không kết nối. Tuy nhiên, lưu ý rằng có thể khó để cung cấp dịch vụ vận chuyển không kết nối trên dịch vụ mạng định hướng kết nối, vì sẽ không hiệu quả nếu thiết lập kết nối để gửi một gói tin và sau đó xé nó ngay lập tức.

Câu hỏi rõ ràng là: nếu dịch vụ lớp vận chuyển quá giống với dịch vụ lớp mạng, tại sao có hai lớp riêng biệt? Tại sao một lớp không đủ? Câu trả lời rất tinh tế, nhưng thực sự quan trọng. Mã vận chuyển chạy hoàn toàn trên

Lớp mạng chủ yếu chạy trên các bộ định tuyến do nhà mạng điều hành (ít nhất là cho mạng diện rộng).

Đó là lý do tại sao người dùng không thực sự kiểm soát được lớp mạng, vì vậy họ không thể giải quyết vấn đề dịch vụ kém bằng cách sử dụng bộ định tuyến tốt hơn hoặc xử lý lỗi nhiều hơn trong lớp liên kết dữ liệu vì họ không sở hữu bộ định tuyến. Khả năng duy nhất là đặt một lớp khác lên trên lớp mạng để cải thiện chất lượng dịch vụ. Nếu trong mạng không kết nối, các gói tin bị mất hoặc bị hỏng, đơn vị vận chuyển có thể phát hiện vấn đề và bù đắp bằng cách truyền lại. Nếu trong mạng định hướng kết nối, một đơn vị vận chuyển được thông báo giữa chừng trong một lần truyền dẫn dài rằng kết nối mạng của nó đã bị chấm dứt đột ngột, không có dấu hiệu nào cho thấy dữ liệu đang được vận chuyển đã bị làm sao, đơn vị vận chuyển có thể thiết lập kết nối mạng mới với đơn vị vận chuyển từ xa. Sử dụng kết nối mạng mới này, đơn vị vận chuyển có thể gửi một truy vấn cho đồng nghiệp của mình để hỏi dữ liệu nào đến và dữ liệu nào không, và biết dữ liệu đó ở đâu, và tiếp tục từ chỗ dừng.

Về bản chất, sự tồn tại của lớp vận chuyển làm cho dịch vụ vận chuyển có thể đáng tin cậy hơn mạng nền, vốn có thể không đáng tin cậy đến thế. Hơn nữa, các nguyên thuỷ vận chuyển có thể được thực hiện như những lời gọi đến thủ tục thư viện để làm cho chúng độc lập với các nguyên thuỷ mạng. Các lời gọi dịch vụ mạng có thể khác nhau đáng kể giữa các mạng (chẳng hạn, các lời gọi dựa trên Ethernet không kết nối có thể khá khác với các lời gọi trên mạng định hướng kết nối).

Nhờ lớp vận chuyển, các lập trình viên ứng dụng có thể viết mã theo một tập hợp chuẩn các nguyên thủy và để các chương trình này hoạt động trên nhiều mạng khác nhau mà không phải lo lắng về việc xử lý các giao diện mạng khác nhau và mức độ tin cậy khác nhau. Nếu tất cả các mạng thực đều hoàn hảo, đều có cùng nguyên thủy dịch vụ và được đảm bảo không bao giờ thay đổi, lớp vận chuyển có thể không cần thiết. Tuy nhiên, trong thế giới thực, nó thực hiện chức năng chính là tách các lớp trên khỏi công nghệ, thiết kế và sự không hoàn hảo của

Vì lý do này, nhiều người đã phân biệt định tính giữa các lớp từ một đến bốn và lớp trên bốn. Bốn lớp dưới cùng có thể được xem là nhà cung cấp dịch vụ vận tải, trong khi lớp trên là người sử dụng dịch vụ vận tải. Sự phân biệt giữa nhà cung cấp và người sử dụng có ảnh hưởng đáng kể đến thiết kế của các lớp và đặt lớp vận chuyển ở vị trí quan trọng, vì nó tạo thành ranh giới chính giữa nhà cung cấp và người sử dụng dịch vụ truyền dữ liệu đáng tin cậy. Đó là mức độ mà các ứng dụng nhìn thấy.

# 6.1.2 Dịch vụ vận tải nguyên thủy

Để cho phép người dùng truy cập dịch vụ vận tải, lớp vận tải phải cung cấp một số thao tác cho chương trình ứng dụng, tức là giao diện dịch vụ vận tải. Mỗi dịch vụ vận tải có giao diện riêng. Trong phần này, trước tiên chúng ta sẽ xem xét một dịch vụ vận tải đơn giản (giả định) và giao diện của nó để xem những yếu tố cần thiết. Trong phần tiếp theo, chúng ta sẽ xem xét một ví dụ thực tế.

Dịch vụ vận chuyển tương tự như dịch vụ mạng, nhưng cũng có một số khác biệt quan trọng. Sự khác biệt chính là dịch vụ mạng được thiết kế để mô hình hóa dịch vụ được cung cấp bởi các mạng thực, các điểm yếu và tất cả. Mạng thực có thể mất các gói tin, vì vậy dịch vụ mạng nói chung là không đáng tin cậy.

Ngược lại, dịch vụ vận tải hướng kết nối lại rất đáng tin cậy. Tất nhiên, các mạng lưới thực sự không phải là không có lỗi, nhưng đó chính xác là mục đích của lớp vận tải-để cung cấp một dịch vụ đáng tin cậy trên một mạng lưới không đáng tin cậy.

Ví dụ, hãy xem xét hai quá trình trên một máy tính được kết nối bằng một đường ống trong UNIX (hoặc bất kỳ phương tiện liên lạc giữa các quá trình khác ). Họ giả định rằng kết nối giữa chúng là hoàn hảo 100 %. Họ không muốn biết về các ghi nhận, các gói tin bị mất, tắc nghẽn, hoặc bất kỳ điều gì tương tự. Điều họ muốn là một kết nối đáng tin cậy 100 %. Quá trình A đưa dữ liệu vào một đầu của đường ống, và quá trình B đưa nó ra khỏi đầu kia. Đây là tất cả những gì mà dịch vụ vận chuyển hướng kết nối hướng đến-che giấu những khiếm khuyết của dịch vụ mạng để các quá trình người dùng có thể giả định sự tồn tại của một luồng bit không có lỗi ngay cả khi chúng đang ở trên các máy tính khác nhau.

Ngoài ra, lớp vận chuyển cũng có thể cung cấp dịch vụ không đáng tin cậy (datagram ). Tuy nhiên, có khá ít điều để nói về điều đó ngoài " biểu đồ dữ liệu của nó ", vì vậy chúng ta sẽ chủ yếu tập trung vào dịch vụ vận chuyển định hướng kết nối trong chương này. Tuy nhiên, có một số ứng dụng, như máy tính máy chủ khách hàng và truyền phát đa phương tiện, được xây dựng trên một dịch vụ vận chuyển không kết nối, và chúng ta sẽ nói một chút về điều đó sau.

Sự khác biệt thứ hai giữa dịch vụ mạng và dịch vụ vận tải là dịch vụ đó được dùng cho ai. Từ góc nhìn của các điểm cuối mạng, dịch vụ mạng chỉ được sử dụng bởi các thực thể vận tải. Rất ít người dùng viết các thực thể vận tải của riêng mình, do đó rất ít người dùng hoặc chương trình thấy dịch vụ mạng trần. Ngược lại, nhiều chương trình (và do đó các lập trình viên) thấy các dịch vụ vận tải nguyên thủy. Do đó, dịch vụ vận tải phải thuận tiện và dễ sử dụng.

Để có ý tưởng về dịch vụ vận tải, hãy xem xét năm nguyên thủy được liệt kê trong Hình 6-2. Giao diện vận tải này thực sự là xương sống, nhưng nó mang lại hương vị thiết yếu của giao diện vận tải định hướng kết nối. Nó cho phép các chương trình ứng dụng thiết lập, sử dụng và sau đó giải phóng các kết nối, điều này đủ cho nhiều ứng dụng.

Để xem những nguyên thuỷ này có thể được sử dụng như thế nào, hãy xem xét một ứng dụng với một máy chủ và một số máy khách từ xa.Để bắt đầu, máy chủ thực hiện một nguyên thuỷ LISTEN, thường bằng cách gọi một thủ tục thư viện tạo ra một cuộc gọi hệ thống mà

<table><tr><td>Primitive</td><td>Packet sent</td><td>Meaning</td></tr><tr><td>LISTEN</td><td>(none)</td><td>Block until some process tries to connect</td></tr><tr><td>CONNECT</td><td>CONNECTION REQ.</td><td>Actively attempt to establish a connection</td></tr><tr><td>SEND</td><td>DATA</td><td>Send information</td></tr><tr><td>RECEIVE</td><td>(none)</td><td>Block until a DATA packet arrives</td></tr><tr><td>DISCONNECT</td><td>DISCONNECTION REQ.</td><td>Request a release of the connection</td></tr></table>

Hình 6-2. Nguyên thủy cho một dịch vụ vận chuyển đơn giản.

chặn máy phục vụ cho đến khi có một máy khách xuất hiện. Khi một máy khách muốn nói chuyện với máy phục vụ, nó thực thi một nguyên thủy NẾU. Thực thể vận chuyển thực hiện nguyên thủy này bằng cách chặn người gọi và gửi gói tin đến máy phục vụ. Đóng gói trong trọng tải của gói tin này là một thông điệp lớp vận chuyển cho thực thể vận chuyển của máy phục vụ.

Một lưu ý nhanh về thuật ngữ bây giờ đã được sắp xếp. Vì thiếu một thuật ngữ tốt hơn, chúng ta sẽ sử dụng thuật ngữ đoạn cho các tin nhắn được gửi từ thực thể vận tải đến thực thể vận tải. TCP, UDP và các giao thức Internet khác sử dụng thuật ngữ này. Một số giao thức cũ sử dụng tên không đẹp mắt TPDU (Đơn vị dữ liệu giao thức vận tải ). Thuật ngữ này hiện không còn được sử dụng nhiều nữa nhưng bạn có thể thấy nó trong các tài liệu và sách cũ.

Như vậy, các đoạn (thay đổi bởi lớp vận chuyển) được chứa trong các gói tin (được trao đổi bởi lớp mạng ). Đổi lại, các gói tin này được chứa trong các khung (thay đổi bởi lớp liên kết dữ liệu ). Khi một khung đến, lớp liên kết dữ liệu xử lý tiêu đề khung, và nếu địa chỉ đích trùng với việc phân phối cục bộ, chuyển nội dung của trường trọng tải khung lên thực thể mạng. Thực thể mạng cũng xử lý tiêu đề gói tin tương tự, rồi chuyển nội dung trọng tải gói tin lên thực thể vận chuyển. Sự lồng nhau này được minh hoạ trong Hình 6-3.

![](images/2d5a2475d63232df1829de15d6c9ef74091985a8fa9965de7e4879aef3059c45.jpg)

<chi tiết>
<summary>text_image</summary>

Khung tiêu đề
Tiêu đề gói
Segment tiêu đề
Segment tải trọng
Tải trọng gói
Tải trọng khung
</details>

Hình 6-3. Lồng ghép các phân đoạn, gói và khung.

Trở lại ví dụ máy khách-máy chủ của chúng tôi, cuộc gọi KẾT NỐI của máy khách làm cho một đoạn yêu cầu KẾT NỐI sẽ được gửi đến máy chủ. Khi nó đến, thực thể vận chuyển kiểm tra xem máy chủ đã bị chặn trên một DANH-SÁCH (tức là đã sẵn sàng để gửi yêu cầu KẾT NỐI) hay chưa.

xử lý yêu cầu). Nếu vậy, nó sẽ giải đóng máy phục vụ và gửi đoạn KẾT NỐI đã TIẾP THEO lại cho máy khách. Khi đoạn này đến, máy khách được giải đóng và kết nối được thiết lập.

Dữ liệu bây giờ có thể được trao đổi bằng cách sử dụng các nguyên lý GỬI và TIẾP NHẬN. Ở dạng đơn giản nhất, một trong hai bên có thể thực hiện một TIẾP NHẬN (chặn) để đợi bên kia thực hiện một GỬI. Khi đoạn đến, người nhận được mở khóa. Sau đó nó có thể xử lý đoạn và gửi trả lời. Miễn là cả hai bên có thể theo dõi lượt gửi của ai, sơ đồ này hoạt động tốt.

Trong lớp vận chuyển, ngay cả trao đổi dữ liệu một chiều đơn giản cũng phức tạp hơn ở lớp mạng. Mọi gói dữ liệu được gửi đi cũng sẽ được thừa nhận (cuối cùng). Các gói mang phân đoạn điều khiển cũng được thừa nhận, ngầm hoặc rõ ràng. Những sự thừa nhận này được quản lý bởi các thực thể vận chuyển, sử dụng giao thức lớp mạng, và không hiển thị cho người dùng vận chuyển. Tương tự, các thực thể vận chuyển cần phải lo lắng về thời gian và truyền lại. Không có cỗ máy nào trong số này hiển thị cho người dùng vận chuyển. Đối với người dùng vận chuyển, một kết nối là một ống bit đáng tin cậy: một đầu chèn các bit vào và chúng xuất hiện một cách kỳ diệu theo cùng một thứ tự ở đầu kia. Khả năng che giấu sự phức tạp này là lý do tại sao các giao thức theo lớp là một công cụ mạnh mẽ như vậy.

Khi không cần kết nối nữa, nó phải được giải phóng để giải phóng không gian bảng trong hai thực thể vận chuyển. Ngắt kết nối có hai biến thể: bất đối xứng và đối xứng. Trong biến thể bất đối xứng, người dùng vận chuyển có thể cấp một đoạn DISCONNECT nguyên thuỷ, mà kết quả là một đoạn DISCONNECT được gởi cho thực thể vận chuyển từ xa. Khi nó đến, kết nối được giải phóng.

Trong biến thể đối xứng, mỗi hướng được đóng riêng biệt, độc lập với hướng còn lại. Khi một bên thực hiện một kết nối bất đối xứng, điều đó có nghĩa là nó không có dữ liệu để gửi nữa nhưng nó vẫn sẵn sàng chấp nhận dữ liệu từ đối tác của nó. Trong mô hình này, một kết nối được phát hành khi cả hai bên đã thực hiện một kết nối bất đối xứng.

Sơ đồ trạng thái cho việc thiết lập và giải phóng kết nối cho những nguyên thủy đơn giản này được trình bày trong Hình 6-4. Mỗi quá trình chuyển tiếp được kích hoạt bởi một sự kiện nào đó, hoặc một nguyên thủy được thực hiện bởi người dùng vận tải cục bộ hoặc một gói tin đến. Để đơn giản, ở đây chúng ta giả định rằng mỗi đoạn được thừa nhận riêng biệt. Chúng ta cũng giả định rằng một mô hình ngắt kết nối đối xứng được sử dụng, với khách hàng đi đầu. Xin lưu ý rằng mô hình này khá đơn giản. Chúng ta sẽ xem xét các mô

# 6.1.3 Ổ cắm Berkeley

Bây giờ chúng ta hãy xem xét ngắn gọn một tập hợp các nguyên thủy vận chuyển khác, các nguyên thủy ổ cắm khi chúng được sử dụng cho TCP. Các ổ cắm được phát hành lần đầu tiên như là một phần của phân phối phần mềm Berkeley UNIX 4.2BSD vào năm 1983. Chúng nhanh chóng trở nên phổ biến. Các nguyên thủy hiện nay được sử dụng rộng rãi cho lập trình Internet trên nhiều hệ điều hành, đặc biệt là các hệ thống dựa trên UNIX, và có một API kiểu ổ cắm cho Windows được gọi là

![](images/53a7700d6f185aad1b8d6cd44d2bf539b24166d504cc6e5ab7ef071ac85337d3.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["IDLE"] --|Kết nối nguyên thủy được thực thi| B["ĐANG CHỜ THÀNH LẬP HOẠT ĐỘNG"]
B -->|Kết nối nguyên thủy được thực thi| C["Đang chờ THÀNH LẬP THỤ ĐỘNG"]
C -->|Thực thi kết nối nguyên thủy| D["THÀNH LẬP"]
D -->|Đã nhận được phân đoạn được chấp nhận kết nối| E["ĐANG NGẮT KẾT NỐI HOẠT ĐỘNG"]
E -->|Đã nhận được đoạn yêu cầu ngắt kết nối| F["ĐỪNG"]
F -->|Ngắt kết nối nguyên thủy được thực thi| G["ĐANG NGẮT KẾT NỐI THỤ ĐỘNG"]
G -->|Đã nhận được phân đoạn yêu cầu ngắt kết nối| H["THÀNH LẬP"]
H -->|Ngắt kết nối nguyên thủy được thực thi| Tôi["ĐANG NGẮT KẾT NỐI Đang hoạt động"]
Tôi -->|Đã nhận được đoạn yêu cầu ngắt kết nối| J["ĐANG RỖI"]
J -->|Đã nhận được phân đoạn yêu cầu ngắt kết nối| K["ĐANG NGẮT KẾT NỐI THỤ ĐỘNG"]
K -->|Thực thi kết nối nguyên thủy| L["ĐANG RỖI"]
L -->|Nhận được phân đoạn yêu cầu kết nối| M["Đang chờ THÀNH LẬP THỤ ĐỘNG"]
M -->|Kết nối nguyên thủy được thực thi| N["ĐANG CHỜ THÀNH LẬP HOẠT ĐỘNG"]
N -->|Đã nhận được phân đoạn được chấp nhận kết nối| O["THÀNH LẬP"]
O -->|Đã nhận được phân đoạn yêu cầu ngắt kết nối| P["ĐỪNG"]
```
</details>

Hình 6-4. Sơ đồ trạng thái cho sơ đồ quản lý kết nối đơn giản. Các chuyển tiếp được dán nhãn in nghiêng gây ra bởi sự đến của gói tin. Các đường thẳng đặc trưng hiển thị trình tự trạng thái của máy khách. Các đường gạch gạch hiển thị trình tự trạng thái của máy chủ.

Các nguyên thủy được liệt kê trong Hình 6-5. Nói chung, chúng tuân theo mô hình của ví dụ đầu tiên của chúng ta nhưng mang lại nhiều đặc điểm và tính linh hoạt hơn. Ở đây chúng ta sẽ không xem xét các phân đoạn tương ứng. Phần thảo luận này sẽ được trình bày sau.

<table><tr><td>Primitive</td><td>Meaning</td></tr><tr><td>SOCKET</td><td>Create a new communication endpoint</td></tr><tr><td>BIND</td><td>Associate a local address with a socket</td></tr><tr><td>LISTEN</td><td>Announce willingness to accept connections; give queue size</td></tr><tr><td>ACCEPT</td><td>Passively establish an incoming connection</td></tr><tr><td>CONNECT</td><td>Actively attempt to establish a connection</td></tr><tr><td>SEND</td><td>Send some data over the connection</td></tr><tr><td>RECEIVE</td><td>Receive some data from the connection</td></tr><tr><td>CLOSE</td><td>Release the connection</td></tr></table>

Hình 6-5. Ổ cắm nguyên thủy cho TCP.

Bốn nguyên thuỷ đầu tiên trong danh sách được thực hiện theo thứ tự đó bởi các máy phục vụ. Nguyên thuỷ SOCKET tạo một điểm cuối mới và phân bổ không gian bảng cho nó trong thực thể vận chuyển. Các tham số của cuộc gọi chỉ định định dạng địa chỉ sẽ được

được sử dụng, loại dịch vụ mong muốn (ví dụ: luồng byte đáng tin cậy) và giao thức.Một cuộc gọi SOCKET thành công trả về một mô tả tập tin thông thường để sử dụng trong các cuộc gọi thành công, giống như cách một cuộc gọi OPEN trên một tập tin làm.

Ổ cắm mới được tạo không có địa chỉ mạng. Chúng được gán bằng cách sử dụng nguyên thuỷ BIND. Một khi máy phục vụ đã ràng buộc địa chỉ vào ổ cắm, khách hàng từ xa có thể kết nối đến nó. Lý do không có cuộc gọi SOCKET tạo địa chỉ trực tiếp là vì một số tiến trình quan tâm đến địa chỉ của chúng (v. d. chúng đã dùng cùng địa chỉ trong nhiều năm và mọi người đều biết địa chỉ này).

Tiếp theo là cuộc gọi LISTEN, phân bổ không gian để xếp hàng các cuộc gọi đến cho trường hợp nhiều khách hàng cố kết nối cùng một lúc. Trái ngược với LISTEN trong ví dụ đầu tiên của chúng tôi, trong mô hình ổ cắm mạng LISTEN không phải là cuộc gọi chặn.

Để ngăn cản chờ kết nối đến, máy phục vụ thực hiện một nguyên gốc ACCEPT. Khi một đoạn yêu cầu kết nối đến, thực thể vận chuyển tạo một ổ cắm mới có cùng thuộc tính với ổ cắm gốc và trả về một mô tả tập tin cho nó. Máy phục vụ sau đó có thể tách nhánh tiến trình hay luồng để xử lý kết nối trên ổ cắm mới và trở lại chờ kết nối tiếp theo trên ổ cắm gốc. ACCEPT trả về một mô tả tập tin, có thể được dùng để đọc và ghi theo cách chuẩn, giống như với tập tin.

Bây giờ hãy xem xét phía máy khách. Ở đây, một ổ cắm trước tiên phải được tạo bằng nguyên thủy SOCKET, nhưng không cần BIND vì địa chỉ được dùng không quan trọng với máy phục vụ. Nguyên thủy KẾT NỐI chặn người gọi và bắt đầu tiến trình kết nối. Khi nó hoàn tất (tức là khi nhận phân đoạn thích hợp từ máy phục vụ) tiến trình máy khách được bỏ chặn và kết nối được thiết lập. Cả hai bên bây giờ có thể dùng GỬI và TIẾP NHẬN để truyền và nhận dữ liệu qua kết nối phức tạp đầy đủ. Các cuộc gọi hệ thống UNIX READ và WRITE tiêu chuẩn cũng có thể được dùng nếu không cần thiết tùy chọn đặc biệt của GỬI và TIẾP NHẬN.

Việc nhả kết nối với ổ cắm là đối xứng. Khi cả hai bên đã thực hiện một nguyên thủy CLOSE, kết nối được nhả.

Ổ cắm đã tỏ ra rất phổ biến và trên thực tế là tiêu chuẩn để trừu tượng hóa dịch vụ vận chuyển thành ứng dụng. API ổ cắm thường được dùng với giao thức TCP để cung cấp dịch vụ định hướng kết nối được gọi là luồng byte đáng tin cậy, đơn giản là ống bit đáng tin cậy mà chúng tôi đã mô tả. Tuy nhiên, các giao thức khác có thể được dùng để thực hiện dịch vụ này bằng cùng một API. Nó nên giống nhau đối với người dùng dịch vụ vận chuyển.

Một ưu điểm của API ổ cắm là nó có thể được sử dụng bởi một ứng dụng cho các dịch vụ vận tải khác. Ví dụ, ổ cắm có thể được sử dụng với một dịch vụ vận tải không kết nối. Trong trường hợp này, CONNECT đặt địa chỉ của đồng đẳng vận tải từ xa và SEND và RECE gửi và nhận dữ liệu đến và từ đồng đẳng từ xa. (Người ta cũng thường sử dụng một tập hợp các cuộc gọi mở rộng, ví dụ SENDTO và RECVFROM, nhấn mạnh các tin nhắn và không giới hạn một ứng dụng cho một đồng đẳng vận tải duy nhất.) Ổ cắm cũng có thể được sử dụng với các giao thức vận tải cung cấp một luồng tin nhắn thay vì luồng byte và có hoặc không có kiểm soát tắc nghẽn. Ví dụ, DCCP (Datagram Congestion Control Protocol) là một giao thức điều khiển tắc nghẽn.

Phiên bản UDP với kiểm soát tắc nghẽn (Kohler et al., 2006). nó phụ thuộc vào người sử dụng vận tải để hiểu những gì dịch vụ họ đang nhận được.

Tuy nhiên, ổ cắm mạng không phải là từ cuối cùng về giao diện truyền tải. Ví dụ, ứng dụng thường làm việc với một nhóm các luồng liên quan, như trình duyệt Mạng yêu cầu nhiều đối tượng từ cùng một máy chủ. Với ổ cắm mạng, sự phù hợp tự nhiên nhất là chương trình ứng dụng sử dụng một luồng trên mỗi đối tượng. Cấu trúc này có nghĩa là kiểm soát tắc nghẽn được áp dụng riêng cho mỗi luồng, không phải cho cả nhóm, điều này là không tối ưu. Nó đặt gánh nặng quản lý tập hợp vào ứng dụng. Một số giao thức và giao diện đã được phát minh để hỗ trợ nhóm các luồng liên quan một cách hiệu quả hơn và đơn giản hơn cho ứng dụng. Hai ví dụ là SCTP (Giao thức truyền tải kiểm soát luồng) được định nghĩa trong RFC 4960 (Ford, 2007) và QUIC (được thảo luận sau).

# 6.1.4 Một ví dụ về lập trình ổ cắm: Một máy chủ tập tin Internet

Để làm ví dụ về việc thực hiện các cuộc gọi ổ cắm mạng, hãy xem xét mã máy khách và máy chủ của Hình 6-6. Ở đây chúng ta có một máy chủ tập tin Internet rất thô sơ cùng với một máy khách ví dụ dùng nó. Mã này có nhiều hạn chế (được thảo luận bên dưới ), nhưng về nguyên tắc, mã máy chủ có thể được biên dịch và chạy trên bất kỳ hệ thống UNIX nào kết nối với Internet. Mã máy khách có thể được biên dịch và chạy trên bất kỳ máy UNIX nào khác trên Internet, bất kỳ nơi nào trên thế giới. Mã máy khách có thể được thực hiện với các tham số thích hợp để lấy bất kỳ tập tin nào mà máy chủ có quyền truy cập trên máy của nó. Tập tin được ghi ra đầu ra tiêu chuẩn, mà tất nhiên có thể được chuyển hướng đến một tập tin hoặc đường ống.

Trước tiên hãy xem mã máy phục vụ. Nó bắt đầu bằng cách thêm vào vài tiêu đề chuẩn, ba tiêu đề sau chứa các định nghĩa và cấu trúc dữ liệu liên quan đến Mạng chính. Tiếp theo là định nghĩa của SERVER\ PORT là 8080. Con số này được chọn tùy ý. Bất kỳ số nào nằm giữa 1024 và 65535 cũng sẽ hoạt động tốt, miễn là nó không được dùng bởi tiến trình khác; các cổng dưới 1023 được dành riêng cho người dùng có quyền đặc biệt.

Hai dòng kế tiếp trong máy phục vụ xác định hằng số. Dòng thứ nhất xác định kích cỡ đoạn theo byte dùng để truyền tập tin. Dòng thứ hai xác định có thể giữ bao nhiêu kết nối đang chờ trước khi hủy thêm kết nối nào nữa.

Sau khi khai báo các biến cục bộ, mã máy phục vụ bắt đầu. Nó bắt đầu bằng cách khởi tạo một cấu trúc dữ liệu sẽ chứa địa chỉ IP của máy phục vụ. Cấu trúc dữ liệu này sẽ sớm bị ràng buộc vào ổ cắm của máy phục vụ. Cuộc gọi đến memset đặt cấu trúc dữ liệu thành mọi số 0. Ba lần gán tiếp theo nó điền vào ba trường của nó. Trường cuối cùng chứa cổng của máy phục vụ. Hàm htonl và htons phải làm việc với việc chuyển đổi các giá trị sang định dạng chuẩn, để mã chạy đúng trên cả hai máy về cuối nhỏ (v. d. Intel x86) và về cuối lớn (v. d. SPARC).

```c
/* Trang này chứa chương trình khách có thể yêu cầu tập tin từ chương trình máy chủ
* ở trang kế tiếp. Máy phục vụ trả lời bằng cách gửi toàn bộ tập tin.
*/

#include <sys/types.h>
#include <unistd.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netdb.h>

# define PORT 8080 SERVER /* tùy ý, nhưng máy khách và máy chủ phải đồng ý */
#define BUF_SIZE 4096 /* kích thước truyền khối */

int main(int argc, char * *argv)
{
int c, s, byte;
char buf[BUF_SIZE];    /* vùng đệm cho tập tin đến */
cấu trúc máy chủ *h;    /*thông tin về máy chủ */
struct sockaddr_in kênh;    /* chứa địa chỉ IP */

if (argc != 3) {printf("Cách sử dụng: client-server-name file-name0); exit(-1);}
h = gethostbyname (argv [1]); /* tra địa chỉ IP của máy chủ */
if (!h) {printf("gethostbyname không định vị được %s0, argv[1]); thoát(-1);}
s = socket(PF_INET, SOCK_STREAM, IPPROTO_TCP);
if (s < 0) {printf("socket call failed0); exit(-1);}
memset(&channel, 0, sizeof(channel));
kênh.sin_family= AF_INET;
memcpy(&channel.sin_addr.s_addr, h->h_addr, h->h_length);
kênh.sin_port= htons(SERVER_PORT);
c = connect(s, (struct sockaddr *) &channel, sizeof(channel));
if (c < 0) {printf("kết nối thất bại0); thoát(-1);}
/* Kết nối đã được thiết lập. Gửi tên tập tin bao gồm 0 byte ở cuối. */
write(s, argv[2], strlen(argv[2])+1);

/* Đi lấy tập tin và ghi nó ra đầu ra tiêu chuẩn. */
trong khi (1) {
bytes = read (s, buf, BUF CỠ); /* đọc từ ổ cắm */
if (bytes <= 0) exit (0); / * kiểm tra kết thúc tập tin */
write(1, buf, byte);    /*ghi vào đầu ra tiêu chuẩn */
}
} 
```  
Hình 6-6. Mã máy khách dùng ổ cắm. Mã máy chủ ở trang kế tiếp.

```c
#include <sys/types.h> /* Đây là mã máy chủ */
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/fcntl.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netdb.h>

# define PORT 8080 SERVER /* tùy ý, nhưng máy khách và máy chủ phải đồng ý */
#define BUF_SIZE 4096 /* kích thước truyền khối */

#xác định QUEUE_SIZE 10

int main(int argc, char *argv[])
{ int s, b, l, fd, sa, byte, on = 1;
char buf[BUF_SIZE];    /* vùng đệm cho tập tin gửi đi */
struct sockaddr_in kênh;    /* chứa địa chỉ IP */

/* Xây dựng cấu trúc địa chỉ để liên kết với socket. */
memset(&channel, 0, sizeof(channel));    /* kênh 0 */
channel.sin_family = AF_INET;
channel.sin_addr.s_addr = htonl(INADDR_ANY);
channel.sin_port = htons(SERVER_PORT);

/* Mở thụ động. Chờ kết nối. */
s = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);    /* tạo ổ cắm */
if (s < 0) {printf("socket call failed0); exit(-1);}
setsockopt(s, SOL_SOCKET, SO_REUSEADDR, (char *) &on, sizeof(on));
b = bind(s, (struct sockaddr *) &channel, sizeof(channel));
if (b < 0) {printf("bind failed0); thoát(-1).}

l = nghe (các) QUEUE_SIZE);    /*chỉ định kích thước hàng đợi */
if (l < 0) {printf("listen failed0); exit(-1).}

/* Ổ cắm đã được thiết lập và đóng lại. Hãy đợi kết nối và xử lý nó. */
trong khi (1) {
sa = accept(s, 0, 0); /* khối cho yêu cầu kết nối */
if (sa < 0) {printf("chấp nhận thất bại0); thoát(-1).}

read (sa, buf, CỠ BUF); /* đọc tên tập tin từ ổ cắm */

/* Lấy và trả lại file. */
fd = open (buf, O RDONLY); / * mở tập tin sẽ được gửi lại */
if (fd < 0) {printf("mở thất bại");

trong khi (1) {
bytes = read (fd, buf, BUF CỠ); /* đọc từ tập tin */
if (bytes <= 0) break; / * kiểm tra kết thúc tập tin */
write(sa, buf, byte);    /*ghi byte vào socket */
}
đóng(fd);    /*đóng tập tin */
đóng(sa);    /*đóng kết nối */
} 
```

Tiếp theo, máy phục vụ tạo một ổ cắm và kiểm tra lỗi (được chỉ ra bởi

/$s < 0$
/
Trong một phiên bản mã sản xuất, thông điệp lỗi có thể giải thích hơn một chút. Cần có cuộc gọi setsockopt (tạm dịch: đặt nền tảng) để cho phép cổng được tái sử dụng để máy phục vụ có thể chạy vô thời hạn, điền vào yêu cầu sau khi yêu cầu. Bây giờ địa chỉ IP được ràng buộc vào ổ cắm, và kiểm tra xem cuộc gọi ràng buộc có thành công không. Bước cuối cùng trong khởi tạo là cuộc gọi lắng nghe để thông báo máy phục vụ sẵn sàng chấp nhận cuộc gọi đến, và bảo hệ thống giữ lại CỠ CỠ trong trường hợp có yêu cầu mới đến trong khi máy phục vụ vẫn còn xử lý yêu cầu hiện thời. Nếu hàng đợi đầy và có yêu cầu thêm đến, chúng sẽ được lặng lẽ loại bỏ.

Tại điểm này, máy phục vụ vào vòng lặp chính của nó, mà nó không bao giờ rời khỏi. Cách duy nhất để dừng nó là giết nó từ bên ngoài. Lời gọi chấp nhận chặn máy phục vụ cho đến khi có khách nào đó cố thiết lập kết nối với nó. Nếu lời gọi chấp nhận thành công, nó trả về một bộ mô tả ổ cắm có thể được dùng để đọc và ghi, tương tự như bộ mô tả tập tin có thể được dùng để đọc và ghi vào ống. Tuy nhiên, không giống như ống một chiều, ổ cắm hai chiều, vì thế sa (ổ cắm được chấp nhận) có thể được dùng để đọc từ kết nối và cũng để ghi vào nó. Một bộ mô tả tập tin ống chỉ để đọc hoặc ghi, nhưng không phải cả hai.

Sau khi thiết lập kết nối, trình phục vụ đọc tên tập tin từ nó. Nếu chưa có tên, trình phục vụ chờ các khối. Sau khi lấy tên tập tin, trình phục vụ mở tập tin và vào một vòng lặp, vòng lặp này đọc các khối từ tập tin và ghi chúng vào ổ cắm cho đến khi toàn bộ tập tin được sao chép. Sau đó trình phục vụ đóng tập tin và kết nối, chờ kết nối tiếp theo xuất hiện. Nó lặp lại vòng lặp này mãi mãi.

Bây giờ chúng ta hãy xem mã khách hàng. Để hiểu cách nó hoạt động, cần phải hiểu cách nó được gọi. Giả sử nó được gọi là khách hàng, một cuộc gọi điển hình là

client flits.cs.vu.nl /usr/tom/filename >f

Cuộc gọi này chỉ hoạt động nếu máy phục vụ đã chạy trên flits.cs.vu.nl và tập tin /usr/tom/tập tin có tồn tại, và máy phục vụ đã có quyền đọc nó. Nếu cuộc gọi thành công, tập tin được chuyển qua Mạng và ghi vào f, sau đó chương trình khách thoát. Vì máy phục vụ tiếp tục sau khi chuyển, chương trình khách có thể được khởi chạy lại nhiều lần để lấy tập tin khác.

Mã máy khách bắt đầu bằng một số bao gồm và khai báo. Việc thực thi bắt đầu bằng cách kiểm tra xem chương trình đã được gọi với số lượng đối số phù hợp chưa, trong đó argc = 3 có nghĩa là chương trình được gọi với tên của nó cộng với hai đối số. Lưu ý rằng argv [1] chứa tên của máy chủ (ví dụ flits.cs.vu.nl) và được chuyển đổi thành địa chỉ IP bằng gethostbyname. Chức năng này sử dụng DNS để tìm tên. Chúng ta sẽ nghiên cứu DNS trong Chap

Kế tiếp, một ổ cắm được tạo và khởi tạo. Sau đó, trình khách cố thiết lập kết nối TCP đến trình phục vụ, dùng kết nối. Nếu trình phục vụ đã khởi động và chạy trên máy có tên, và được gắn vào SERVER\ CỔNG, hoặc là chạy không hoặc có chỗ trong hàng đợi nghe, thì kết nối (cuối cùng) sẽ được thiết lập. Sử dụng kết nối, trình khách gửi tên tập tin bằng cách ghi vào ổ cắm.

Số lượng byte được gửi lớn hơn một so với tên thích hợp, vì byte 0 chấm dứt tên cũng phải được gửi để cho máy chủ biết tên kết thúc ở đâu.

Bây giờ trình khách vào một vòng lặp, đọc từng khối tập tin từ ổ cắm và sao chép nó ra đầu ra tiêu chuẩn. Khi nó được thực hiện, nó chỉ thoát.

Thủ tục fatal in ra một thông điệp lỗi và thoát. Máy phục vụ cần thủ tục tương tự, nhưng nó bị bỏ qua do thiếu chỗ trên trang. Vì máy khách và máy phục vụ được biên dịch riêng và thường chạy trên máy tính khác nhau, chúng không thể chia sẻ mã fatal.

Để ghi lại, máy chủ này không phải là từ cuối cùng trong miền máy chủ. Việc kiểm tra lỗi của nó là ít ỏi và báo cáo lỗi là tầm thường. Vì nó xử lý mọi yêu cầu theo trình tự (vì nó chỉ có một luồng) nên hiệu suất của nó là kém. Rõ ràng nó chưa bao giờ nghe nói về bảo mật, và sử dụng các cuộc gọi hệ thống UNIX trần không phải là cách để đạt được sự độc lập nền tảng. Nó cũng đưa ra một số giả định không hợp pháp về mặt kỹ thuật, như giả định tên tập tin phù hợp với bộ đệm và được truyền nguyên tử. Mặc dù có những thiếu sót này, nó vẫn là một máy chủ tập tin Internet hoạt động tốt. Để biết thêm thông tin về việc sử dụng ổ cắm, xem Donahoo và Calvert (2008, 2009); và Stevens et al. (2004).

# 6.2 CÁC YẾU TỐ CỦA GIAO THỨC VẬN CHUYỂN

Dịch vụ vận tải được thực hiện bằng một giao thức vận tải được sử dụng giữa hai đơn vị vận tải. Theo một số cách, các giao thức vận tải giống với các giao thức liên kết dữ liệu mà chúng ta đã nghiên cứu chi tiết trong Chương 3. Cả hai đều phải xử lý kiểm soát lỗi, sắp xếp thứ tự và kiểm soát dòng chảy cùng các vấn đề khác.

Tuy nhiên, sự khác biệt đáng kể giữa hai cũng tồn tại.Những khác biệt này là do sự khác biệt lớn giữa các môi trường mà hai giao thức hoạt động, như được thể hiện trong Hình 6-7. Tại lớp liên kết dữ liệu, hai bộ định tuyến giao tiếp trực tiếp thông qua một kênh vật lý, cho dù có dây hay không dây, trong khi ở lớp vận chuyển, kênh vật lý này được thay thế bởi toàn bộ mạng.Sự khác biệt này có nhiều ý nghĩa quan trọng đối với các giao thức.

![](images/d81571301b3d8a99c6e409e7ce8482c339e08e7dd01f7007d030ef8e60776d07.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bộ định tuyến"] --> B["Kênh liên lạc vật lý"]
B --> C["Kết thúc"]
```
</details>

(a)

![](images/c4ca41eff5ed6ebf5f41895e0d0aa2e5b381a6b275100a17dfff1424a8169531.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Bộ định tuyến --> Mạng
Mạng --> Máy chủ
kiểu Bộ định tuyến điền:#f9f,đột quỵ:#333
style Điền vào mạng:#ccf,đột quỵ:#333
kiểu Máy chủ điền:#cfc,đột quỵ:#333
```
</details>

(b)   
Hình 6-7. (a) Môi trường của lớp liên kết dữ liệu. (b) Môi trường của lớp vận chuyển.

Đối với một điều, trên các liên kết điểm-đối-điểm như dây hoặc cáp quang, thường thì bộ định tuyến không cần thiết phải chỉ định bộ định tuyến nào nó muốn nói chuyện-mỗi bộ định tuyến

đường dẫn đi trực tiếp đến bộ định tuyến nào đó. Trong lớp vận chuyển, cần phải định địa chỉ rõ ràng đích đến.

Một ví dụ khác, quá trình thiết lập kết nối qua dây của Hình 6-7 (a) rất đơn giản: đầu kia luôn ở đó (trừ khi nó bị hỏng, trong trường hợp đó, nó không ở đó).

Một khác biệt nữa (cực kỳ phiền phức) giữa lớp liên kết dữ liệu và lớp vận chuyển là khả năng tồn tại dung lượng lưu trữ trong mạng. Khi bộ định tuyến gửi một gói tin qua một liên kết, nó có thể đến hoặc bị mất, nhưng nó không thể nảy xung quanh trong một thời gian, ẩn nấp ở một góc xa của thế giới, và đột nhiên xuất hiện sau các gói tin khác được gửi muộn hơn nhiều. Nếu mạng sử dụng các gói tin dữ liệu, được định tuyến độc lập bên trong, có một xác suất không đáng kể rằng một gói tin có thể đi theo tuyến đường đẹp, đến muộn và không theo thứ tự mong đợi, hoặc thậm chí các bản sao của gói tin sẽ đến. Hậu quả của khả năng trì hoãn và sao chép các gói tin của mạng đôi khi có thể là thảm họa và có thể yêu cầu sử dụng các giao thức đặc biệt để vận chuyển thông tin một cách chính xác.

Sự khác biệt cuối cùng giữa các lớp liên kết dữ liệu và lớp vận chuyển là ở mức độ chứ không phải kiểu. Bộ đệm và kiểm soát dòng chảy là cần thiết ở cả hai lớp, nhưng sự hiện diện trong lớp vận chuyển của một số lượng lớn các kết nối khác nhau với băng thông dao động khi các kết nối cạnh tranh với nhau có thể đòi hỏi một cách tiếp cận khác so với cách chúng ta sử dụng trong lớp liên kết dữ liệu. Một số giao thức được thảo luận trong Chương 3 phân bổ một số lượng cố định các bộ đệm cho mỗi dòng, để khi một khung đến, một bộ đệm luôn sẵn sàng. Trong

# 6.2.1 Đánh địa chỉ

Khi một tiến trình ứng dụng muốn thiết lập kết nối với một tiến trình ứng dụng từ xa, nó phải chỉ định tiến trình nào trên điểm cuối từ xa cần kết nối. Phương pháp thường được dùng là xác định địa chỉ vận chuyển mà các tiến trình có thể lắng nghe các yêu cầu kết nối. Trong Internet, các điểm cuối này được gọi là cổng. Chúng ta sẽ dùng thuật ngữ chung TSAP (Điểm truy cập dịch vụ vận chuyển) để chỉ một điểm cuối cụ thể trong lớp vận chuyển. Các điểm cuối tương tự trong lớp mạng (tức là địa chỉ lớp mạng) không

Hình 6-8 minh họa mối quan hệ giữa NSAP, TSAP và kết nối vận chuyển sử dụng chúng. Các quy trình ứng dụng, cả máy khách và máy chủ,

có thể tự gắn vào một TSAP cục bộ để thiết lập kết nối đến một TSAP từ xa. Những kết nối này chạy qua NSAP trên mỗi máy, như đã chỉ ra. Mục đích của việc có TSAP là trong một số mạng, mỗi máy tính có một NSAP duy nhất, vì vậy cần có một số cách để phân biệt nhiều điểm cuối vận chuyển có chung NSAP đó.

![](images/16e650cb9373a8df123071e279b1461de3951565248e158a61be7f01413a6f77.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
sơ đồ con Máy chủ 1
A["Quy trình đăng ký"] --> B["TSAP 1208"]
B --> C["Kết nối giao thông"]
C --> D["NSAP"]
kết thúc
sơ đồ con Máy chủ 2
E["Server 1"] --> F["TSAP 1522"]
G["Server 2"] --> H["TSAP1836"]
I["Lớp mạng"] --> J["NSAP"]
K["Lớp liên kết dữ liệu"] --> L["Lớp vật lý"]
kết thúc
A -.-> C
E -.-> G
F -.-> Tôi
H -.-> K
```
</details>

Hình 6-8. TSAP, NSAP và kết nối vận chuyển.

Một kịch bản khả thi cho kết nối vận chuyển như sau:

1. Một quy trình máy chủ thư điện tử tự gắn với TSAP 1522 trên máy chủ 2 để chờ cuộc gọi đến. Cách thức một quy trình gắn với TSAP nằm ngoài mô hình mạng và hoàn toàn phụ thuộc vào hệ điều hành cục bộ. Ví dụ, một cuộc gọi như LISTEN của chúng tôi có thể được sử dụng.
2. Một quy trình ứng dụng trên máy chủ 1 muốn gửi một email, vì vậy nó tự đính kèm TSAP 1208 và đưa ra yêu cầu kết nối. Yêu cầu này chỉ định TSAP 1208 trên máy chủ 1 là nguồn và TSAP 1522 trên máy chủ 2 là đích. Hành động này cuối cùng dẫn đến việc thiết lập kết nối vận chuyển giữa quy trình ứng dụng và máy chủ.
3. Quá trình ứng dụng sẽ gửi qua tin nhắn thư.
4. Người nhận thư trả lời rằng họ sẽ chuyển thư.
5. Kết nối vận chuyển được giải phóng.

Lưu ý rằng cũng có thể có các máy chủ khác trên máy chủ 2 được gắn vào các TSAP khác và đang chờ kết nối đến đến qua cùng một NSAP.

Bức tranh vẽ bên trên là tốt, trừ việc chúng ta đã bỏ qua một vấn đề nhỏ: làm thế nào người dùng xử lý trên máy chủ 1 biết rằng máy chủ thư được gắn vào TSAP 1522? Một khả năng là máy chủ thư đã tự gắn vào TSAP 1522 trong nhiều năm và dần dần tất cả người dùng mạng đã học được điều này. Trong mô hình này, dịch vụ có địa chỉ TSAP ổn định được liệt kê trong tập tin ở những nơi nổi tiếng. Ví dụ, tập tin /etc/services trên hệ thống UNIX liệt kê máy chủ nào được gắn vĩnh viễn vào cổng nào, bao gồm cả việc máy chủ thư được tìm thấy trên cổng TCP 25.

Mặc dù địa chỉ TSAP ổn định hoạt động cho một số lượng nhỏ các dịch vụ chính không bao giờ thay đổi (ví dụ: máy chủ Web), các quy trình người dùng nói chung, thường muốn nói chuyện với các quy trình người dùng khác không có địa chỉ TSAP được biết trước hoặc có thể tồn tại chỉ trong một thời gian ngắn.

Để xử lý tình trạng này, có thể dùng một lược đồ khác. Trong lược đồ này, tồn tại một tiến trình đặc biệt gọi là bộ ánh xạ cổng. Để tìm địa chỉ TSAP tương ứng với tên dịch vụ, như  BitTorrent , người dùng thiết lập kết nối đến bộ ánh xạ (bộ này lắng nghe một TSAP nổi tiếng).

Trong mô hình này, khi một dịch vụ mới được tạo, nó phải tự đăng ký với bộ chuyển đổi, đưa ra cả tên dịch vụ (thường là một chuỗi ASCII) và TSAP của nó. Bộ chuyển đổi ghi lại thông tin này trong cơ sở dữ liệu nội bộ của nó để khi có truy vấn sau, nó sẽ biết câu trả lời.

Chức năng của thiết bị này tương tự như chức năng của một nhân viên trợ giúp thư tín trong hệ thống điện thoại-nó cung cấp một bản đồ tên trên các con số. Cũng giống như trong hệ thống điện thoại, địa chỉ của một TSAP nổi tiếng được sử dụng bởi thiết bị này là rất phổ biến. Nếu bạn không biết số của nhân viên thông tin, bạn không thể gọi cho họ để tìm ra. Nếu bạn nghĩ rằng số điện thoại bạn gọi để tìm thông tin là hiển nhiên, hãy thử gọi ở nước ngoài.

Nhiều tiến trình máy phục vụ có thể tồn tại trên máy sẽ rất hiếm khi được dùng. Sẽ phí khi mỗi tiến trình hoạt động và lắng nghe địa chỉ TSAP ổn định cả ngày. Một sơ đồ thay thế được hiển thị trong Hình 6-9 dưới dạng đơn giản. Nó được biết như là giao thức kết nối đầu tiên. Thay vì mọi máy phục vụ có thể hiểu được lắng nghe tại một TSAP nổi tiếng, mỗi máy muốn cung cấp dịch vụ cho người dùng ở xa có một máy phục vụ tiến trình đặc biệt hoạt động như là ủy nhiệm cho máy phục vụ ít được dùng hơn. Máy phục vụ này được gọi là inetd trên hệ thống UNIX. Nó lắng nghe một tập hợp các cổng cùng lúc, chờ yêu cầu kết nối. Người dùng tiềm năng của dịch vụ bắt đầu bằng cách thực hiện yêu cầu CONNECT, xác định địa chỉ TSAP của dịch vụ họ muốn. Nếu không có máy phục vụ nào đợi họ, họ có kết nối đến máy phục vụ tiến trình, như trong Hình 6-9 (a).

![](images/b16c8f1acfca9ce90f17d98e55a7afc7e90611aa4fced10d78729b0f5fdf97a1.jpg)  
Hình 6-9. Cách một tiến trình người dùng trên máy chủ 1 thiết lập một kết nối với một máy chủ thư trên máy chủ 2 thông qua một máy chủ tiến trình.

Sau khi nhận được yêu cầu đến, trình phục vụ tiến trình xuất hiện trình phục vụ đã yêu cầu, cho phép nó kế thừa kết nối đã có với người dùng. Trình phục vụ mới thực hiện công việc đã yêu cầu, còn trình phục vụ tiến trình quay lại lắng nghe yêu cầu mới, như trong Hình 6-9 (b ). Phương pháp này chỉ áp dụng khi có thể tạo trình phục vụ theo yêu cầu.

# 6.2.2 Thiết lập kết nối

Thiết lập kết nối nghe có vẻ dễ dàng, nhưng thực ra lại khó khăn đến đáng ngạc nhiên. Thoạt nhìn, có vẻ như chỉ cần một đơn vị vận tải gửi đoạn yêu cầu kết nối đến đích và chờ đợi một câu trả lời kết nối được chấp nhận. Vấn đề xảy ra khi mạng có thể mất, trì hoãn, hỏng và trùng lặp gói tin. Hành vi này gây ra những biến chứng nghiêm trọng.

# Vấn đề: Gói bị trễ và trùng lặp

Hãy tưởng tượng một mạng bị tắc nghẽn đến nỗi các lời xác nhận hầu như không bao giờ trở lại đúng thời gian và mỗi gói tin được truyền lại hai hoặc ba lần hoặc nhiều hơn. Giả sử rằng mạng sử dụng sơ đồ dữ liệu bên trong và mỗi gói tin theo một lộ trình khác nhau. Một số gói tin có thể bị kẹt trong một tắc nghẽn giao thông bên trong

Mạng và mất một thời gian dài để đến. Có nghĩa là, họ có thể bị trì hoãn trong mạng và bật ra sau đó nhiều, khi người gửi nghĩ rằng họ đã bị mất.

Cơn ác mộng tồi tệ nhất có thể xảy ra như sau. Một người dùng thiết lập một kết nối với ngân hàng, gửi tin nhắn yêu cầu ngân hàng chuyển một lượng lớn tiền vào tài khoản của một người không đáng tin cậy. Không may là các gói tin quyết định đi theo con đường tuyệt đẹp đến điểm đến và đi khám phá một góc xa của mạng lưới. Người gửi sau đó đếm số lần và gửi lại tất cả. Lần này các gói tin đi theo con đường ngắn nhất và được gửi đi nhanh chóng, do đó người gửi giải phóng kết nối.

Thật không may, cuối cùng, lô gói tiền ban đầu cũng đã thoát ra khỏi nơi ẩn náu và đến đúng địa điểm, yêu cầu ngân hàng thiết lập một kết nối mới và chuyển tiền (một lần nữa ). Ngân hàng không có cách nào để biết được đây là những bản sao. Nó phải giả định rằng đây là giao dịch độc lập thứ hai và chuyển tiền một lần nữa.

Kịch bản này nghe có vẻ không chắc chắn, thậm chí không hợp lý, nhưng vấn đề là: các giao thức phải được thiết kế để đúng trong mọi trường hợp. Chỉ những trường hợp thông thường cần được thực hiện hiệu quả để đạt được hiệu suất mạng lưới tốt, nhưng giao thức phải có khả năng đối phó với các trường hợp không phổ biến mà không bị phá vỡ. Nếu không thể, chúng ta đã xây dựng một mạng lưới trong thời tiết tốt có thể thất bại mà không cần cảnh báo khi điều kiện trở nên khó khăn.

Trong phần còn lại của phần này, chúng ta sẽ nghiên cứu vấn đề các bản sao bị trì hoãn, nhấn mạnh vào các thuật toán nhằm thiết lập các kết nối một cách đáng tin cậy, để những cơn ác mộng như trên không thể xảy ra. Điểm mấu chốt của vấn đề là các bản sao bị trì hoãn được cho là các gói tin mới. Chúng ta không thể ngăn chặn các gói tin bị sao chép và trì hoãn. Nhưng nếu và khi điều này xảy ra, các gói tin phải bị loại bỏ dưới dạng bản sao và không được xử lý như gói tin mới.

Vấn đề có thể được giải quyết theo nhiều cách khác nhau nhưng không cách nào có thể làm chúng ta hài lòng. Cách thứ nhất là sử dụng địa chỉ vận chuyển bỏ đi. Với cách này, mỗi khi cần một địa chỉ vận chuyển, một địa chỉ mới sẽ được tạo ra. Khi một kết nối được tạo ra, địa chỉ đó sẽ bị loại bỏ và không bao giờ được sử dụng lại. Những gói tin bị sao chép chậm trễ sẽ không bao giờ tìm được đường đến một quá trình vận chuyển và không gây ra thiệt hại nào. Tuy nhiên, cách tiếp cận này khiến việc kết nối với một quá trình ngay từ đầu trở nên khó khăn hơn.

Một tùy chọn khác là cung cấp mỗi kết nối một định danh duy nhất (tức là một số thứ tự tăng dần cho mỗi kết nối đã thiết lập) được chọn bởi bên khởi tạo và đặt vào mỗi đoạn, bao gồm đoạn yêu cầu kết nối. Sau mỗi kết nối được phát hành, mỗi thực thể vận chuyển có thể cập nhật bảng liệt kê các kết nối đã cũ như là cặp (thực thể vận chuyển, định danh kết nối ). Khi nào có yêu cầu kết nối, có thể kiểm tra nó trong bảng để xem nó có thuộc về kết nối đã phát hành trước đó không.

Tiếc thay, sơ đồ này có một lỗ hổng cơ bản: nó yêu cầu mỗi thực thể vận chuyển duy trì một lượng thông tin lịch sử nhất định vô thời hạn. Lịch sử này phải tồn tại ở cả máy nguồn lẫn máy đích. Nếu không, nếu một máy nào đó không thể truy cập được, nó sẽ không thể truy cập được.

máy bị hỏng và mất bộ nhớ, nó sẽ không còn biết định danh kết nối nào đã được sử dụng bởi các đồng nghiệp của nó.

Thay vào đó, chúng ta cần một chiến thuật khác để đơn giản hóa vấn đề. Thay vì cho phép các gói tin tồn tại mãi mãi trong mạng lưới, chúng ta nghĩ ra một cơ chế để tiêu diệt các gói tin đã cũ vẫn còn đang mắc kẹt. Với sự hạn chế này, vấn đề trở nên dễ kiểm soát hơn.

Tuổi thọ gói tin có thể được giới hạn ở mức tối đa đã biết bằng cách sử dụng một (hoặc nhiều) kỹ thuật sau:

1. Thiết kế mạng bị hạn chế   
2. Đặt một bộ đếm bước nhảy trong mỗi gói.   
3. Đánh dấu thời gian cho từng gói.

Kỹ thuật thứ nhất bao gồm bất cứ phương pháp nào ngăn chặn gói tin lặp lại, kết hợp với một số cách trễ biên bao gồm tắc nghẽn trên đường dẫn dài nhất có thể (hiện thời đã biết ). Rất khó, vì mạng nội bộ có thể nằm trong phạm vi từ một thành phố đơn lẻ đến quốc tế. Phương pháp thứ hai bao gồm số đếm hop được khởi tạo thành một giá trị thích hợp nào đó, và giảm dần mỗi lần gói tin được chuyển tiếp. Giao thức mạng chỉ đơn giản loại bỏ bất cứ gói tin nào có bộ đếm hop bằng không. Phương pháp thứ ba yêu cầu mỗi gói tin phải chịu thời gian nó được tạo, với bộ định tuyến đồng ý loại bỏ bất cứ gói tin nào cũ hơn thời gian đã đồng ý. Phương pháp thứ hai này yêu cầu đồng bộ đồng hồ bộ định tuyến, mà bản thân nó là một việc không tầm thường, và trong thực tế, bộ đếm hop là một xấp xỉ đủ gần với tuổi.

Trong thực tế, chúng ta sẽ cần phải đảm bảo không chỉ gói tin đã chết, mà còn mọi sự xác nhận nó cũng đã chết, vì thế bây giờ chúng ta sẽ đưa ra một chu kỳ T, là một bội số nhỏ của tuổi thọ gói tin tối đa thật sự. Tuổi thọ gói tin tối đa là một hằng số bảo thủ cho mạng; đối với Mạng, nó được tùy ý lấy là 120 giây. Bội số này phụ thuộc vào giao thức, và chỉ có tác dụng làm cho T dài hơn. Nếu chúng ta đợi một thời gian T giây sau khi gói tin được gửi đi, chúng ta có thể chắc chắn rằng mọi dấu vết của nó đã biến mất, và rằng nó cũng như các xác nhận của nó sẽ không đột ngột xuất hiện để làm phức tạp vấn đề.

Với giới hạn thời gian sống gói tin, có thể nghĩ ra một cách thực tế và dễ dàng để loại bỏ các đoạn lặp bị trễ. Phương pháp được mô tả dưới đây là do Tomlinson (1975), được Sunshine và Dalal (1978) hoàn thiện. Các biến thể của nó được sử dụng rộng rãi trong thực tế, bao gồm cả trong TCP.

Trọng tâm của phương pháp này là để nguồn gắn nhãn phân đoạn với số thứ tự sẽ không được dùng lại trong vòng T giây. Khoảng thời gian, T, và tốc độ gói tin trên giây quyết định kích cỡ của số thứ tự. Bằng cách này, chỉ một gói tin có số thứ tự đã cho có thể tồn tại tại một thời điểm nào đó. Bản sao của gói tin này vẫn còn có thể xảy ra, và chúng phải bị đích loại bỏ.

Tuy nhiên, không còn trường hợp một bản sao bị trì hoãn của một gói cũ có thể đánh bại một gói mới có cùng số thứ tự và được chấp nhận bởi đích đến thay thế.

Để tránh vấn đề một cỗ máy mất toàn bộ bộ nhớ về vị trí của nó sau một vụ tai nạn, một khả năng là yêu cầu các thực thể vận chuyển phải tạm dừng trong T giây sau khi phục hồi. Thời gian tạm dừng sẽ cho phép tất cả các đoạn cũ chết đi, vì vậy người gửi có thể bắt đầu lại với bất kỳ số thứ tự nào. Tuy nhiên, trong một mạng internet phức tạp, T có thể lớn, nên chiến lược này không hấp dẫn.

Thay vào đó, Tomlinson đề xuất trang bị cho mỗi máy chủ một đồng hồ thời gian trong ngày. Các đồng hồ ở các máy chủ khác nhau không cần phải được đồng bộ hóa. Mỗi đồng hồ được giả định là có dạng một bộ đếm nhị phân tự tăng dần trong các khoảng thời gian đồng nhất. Hơn nữa, số bit trong bộ đếm phải bằng hoặc vượt quá số bit trong các số thứ tự. Cuối cùng, và quan trọng nhất, đồng hồ được giả định sẽ tiếp tục chạy ngay cả khi máy chủ đi xuống.

Khi một kết nối được thiết lập, các k-bit thứ tự thấp của đồng hồ được dùng làm số thứ tự khởi tạo k-bit. Như vậy, không giống như các giao thức Chap. 3 của chúng ta, mỗi kết nối bắt đầu đánh số các đoạn của nó bằng một số thứ tự khởi tạo khác nhau. Không gian chuỗi phải lớn đến nỗi khi các số thứ tự thời gian quấn quanh, các đoạn cũ có cùng số thứ tự đã biến mất từ lâu. Mối quan hệ tuyến tính này giữa thời gian và các số thứ tự khởi tạo được hiển thị trong Hình 6-10 (a )

Khi cả hai thực thể vận chuyển đã đồng ý về số thứ tự ban đầu, bất kỳ giao thức cửa sổ trượt nào cũng có thể được dùng để điều khiển luồng dữ liệu. Giao thức cửa sổ này sẽ tìm và loại bỏ chính xác các bản sao của gói tin sau khi chúng đã được chấp nhận. Trong thực tế, đường cong số thứ tự ban đầu (được hiển thị bởi đường nặng) không phải tuyến tính, mà là một cầu thang, vì đồng hồ tiến lên theo các bước rời rạc. Để đơn giản, chúng ta sẽ bỏ qua chi tiết này.

Để giữ cho số thứ tự gói tin không bị vùng cấm, chúng ta cần phải cẩn thận theo hai khía cạnh. Chúng ta có thể gặp rắc rối theo hai cách khác nhau. Nếu một máy chủ gửi quá nhiều dữ liệu quá nhanh trên một kết nối mới mở, số thứ tự thực tế và đường cong thời gian có thể tăng mạnh hơn số thứ tự ban đầu và đường cong thời gian, khiến số thứ tự đi vào vùng cấm. Để ngăn cản điều này xảy ra, tốc độ dữ liệu tối đa trên bất kỳ kết nối nào là một đoạn trên mỗi nhịp đồng hồ. Điều này cũng có nghĩa là thực thể vận chuyển phải đợi đến khi đồng hồ kêu tích tắc rồi mới mở một kết nối mới sau khi khởi động lại sự cố, để tránh cùng một số được dùng hai lần. Cả hai điểm này đều ủng hộ một nhịp ngắn (1).

/$\mu$
/
Tuy nhiên, đồng hồ không thể đánh dấu quá nhanh so với số thứ tự. Vì vậy, nếu bạn muốn biết số thứ tự của dãy số, hãy nhấn phím  Enter.

![](images/0ce0e079c1e0ad7f7dea62095c957fc91ee2393f3c51d4a545a5ee4c918ec16a.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian | Số thứ tự |
| ---- | ---------------- |
| 60 | 70 |
</details>

(a)

![](images/f13a7dab138f9ca4bdb10b3500a0ee676cab6085a51a1a3a666b1364a46759c9.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian | Số thứ tự |
| ---- | ---------------- |
| 0 | 0 |
| T | 1 |
</details>

(b)   
Hình 6-10. (a) Các đoạn không thể đi vào vùng cấm. (b) Vấn đề đồng bộ lại.

tốc độ xung nhịp của

/$C$
/
và một không gian số thứ tự có kích thước

/$S$
/
, chúng ta phải có

/$S / C > T$
/
để dãy số không thể quấn quanh quá nhanh.

Việc gửi dữ liệu quá nhanh không phải là cách duy nhất để đi vào vùng cấm từ bên dưới không phải là cách duy nhất để gặp rắc rối. Từ Hình 6-10 (b), chúng ta thấy rằng ở bất kỳ tốc độ dữ liệu nào nhỏ hơn tốc độ đồng hồ, đường cong của các dãy số thực tế được sử dụng so với thời gian cuối cùng sẽ đi vào vùng cấm từ bên trái khi các dãy số quấn quanh. Độ dốc của các dãy số thực tế càng lớn, sự kiện này sẽ bị trì hoãn càng lâu. Tránh tình trạng này sẽ hạn chế tốc độ tiến của các

Phương pháp dựa vào đồng hồ giải quyết vấn đề không thể phân biệt đoạn trùng lặp bị trễ với đoạn mới. Tuy nhiên, có một trở ngại thực tế khi dùng nó để thiết lập kết nối. Vì chúng ta thường không nhớ số thứ tự qua các kết nối tại đích đến, chúng ta vẫn không có cách nào biết liệu đoạn KIẾN NGHỊ có chứa số thứ tự ban đầu có phải là trùng lặp của kết nối gần đây hay không. Trở ngại này không tồn tại trong khi kết nối vì giao thức cửa sổ trượt không nhớ số thứ tự hiện tại.

# Giải pháp: Bắt tay ba chiều

Để giải quyết vấn đề cụ thể này, Tomlinson (1975) đã giới thiệu bắt tay ba chiều. Giao thức thiết lập này liên quan đến việc kiểm tra ngang hàng với giao thức khác xem yêu cầu kết nối có thực sự hiện hành hay không. Thủ tục thiết lập bình thường khi máy chủ 1 khởi tạo được hiển thị trong Hình 6-11 (a ). Máy chủ 1 chọn một dãy số, x, và gửi đoạn yêu cầu kết nối có chứa nó cho máy chủ 2. Máy chủ 2 trả lời với đoạn ACK thừa nhận x và công bố dãy đầu tiên

cuối cùng, máy chủ 1 thừa nhận sự lựa chọn của máy chủ 2 về số dãy đầu tiên trong phân đoạn dữ liệu đầu tiên mà nó gửi.

![](images/db0c2625536ce8fee6156bbe4ba008603ffa4f824c8023859bc1956d6a9f9311.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] --|CR (seq = x)| B["Máy chủ 2"]
B -->|ACK (seq = y, ACK = x)| A
A -->|DỮ LIỆU (seq = x, ACK = y)| B
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#bbf,đột quỵ:#333
```
</details>

(a)

![](images/50113001ad0ec8af22f8a6fed7f4e1f9db0868766ec9519cfa2379d26ed80356.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] --|CR (seq = x)| B["Máy chủ 2"]
B -->|ACK (seq = y, ACK = x)| A
A -->|TỪ CHỐI (ACK = y)| B
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#bbf,đột quỵ:#333
```
</details>

(b)

![](images/6ce52900b3de2bd13f2ee2ec9d9b1b0628ef27af2775203a2257009eb8f95324.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] --|CR (seq = x)| B["Máy chủ 2"]
B -->|ACK (seq = y, ACK = x)| A
A -->|ACK (seq = y, ACK = z)| B
B -->|DỮ LIỆU (seq = x, ACK = z)| A
A -->|Bản sao cũ| B
B -->|Bản sao cũ| A
A -->|TỪ CHỐI (ACK = y)| B
B -->|TỪ CHỐI (ACK = y)| A
A -->|Thời gian| A
```
</details>

(c)   
Hình 6-11. Ba kịch bản giao thức để thiết lập kết nối bằng cách sử dụng một cái bắt tay ba chiều. CR biểu thị YÊU CẦU KẾT NỐI. (a) Thao tác bình thường. (b) YÊU CẦU KẾT NỐI cũ trùng lặp không rõ xuất hiện từ đâu. (c) YÊU CẦU KẾT NỐI trùng lặp và ACK trùng lặp.

Bây giờ hãy xem cách bắt tay ba chiều hoạt động khi có các đoạn điều khiển trùng lặp bị trễ. Trong Hình 6-11 (b ), đoạn đầu tiên là một đoạn KÝ-TỰ trùng lặp bị trễ từ một kết nối cũ. Đoạn này đến được máy chủ 2 mà không cần máy chủ 1 biết. Máy chủ 2 phản ứng với đoạn này bằng cách gửi cho máy chủ 1 một đoạn ACK, thực ra yêu cầu xác minh rằng máy chủ 1 thật sự đang cố thiết lập một kết nối mới. Khi máy chủ 1 từ chối nỗ lực thiết lập kết nối của máy chủ

Trường hợp xấu nhất là khi cả một YÊU CẦU KẾT NỐI bị trễ và một ACK đang trôi nổi trong mạng con. Trường hợp này được hiển thị trong Hình 6-11 (c ). Như trong ví dụ trước, máy 2 nhận một YÊU CẦU KẾT NỐI bị trễ và trả lời nó. Ở điểm này, điều quan trọng là nhận ra rằng máy 2 đã đề nghị dùng y làm số thứ tự ban đầu để máy 2 lưu lượng 1, biết rõ rằng không đoạn nào chứa số thứ tự y hay lời xác nhận với y vẫn còn tồn tại. Khi đoạn bị trễ thứ hai cuối cùng đến máy 2, việc z đã được nhận ra thay vì y nói với máy 2 rằng đoạn này cũng là một bản sao cũ. Điều quan trọng cần nhận ra ở đây là không có sự kết hợp của các đoạn cũ có thể làm cho giao thức bị hỏng và có một kết nối được thiết lập một cách tình cờ khi không ai muốn nó.

TCP luôn luôn dùng cái bắt tay ba chiều này để thiết lập kết nối. Trong một kết nối, một dấu thời gian được dùng để mở rộng số thứ tự 32-bit để nó không quấn trong vòng đời gói tin tối đa, ngay cả đối với các kết nối gigabit trên giây. Cơ chế này là một sửa chữa TCP cần thiết vì nó được dùng trên các liên kết ngày càng nhanh hơn. Nó được mô tả trong RFC 1323 và được gọi là PAWS (Bảo vệ chống lại các số thứ tự quấn ). Qua các kết nối, để có các số thứ tự ban đầu và trước khi PAWS có thể hoạt động, TCP ban đầu sử dụng sơ đồ dựa trên đồng hồ vừa được mô tả. Tuy nhiên, điều này hóa ra có một lỗ hổng bảo mật. Đồng hồ làm cho kẻ tấn công dễ dàng dự đoán số thứ tự ban đầu tiếp theo và gửi các gói tin đánh lừa bắt tay ba chiều và thiết lập một kết nối giả. Để đóng lỗ hổng này, các số thứ tự ban đầu giả ngẫu nhiên được dùng cho các kết nối trong thực tế. Tuy nhiên, điều quan trọng là các số thứ tự ban đầu không lặp lại trong một khoảng thời gian mặc dù chúng có vẻ ngẫu nhiên đối với người quan sát. Nếu không, các bản sao bị trì hoãn có thể gây thiệt hại nghiêm trọng.

# 6.2.3 Phát hành kết nối

Giải phóng một kết nối dễ dàng hơn thiết lập một kết nối. Tuy nhiên, có nhiều cạm bẫy hơn chúng ta nghĩ. Như đã đề cập ở trên, có hai kiểu kết thúc kết nối: giải phóng bất đối xứng và giải phóng đối xứng. Giải phóng bất đối xứng là cách hệ thống điện thoại hoạt động: khi một bên cúp máy, kết nối bị ngắt. Giải phóng đối xứng coi kết nối là hai kết nối đơn hướng riêng biệt và yêu cầu giải phóng từng kết nối riêng biệt.

Phát hành bất đối xứng là đột ngột và có thể dẫn đến mất dữ liệu. Hãy xem kịch bản của Hình 6-12. Sau khi kết nối được thiết lập, máy chủ 1 gửi một đoạn đến đúng máy chủ 2. Sau đó máy chủ 1 gửi một đoạn khác. Thật không may, máy chủ 2 phát ra một DISCONNECT trước khi đoạn thứ hai đến. Kết quả là kết nối được phát hành và dữ liệu bị mất.

Rõ ràng, cần có một giao thức phát hành tinh vi hơn để tránh mất dữ liệu. Một cách là dùng phát hành đối xứng, trong đó mỗi hướng được phát hành độc lập với hướng kia. Ở đây, máy chủ có thể tiếp tục nhận dữ liệu ngay cả sau khi nó đã gửi đoạn DISCONNECT.

![](images/eec6e63a5bf5f0e73ced6fc54c153a15a6711fb08764b088eeb59250dfc04f0f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] --|CR| B["Máy chủ 2"]
B -->|ACK| A
A -->|DỮ LIỆU| B
B -->|DỮ LIỆU| A
A -->|DR| B
B -->|Không có dữ liệu được gửi sau một yêu cầu ngắt kết nối| A
```
</details>

Hình 6-12. Ngắt kết nối đột ngột kèm theo mất dữ liệu.

Giải phóng đối xứng thực hiện công việc khi mỗi tiến trình có một lượng dữ liệu cố định để gửi đi và biết rõ khi nào nó gửi đi. Trong các tình huống khác, việc xác định rằng tất cả công việc đã được thực hiện và kết nối nên bị chấm dứt là không rõ ràng. Người ta có thể hình dung một giao thức trong đó host 1 nói "Tôi đã xong. Bạn cũng xong chưa?" Nếu host 2 trả lời: "Tôi cũng xong rồi. Tạm biệt, kết nối có thể được giải phóng an toàn."

Không may là phương pháp này không phải lúc nào cũng hiệu quả. Có một vấn đề nổi tiếng minh họa cho vấn đề này. Nó được gọi là vấn đề hai quân. Hãy tưởng tượng một đội quân trắng đóng trại trong một thung lũng, như trong Hình 6-13. Trên cả hai sườn đồi xung quanh là các đội quân xanh. Đội quân trắng lớn hơn một trong hai đội quân xanh, nhưng cùng nhau, các đội quân xanh lớn hơn đội quân trắng. Nếu một trong hai đội quân xanh tấn công chính nó, nó sẽ bị đánh bại, nhưng nếu hai đội quân xanh tấn công cùng một lúc, họ sẽ chiến thắng.

Quân đội xanh muốn đồng bộ hoá các cuộc tấn công của họ. Tuy nhiên, phương tiện liên lạc duy nhất của họ là gửi các sứ giả đi bộ xuống thung lũng, nơi họ có thể bị bắt và tin nhắn bị mất (nghĩa là họ phải sử dụng một kênh liên lạc không đáng tin cậy).

Giả sử chỉ huy của đội xanh số 1 gửi một thông điệp: "Tôi đề xuất chúng ta sẽ tấn công vào bình minh ngày 29 tháng 3. Thế nào?" Giờ giả sử thông điệp đến, chỉ huy của đội xanh số 2 đồng ý, và câu trả lời của anh ta được trả về an toàn cho đội xanh số 1. Liệu cuộc tấn công có xảy ra không? Có lẽ là không, bởi vì chỉ huy số 2 không biết liệu câu trả lời của anh ta có được thông qua hay không. Nếu không, đội xanh số 1 sẽ không tấn công, vì vậy sẽ thật ngu

Bây giờ chúng ta hãy cải thiện giao thức bằng cách làm cho nó một cái bắt tay ba chiều. Người khởi xướng đề xuất ban đầu phải thừa nhận phản hồi. Giả sử không có tin nhắn nào bị mất, đội xanh # 2 sẽ nhận được sự thừa nhận, nhưng chỉ huy của

6.2

ELEMEN GIAO THỨC VẬN CHUYỂN

![](images/be51a3e2721a8909acebc931c75c12cf88ce9ac16ffb22165ec6960912d2727c.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Xanh
Quân đội
B
</details>

![](images/8eb8dcc3627df37e8969e4f5009e127738c206a710d0de558805dec779e40c3c.jpg)

<chi tiết>
<summary>text_image</summary>

W
Quân đội
</details>

6-13. Vấn đề hai quân đội

Đội Xanh số 1 sẽ do dự, anh ta không biết mình đã nhận được thông báo, và nếu không biết đội Xanh số 1 sẽ không tấn công.

Trên thực tế, có thể chứng minh rằng một giao thức tồn tại và có hiệu quả. Đó là một giao thức đã tồn tại. Hoặc là lần cuối cùng của giao thức là cần thiết, nhưng không phải vậy. Nếu không, chúng ta có thể loại bỏ nó (và bất kỳ thông điệp không cần thiết nào) để chúng được để lại một giao thức trong đó mọi thông điệp đều cần thiết. Điều gì sẽ xảy ra nếu thông điệp cuối cùng không được truyền đi? Chúng ta chỉ muốn nó là cần thiết, vì vậy nếu nó không cần thiết, cuộc tấn công sẽ không diễn ra. Vì câu thông điệp cuối cùng không bao giờ chắc chắn về sự xuất hiện của nó, nên anh ta sẽ không mạo hiểm tấn công. Khi có một đội quân xanh khác biết, nó cũng sẽ không tấn công.

Để thấy sự liên quan của việc hai quân đội ủng hộ và giải phóng các kết nối, hơn là các vấn đề quân sự, chỉ cần thay thế "disconni-ter" hoặc "tấn công." Nếu không bên nào sẵn sàng ngắt kết nối cho đến khi tin rằng bên khác đã chuẩn bị, cũng ngắt kết nối, sự ngắt kết nối sẽ không bao giờ xảy ra.

Trên thực tế, chúng ta có thể tránh được tình huống khó xử này bằng cách buộc người sử dụng phải đồng ý và đẩy vấn đề lên phía người sử dụng vận tải, hãy để chúng ta tự quyết định khi nào thì giải quyết xong. Đây là một vấn đề dễ giải quyết hơn trên hình 6-14 minh họa bốn kịch bản phát hành bằng cách sử dụng một cái bắt tay ba chiều. Giao thức này không phải là không thể sai lầm, nó thường là thích hợp.

Trong Hình 6-14 (a), chúng ta thấy trường hợp thông thường, trong đó một trong các chữ cái gửi đoạn DR (ĐỀ NGHỊ KẾT NỐI) để khởi chạy kết nối đến một hộp thư. Khi nó đến, người nhận gửi lại đoạn DR và bắt đầu một thời gian đến hộp thư mà DR của nó bị mất. Khi DR này đến, người gửi ban đầu gửi lại đoạn cuối và giải phóng kết nối. Cuối cùng, khi đoạn ACK đến, trình điều khiển cũng giải phóng kết nối. Giải phóng kết nối có

gỡ bỏ thông tin về kết nối ra bảng kết nối đang mở, và bằng cách nào đó gửi tín hiệu cho chủ sở hữu kết nối (người dùng vận chuyển ). Hành động này khác với người dùng vận chuyển phát hành nguyên thuỷ DISCONNECT.

![](images/a98b55e0e04692352bc68ce5d423d506de910530a28f3e5d93d7235f96da2657.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A ["Host 1\nSend DR + start timer"] -->|DR| B ["Host 2\nSend DR + start timer"]
C["Giải phóng kết nối"] -->|DR| B
D["Gửi ACK"] -->|ACK| B
```
</details>

(a)

![](images/d779e561530e7743f42ba1382263e7099e088753a054452ccaeccdcdd763995f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Host 1"] -->|DR| B["Máy chủ 2"]
C["Gửi DR + bộ đếm thời gian bắt đầu"] -->|DR| B
D["Giải phóng kết nối"] -->|DR| B
E["Gửi ACK"] -->|ACK| F["Mất tích"]
B --> G["Gửi DR + bộ đếm thời gian bắt đầu"]
G --> H["(Timeout) giải phóng kết nối"]
```
</details>

(b)

![](images/55b9b33296112516985e7129f87c0a2415cfc2c785d43e8a07735298e80c13fb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
sơ đồ con Máy chủ 1
A ["Gửi DR + bộ đếm thời gian khởi động"] -->|DR| B ["Gửi DR & bộ đếm thời gian khởi động"]
C ["(Timeout) send DR + start timer"] -->|DR| D ["Send DR & start timer"]
E["Giải phóng kết nối"] -->|DR| F["Giải phóng kết nối"]
G["Gửi ACK"] -->|ACK| H["Gửi ACK"]
kết thúc
sơ đồ con Máy chủ 2
I ["Gửi DR & bộ đếm thời gian khởi động"] -->|DR|J ["Gửi DR & bộ đếm thời gian khởi động"]
K ["Gửi DR & bộ đếm thời gian khởi động"] -->|DR| L ["Gửi DR & bộ đếm thời gian khởi động"]
M["Giải phóng kết nối"] -->|DR| N["Giải phóng kết nối"]
O["Gửi ACK"] -->|ACK| P["Gửi ACK"]
kết thúc
```
</details>

(c)

![](images/cfb7a7c2172ce69cd7bc0584272ab490a5384e3cc5a3ae1a3bdee5175af72555.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
sơ đồ con Máy chủ 1
A ["Gửi DR + bộ đếm thời gian khởi động"] - - > B ["(Timeout) gửi DR + bộ đếm thời gian khởi động"]
B --> C["(N Timeouts) giải phóng kết nối"]
D["DR"] --> E["Gửi DR & bắt đầu hẹn giờ"]
E --> F["(Hết thời gian chờ) giải phóng kết nối"]
kết thúc
sơ đồ con Máy chủ 2
G["Lost"] --> H["Gửi DR & bắt đầu hẹn giờ"]
H --> I["(Timeout) giải phóng kết nối"]
J["Lost"] --> K["Gửi DR & bắt đầu hẹn giờ"]
K --> L["(Hết thời gian chờ) giải phóng kết nối"]
kết thúc
```
</details>

(d)   
Hình 6-14. Bốn kịch bản giao thức để phát hành kết nối. (a) Trường hợp bình thường của bắt tay ba chiều. (b) Mất ACK cuối cùng. (c) Mất phản hồi. (d) Mất phản hồi và các DR tiếp theo.

Nếu đoạn ACK cuối cùng bị mất, như trong Hình 6-14 (b), tình trạng này được lưu bằng bộ đếm thời gian. Khi bộ đếm thời gian hết hạn, kết nối vẫn được giải phóng.

Bây giờ hãy xem xét trường hợp DR thứ hai bị mất. Người dùng bắt đầu ngắt kết nối sẽ không nhận được phản hồi mong đợi, sẽ hết thời gian và sẽ bắt đầu lại từ đầu. Trong Hình 6-14 (c), chúng ta sẽ thấy cách thức hoạt động này, giả sử rằng lần thứ hai không có phân đoạn nào bị mất và tất cả các phân đoạn được phân phối chính xác và đúng thời gian.

Kịch bản cuối cùng của chúng ta, Fig. 6-14 (d), giống như Fig. 6-14 (c) ngoại trừ việc bây giờ chúng ta giả định tất cả các nỗ lực lặp đi lặp lại để truyền lại DR cũng thất bại do các đoạn bị mất. Sau N lần thử lại, người gửi chỉ từ bỏ và giải phóng kết nối. Trong khi đó, người nhận hết thời gian và cũng thoát ra.

Mặc dù giao thức này thường đủ, nhưng về lý thuyết nó có thể thất bại nếu truyền lại DR và N đầu tiên bị mất. Người gửi sẽ từ bỏ và nhả kết nối, trong khi phía bên kia không biết gì về những nỗ lực ngắt kết nối và vẫn còn hoạt động. Tình trạng này dẫn đến kết nối nửa mở. Không thể chấp nhận được.

Chúng ta có thể tránh được vấn đề này bằng cách không cho phép người gửi bỏ cuộc sau N lần thử lại và buộc họ phải tiếp tục mãi mãi cho đến khi nhận được phản hồi. Tuy nhiên, nếu phía bên kia được phép tạm dừng, người gửi sẽ tiếp tục mãi mãi, bởi vì sẽ không có phản hồi nào forthcoming. Nếu chúng ta không cho phép phía nhận tạm dừng, giao thức sẽ được treo trong Hình 6-14 (d).

Một cách để tắt kết nối nửa mở là có một quy tắc nói rằng nếu không có đoạn nào đến trong một số giây nhất định, kết nối sẽ tự động ngắt. Bằng cách đó, nếu một bên ngắt kết nối, bên kia sẽ phát hiện sự thiếu hoạt động và cũng ngắt kết nối. Quy tắc này cũng xử lý trường hợp kết nối bị hỏng (vì mạng không còn có thể cung cấp gói tin giữa các máy chủ) mà không có kết thúc ngắt kết nối trước.

Tất nhiên, nếu đưa ra quy tắc này, mỗi thực thể vận chuyển cần thiết có bộ đếm thời gian, nó sẽ dừng lại và sau đó khởi động lại mỗi khi một đoạn được gửi đi. Nếu bộ đếm thời gian này hết hạn, một đoạn giả được gửi đi, chỉ để giữ cho phía bên kia không ngắt kết nối. Mặt khác, nếu sử dụng quy tắc ngắt tự động và quá nhiều đoạn giả trong một hàng bị mất trên kết nối không hoạt động, trước tiên là một bên, sau đó bên kia sẽ tự động ngắt kết nối.

Chúng ta sẽ không nói thêm về điểm này nữa, nhưng bây giờ chúng ta đã thấy rõ ràng rằng việc giải phóng một kết nối mà không làm mất dữ liệu không hề đơn giản như lúc đầu. Bài học ở đây là người sử dụng phương tiện vận tải phải quyết định khi nào nên ngắt kết nối-vấn đề này không thể giải quyết một cách dễ dàng bởi chính các đơn vị vận tải. Để thấy được tầm quan trọng của ứng dụng này, hãy xem xét trường hợp TCP thường đóng đối xứng (mỗi bên đóng một nửa kết nối của mình bằng gói FIN khi gửi dữ liệu), nhiều máy chủ Web gửi cho khách hàng gói RST khiến cho kết nối bị đóng đột ngột, giống như đóng bất đối xứng. Điều này chỉ có hiệu quả bởi vì máy chủ Web biết rõ mô hình trao đổi dữ liệu. Đầu tiên, nó nhận được yêu cầu từ khách hàng, đó là toàn bộ dữ liệu mà khách hàng sẽ gửi, và sau đó nó gửi phản hồi cho khách hàng.

Khi máy phục vụ Mạng đã trả lời xong, mọi dữ liệu đã được gửi theo một trong hai hướng. Máy phục vụ có thể gửi cảnh báo cho khách hàng và đột ngột đóng kết nối. Nếu khách hàng nhận cảnh báo này, nó sẽ thả trạng thái kết nối ở đó. Nếu khách hàng không nhận cảnh báo, nó cuối cùng sẽ nhận ra máy phục vụ không còn nói chuyện với nó nữa và thả trạng thái kết nối. Dữ liệu đã được chuyển thành công trong cả hai trường hợp.

# 6.2.4 Kiểm soát lỗi và kiểm soát luồng

Sau khi đã kiểm tra chi tiết việc thiết lập và giải phóng kết nối, giờ chúng ta hãy xem xét cách quản lý kết nối trong khi sử dụng. Vấn đề chính là kiểm soát lỗi và kiểm soát dòng chảy. Kiểm soát lỗi là đảm bảo dữ liệu được truyền đi với độ tin cậy mong muốn, thường là tất cả dữ liệu được truyền đi mà không có lỗi nào. Kiểm soát dòng chảy là giữ cho máy phát nhanh không chạy quá máy thu chậm.

Cả hai vấn đề này đều đã xuất hiện trước đây, khi chúng ta nghiên cứu lớp liên kết dữ liệu. Các giải pháp được sử dụng ở lớp vận chuyển là các cơ chế tương tự như chúng ta đã nghiên cứu trong Chương 3. Tóm tắt rất ngắn gọn: '

1. Một khung chứa một mã phát hiện lỗi (ví dụ: CRC hoặc checksum) được sử dụng để kiểm tra xem thông tin đã được nhận đúng hay chưa.
2. Một frame mang một dãy số để nhận dạng chính nó và được người gửi truyền lại cho đến khi nhận được thông báo đã nhận thành công từ người nhận. Thông báo này được gọi là ARQ (Automatic Repeat reQuest-Thư lặp lại tự động).
3. Có một số khung tối đa mà người gửi sẽ cho phép xuất hiện bất cứ lúc nào, tạm dừng nếu người nhận không nhận được các khung đủ nhanh. Nếu số tối đa này là một gói tin, giao thức được gọi là stop-and-wait (dừng và đợi ). Cửa sổ lớn hơn cho phép xử lý đường ống và cải tiến hiệu suất trên các liên kết dài, nhanh.
4. Giao thức cửa sổ trượt kết hợp các tính năng này và cũng được sử dụng để hỗ trợ truyền dữ liệu hai chiều.

Cho rằng các cơ chế này được sử dụng trên các khung ở lớp liên kết, thì tự nhiên ta tự hỏi tại sao chúng cũng được sử dụng trên các đoạn ở lớp vận chuyển. Tuy nhiên, có rất ít sự trùng lặp giữa các lớp liên kết và vận chuyển trong thực tế. Mặc dù cùng một cơ chế được sử dụng, nhưng có sự khác biệt về chức năng và mức độ.

Để tìm sự khác nhau trong chức năng, xem xét phát hiện lỗi. Tổng kiểm tra lớp liên kết bảo vệ một khung trong khi nó đi qua một liên kết đơn lẻ. Tổng kiểm tra lớp vận chuyển bảo vệ một đoạn trong khi nó đi qua toàn bộ đường dẫn mạng. Nó là kiểm tra đầu-cuối, không giống như kiểm tra mọi liên kết. Saltzer et al. (1984) mô tả một tình huống trong đó gói tin bị hỏng bên trong bộ định tuyến. Tổng kiểm tra lớp liên kết bảo vệ gói tin chỉ khi chúng đi qua một liên kết, không phải khi chúng ở bên trong bộ định tuyến. Do đó, gói tin được gửi không chính xác mặc dù chúng đúng theo kiểm tra mọi liên kết.

Điều này và các ví dụ khác đã khiến Saltzer và cộng sự nói rõ cái được gọi là đối số từ đầu đến cuối. Theo lập luận này, kiểm tra lớp vận chuyển chạy từ đầu đến cuối là điều cần thiết cho tính chính xác, và kiểm tra lớp liên kết là không cần thiết

nhưng vẫn có giá trị để cải thiện hiệu suất (vì không có chúng, một gói tin bị hỏng có thể được gửi đi trên toàn bộ đường dẫn một cách không cần thiết).

Xem xét sự khác nhau về mức độ, như truyền lại và giao thức cửa sổ trượt. Phần lớn liên kết không dây, trừ liên kết vệ tinh, có thể có một khung duy nhất xuất hiện từ người gửi tại một thời điểm. Tức là, sản phẩm hoãn băng thông cho liên kết đủ nhỏ để không thể lưu trữ cả một khung bên trong liên kết. Trong trường hợp này, một kích cỡ cửa sổ nhỏ là đủ cho hiệu suất tốt. Ví dụ, 802.11 dùng giao thức dừng-và-chờ, truyền hoặc truyền lại mỗi khung và đợi nhận nó trước khi chuyển sang khung kế tiếp. Có kích cỡ cửa sổ lớn hơn một khung sẽ thêm phức tạp mà không cải thiện hiệu suất. Đối với liên kết cáp quang và có dây, như Ethernet (chuyển mạch) hay xương sau ISP, tỷ lệ lỗi thấp đến nỗi có thể bỏ qua truyền lại lớp liên kết, vì truyền lại từ đầu đến cuối sẽ sửa chữa tổn thất khung còn lại.

Mặt khác, nhiều kết nối TCP có sản phẩm hoãn băng thông lớn hơn nhiều so với một đoạn truyền đơn lẻ. Hãy xem xét một kết nối gửi dữ liệu qua Mỹ với 1 Mbps với thời gian khứ hồi 200 msec. Ngay cả đối với kết nối chậm này, 200 Kbit dữ liệu sẽ được lưu trữ tại máy thu trong thời gian cần thiết để gửi một đoạn và nhận được một xác nhận. Đối với những tình huống này, một cửa sổ trượt lớn phải được sử dụng. Dừng-và-chờ sẽ làm tê liệt hiệu suất. Trong ví dụ của chúng ta, nó sẽ giới hạn hiệu suất ở một đoạn mỗi 200 msec, hoặc 5 đoạn/giây bất kể mạng thực sự nhanh đến đâu.

Vì các giao thức vận chuyển thường sử dụng cửa sổ trượt lớn hơn, chúng ta sẽ xem xét vấn đề dữ liệu đệm cẩn thận hơn. Vì máy chủ có thể có nhiều kết nối, mỗi kết nối được xử lý riêng biệt, nó có thể cần một lượng đáng kể dữ liệu đệm cho cửa sổ trượt. Bộ đệm cần thiết ở cả bên gửi và bên nhận. Chắc chắn là chúng cần thiết ở bên gửi để giữ tất cả các đoạn đã được truyền đi nhưng chưa được nhận diện. Chúng cần thiết ở đó vì các đoạn này có thể bị mất và cần được truyền lại.

Tuy nhiên, vì người gửi đang đệm, người nhận có thể hoặc không thể dành bộ đệm riêng cho kết nối riêng, nếu nó thấy thích hợp. Người nhận có thể, ví dụ, duy trì một nhóm bộ đệm duy nhất được chia sẻ bởi mọi kết nối. Khi một đoạn được đưa vào, một nỗ lực được thực hiện để tự động có được một bộ đệm mới. Nếu có, đoạn được chấp nhận; nếu không, nó bị loại bỏ. Vì người gửi đã sẵn sàng để truyền lại đoạn bị mất bởi mạng, không có thiệt hại lâu dài nào được thực hiện bằng cách để người nhận bỏ đoạn, mặc dù một số tài nguyên bị lãng phí. Người gửi chỉ tiếp tục cố gắng cho đến khi nhận được sự xác nhận.

Sự đánh đổi tốt nhất giữa đệm nguồn và đệm đích phụ thuộc vào loại lưu lượng được kết nối mang theo. Đối với lưu lượng bùng nổ băng thông thấp, như được tạo ra bởi người dùng gõ vào máy tính từ xa, không nên dành bất kỳ bộ đệm nào, mà nên lấy chúng một cách tự động ở cả hai đầu, dựa vào đệm ở người gửi nếu thỉnh thoảng phải bỏ đoạn. Mặt khác, đối với truyền tập tin và hầu hết lưu lượng băng thông cao khác, tốt hơn là dùng bộ đệm đích.

bộ nhận dành một cửa sổ đầy đủ bộ đệm, để cho phép dữ liệu lưu chuyển với tốc độ tối đa. Đây là chiến lược mà TCP dùng.

Vẫn còn vấn đề tổ chức vùng đệm như thế nào. Nếu phần lớn các đoạn có kích cỡ gần như giống nhau, thì tự nhiên tổ chức bộ đệm thành một nhóm bộ đệm có kích cỡ giống nhau, với một đoạn trên mỗi bộ đệm, như trong Hình 6-15 (a ). Tuy nhiên, nếu có sự khác nhau lớn về kích cỡ đoạn, từ yêu cầu ngắn cho trang Mạng đến gói lớn trong truyền tập tin ngang hàng, một nhóm bộ đệm có kích cỡ cố định sẽ gây ra vấn đề. Nếu kích cỡ bộ đệm được chọn bằng đoạn lớn nhất có thể, thì không gian sẽ bị lãng phí mỗi khi một đoạn ngắn đến. Nếu kích cỡ bộ đệm được chọn nhỏ hơn kích cỡ đoạn lớn nhất, cần nhiều bộ đệm cho đoạn dài, với độ phức tạp đi kèm.

![](images/0075773927ee3f5d313ebaec895a37f62550a5ed9d4366823094899aaa4d428e.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị LR
A[" "] --> B[" "]
B --> C[" "]
```
</details>

(a)

![](images/bd4eea0932d096f2f36cf181f7ce45da2187be633e24a89c1515da5d53a5d70b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A[" "] --> B[" "]
B --> C[" "]
C --> D[" "]
D --> E[" "]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#fff,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
lưu ý bên phải B: Dung lượng chưa sử dụng
```
</details>

(c)   
Hình 6-15. (a) Các bộ đệm kích cỡ cố định được xích. (b) Các bộ đệm kích cỡ thay đổi được xích. (c) Một bộ đệm tròn lớn cho mỗi kết nối.

Một cách tiếp cận vấn đề kích cỡ bộ đệm là dùng bộ đệm có kích cỡ thay đổi, như trong Hình 6-15 (b ). Ưu điểm ở đây là sử dụng bộ nhớ tốt hơn, với giá quản lý bộ đệm phức tạp hơn. Khả năng thứ ba là dành một bộ đệm tròn lớn cho mỗi kết nối, như trong Hình 6-15 (c ). Hệ thống này đơn giản và tao nhã, không phụ thuộc vào kích cỡ đoạn, nhưng chỉ sử dụng bộ nhớ tốt khi các kết nối được tải nặng.

Khi các kết nối được mở và đóng, và khi mô hình lưu thông thay đổi, người gửi và người nhận cần tự động điều chỉnh việc phân bổ bộ đệm của họ. Do đó, giao thức vận chuyển nên cho phép một máy gửi yêu cầu không gian đệm ở đầu kia. Bộ đệm có thể được phân bổ cho mỗi kết nối, hoặc chung cho mọi kết nối chạy giữa hai máy. Ngoài ra, người nhận biết được các kết nối này có thể được phân bổ cho mỗi kết nối.

tình trạng bộ đệm của nó (nhưng không biết lưu lượng được cung cấp) có thể cho người gửi biết "Tôi đã dành riêng bộ đệm X cho bạn." Nếu số lượng kết nối mở tăng lên, có thể cần thiết để giảm phân bổ, vì vậy giao thức nên cung cấp cho khả năng này.

Một cách tổng quát hợp lý để quản lý phân bổ bộ đệm động là tách rời việc đệm khỏi các lời xác nhận, trái ngược với giao thức cửa sổ trượt của Chap. 3. Quản lý bộ đệm động có nghĩa là một cửa sổ có kích cỡ thay đổi. Ban đầu, người gửi yêu cầu một số lượng bộ đệm nhất định, dựa vào nhu cầu mong đợi của nó. Người nhận sau đó cấp càng nhiều bộ đệm càng đủ khả năng. Mỗi lần người gửi truyền một đoạn, nó phải giảm phân bổ, dừng lại hoàn toàn khi phân bổ đạt đến số không. Người nhận tách rời phân bổ cả lời xác nhận lẫn bộ đệm vào lưu lượng ngược. TCP sử dụng sơ đồ này, mang phân bổ bộ đệm vào trường đầu tên là Kích cỡ Cửa sổ.

Hình 6-16 có một ví dụ về cách quản lý cửa sổ động có thể hoạt động trong mạng lưới dữ liệuagram với số thứ tự 4-bit. Trong ví dụ này, dữ liệu chảy theo phân đoạn từ máy chủ A đến máy chủ B, và các lời xác nhận và phân bổ bộ đệm chảy theo phân đoạn theo chiều ngược lại. Ban đầu, A muốn tám bộ đệm, nhưng nó chỉ được cấp bốn trong số này. Sau đó nó gửi ba phân đoạn, trong đó phân đoạn thứ ba bị mất. Phân đoạn 6 thừa nhận nhận tất cả các phân đoạn cho đến và bao gồm cả chuỗi số 1, cho phép A nhả những bộ đệm đó, và hơn nữa thông báo cho A rằng nó có quyền gửi thêm ba phân đoạn bắt đầu ngoài chuỗi số 1 (tức là phân đoạn 2, 3, và 4 ). A biết rằng nó đã gửi số 2, nên nó nghĩ rằng nó có thể gửi phân đoạn 3 và 4, mà nó tiếp tục làm. Lúc này nó bị chặn và phải đợi phân bổ bộ đệm thêm. Tuy nhiên, việc truyền lại do thời hạn (dòng 9) có thể xảy ra trong khi bị chặn, vì chúng dùng bộ đệm đã được phân bổ. Ở dòng 10, B thừa nhận nhận tất cả các phân đoạn cho đến và bao gồm cả 4, nhưng từ chối để A tiếp tục. Tình trạng như thế không thể xảy ra với giao thức cửa sổ cố định Chap. 3. Phân đoạn tiếp theo từ B đến A phân bổ một bộ đệm khác và cho phép A tiếp tục. Điều này sẽ xảy ra khi B có không gian bộ đệm, có thể vì người dùng vận chuyển đã chấp nhận nhiều dữ liệu phân đoạn hơn.

Vấn đề với các sơ đồ phân bổ bộ đệm kiểu này có thể nảy sinh trong mạng lưới dữ liệuagram nếu các phân đoạn điều khiển có thể bị mất-điều mà chắc chắn chúng có thể bị mất. Hãy nhìn vào dòng 16. B giờ đã phân bổ nhiều bộ đệm hơn cho A, nhưng phân đoạn phân bổ đã bị mất. Úi trời. Vì các phân đoạn điều khiển không được sắp xếp theo trình tự hoặc quá thời gian, nên A giờ bị bế tắc. Để ngăn chặn tình trạng này, mỗi máy chủ nên định kỳ gửi các phân đoạn điều khiển cho biết sự xác nhận và trạng thái bộ đệm trên mỗi kết nối. Bằng cách đó, sớm hay muộn, sự bế tắc sẽ bị phá vỡ.

Cho đến bây giờ chúng ta đã giả định rằng giới hạn duy nhất áp đặt cho tốc độ dữ liệu của người gửi là lượng không gian bộ đệm có sẵn trong người nhận. Điều này thường không đúng. Bộ nhớ đã từng đắt tiền nhưng giá đã giảm đáng kể. Các máy chủ có thể được trang bị đủ bộ nhớ mà việc thiếu bộ đệm hiếm khi là một vấn đề, ngay cả đối với các kết nối diện rộng. Tất nhiên, điều này phụ thuộc vào kích thước bộ đệm được thiết lập đủ lớn, điều này không phải luôn luôn đúng với TCP (Zhang et al., 2002).

<table><tr><td></td><td>A</td><td>Message</td><td>B</td><td>Comments</td></tr><tr><td>1</td><td>

/$\rightarrow$
/
</td><td>

/$\langle request\ 8\ buffers\rangle$
/
</td><td>

/$\rightarrow$
/
</td><td>A muốn 8 bộ đệm</td></tr><tr><td>2</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>B chỉ cấp tin nhắn 0-3</td></tr><tr><td>3</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A hiện còn lại 3 bộ đệm</td></tr><tr><td>4</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A hiện còn 2 bộ đệm</td></tr><tr><td>5</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\cdots$
/
</td><td>Tin nhắn bị mất nhưng A cho rằng còn 1 tin</td></tr><tr><td>6</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>B thừa nhận 0 và 1, cho phép 2-4</td></tr><tr><td>7</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A còn 1 bộ đệm</td></tr><tr><td>8</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A còn 0 bộ đệm và phải dừng</td></tr><tr><td>9</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>Hết thời gian và truyền lại</td></tr><tr><td>10</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>Mọi chuyện đã được thừa nhận nhưng A vẫn bị chặn</td></tr><tr><td>11</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>A bây giờ có thể gửi 5</td></tr><tr><td>12</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>B tìm thấy bộ đệm mới ở đâu đó</td></tr><tr><td>13</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A còn 1 bộ đệm</td></tr><tr><td>14</td><td>

/$\rightarrow$
/
</td><td></td><td>

/$\rightarrow$
/
</td><td>A hiện lại bị chặn</td></tr><tr><td>15</td><td>

/$\leftarrow$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>A vẫn bị chặn</td></tr><tr><td>16</td><td>

/$\cdots$
/
</td><td></td><td>

/$\leftarrow$
/
</td><td>Tiềm ẩn bế tắc</td></tr></table>

Hình 6-16. Phân bổ bộ đệm động. Các mũi tên chỉ hướng truyền. Dấu chấm lửng (...) chỉ một đoạn bị mất.

Khi không gian bộ đệm không còn giới hạn luồng tối đa, một nút cổ chai khác sẽ xuất hiện: khả năng mang của mạng. Nếu các bộ định tuyến lân cận có thể trao đổi nhiều nhất x gói tin/giây và có k đường dẫn rời nhau giữa một cặp máy, thì không có cách nào để các máy đó có thể trao đổi nhiều hơn kx đoạn/giây, bất kể có bao nhiêu không gian bộ đệm sẵn sàng ở mỗi đầu. Nếu người gửi đẩy quá mạnh (tức là gửi nhiều hơn kx đoạn/giây), mạng sẽ bị tắc nghẽn vì nó không thể phân phối đoạn nhanh như khi chúng đến.

Cần có một cơ chế giới hạn truyền từ người gửi dựa trên khả năng mang của mạng chứ không phải là khả năng đệm của người nhận.Belsnes (1975) đề xuất sử dụng sơ đồ điều khiển dòng chảy cửa sổ trượt trong đó người gửi tự động điều chỉnh kích thước cửa sổ để phù hợp với khả năng mang của mạng.

Điều này có nghĩa là một cửa sổ trượt động có thể thực hiện cả điều khiển luồng và điều khiển tắc nghẽn. Nếu mạng có thể xử lý c đoạn/giây và thời gian khứ hồi (bao gồm truyền, lan truyền, xếp hàng, xử lý tại đầu nhận, và trả lại lời xác nhận) là r, cửa sổ của người gửi nên là cr. Với một cửa sổ có kích cỡ này, người gửi thường hoạt động với đường ống đầy. Bất kỳ giảm nhỏ nào trong hiệu suất mạng sẽ gây ra chặn. Vì dung lượng mạng sẵn sàng cho luồng nào thay đổi theo thời gian, kích cỡ cửa sổ nên được điều chỉnh thường xuyên, để theo dõi thay đổi dung lượng chứa. Như chúng ta sẽ thấy sau, TCP sử dụng một sơ đồ tương tự.

# 6.2.5 Ghép kênh

Việc ghép kênh, hay chia sẻ nhiều cuộc hội thoại qua các kết nối, mạch ảo và liên kết vật lý, đóng vai trò trong nhiều lớp kiến trúc mạng. Trong lớp vận chuyển, nhu cầu ghép kênh có thể nảy sinh theo nhiều cách. Ví dụ, nếu chỉ có một địa chỉ mạng trên máy chủ, tất cả các kết nối vận chuyển trên máy đó phải sử dụng nó. Khi một đoạn đi vào, cần phải có một số cách để chỉ ra quá trình nào cần cho nó. Tình huống này, được gọi là ghép kênh, được thể hiện trong Hình 6-17 (a).

![](images/020d711f573569f18df6400748f12f44b9bdd4f55d3826f94f629b3a0e6c1372.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Lớp 1"] --> B["Các đường định tuyến"]
B --> C["Lớp 2"]
C --> D["Lớp 3"]
D --> E["Lớp 4"]
E --> F["Dòng bộ định tuyến"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
tô màu kiểu C:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
kiểu E điền:#cff,đột quỵ:#333
kiểu F điền:#ffc,đột quỵ:#333
```
</details>

(a)

![](images/d884d1101d62252416441559b0ff986be4180eebf3ebd5332b7a6632ecfc0815.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Nút trung tâm"] --> B["Nút 1"]
A --> C["Nút 2"]
A --> D["Nút 3"]
A --> E["Nút 4"]
A --> F["Nút 5"]
G["Địa chỉ vận chuyển"] --> A
H["Địa chỉ mạng"] --> A
I["Mũi tên hướng xuống"] --> A
J["Mũi tên hướng xuống"] --> A
```
</details>

(b)   
Hình 6-17. (a) Ghép kênh. (b) Ghép kênh nghịch đảo.

Việc ghép kênh cũng có thể hữu ích trong lớp vận chuyển vì một lý do khác. Chẳng hạn, giả sử một máy chủ có nhiều đường dẫn mạng có thể sử dụng. Nếu người dùng cần nhiều băng thông hơn hoặc độ tin cậy hơn một trong các đường dẫn mạng có thể cung cấp, một cách khác là có một kết nối phân phối lưu lượng giữa nhiều đường dẫn mạng trên cơ sở round-robin, như được chỉ ra trong Hình 6-17 (b ). Cách hoạt động này được gọi là ghép kênh nghịch đảo. Khi k kết nối mạng mở, băng thông hiệu quả có thể tăng theo hệ số k. Một ví dụ về ghép kênh nghịch đảo là SCTP có thể chạy kết nối sử dụng nhiều giao diện mạng. Ngược lại, TCP sử dụng một điểm cuối mạng duy nhất. Ghép kênh nghịch đảo cũng được tìm thấy ở lớp liên kết, khi nhiều liên kết tốc độ thấp được sử dụng song song như một liên kết nhanh.

# 6.2.6 Khôi phục sự cố

Nếu máy chủ và bộ định tuyến bị sự cố hoặc kết nối tồn tại lâu dài (ví dụ: tải xuống phần mềm hoặc phương tiện lớn), phục hồi từ những sự cố này trở thành một vấn đề.Nếu thực thể vận chuyển hoàn toàn nằm trong máy chủ, phục hồi từ mạng

Các đơn vị vận chuyển luôn mong đợi các đoạn bị mất và biết cách đối phó với chúng bằng cách sử dụng truyền lại.

Một vấn đề rắc rối hơn là làm thế nào để phục hồi từ sự cố máy chủ. Đặc biệt, khách hàng có thể mong muốn tiếp tục làm việc khi máy chủ bị lỗi và khởi động lại nhanh chóng. Để minh họa khó khăn này, hãy giả định rằng một máy chủ, máy khách, đang gửi một tập tin dài cho một máy chủ khác, máy chủ tập tin, bằng giao thức dừng-và-chờ đơn giản. Lớp vận chuyển trên máy chủ chỉ chuyển từng đoạn đến cho người dùng vận chuyển. Nửa đường truyền, máy chủ bị hỏng. Khi nó trở lại, các bảng của nó được khởi tạo lại, nên nó không còn biết chính xác nó ở đâu nữa.

Để phục hồi trạng thái trước, máy phục vụ có thể gửi đoạn phát sóng cho mọi máy khác, thông báo rằng nó vừa bị sụp, và yêu cầu khách hàng thông báo trạng thái của mọi kết nối còn mở. Mỗi máy phục vụ có thể ở một trong hai trạng thái: một đoạn đang chạy, S1, hay không có đoạn đang chạy, S0. Chỉ dựa vào thông tin trạng thái này, máy phục vụ phải quyết định có nên truyền lại đoạn gần nhất hay không.

Thoạt nhìn, có vẻ rõ ràng: trình khách nên truyền lại nếu và chỉ nếu nó có một đoạn chưa được công nhận đang xuất hiện (nghĩa là đang ở trạng thái

/$SI$
/
Nếu bạn không thể tìm ra cách giải quyết vấn đề, hãy thử tìm hiểu xem liệu bạn có thể giải quyết vấn đề này bằng cách nào. Bạn có thể tìm hiểu cách giải quyết vấn đề này bằng cách xem xét các bước tiếp cận khác nhau. Ví dụ, hãy xem xét tình huống trong đó thực thể vận chuyển của máy chủ gửi một lời xác nhận trước, và sau đó, khi lời xác nhận đã được gửi đi, ghi vào quá trình ứng dụng. Viết một đoạn vào luồng kết quả và gửi một lời xác nhận là hai sự kiện riêng biệt không thể được thực hiện đồng thời. Nếu một sự cố xảy ra sau khi lời xác nhận đã được gửi đi nhưng trước khi việc ghi hoàn tất, thì khách hàng sẽ nhận được lời xác nhận và do đó ở trạng thái " không có sự hiện diện của người dùng ".

/$SO$
/
Khi thông báo phục hồi sự cố đến. Do đó, khách hàng sẽ không truyền lại (không chính xác) khi nghĩ rằng đoạn đã đến. Quyết định này của khách hàng dẫn đến một đoạn bị thiếu.

Lúc này, bạn có thể nghĩ: "Vấn đề đó có thể được giải quyết dễ dàng. Tất cả những gì bạn phải làm là lập trình lại thực thể vận chuyển để viết trước rồi gửi lời cảm ơn." Thử lại. Tưởng tượng rằng việc viết đã xong nhưng sự cố xảy ra trước khi lời cảm ơn có thể được gửi đi. Client sẽ ở trạng thái S1 và do đó truyền lại, dẫn đến một đoạn lặp không bị phát hiện trong luồng đầu ra đến quá trình ứng dụng máy chủ.

Dù chương trình khách và máy phục vụ được lập trình như thế nào, luôn luôn có trường hợp giao thức không phục hồi đúng. Máy phục vụ có thể được lập trình theo một trong hai cách: ghi nhận trước, hoặc ghi trước. Máy khách có thể được lập trình theo một trong bốn cách: luôn luôn truyền lại đoạn cuối, không bao giờ truyền lại đoạn cuối, chỉ truyền lại trong trạng thái S0, hoặc chỉ truyền lại trong trạng thái S1. Điều này cho tám tổ hợp, nhưng như ta sẽ thấy, với mỗi tổ hợp có một số tập hợp sự kiện làm cho giao thức bị hỏng.

Có ba sự kiện có thể xảy ra tại máy chủ: gửi một lời cảm ơn

/$(A)$
/
, ghi vào tiến trình đầu ra

/$(W)$
/
, và gặp sự cố

/$(C)$
/
. Ba sự kiện có thể xảy ra trong sáu

thứ tự khác nhau:

/$AC(W)$
/
, AWC,

/$C(AW)$
/
,

/$C(WA)$
/
, WAC, và

/$WC(A)$
/
, trong đó dấu ngoặc đơn được dùng để chỉ ra rằng cả A lẫn W đều không thể theo C (tức là, một khi nó bị sập, nó đã bị sập).

Chiến lược được sử dụng bởi máy chủ nhận 

<table><tr><td rowspan="2">Strategy used by sending host</td><td colspan="3">First ACK, then write</td><td colspan="3">First write, then ACK</td></tr><tr><td>AC(W)</td><td>AWC</td><td>C(AW)</td><td>C(WA)</td><td>W AC</td><td>WC(A)</td></tr><tr><td>Always retransmit</td><td>OK</td><td>DUP</td><td>OK</td><td>OK</td><td>DUP</td><td>DUP</td></tr><tr><td>Never retransmit</td><td>LOST</td><td>OK</td><td>LOST</td><td>LOST</td><td>OK</td><td>OK</td></tr><tr><td>Retransmit in S0</td><td>OK</td><td>DUP</td><td>LOST</td><td>LOST</td><td>DUP</td><td>OK</td></tr><tr><td>Retransmit in S1</td><td>LOST</td><td>OK</td><td>OK</td><td>OK</td><td>OK</td><td>DUP</td></tr></table>

OK = Giao thức hoạt động chính xác
DUP = Giao thức tạo ra một thông báo trùng lặp
LOST = Giao thức mất tin nhắn

Hình 6-18. Sự kết hợp khác nhau của chiến lược máy khách và máy chủ.

Việc làm cho giao thức phức tạp hơn không giúp ích gì. Ngay cả khi máy khách và máy chủ trao đổi nhiều đoạn trước khi máy chủ cố gắng viết, để máy khách biết chính xác điều gì sắp xảy ra, thì máy khách cũng không có cách nào biết được liệu một sự cố xảy ra ngay trước hay ngay sau khi viết. Kết luận là không thể tránh khỏi: theo quy tắc cơ bản của chúng ta không có sự kiện đồng thời-nghĩa là, các sự kiện riêng biệt xảy ra lần lượt không cùng một lúc-sự cố và phục hồi của máy chủ không thể được làm rõ ràng đối với các lớp cao hơn.

Đặt trong thuật ngữ tổng quát hơn, kết quả này có thể được phát biểu lại là "khôi phục từ sự cố lớp N chỉ có thể được thực hiện bởi lớp

/$N + 1$
/
, "và sau đó chỉ khi lớp cao hơn giữ lại đủ thông tin trạng thái để tái tạo lại nơi nó đã ở trước khi vấn đề xảy ra.Điều này phù hợp với trường hợp đã đề cập ở trên rằng lớp vận chuyển có thể phục hồi từ các lỗi trong lớp mạng, với điều kiện mỗi đầu kết nối theo dõi vị trí của nó.

Vấn đề này đưa chúng ta đến vấn đề cái gọi là sự thừa nhận từ đầu đến cuối thực sự có nghĩa là gì. Về nguyên tắc, giao thức vận chuyển là từ đầu đến cuối và không bị xích như các lớp thấp hơn. Bây giờ hãy xem xét trường hợp người dùng nhập yêu cầu giao dịch đối với cơ sở dữ liệu từ xa. Giả sử rằng thực thể vận chuyển từ xa được lập trình để trước tiên chuyển các phân đoạn lên lớp tiếp theo và sau đó thừa nhận.

Ngay cả trong trường hợp này, việc nhận được một lời xác nhận từ máy của người dùng không nhất thiết có nghĩa là máy chủ từ xa đã thức đủ lâu để thực sự cập nhật cơ sở dữ liệu. Một lời xác nhận thực sự từ đầu đến cuối, mà việc nhận được có nghĩa là công việc đã thực sự được thực hiện và thiếu nó có nghĩa là nó chưa được thực hiện, có lẽ không thể đạt được. Điểm này được thảo luận chi tiết hơn bởi Saltzer et al. (1984).

# 6.3 KIỂM SOÁT TẮC TẮC

Nếu các thiết bị vận chuyển gửi quá nhiều gói tin vào mạng quá nhanh, mạng sẽ bị tắc nghẽn, hiệu suất bị giảm do các gói tin bị trì hoãn và mất. Kiểm soát tắc nghẽn để tránh vấn đề này là trách nhiệm của mạng và các lớp vận chuyển. Tắc nghẽn xảy ra ở các bộ định tuyến, do đó nó được phát hiện ở lớp mạng. Tuy nhiên, tắc nghẽn cuối cùng là do lưu lượng được gửi vào mạng bởi lớp vận chuyển. Cách hiệu quả duy nhất để kiểm soát tắc nghẽn là giao thức vận chuyển gửi gói tin vào mạng chậm hơn.

Trong chương 5, chúng ta đã nghiên cứu cơ chế kiểm soát tắc nghẽn trong lớp mạng. Trong phần này, chúng ta sẽ nghiên cứu nửa kia của vấn đề, cơ chế kiểm soát tắc nghẽn trong lớp vận chuyển. Sau khi mô tả mục tiêu của kiểm soát tắc nghẽn, chúng ta sẽ mô tả cách các máy chủ có thể điều chỉnh tốc độ mà họ gửi gói tin vào mạng. Internet phụ thuộc rất nhiều vào lớp vận chuyển để kiểm soát tắc nghẽn, và các thuật toán cụ thể được xây dựng trong TCP và các giao thức khác.

# 6.3.1 Phân bổ băng thông mong muốn

Trước khi mô tả cách điều tiết giao thông, chúng ta phải hiểu mình đang cố gắng đạt được gì bằng cách chạy thuật toán kiểm soát tắc nghẽn. Nghĩa là, chúng ta phải xác định trạng thái mà thuật toán kiểm soát tắc nghẽn tốt sẽ vận hành mạng lưới. Mục tiêu không chỉ đơn giản là tránh tắc nghẽn. Đó là tìm ra một phân bổ băng thông tốt cho các đơn vị vận tải đang sử dụng mạng lưới. Một phân bổ tốt sẽ mang lại hiệu suất tốt vì nó sử dụng tất cả băng thông sẵn có nhưng tránh tắc nghẽn, nó sẽ công bằng với các đơn vị vận tải cạnh tranh

# Hiệu quả và sức mạnh

Việc phân bổ băng thông hiệu quả cho các đơn vị vận tải sẽ sử dụng tất cả dung lượng mạng sẵn có. Tuy nhiên, không đúng khi nghĩ rằng nếu có một liên kết 100-Mbps, năm đơn vị vận tải sẽ nhận được 20 Mbps mỗi đơn vị. Chúng thường sẽ nhận được ít hơn 20 Mbps nếu hoạt động tốt. Lý do là vì

Lưu lượng truy cập thường bị gián đoạn. Hãy nhớ lại rằng trong Mục 5.3, chúng ta đã mô tả " goodput " (hay tỷ lệ các gói tin hữu ích đến với thiết bị nhận) là một hàm của tải được cung cấp. Đường cong này và đường cong tương ứng cho độ trễ là một hàm của tải được cung cấp được trình bày trong Hình 6-19.

![](images/05dfcd4bbfc0363b162d3ecfa99c02b06c0b363317646c150130cbd581c3cb90.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tải được cung cấp (gói/giây) | Goodput (gói/giây) |
| -------------------------- | --------------------- |
| 0 | 0 |
| Thấp | Thấp |
| Trung bình | Trung bình |
| Cao | Cao |
</details>

(a)

![](images/94880aff6487344809e31ff64207d01bdf30aa10e013f9f71f0f7b0af5d30396.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tải được cung cấp (gói/giây) | Độ trễ (giây) |
| -------------------------- | --------------- |
| 0 | 0 |
| 1 | ~5 |
| 2 | ~10 |
| 3 | ~15 |
| 4 | ~20 |
| 5 | ~25 |
| 6 | ~30 |
| 7 | ~35 |
| 8 | ~40 |
| 9 | ~45 |
| 10 | ~50 |
| 11 | ~55 |
| 12 | ~60 |
| 13 | ~65 |
| 14 | ~70 |
| 15 | ~75 |
| 16 | ~80 |
| 17 | ~85 |
| 18 | ~90 |
| 19 | ~95 |
| 20 | ~100 |
</details>

(b)   
Hình 6-19. (a) Goodput và (b) delay như là một hàm của tải được cung cấp.

Khi tải tăng như Hình 6-19 (a ), đầu tiên chất lượng tăng ở cùng tốc độ, nhưng khi tải tiến gần đến dung lượng, chất lượng tăng dần. Sự sụt giảm này là do sự bùng nổ lưu lượng đôi khi có thể tăng lên và gây ra một số tổn thất tại bộ đệm bên trong mạng. Nếu giao thức vận chuyển được thiết kế kém và truyền lại các gói tin bị trì hoãn nhưng không bị mất, mạng có thể bị sụp đổ tắc nghẽn. Trong trạng thái này, người gửi đang gửi dữ dội các gói tin, nhưng ngày càng ít công việc hữu ích được thực

Độ trễ tương ứng được đưa ra trong Hình 6-19 (b) Ban đầu độ trễ là cố định, biểu thị độ trễ lan truyền trên mạng. Khi tải tiến gần đến dung lượng, độ trễ tăng lên, ban đầu chậm, sau đó nhanh hơn nhiều. Điều này lại do sự bùng nổ lưu lượng truy cập có xu hướng tăng cao ở tải trọng cao. Độ trễ không thể đi đến vô cùng, ngoại trừ trong một mô hình trong đó các bộ định tuyến có bộ đệm vô hạn. Thay vào đó, các gói tin sẽ bị mất sau khi trải qua độ trễ tối đa của bộ đệm

Đối với cả hai goodput và delay, hiệu suất bắt đầu giảm khi bắt đầu tắc nghẽn. Theo trực giác, chúng ta sẽ có được hiệu suất tốt nhất từ mạng nếu chúng ta phân bổ băng thông lên cho đến khi độ trễ bắt đầu tăng lên nhanh chóng. Điểm này là dưới dung lượng. Để xác định nó, Kleinrock (1979) đề xuất thước đo sức mạnh, trong đó

$$p o w e r = \frac {l o a d}{d e l a y}$$

Ban đầu, công suất sẽ tăng với tải được cung cấp, vì độ trễ vẫn nhỏ và gần như không đổi, nhưng sẽ đạt đến mức tối đa và giảm khi độ trễ tăng nhanh. Tải trọng có công suất cao nhất đại diện cho một tải hiệu quả cho thực thể vận chuyển đặt trên mạng. Mạng nên cố gắng đóng nó càng gần càng tốt.

# Công bằng tối đa-tối thiểu

Trong phần thảo luận ở trên, chúng ta không nói về cách phân chia băng thông giữa các bộ gửi khác nhau. Điều này nghe có vẻ như một câu hỏi đơn giản-cho tất cả các bộ gửi một phần băng thông bằng nhau-nhưng nó phức tạp hơn thế.

Có lẽ điều đầu tiên cần xem xét là vấn đề này liên quan gì đến kiểm soát tắc nghẽn. Xét cho cùng, nếu mạng cho người gửi một lượng băng thông nhất định để sử dụng, người gửi chỉ nên dùng lượng băng thông đó. Tuy nhiên, thường thì mạng không có một sự bảo lưu băng thông nghiêm ngặt cho mỗi luồng hoặc kết nối. Chúng có thể cho một số luồng nếu chất lượng dịch vụ được hỗ trợ, nhưng nhiều kết nối sẽ tìm cách sử dụng bất kỳ băng thông nào có sẵn hoặc được mạng gộp lại dưới một sự phân bổ chung. Ví dụ, dịch vụ phân biệt của IETF chia lưu lượng thành hai lớp và các kết nối cạnh tranh băng thông trong mỗi lớp. Các bộ định tuyến IP thường có tất cả các kết nối cạnh tranh băng thông. Trong trường hợp này, chính cơ chế kiểm soát tắc nghẽn đang phân bổ băng thông cho các kết nối cạnh tranh.

Điều thứ hai cần xem xét là một phần công bằng có ý nghĩa gì đối với các dòng chảy trong mạng lưới. Nó đủ đơn giản nếu

/$N$
/
Dòng chảy sử dụng một liên kết duy nhất, trong trường hợp đó tất cả chúng có thể có

/$1 / N$
/
Nhưng điều gì sẽ xảy ra nếu các dòng chảy khác nhau nhưng chồng chéo lên nhau trên các đường dẫn mạng? Ví dụ, một dòng chảy có thể đi qua ba liên kết, và các dòng chảy khác có thể đi qua một liên kết. Dòng chảy ba liên kết tiêu thụ nhiều tài nguyên mạng hơn. Có thể công bằng hơn khi cho nó ít băng thông hơn dòng chảy một liên kết. Chắc chắn có thể hỗ trợ nhiều dòng chảy một liên kết hơn bằng cách giảm băng thông của dòng chảy ba liên kết. Điểm này cho thấy sự căng thẳng cố hữu giữa tính công bằng và hiệu quả.

Tuy nhiên, chúng ta sẽ áp dụng khái niệm về tính công bằng không phụ thuộc vào độ dài đường dẫn của mạng. Ngay cả với mô hình đơn giản này, việc cho các kết nối một phần băng thông bằng nhau là một chút phức tạp vì các kết nối khác nhau sẽ đi theo những con đường khác nhau trong mạng và bản thân những con đường này sẽ có những khả năng khác nhau. Trong trường hợp này, một dòng chảy có thể bị tắc nghẽn ở một liên kết hạ lưu và chiếm một phần nhỏ hơn của một liên kết thượng lưu so với các dòng chảy khác; việc giảm băng thông của các dòng chảy khác sẽ làm chậm chúng nhưng sẽ không giúp ích gì cho dòng chảy bị tắc nghẽn.

Hình thức công bằng thường được mong muốn cho việc sử dụng mạng là công bằng max-min. Một phân bổ là công bằng max-min nếu băng thông được cung cấp cho một dòng chảy không thể tăng lên mà không làm giảm băng thông được cung cấp cho một dòng chảy khác với một phân bổ không lớn hơn. Nghĩa là, tăng băng thông của một dòng chảy sẽ chỉ làm cho tình hình tồi tệ hơn đối với các dòng chảy kém hơn.

Hãy xem một ví dụ. Một phân bổ công bằng max-min được hiển thị cho một mạng với bốn luồng,

/$A$
/
,

/$B$
/
,

/$C$
/
, và

/$D$
/
Hình 6-20. Mỗi liên kết giữa các bộ định tuyến có cùng dung lượng, được coi là một đơn vị, mặc dù trong trường hợp tổng quát, các liên kết sẽ có dung lượng khác nhau. Ba dòng chảy cạnh tranh để tìm liên kết bên dưới bên trái giữa các bộ định tuyến.

/$R4$
/


Và R5. Mỗi dòng chảy này, do đó, được 1/3 liên kết. Dòng chảy còn lại, A, cạnh tranh với B trong liên kết từ R2 đến R3. Vì B có phân bổ 1/3, A được 2/3 liên kết còn lại. Chú ý rằng tất cả các liên kết khác đều có dung lượng dự trữ. Tuy nhiên, dung lượng này không thể được trao cho bất kỳ dòng chảy nào mà không làm giảm dung lượng của dòng chảy khác, thấp hơn. Ví dụ, nếu cho dòng chảy B nhiều băng thông hơn, thì dòng chảy A sẽ ít hơn. Điều này là hợp lý vì dòng chảy A đã có nhiều băng thông hơn. Tuy nhiên, dung lượng của dòng chảy C hoặc D (hoặc cả hai) phải giảm để cho B nhiều băng thông hơn, và các dòng chảy này sẽ có ít băng thông hơn B. Như vậy, phân bổ là tối đa-phút.

![](images/9ed017648f4c011d965bafea95d1fd8a43c4af1411ea99f03c044162f1e6ee29.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Bộ định tuyến A"] --|2/3| R1["Bộ định tuyến R1"]
R1 -->|2/3| R2["Bộ định tuyến R2"]
R2 -->|1/3| R3["Bộ định tuyến R3"]
R3 -->|A| B["Bộ định tuyến B"]
R4["Bộ định tuyến C"] -->|1/3| R5["Bộ định tuyến R5"]
R5 -->|1/3| R6["Bộ định tuyến R6"]
R6 -->|C| D["Bộ định tuyến D"]
R4 -->|1/3| R5
R5 -->|1/3| R6
```
</details>

Hình 6-20. Phân bổ băng thông tối đa tối thiểu cho bốn luồng.

Các phân bổ Max-min có thể được tính toán dựa trên kiến thức toàn cầu về mạng lưới. Một cách trực quan để suy nghĩ về chúng là tưởng tượng rằng tốc độ của tất cả các dòng chảy bắt đầu bằng 0 và tăng dần. Khi tốc độ đạt đến nút cổ chai đối với bất kỳ dòng chảy nào, dòng chảy đó sẽ ngừng tăng. Các dòng chảy khác tiếp tục tăng, chia sẻ đều trong khả năng có sẵn, cho đến khi chúng cũng đạt đến nút cổ chai tương ứng.

Việc xem xét thứ ba là mức độ cân nhắc tính công bằng. Một mạng lưới có thể công bằng ở mức độ kết nối, kết nối giữa một cặp máy chủ hoặc tất cả các kết nối trên mỗi máy chủ. Chúng tôi đã kiểm tra vấn đề này khi thảo luận về WFQ (Weighted Fair Queueing) ở Mục 5.4 và kết luận rằng mỗi định nghĩa này đều có vấn đề riêng. Ví dụ, xác định tính công bằng trên mỗi máy chủ có nghĩa là một máy chủ bận rộn sẽ không thể có giá tốt hơn một chiếc điện thoại di động, trong khi xác định tính công bằng trên mỗi kết nối khuyến khích các máy chủ mở thêm nhiều kết nối hơn. Cho rằng không có câu trả lời rõ ràng, tính công bằng thường được xem xét trên mỗi kết nối, nhưng tính công bằng chính xác thường không phải là mối quan tâm. Trên thực tế, điều quan trọng hơn là không có kết nối nào bị thiếu băng thông, cũng như tất cả các kết nối đều nhận được cùng một lượng băng thông. Trên thực tế, với TCP, có thể mở nhiều kết nối và cạnh tranh mạnh mẽ hơn để có được băng thông. Chiến thuật này được các ứng dụng đói băng thông như BitTorrent sử dụng để chia sẻ tập tin ngang hàng.

# Hội tụ

Một tiêu chuẩn cuối cùng là thuật toán kiểm soát tắc nghẽn hội tụ nhanh chóng để phân bổ băng thông công bằng và hiệu quả. Thảo luận về điểm hoạt động mong muốn ở trên giả định một môi trường mạng tĩnh. Tuy nhiên, các kết nối được

luôn luôn đến và đi trong một mạng, và băng thông cần thiết cho một kết nối nhất định cũng sẽ thay đổi theo thời gian, ví dụ, khi người dùng duyệt web và đôi khi tải xuống video lớn.

Do sự thay đổi nhu cầu, điểm hoạt động lý tưởng cho mạng thay đổi theo thời gian. Một thuật toán kiểm soát tắc nghẽn tốt phải hội tụ nhanh đến điểm hoạt động lý tưởng, và nó phải theo dõi điểm đó khi nó thay đổi theo thời gian. Nếu sự hội tụ quá chậm, thuật toán sẽ không bao giờ gần điểm hoạt động đang thay đổi. Nếu thuật toán không ổn định, nó có thể không hội tụ đến điểm đúng trong một số trường hợp, hoặc thậm chí dao động quanh điểm đúng.

Một ví dụ về phân bổ băng thông thay đổi theo thời gian và hội tụ nhanh chóng được thể hiện trong Hình 6-21. Ban đầu, dòng 1 có tất cả băng thông. Một giây sau, dòng 2 bắt đầu. Nó cũng cần băng thông. Phân bổ nhanh chóng thay đổi để cho mỗi dòng chảy này một nửa băng thông. Tại 4 giây, dòng thứ ba nối với nhau. Tuy nhiên, dòng chảy này chỉ sử dụng

/$20\%$
/
- Lưu lượng 1 và 2: Lưu lượng 1 và 2 được điều chỉnh nhanh chóng, chia đôi lượng băng thông có sẵn cho từng loại.

/$40\%$
/
Sau 9 giây, dòng thứ hai rời đi, và dòng thứ ba vẫn không thay đổi. Dòng đầu tiên nhanh chóng chụp được

/$80\%$
/
của băng thông. Lúc nào cũng vậy, tổng băng thông được cấp phát là xấp xỉ

/$100\%$
/
Để mạng được sử dụng đầy đủ và các luồng cạnh tranh được đối xử bình đẳng (nhưng không phải sử dụng nhiều băng thông hơn mức cần thiết).

![](images/885c972bd9a1d3741d68d11fa32aa411c706d74dbf894cd07ec474ab9b186839.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian (giây) | Phân bổ băng thông |
|-------------|----------------------|
| 0 | 1 |
| 1 | 0,5 |
| 4 | 0,5 |
| 9 | 0,8 |
</details>

Hình 6-21. Thay đổi phân bổ băng thông theo thời gian.

# 6.3.2 Điều chỉnh tốc độ gửi

Giờ là lúc cho phần chính. Làm thế nào để điều chỉnh tốc độ gửi để đạt được sự phân bổ băng thông mong muốn? Tốc độ gửi có thể bị giới hạn bởi hai yếu tố. Thứ nhất là kiểm soát dòng chảy, trong trường hợp không đủ bộ đệm ở đầu nhận. Thứ hai là tắc nghẽn, trong trường hợp không đủ dung lượng trong mạng. Trong Hình 6-22, chúng ta thấy vấn đề này được minh họa bằng thủy lực.

Hình 6-22 (a) cho thấy một đường ống dày dẫn đến một máy thu có dung lượng nhỏ. Đây là tình huống kiểm soát dòng chảy có giới hạn. Miễn là người gửi không gửi nhiều nước hơn khả năng chứa của xô thì sẽ không mất nước. Hình 6-22 (b) cho thấy giới hạn không phải là khả năng chứa xô mà là khả năng mang bên trong của mạng lưới. Nếu quá nhiều nước vào quá nhanh, nó sẽ trở lại và một số nước sẽ bị mất (trong trường hợp này là do phễu tràn).

![](images/1cce330adb73c5ca5c9208459dc2c0a71683cf032a70532809b34a56c72bc68c.jpg)  
Hình 6-22. (a) Một mạng nhanh cấp nguồn cho một máy thu dung lượng thấp. (b) Một mạng chậm cấp nguồn cho một máy thu dung lượng cao.

Những trường hợp này có thể xuất hiện tương tự như người gửi, vì truyền quá nhanh sẽ làm mất gói tin. Tuy nhiên, chúng có những nguyên nhân khác nhau và yêu cầu các giải pháp khác nhau. Chúng ta đã nói về một giải pháp điều khiển dòng chảy với một cửa sổ có kích thước thay đổi. Bây giờ chúng ta sẽ xem xét một giải pháp kiểm soát tắc nghẽn. Vì một trong hai vấn đề này có thể xảy ra, giao thức vận chuyển nói chung sẽ cần phải chạy cả hai giải pháp và làm chậm lại nếu một trong hai vấn đề xảy ra.

Giao thức truyền tải nên điều chỉnh tốc độ gửi như thế nào phụ thuộc vào hình thức của thông tin phản hồi được trả về bởi mạng. Các lớp mạng khác nhau có thể trả về các loại thông tin phản hồi khác nhau. Thông tin phản hồi có thể rõ ràng hoặc ẩn, và nó có thể chính xác hoặc không chính xác.

Một ví dụ về thiết kế rõ ràng và chính xác là khi các bộ định tuyến cho các nguồn biết tốc độ gửi. Các thiết kế trong các tài liệu như XCP (EXplicit Congestion Protocol-Giao thức tắc nghẽn eXplicit) hoạt động theo cách này (Katabi et al., 2002 ). Thiết kế rõ ràng và không chính xác là việc sử dụng ECN (Explicit Congestion Notification-Thông báo tắc nghẽn eXplicit) với TCP. Trong thiết kế này, các bộ định tuyến đặt các bit trên các gói tin bị tắc nghẽn để cảnh báo người gửi phải giảm tốc độ, nhưng không cho họ biết phải giảm tốc độ bao nhiêu.

Trong các thiết kế khác, không có tín hiệu rõ ràng. FAST TCP đo độ trễ vòng và dùng số liệu đó làm tín hiệu để tránh tắc nghẽn (Wei et al., 2006 ). Cuối cùng, dưới dạng kiểm soát tắc nghẽn phổ biến nhất trong Internet ngày nay, TCP với bộ định tuyến thả xuống hoặc RED, mất gói tin được suy ra và dùng để báo hiệu rằng mạng đã bị tắc nghẽn. Có nhiều biến thể của dạng TCP này, bao gồm TCP CUBIC, được dùng trong Linux (

<table><tr><td>Protocol</td><td>Signal</td><td>Explicit?</td><td>Precise?</td></tr><tr><td>XCP</td><td>Rate to use</td><td>Yes</td><td>Yes</td></tr><tr><td>TCP with ECN</td><td>Congestion warning</td><td>Yes</td><td>No</td></tr><tr><td>FAST TCP</td><td>End-to-end delay</td><td>No</td><td>Yes</td></tr><tr><td>Compound TCP</td><td>Packet loss &amp; end-to-end delay</td><td>No</td><td>Yes</td></tr><tr><td>CUBIC TCP</td><td>Packet loss</td><td>No</td><td>No</td></tr><tr><td>TCP</td><td>Packet loss</td><td>No</td><td>No</td></tr></table>

Hình 6-23. Tín hiệu của một số giao thức điều khiển tắc nghẽn.

Nếu một tín hiệu rõ ràng và chính xác được đưa ra, đơn vị vận tải có thể sử dụng tín hiệu đó để điều chỉnh tốc độ của nó theo điểm hoạt động mới. Ví dụ, nếu XCP cho người gửi biết tốc độ cần sử dụng, người gửi có thể chỉ cần sử dụng tốc độ đó. Tuy nhiên, trong các trường hợp khác, một số phỏng đoán có liên quan. Trong trường hợp không có tín hiệu tắc nghẽn, người gửi nên tăng tốc độ của họ. Khi có tín hiệu tắc nghẽn, người gửi nên giảm tốc độ của họ. Cách tăng hoặc giảm tốc độ được đưa ra bởi một luật kiểm soát. Những luật này có ảnh hưởng lớn đến hiệu suất.

Chiu và Jain (1989) đã nghiên cứu trường hợp phản hồi tắc nghẽn nhị phân và kết luận rằng AIMD (Additive Increase Multiplicative Reduction) là luật điều khiển thích hợp để đi đến điểm hoạt động hiệu quả và công bằng. Để lập luận trường hợp này, họ xây dựng một lập luận bằng đồ thị cho trường hợp đơn giản của hai kết nối cạnh tranh băng thông của một liên kết duy nhất. Đồ thị trong Hình 6-24 cho thấy băng thông được phân bổ cho người dùng 1 trên trục x và cho người dùng 2 trên trục y.

tổng phân bổ của chúng đi qua đường này.Phần giao của các đường này là điểm hoạt động mong muốn, khi cả hai người dùng có cùng băng thông và tất cả băng thông mạng được sử dụng.

![](images/cec6e0eee576936f1d93315c4ce0087d8d28ccfa362d3a914be020e0f51d07cc.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Băng thông của người dùng 1 | Băng thông của người dùng 2 |
| ------------------ | ------------------ |
| 0 | 0 |
| 100 | 100 |
</details>

Hình 6-24. Điều chỉnh băng thông cộng và nhân.

Hãy xem xét điều gì sẽ xảy ra từ một số phân bổ ban đầu nếu cả người dùng 1 và người dùng 2 tăng thêm băng thông tương ứng theo thời gian. Ví dụ, mỗi người dùng có thể tăng tỷ lệ gửi của họ lên 1 Mbps mỗi giây. Cuối cùng, điểm vận hành đi qua đường hiệu quả và cả hai người dùng nhận được một tín hiệu tắc nghẽn từ mạng. Ở giai đoạn này, họ phải giảm phân bổ của họ. Tuy nhiên, giảm thêm sẽ chỉ khiến họ dao động dọc theo đường phụ. Tình huống này được minh họa trong Hình 6-24. Hành vi sẽ giữ cho điểm vận hành gần với hiệu quả, nhưng nó sẽ không nhất thiết phải công bằng.

Tương tự, hãy xem xét trường hợp khi cả hai người dùng tăng băng thông của họ theo thời gian cho đến khi họ nhận được tín hiệu tắc nghẽn. Ví dụ, người dùng có thể tăng tốc độ gửi của họ lên 10% mỗi giây. Nếu sau đó họ giảm tốc độ gửi theo nhân, điểm hoạt động của người dùng sẽ chỉ dao động dọc theo một đường nhân. Hành vi này cũng được thể hiện trong Hình 6-24. Đường nhân có độ dốc khác với đường cộng. (Nó chỉ đến gốc, trong khi đường cộng có góc 45 độ ). Nhưng nếu không thì cũng không tốt hơn. Trong cả hai trường hợp, người dùng sẽ hội tụ về tốc độ gửi tối ưu vừa công bằng vừa hiệu quả.

Giờ hãy xem xét trường hợp người dùng tăng phụ thuộc vào việc phân bổ băng thông của họ và sau đó giảm phụ thuộc vào việc tăng mật độ khi có tín hiệu tắc nghẽn. Hành vi này là định luật điều khiển AIMD, và nó được thể hiện trong Hình 6-25. Có thể thấy rằng con đường được tìm thấy bởi hành vi này hội tụ về điểm tối ưu vừa công bằng vừa hiệu quả. Sự hội tụ này xảy ra bất kể điểm bắt đầu là gì, khiến cho AIMD trở nên hữu ích rộng rãi. Cũng với lập luận trên, sự kết hợp duy

AIMD là luật điều khiển được sử dụng bởi TCP, dựa trên đối số này và một đối số ổn định khác (rằng nó rất dễ dàng để lái mạng vào tắc nghẽn và

![](images/5f5c982921251e849214ba12f972fa1ba4be41517ec47acbc2423f6c96b06450.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Băng thông của người dùng 1 | Băng thông của người dùng 2 |
| ------------------ | ------------------ |
| 0 | 0 |
| 100% | 100% |
</details>

Hình 6-25. Luật điều khiển tăng nhân giảm (AIMD).

khó phục hồi, nên chính sách tăng nên nhẹ nhàng và chính sách giảm nên mạnh mẽ).

Mục 6.5, chúng ta sẽ mô tả chi tiết cách TCP thực hiện luật điều khiển AIMD để điều chỉnh tốc độ gửi và kiểm soát tắc nghẽn. Nhiệm vụ này khó hơn ta tưởng, vì tốc độ được đo trong một khoảng thời gian nào đó và lưu lượng bị gián đoạn. Thay vì điều chỉnh tốc độ trực tiếp, một chiến lược thường được dùng trong thực tế là điều chỉnh kích thước của cửa sổ trượt. TCP sử dụng chiến lược này. Nếu kích thước cửa sổ là W và thời gian khứ hồi là RTT, thì tốc độ tương đương là W/RTT. Chiến lược này dễ kết hợp với điều khiển luồng, vốn đã dùng cửa sổ, và có lợi thế là người gửi tiến hành các gói tin bằng cách sử dụng các lời cảm ơn, và do đó làm chậm một RTT nếu nó ngừng nhận các báo cáo về các gói tin rời khỏi mạng.

Vấn đề cuối cùng là có thể có nhiều giao thức vận tải khác nhau gửi lưu lượng vào mạng. Điều gì sẽ xảy ra nếu các giao thức khác nhau cạnh tranh với các luật điều khiển khác nhau để tránh tắc nghẽn? Phân bổ băng thông không bằng nhau, đó là điều xảy ra. Vì TCP là hình thức kiểm soát tắc nghẽn thống trị trong Internet, nên có áp lực đáng kể từ cộng đồng đối với các giao thức vận tải mới được thiết kế sao cho chúng cạnh tranh công bằng với nó. Các giao thức truyền phát trực tuyến ban đầu gây ra vấn đề do giảm thông lượng TC

# 6.3.3 Sự cố không dây

Giao thức vận chuyển như TCP thực hiện kiểm soát tắc nghẽn nên độc lập với các công nghệ lớp mạng và liên kết cơ bản. Đó là một lý thuyết tốt, nhưng trong thực tế có những vấn đề với mạng không dây. Vấn đề chính là mất gói tin thường được sử dụng như một tín hiệu tắc nghẽn, bao gồm cả TCP như chúng ta có

Mạng không dây mất gói tin mọi lúc do lỗi truyền dẫn. Chúng chỉ không đáng tin cậy như mạng có dây.

Với luật điều khiển AIMD, thông lượng cao đòi hỏi mức độ tổn thất gói tin rất nhỏ. Các phân tích của Padhye et al. (1998) cho thấy thông lượng tăng lên theo căn bậc hai nghịch đảo của tỷ lệ tổn thất gói tin. Điều này có nghĩa là trong thực tế, tỷ lệ tổn thất đối với các kết nối TCP nhanh là rất nhỏ; 1% là tỷ lệ tổn thất vừa phải, và đến thời điểm tỷ lệ tổn thất đạt 10% thì kết nối đã ngừng hoạt động một cách hiệu quả. Tuy nhiên, đối với các

Để hoạt động tốt, tổn thất gói tin duy nhất mà thuật toán kiểm soát tắc nghẽn nên quan sát là tổn thất do băng thông không đủ, không phải tổn thất do lỗi truyền dẫn. Một giải pháp cho vấn đề này là che giấu tổn thất không dây bằng cách truyền lại qua liên kết không dây. Lấy thí dụ, 802.11 dùng giao thức stop-and-wait (dừng-và-chờ) để gửi mỗi khung, thử lại việc truyền nhiều lần nếu cần thiết, trước khi báo cáo tổn thất gói tin cho lớp cao hơn. Trong trường hợp thông thường, mỗi gói tin được gửi mặc dù lỗi truyền dẫn thoáng qua không hiển thị cho lớp cao hơn.

Hình 6-26 cho thấy một đường dẫn có liên kết không dây và có dây, sử dụng chiến lược che giấu. Có hai khía cạnh cần lưu ý. Thứ nhất, người gửi không nhất thiết phải biết đường dẫn bao gồm liên kết không dây, vì tất cả những gì họ thấy là liên kết có dây mà nó được gắn vào. Các đường dẫn Internet không đồng nhất và không có phương pháp chung nào để người gửi biết loại liên kết nào bao gồm đường dẫn. Điều này làm phức tạp vấn đề kiểm soát tắc nghẽn, vì không có cách dễ dàng nào để sử dụng một giao thức cho liên

![](images/9ee53a04e84cfdd966030b727ad22bcbc7b2532bc9af48bb24a014d87d4b69ce.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
Người gửi["Người gửi"] -->|Liên kết có dây| Bộ định tuyến1["Bộ định tuyến"]
Router1 -->|Liên kết không dây| Bộ định tuyến2["Bộ định tuyến"]
Router2 -.-> Bộ thu["Bộ thu"]
Router1 -.-> Packet["Truyền lại lớp liên kết (mất = lỗi truyền)"]
Gói tin -->|Xuất phát với điều khiển tắc nghẽn từ đầu đến cuối (mất = tắc nghẽn)| Người gửi
```
</details>

Hình 6-26. Kiểm soát tắc nghẽn trên đường dẫn với liên kết không dây

Khía cạnh thứ hai là một câu đố. Hình vẽ cho thấy hai cơ chế bị tổn thất chi phối: truyền lại khung lớp liên kết và kiểm soát tắc nghẽn lớp vận chuyển. Câu đố là làm thế nào hai cơ chế này có thể cùng tồn tại mà không bị nhầm lẫn. Suy cho cùng, một tổn thất chỉ nên khiến một cơ chế hành động bởi vì nó hoặc là lỗi truyền dẫn hoặc tín hiệu tắc nghẽn. Không thể là cả hai. Nếu cả hai cơ chế đều không hoạt động, thì chúng ta sẽ không thể giải quyết vấn đề này.

Khi các cơ chế hoạt động (bằng cách truyền lại khung và làm chậm tốc độ gửi ), chúng ta sẽ quay lại với vấn đề ban đầu về các phương tiện vận chuyển chạy quá chậm qua các liên kết không dây. Hãy xem xét câu đố này một lúc và xem liệu bạn có thể giải quyết nó hay không.

Giải pháp là hai cơ chế hoạt động ở các khoảng thời gian khác nhau. Việc truyền lại lớp liên kết xảy ra theo thứ tự từ micro giây đến mili giây đối với các liên kết không dây như 802.11. Bộ đếm thời gian tổn thất trong các giao thức vận chuyển cháy theo thứ tự mili giây đến giây. Sự khác biệt là ba bậc độ lớn. Điều này cho phép các liên kết không dây phát hiện tổn thất khung và truyền lại khung để sửa lỗi truyền tải từ lâu trước khi thực thể vận chuyển suy ra tổn thất gói tin.

Chiến lược che mặt đủ để cho hầu hết các giao thức vận chuyển chạy tốt trên hầu hết các liên kết không dây. Tuy nhiên, nó không phải luôn luôn là một giải pháp phù hợp. Một số liên kết không dây có thời gian khứ hồi dài, như vệ tinh. Đối với các liên kết này, phải sử dụng các kỹ thuật khác để che mặt mất, như FEC (Chỉnh sửa lỗi chuyển tiếp), hoặc giao thức vận chuyển phải sử dụng tín hiệu không mất để kiểm soát tắc nghẽn.

Vấn đề thứ hai với kiểm soát tắc nghẽn đối với liên kết không dây là dung lượng thay đổi. Tức là dung lượng của liên kết không dây thay đổi theo thời gian, đôi khi đột ngột, khi các nút di chuyển và tỷ lệ tín hiệu/nhiễu thay đổi theo điều kiện kênh thay đổi. Điều này không giống như liên kết có dây có dung lượng cố định. Giao thức vận chuyển phải thích ứng với dung lượng thay đổi của liên kết không dây, nếu không nó sẽ làm cong mạng hoặc không sử dụng dung lượng sẵn có.

Một giải pháp khả dĩ cho vấn đề này đơn giản là đừng lo lắng về nó. Chiến lược này khả thi vì các thuật toán kiểm soát tắc nghẽn phải xử lý trường hợp người dùng mới vào mạng hoặc người dùng hiện tại thay đổi tốc độ gửi. Mặc dù dung lượng của các liên kết có dây là cố định, hành vi thay đổi của người dùng khác tự nó là sự thay đổi băng thông có sẵn cho một người dùng nhất định. Như vậy có thể chạy TCP đơn giản trên một đường dẫn với một liên kết không dây 802.11 và đạt được hiệu suất hợp lý.

Tuy nhiên, khi có nhiều biến đổi không dây, giao thức vận chuyển được thiết kế cho các liên kết có dây có thể gặp khó khăn trong việc theo kịp và cung cấp hiệu suất kém. Giải pháp trong trường hợp này là giao thức vận chuyển được thiết kế cho các liên kết không dây. Một thiết lập đặc biệt khó khăn là mạng lưới không dây, trong đó nhiều liên kết không dây can thiệp phải được vượt qua, các tuyến đường thay đổi do tính di động, và có rất nhiều tổn thất. Nghiên cứu trong lĩnh vực này đang được tiến hành. Xem Li et al. (2009) để biết một ví dụ về thiết kế giao thức vận chuyển không dây.

# 6.4 GIAO THỨC VẬN CHUYỂN INTERNET: UDP

Internet có hai giao thức chính trong lớp vận chuyển, một giao thức không kết nối và một giao thức hướng kết nối. Các giao thức bổ sung cho nhau. Giao thức không kết nối là UDP. Nó gần như không làm gì ngoài việc gửi các gói tin giữa các ứng dụng, cho phép các ứng dụng xây dựng các giao thức riêng của chúng trên đầu như

cần thiết. Giao thức hướng kết nối là TCP. Nó làm hầu hết mọi thứ. Nó tạo kết nối và tăng độ tin cậy với truyền lại, cùng với kiểm soát dòng chảy và kiểm soát tắc nghẽn, tất cả thay mặt cho các ứng dụng sử dụng nó.

Trong phần sau, chúng ta sẽ nghiên cứu UDP và TCP. Chúng ta sẽ bắt đầu với UDP bởi vì nó đơn giản nhất. Chúng ta cũng sẽ xem xét hai cách sử dụng UDP. Vì UDP là một giao thức lớp vận chuyển thường chạy trong hệ điều hành và các giao thức sử dụng UDP thường chạy trong không gian người dùng, những cách sử dụng này có thể được coi là ứng dụng. Tuy nhiên, các kỹ thuật họ sử dụng là hữu ích cho nhiều ứng dụng và được coi là thuộc về một dịch vụ vận chuyển, vì vậy chúng tôi sẽ bao gồm chúng ở đây.

# 6.4.1 Giới thiệu về UDP

Bộ giao thức Internet hỗ trợ một giao thức vận chuyển không kết nối được gọi là UDP (Giao thức dữ liệu người dùng). UDP cung cấp một cách để ứng dụng gửi sơ đồ IP đóng gói mà không cần thiết lập kết nối. UDP được mô tả trong RFC 768.

UDP truyền đoạn bao gồm một phần đầu 8 byte theo sau là trọng tải. Phần đầu được hiển thị trong hình 6-27. Hai cổng phục vụ để nhận diện điểm cuối trong máy nguồn và máy đích. Khi gói tin UDP đến, trọng tải của nó được chuyển cho tiến trình gắn vào cổng đích. Sự gắn kết này xảy ra khi nguyên thủy BIND hay cái gì tương tự được dùng, như ta thấy trong hình 6-6 cho TCP (quá trình liên kết giống với UDP ). Hãy nghĩ về cổng như hộp thư mà ứng dụng có thể thuê để nhận gói tin. Ta sẽ nói thêm về chúng khi mô tả TCP, cũng dùng cổng. Thực ra, giá trị chính của UDP hơn chỉ dùng IP thô là bổ sung cổng nguồn và cổng đích. Không có trường cổng, lớp vận chuyển sẽ không biết phải làm gì với mỗi gói tin đến. Với chúng, nó truyền đoạn nhúng cho ứng dụng đúng.

![](images/2f188355b6d0433e309b32c177fd4acfeae746fad0306ec9583d35d2f937c935.jpg)

<chi tiết>
<summary>text_image</summary>

32 Bit
Cổng nguồn Cổng đích
UDP tổng kiểm tra UDP
</details>

Hình 6-27. Tiêu đề UDP.

Cổng nguồn là cần thiết khi trả lời phải được gửi lại cho nguồn. Bằng cách sao chép trường cổng nguồn từ đoạn tới vào trường cổng đích của đoạn đi, tiến trình gửi trả lời có thể xác định tiến trình nào trên máy gửi để nhận nó.

Trường độ dài UDP bao gồm phần đầu 8 byte và dữ liệu. Độ dài tối thiểu là 8 byte, để bao trùm phần đầu. Độ dài tối đa là 65.515 byte, mà

là thấp hơn số lớn nhất sẽ phù hợp với 16 bit vì kích thước giới hạn trên gói IP.

Một Checksum tuỳ chọn cũng được cung cấp để tăng độ tin cậy. Nó tổng hợp phần đầu, dữ liệu, và một giả phần đầu IP. Khi thực hiện tính toán này, trường Checksum được đặt thành 0 và trường dữ liệu được thêm một byte 0 nếu chiều dài của nó là số lẻ. Thuật toán tổng kiểm chỉ đơn giản là cộng tất cả các từ 16-bit trong phần bù của một người và lấy phần bù của tổng. Kết quả là, khi người nhận thực hiện tính toán trên toàn bộ đoạn, bao gồm cả trường Checksum, kết quả nên là 0. Nếu tổng kiểm không được tính, nó được lưu trữ dưới dạng 0, vì do trùng khớp ngẫu nhiên giữa số bù của một người, một số 0 thực được tính được lưu trữ dưới dạng tất cả các số 1. Tuy nhiên, tắt nó đi là ngu ngốc trừ khi chất lượng dữ liệu không quan trọng (ví dụ, đối với lời nói số hoá).

Phần đầu giả cho trường hợp IPv4 được hiển thị trong Hình 6-28. Nó chứa địa chỉ IPv4 32-bit của máy nguồn và máy đích, số giao thức cho UDP (17), và số byte cho đoạn UDP (bao gồm phần đầu ). Nó khác nhau nhưng tương tự với IPv6. Bao gồm phần đầu giả trong tính tổng kiểm tra UDP giúp phát hiện gói tin được gửi sai, nhưng bao gồm nó cũng vi phạm hệ thống phân cấp giao thức vì địa chỉ IP trong nó thuộc về lớp I

![](images/79adca22f2181d6295cbb19c5aa851507de5e1c58cebb61f934f3813b7f68317.jpg)

<chi tiết>
<summary>text_image</summary>

32 Bit
Địa chỉ nguồn
Địa chỉ đích
0 0 0 0 0 0 0 Giao thức = 17 chiều dài UDP
</details>

Hình 6-28. Phần đầu giả IPv4 có trong tổng kiểm tra UDP.

Có lẽ nên đề cập rõ ràng một số điều UDP không làm. Nó không điều khiển luồng, điều khiển tắc nghẽn, hay truyền lại khi nhận một đoạn sai. Tất cả những điều đó phụ thuộc vào tiến trình người dùng. Điều nó làm là cung cấp một giao diện cho giao thức IP với tính năng thêm của tách kênh nhiều tiến trình sử dụng các cổng và tùy chọn phát hiện lỗi đầu cuối. Đó là tất cả những gì nó làm.

Đối với ứng dụng cần kiểm soát chính xác luồng gói tin, kiểm soát lỗi, hay thời gian, UDP cung cấp đúng những gì bác sĩ yêu cầu. Một vùng đặc biệt hữu ích là trong tình huống máy phục vụ khách. Thường thì máy khách gửi một yêu cầu ngắn đến máy phục vụ và mong đợi trả lời ngắn. Nếu yêu cầu hoặc trả lời ngắn, thì máy phục vụ khách sẽ không trả lời.

bị mất, trình khách có thể tạm dừng và thử lại. Không chỉ mã đơn giản, mà còn yêu cầu ít thông điệp hơn (mỗi hướng một thông điệp) so với giao thức yêu cầu thiết lập ban đầu như TCP.

Một ứng dụng dùng UDP theo cách này là DNS (Hệ thống Tên Miền) mà chúng ta sẽ nghiên cứu trong Chương 7. Nói ngắn gọn, một chương trình cần tra tìm địa chỉ IP của một số tên máy, ví dụ www.cs.berkeley.edu, có thể gửi gói tin UDP chứa tên máy đến một máy phục vụ DNS. Máy phục vụ trả lời gói tin UDP chứa địa chỉ IP của máy. Không cần thiết lập trước và không cần phát hành sau đó. Chỉ cần hai tin nhắn đi qua mạng.

# 6.4.2 Cuộc gọi thủ tục từ xa

Theo một nghĩa nào đó, gửi một tin nhắn đến một máy chủ ở xa và nhận được câu trả lời lại rất giống với việc thực hiện một cuộc gọi hàm trong ngôn ngữ lập trình. Trong cả hai trường hợp, bạn bắt đầu với một hoặc nhiều tham số và bạn nhận được kết quả. Quan sát này đã khiến mọi người cố gắng sắp xếp các tương tác yêu cầu-phản hồi trên mạng dưới dạng các cuộc gọi thủ tục. Sự sắp xếp như vậy làm cho các ứng dụng mạng dễ lập trình hơn và quen thuộc hơn để xử lý. Ví dụ, chỉ cần tưởng tượng một thủ tục có tên get\ IP\ address (máy chủ\ name) hoạt động bằng cách gửi gói UDP đến máy chủ DNS và chờ trả lời, tính thời gian và thử lại nếu không có trả lời đủ nhanh. Bằng cách này, tất cả các chi tiết của mạng có thể được ẩn khỏi lập trình viên.

Birrell và Nelson (1984) đã thực hiện công việc chủ chốt trong lĩnh vực này. Tóm lại, điều Birrell và Nelson đề xuất là cho phép các chương trình gọi thủ tục ở các máy chủ từ xa. Khi một quá trình trên máy 1 gọi thủ tục trên máy 2, quá trình gọi trên máy 1 bị đình chỉ và việc thực hiện thủ tục đã gọi diễn ra trên máy 2. Thông tin có thể được chuyển từ người gọi đến callee trong các tham số và có thể quay lại trong kết quả thủ tục. Không có thông điệp nào được truyền đi đối với lập trình viên ứng dụng. Kỹ thuật này được gọi là RPC (Remote Procedure Call-Cuộc gọi thủ tục từ xa) và đã trở thành nền tảng cho nhiều ứng dụng mạng. Theo truyền thống, thủ tục gọi được gọi là máy khách và thủ tục được gọi được gọi là máy chủ, và chúng ta cũng sẽ sử dụng những tên này ở đây.

Ý tưởng đằng sau RPC là làm cho một cuộc gọi thủ tục từ xa càng giống một cuộc gọi cục bộ càng tốt. Ở dạng đơn giản nhất, để gọi một thủ tục từ xa, chương trình khách phải được ràng buộc với một thủ tục thư viện nhỏ, gọi là mẩu máy khách, đại diện cho thủ tục máy chủ trong không gian địa chỉ của khách. Tương tự, máy chủ được ràng buộc với một thủ tục gọi là mẩu máy chủ. Những thủ tục này che giấu sự thật rằng cuộc gọi thủ tục từ máy khách đến máy chủ không phải là cục bộ.

Các bước thực tế trong việc tạo một RPC được hiển thị trong Hình 6-29. Bước 1 là khách hàng gọi cuống khách hàng. Cuộc gọi này là một cuộc gọi thủ tục cục bộ, với các tham số được đẩy vào ngăn xếp theo cách thông thường. Bước 2 là cuống khách hàng đóng gói các tham số thành một tin nhắn và thực hiện một cuộc gọi hệ thống để gửi tin nhắn. Đóng gói các tham số được gọi là sắp xếp. Bước 3 là hệ điều hành gửi các thông số của khách hàng vào ngăn xếp. Bước 4 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 5 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp. Bước 6 là hệ thống gửi các thông số của khách hàng vào ngăn xếp.

tin nhắn từ máy khách đến máy chủ. Bước 4 là hệ điều hành chuyển gói tin đến tới mẩu máy chủ. Cuối cùng, bước 5 là mẩu máy chủ gọi thủ tục máy chủ với các tham số không được trộn lẫn. Trả lời theo cùng một đường theo hướng khác.

![](images/b0dd6cd9661ac6b484b4a2b251b53438f9d7bfe58c09ef9e03c7238b5e76ce0b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
subgraph_Client_CPU["CPU khách"]
A["Khách hàng"] -->|1| B["Sơ khai khách hàng"]
B -->|2| C["Hệ điều hành"]
kết thúc
subgraph_Server_CPU["CPU máy chủ"]
D["Server"] --|5| E["sơ khai máy chủ"]
E -->|4| F["Hệ điều hành"]
kết thúc
C -->|3| G["Mạng"]
E -->|4| G
kiểu Client_CPU điền:#f9f,đột quỵ:#333
kiểu Server_CPU điền:#bbf,đột quỵ:#333
```
</details>

Hình 6-29. Các bước thực hiện một cuộc gọi quy trình từ xa. Các mẩu thông tin được tô đậm.

Mục chính cần ghi chú ở đây là thủ tục máy khách, được ghi bởi người dùng, chỉ gọi thủ tục thông thường (tức là cục bộ) cho mẩu máy khách, có cùng tên với thủ tục máy phục vụ. Vì thủ tục máy khách và mẩu máy khách nằm trong cùng một vùng địa chỉ, tham số được truyền qua theo cách thông thường. Tương tự, thủ tục máy phục vụ được gọi bằng thủ tục trong vùng địa chỉ của nó với tham số nó cần. Đối với thủ tục máy phục vụ, không có gì bất thường. Bằng cách này, thay vì V/R được thực hiện trên ổ cắm, thông tin liên lạc mạng được thực hiện bằng cách giả gọi thủ tục thông thường.

Mặc dù RPC có vẻ đẹp khái niệm, nhưng có vài con rắn ẩn dưới cỏ. Một con rắn lớn là việc sử dụng tham số con trỏ. Bình thường, chuyển con trỏ tới một thủ tục không phải là vấn đề. Thủ tục được gọi có thể sử dụng con trỏ theo cách mà người gọi có thể, vì cả hai thủ tục đều sống trong cùng một không gian địa chỉ ảo. Với RPC, con trỏ chuyển qua là không thể, vì máy khách và máy chủ ở hai không gian địa chỉ khác nhau.

Trong vài trường hợp, có thể dùng mẹo để chuyển con trỏ. Giả sử tham số đầu tiên là một con trỏ đến một số nguyên k. Mẩu máy khách có thể sắp xếp k và gửi nó đến máy phục vụ. Mẩu máy phục vụ sau đó tạo ra một con trỏ đến k và chuyển nó đến thủ tục máy phục vụ, đúng như nó mong đợi. Khi thủ tục máy phục vụ trả lại điều khiển cho mẩu máy phục vụ, cái sau gửi k trở lại cho máy khách, nơi mà k mới được sao chép qua cái cũ, chỉ trong trường hợp máy phục vụ thay đổi nó. Thực tế, chuỗi gọi tiêu chuẩn của gọi-theo-tham-sách đã được thay thế bằng gọi-theo-sao-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-lấy-l

Vấn đề thứ hai là trong những ngôn ngữ kiểu yếu, như C, hoàn toàn hợp pháp khi viết một thủ tục tính tích bên trong của hai vectơ (rãnh) mà không cần chỉ rõ một trong hai cái lớn đến mức nào. Mỗi cái có thể được chấm dứt bằng một giá trị đặc biệt chỉ được biết đến với các thủ tục gọi và gọi. Trong những trường hợp này, về cơ bản, mẩu khách hàng không thể sắp xếp các tham số: nó không có cách nào để xác định chúng lớn đến mức nào.

Vấn đề thứ ba là không phải lúc nào cũng có thể suy ra các kiểu tham số, thậm chí từ một đặc tả chính thức hay từ chính mã. Một ví dụ là printf, có thể có bất kỳ số tham số nào (ít nhất một tham số) và các tham số có thể là một hỗn hợp tùy ý của các số nguyên, số ngắn, số dài, ký tự, chuỗi, số dấu phẩy động có độ dài khác nhau, và các kiểu khác. Cố gắng gọi printf như một thủ tục từ xa sẽ là không thể vì C quá cho phép. Tuy nhiên, một quy tắc nói rằng RPC có thể được sử dụng miễn là bạn không lập trình bằng C (hoặc C + +) sẽ không phổ biến với nhiều lập trình viên.

Vấn đề thứ tư liên quan đến việc sử dụng biến toàn cục. Thông thường, quy trình gọi và quy trình được gọi có thể liên lạc bằng cách sử dụng biến toàn cục (mặc dù đây không phải là một phương pháp tốt), ngoài việc liên lạc thông qua các tham số. Nhưng nếu quy trình được gọi được chuyển đến một máy tính từ xa, mã sẽ bị lỗi vì các biến toàn cục không còn được chia sẻ nữa.

Những vấn đề này không có nghĩa là cho rằng RPC là vô vọng.Trên thực tế, nó được sử dụng rộng rãi, nhưng một số hạn chế là cần thiết để làm cho nó hoạt động tốt trong thực tế.

Về giao thức lớp vận chuyển, UDP là một cơ sở tốt để thực hiện RPC. Cả yêu cầu và đáp ứng có thể được gửi như một gói tin UDP riêng lẻ trong trường hợp đơn giản nhất, và thao tác có thể nhanh. Tuy nhiên, một thực hiện phải bao gồm máy khác. Vì yêu cầu hay đáp ứng có thể bị mất, ứng dụng khách phải giữ bộ đếm thời gian để truyền lại yêu cầu. Ghi chú rằng đáp ứng đóng vai trò là sự xác nhận ngầm cho yêu cầu, vì thế yêu cầu không cần được xác nhận riêng. Đôi khi tham số hay kết quả có thể lớn hơn kích cỡ gói tin UDP tối đa, trong trường hợp này cần một giao thức nào đó để gửi các thư lớn thành từng phần và lắp ráp chúng lại một cách đúng đắn. Nếu nhiều yêu cầu và đáp ứng có thể trùng nhau (như trong trường hợp lập trình đồng thời), cần một định danh để khớp yêu cầu với đáp ứng.

Một quan ngại cấp cao hơn là thao tác có thể không có tính idempotent (tức là an toàn để lặp lại) Trường hợp đơn giản là thao tác idempotent như yêu cầu và trả lời DNS. Trình khách có thể truyền lại một cách an toàn những yêu cầu này nhiều lần nữa và nhiều lần nữa nếu không có trả lời. Không quan trọng là máy chủ không nhận được yêu cầu, hay là trả lời đã bị mất. Câu trả lời, khi nó cuối cùng đến, sẽ giống nhau (giả sử cơ sở dữ liệu DNS không được cập nhật trong lúc đó ). Tuy nhiên, không phải mọi thao tác đều là idempotent, ví dụ, vì chúng có tác dụng phụ quan trọng như tăng bộ đếm. RPC cho các thao tác này đòi hỏi ngữ nghĩa mạnh hơn để khi lập trình viên gọi một thủ tục, nó không được thực hiện nhiều lần. Trong trường hợp này, có thể cần thiết thiết lập một kết nối TCP và gửi yêu cầu qua nó thay vì sử dụng UDP.

# 6.4.3 Giao thức truyền tải thời gian thực

RPC máy chủ khách hàng là một lĩnh vực trong đó UDP được sử dụng rộng rãi. Một lĩnh vực khác là cho các ứng dụng đa phương tiện thời gian thực. Đặc biệt, khi radio Internet, điện thoại Internet, âm nhạc theo yêu cầu, hội nghị truyền hình, video theo yêu cầu và các ứng dụng đa phương tiện khác trở nên phổ biến hơn, mọi người đã phát hiện ra rằng mỗi ứng dụng đang tái phát minh ít nhiều cùng một giao thức vận chuyển thời gian thực. Dần dần, rõ ràng là có một giao thức vận chuyển thời gian thực chung cho nhiều ứng dụng sẽ

Như vậy RTP (Giao thức vận chuyển thời gian thực) ra đời. Nó được mô tả trong RFC 3550 và hiện đang được sử dụng rộng rãi cho các ứng dụng đa phương tiện. Chúng ta sẽ mô tả hai khía cạnh của vận chuyển thời gian thực. Thứ nhất là giao thức RTP để vận chuyển dữ liệu âm thanh và video trong các gói tin. Thứ hai là quá trình xử lý diễn ra, chủ yếu ở đầu thu, để phát âm thanh và video đúng thời điểm. Các chức năng này phù hợp với ngăn xếp giao thức như được hiển thị

![](images/c952631a5aab1f83399ae9580fa842a239871a63a63670e8bf99438f5e71fa9f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Không gian người dùng"] --> B["Ứng dụng đa phương tiện"]
B --> C["RTP"]
C --> D["Giao diện ổ cắm"]
E["Hạt nhân hệ điều hành"] --> F["UDP"]
E --> G["IP"]
E --> H["Ethernet"]
```
</details>

![](images/672bc48cf3d08574636e50bd7eb63a77ad93512b84fa58e05539e0f8a952a14b.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tiêu đề Ethernet"] --> B["Tiêu đề IP"]
B --> C["Tiêu đề UDP"]
C --> D["Tiêu đề RTP"]
D --> E["tải trọng RTP"]
E --> F["tải trọng UDP"]
F --> G["IP tải trọng"]
G --> H["Tải trọng Ethernet"]
kiểu A điền:#ccc,đột quỵ:#333
kiểu B điền:#ccc,đột quỵ:#333
kiểu C điền:#ccc,đột quỵ:#333
kiểu D điền:#ccc,đột quỵ:#333
kiểu E điền:#ccc,đột quỵ:#333
kiểu F điền:#ccc,đột quỵ:#333
kiểu G điền:#ccc,đột quỵ:#333
kiểu H điền:#ccc,đột quỵ:#333
```
</details>

Hình 6-30. (a) Vị trí của RTP trong ngăn xếp giao thức. (b) Lồng ghép các gói tin.

RTP thường chạy trong không gian người dùng qua UDP (trong hệ điều hành ). Nó hoạt động như sau. Ứng dụng đa phương tiện bao gồm nhiều luồng âm thanh, video, văn bản, và có thể các luồng khác. Chúng được đưa vào thư viện RTP, nằm trong không gian người dùng cùng với ứng dụng. Thư viện này ghép các luồng và mã hoá chúng trong gói tin RTP, mà nó chèn vào ổ cắm. Ở phía hệ điều hành của ổ cắm, gói tin UDP được tạo ra để bọc gói tin RTP và được trao cho IP để truyền qua một liên kết như Ethernet. Quá trình ngược xảy ra ở đầu nhận. Ứng dụng đa phương tiện cuối cùng nhận dữ liệu đa phương tiện từ thư viện RTP. Nó chịu trách nhiệm phát phương tiện. Ngăn xếp giao thức cho tình trạng này được hiển thị trong Hình 6-30 (a ). Lồng gói tin được hiển thị trong Hình 6-30 (b).

Như một hệ quả của thiết kế này, nó là một chút khó khăn để nói RTP lớp nào là trong. Kể từ khi nó chạy trong không gian người dùng và được liên kết với chương trình ứng dụng, nó chắc chắn trông giống như một giao thức ứng dụng. Mặt khác, nó là một giao thức chung, độc lập ứng dụng chỉ cung cấp phương tiện vận chuyển, vì vậy nó cũng trông giống như

Có lẽ mô tả tốt nhất là nó là một giao thức vận chuyển mà chỉ xảy ra để được thực hiện trong lớp ứng dụng, đó là lý do tại sao chúng tôi đang bao gồm nó trong chương này.

# RTP—Giao thức truyền tải thời gian thực

Chức năng cơ bản của RTP là ghép nhiều luồng dữ liệu thời gian thực vào một luồng gói tin UDP. Luồng UDP có thể được gởi đến một đích đến (liên lạc) hay nhiều đích đến (đa điểm ). Vì RTP chỉ dùng UDP thường, các gói tin của nó không được bộ định tuyến xử lý đặc biệt, trừ khi bật một số tính năng chất lượng dịch vụ IP thường. Đặc biệt, không có sự bảo đảm đặc biệt về việc gởi, và gói tin có thể bị mất, bị trì hoãn, bị hỏng, v. v.

Định dạng RTP có vài tính năng giúp bộ nhận làm việc với thông tin đa phương tiện. Mỗi gói tin được gởi trong luồng RTP được ghi số thứ nhất cao hơn người tiền nhiệm của nó. Việc ghi số này cho phép đích xác định có gói tin nào còn thiếu hay không. Thiếu gói tin, hành động tốt nhất cho đích là tùy vào ứng dụng. Có thể bỏ qua khung hình ảnh nếu gói tin đang mang dữ liệu hình ảnh, hoặc ước lượng giá trị còn thiếu bằng phép nội suy nếu gói tin đang mang dữ liệu âm thanh. Truyền lại không phải là một lựa chọn khả thi, vì gói tin truyền lại có lẽ sẽ đến quá trễ để có ích. Hệ quả là, RTP không có sự xác nhận, và không có cơ chế yêu cầu truyền lại.

Mỗi tải trọng RTP có thể chứa nhiều mẫu, và chúng có thể được mã hoá theo bất kỳ cách nào ứng dụng muốn.Để cho phép tương tác lẫn nhau, RTP xác định một số cấu hình (ví dụ, một luồng âm thanh), và cho mỗi cấu hình, nhiều định dạng mã hoá có thể được cho phép.Ví dụ, một luồng âm thanh có thể được mã hoá thành các mẫu PCM 8-bit ở 8 kHz sử dụng mã hoá delta, mã hoá dự đoán, mã hoá GSM, mã hoá MP3, v.v. RTP cung cấp một trường header trong đó nguồn có thể chỉ định mã hoá nhưng nếu không thì không tham gia vào cách mã hoá được thực hiện.

Một tiện ích khác mà nhiều ứng dụng thời gian thực cần đến là dấu thời gian. Ý tưởng ở đây là cho phép nguồn liên kết một dấu thời gian với mẫu đầu tiên trong mỗi gói. Dấu thời gian liên quan đến điểm bắt đầu luồng, nên chỉ có sự khác biệt giữa các dấu thời gian là đáng kể. Giá trị tuyệt đối không có ý nghĩa. Như chúng ta sẽ mô tả ngắn gọn, cơ chế này cho phép đích đến thực hiện một lượng nhỏ việc đệm và phát mỗi mẫu đúng số mili giây sau khi bắt đầu luồng, không phụ thuộc vào thời điểm gói chứa mẫu đến.

Dấu thời gian không chỉ làm giảm hiệu ứng của sự thay đổi độ trễ mạng, mà còn cho phép nhiều luồng được đồng bộ hoá với nhau. Ví dụ, một chương trình truyền hình kỹ thuật số có thể có một luồng video và hai luồng âm thanh. Hai luồng âm thanh có thể là cho phát sóng âm thanh nổi hoặc để xử lý phim với một bản nhạc gốc và một bản nhạc được lồng tiếng bằng ngôn ngữ địa phương, cho người xem một sự lựa chọn. Mỗi luồng đến từ một vật lý khác nhau

thiết bị, nhưng nếu chúng được định thời từ một bộ đếm duy nhất, chúng có thể được phát lại đồng bộ, ngay cả khi các luồng được truyền và/hoặc nhận hơi thất thường.

Tiêu đề RTP được minh hoạ trong Hình 6-31. Nó bao gồm ba từ 32-bit và một số phần mở rộng tiềm năng. Từ đầu tiên chứa trường Phiên bản, vốn đã ở 2. Hãy hy vọng phiên bản này rất gần với phiên bản cuối cùng vì chỉ còn lại một điểm mã (mặc dù 3 có thể được định nghĩa là phiên bản thực nằm trong một từ mở rộng).

![](images/bf0503f753e446a5288da473aad3850222526a998455a45f9a7eac519ebd00d4.jpg)

<chi tiết>
<summary>text_image</summary>

32 bit
Ver. P X CC M Loại tải Số thứ tự
Dấu thời gian
Định danh nguồn đồng bộ
Định danh nguồn đóng góp
</details>

Hình 6-31. Tiêu đề RTP.

Bít P chỉ ra gói tin đã được độn thành bội số của 4 byte. Byte độn cuối cùng cho biết đã thêm bao nhiêu byte. Bít X chỉ ra có một phần đầu mở rộng. Định dạng và ý nghĩa của phần đầu mở rộng không được xác định. Điều duy nhất được xác định là từ đầu tiên của phần mở rộng cho biết độ dài. Đây là cửa thoát cho mọi yêu cầu không lường trước.

Trường CC cho biết có bao nhiêu nguồn đóng góp, từ 0 đến 15 (xem bên dưới ). Bit M là bit đánh dấu đặc trưng cho ứng dụng. Nó có thể được dùng để đánh dấu đầu của khung hình, đầu của từ trong kênh âm thanh, hay cái gì khác mà ứng dụng hiểu. Trường kiểu Payload cho biết thuật toán mã hoá nào đã được dùng (v. d. âm thanh 8-bit không nén, MP3, v. v.) Vì mỗi gói tin mang trường này, mã hoá có thể thay đổi trong khi truyền. Số thứ tự chỉ là một bộ đếm được tăng lên trên mỗi gói tin RTP được gửi đi. Nó được dùng để phát hiện các gói tin bị mất.

Dấu vết thời gian được tạo bởi nguồn của luồng để ghi chú khi nào mẫu đầu tiên trong gói được tạo. Giá trị này có thể giúp giảm sự thay đổi thời gian, gọi là jitter, tại đầu thu bằng cách tách phát lại khỏi thời gian đến của gói. Định danh nguồn Đồng bộ hóa cho biết gói tin thuộc về luồng nào. Nó là phương pháp được dùng để ghép và tách nhiều luồng dữ liệu vào một

Cuối cùng, các định danh nguồn Đóng góp, nếu có, được sử dụng khi các bộ trộn có mặt trong phòng thu. Trong trường hợp đó, bộ trộn là nguồn đồng bộ và các luồng được trộn được liệt kê ở đây.

# RTCP—Giao thức điều khiển vận chuyển thời gian thực

RTP có một giao thức chị em nhỏ (giao thức anh chị em?) được gọi là RTCP (Giao thức điều khiển vận chuyển thời gian thực). nó được xác định cùng với RTP trong RFC 3550 và xử lý phản hồi, đồng bộ hoá, và giao diện người dùng. Nó không vận chuyển bất kỳ mẫu phương tiện nào.

Hàm đầu tiên có thể được dùng để cung cấp thông tin phản hồi về độ trễ, biến thiên độ trễ hay jitter, băng thông, tắc nghẽn, và các thuộc tính mạng khác cho nguồn. Thông tin này có thể được quá trình mã hóa dùng để tăng tốc độ dữ liệu (và cung cấp chất lượng tốt hơn) khi mạng đang hoạt động tốt, và để giảm tốc độ dữ liệu khi có vấn đề trong mạng. Bằng cách cung cấp thông tin phản hồi liên tục, thuật toán mã hóa có thể được điều chỉnh liên tục để cung cấp chất lượng tốt nhất có thể trong tình huống hiện thời. Lấy thí dụ, nếu băng thông tăng hay giảm trong khi truyền, thuật toán mã hóa có thể chuyển từ MP3 sang PCM 8-bit sang mã hóa delta theo yêu cầu. Trường kiểu Payload được dùng để cho đích biết thuật toán mã hóa nào được dùng cho gói tin hiện thời, để nó có thể thay đổi nó theo yêu cầu.

Một vấn đề liên quan đến việc cung cấp phản hồi là các báo cáo RTCP được gửi đến tất cả người tham gia. Đối với một ứng dụng đa dịch vụ với một nhóm lớn, băng thông được RTCP sử dụng sẽ nhanh chóng tăng lên. Để ngăn chặn điều này xảy ra, người gửi RTCP giảm tỷ lệ báo cáo của họ để tiêu thụ chung không quá 5% băng thông phương tiện. Để làm điều này, mỗi người tham gia cần biết băng thông phương tiện mà họ biết từ người gửi và số lượng người tham gia, mà họ ước tính bằng cách nghe

RTCP cũng xử lý đồng bộ hoá liên luồng.Vấn đề là các luồng khác nhau có thể sử dụng các đồng hồ khác nhau, với các độ hạt khác nhau và tốc độ trôi khác nhau.RTCP có thể được sử dụng để giữ cho chúng đồng bộ.

Cuối cùng, RTCP cung cấp một cách để đặt tên cho các nguồn khác nhau (ví dụ: trong văn bản ASCII). thông tin này có thể được hiển thị trên màn hình của người nhận để chỉ ra ai đang nói chuyện tại thời điểm đó.

Thông tin thêm về RTP có thể tìm thấy trong Perkins (2003).

# Phát bằng bộ đệm và kiểm soát jitter

Khi thông tin phương tiện đến đầu nhận, nó phải được phát vào thời điểm thích hợp. Nói chung, đây sẽ không phải là thời điểm mà gói tin RTP đến đầu nhận, vì gói tin sẽ mất một ít thời gian để đi qua mạng. Ngay cả khi gói tin được đưa vào với khoảng thời gian chính xác giữa chúng tại người gửi, chúng sẽ đến đầu nhận với thời gian tương đối khác nhau.

Ngay cả một lượng nhỏ jitter gói có thể gây ra các tạo tác phương tiện gây phân tâm, chẳng hạn như các khung video giật và âm thanh khó hiểu, nếu phương tiện chỉ đơn giản là phát khi nó đến.

Giải pháp cho vấn đề này là đệm các gói tin tại đầu nhận trước khi phát để giảm jitter. Ví dụ, trong Hình 6-32, chúng ta thấy một dòng gói tin được gửi đi với một lượng jitter đáng kể. Gói 1 được gửi từ máy chủ lúc t = 0 giây và đến máy khách lúc t = 1 giây. Gói 2 bị trễ hơn và mất 2 giây để đến. Khi gói tin đến, chúng được đệm trên máy khách.

![](images/074c866aec38c2ed4abf937c1177bcb67887db11e4e0ed89a009891982032469.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Nguồn bộ khởi hành"] - - > B ["1 2 3 4 5 6 7 8"]
C ["Bộ đóng gói đến bộ đệm"] - - > D ["1 2 3 4 5 6"]
E ["Bộ gói bị xoá khỏi bộ đệm"] - - > F ["1 2 3 4 5 6 7"]
G ["Thời gian trong bộ đệm"] --> H ["1 2 3 4 5 6 7"]
I["Khoảng cách khi phát lại"] --> J["8"]
```
</details>

Hình 6-32. Làm mịn luồng đầu ra bằng cách đệm các gói.

Tại thời điểm t = 10 giây, phát lại bắt đầu. Tại thời điểm này, gói tin từ 1 đến 6 đã được đệm để có thể gỡ bỏ chúng khỏi bộ đệm trong khoảng đồng nhất để phát trơn tru. Trong trường hợp chung, không cần thiết phải sử dụng khoảng đồng nhất vì nhãn thời gian RTP cho biết khi nào nên phát phương tiện.

Không may là gói tin 8 bị trễ quá nhiều đến nỗi không có sẵn khi khe phát hiện ra. Có hai lựa chọn. Gói tin 8 có thể bỏ qua và trình phát có thể chuyển tiếp sang gói tin tiếp theo. Một cách khác, phát lại có thể dừng cho đến khi gói tin 8 đến, tạo ra khoảng trống khó chịu trong nhạc hay phim. Trong ứng dụng truyền thông trực tiếp như cuộc gọi qua IP, gói tin thường bị bỏ qua. Ứng dụng trực tiếp không hoạt động tốt khi chờ. Trong ứng dụng truyền thông trực tiếp, trình phát có thể tạm dừng. Vấn đề này có thể được giảm bớt bằng cách trì hoãn thời gian bắt đầu nhiều hơn, bằng cách dùng bộ đệm lớn hơn. Với trình phát âm thanh hay video trực tiếp, bộ đệm khoảng 10 giây thường được dùng để đảm bảo trình phát nhận được mọi gói tin (không bị bỏ trong mạng) kịp thời. Với ứng dụng trực tiếp như hội nghị truyền hình, bộ đệm ngắn là cần thiết để đáp ứng.

Một điểm quan trọng cần xem xét cho việc phát mượt là điểm phát lại, hay đợi bao lâu ở đầu thu để xem phương tiện truyền thông trước khi phát nó. Việc quyết định đợi bao lâu phụ thuộc vào jitter. Sự khác biệt giữa kết nối có jitter thấp và có jitter cao được hiển thị trong Hình 6-33. Độ trễ trung bình có thể không khác nhau nhiều giữa hai kết nối, nhưng nếu có jitter cao thì điểm phát lại có thể cần phải xa hơn nhiều để thu được 99% gói tin so với nếu có jitter thấp.

![](images/45950faab455a83a9570e1398ea06921fb1f14736014902a0bdb23ca807a1d4d.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Trì hoãn | Phần của gói |
|-------|----------------------|
| Thấp | 0 |
| Cao | Đỉnh |
</details>

(a)

![](images/a135583c168a65198f5770f440d91ce33b1ba499ab0224c439393ef9e31e2e10.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Trì hoãn | Phần của gói |
|-------|----------------------|
| Độ giật thấp | Đỉnh (xấp xỉ) |
</details>

(b)   
Hình 6-33. (a) Độ biến động cao. (b) Độ biến động thấp.

Để chọn một điểm phát lại tốt, ứng dụng có thể đo jitter bằng cách xem sự khác nhau giữa dấu thời gian RTP và thời gian đến. Mỗi khác biệt cho một mẫu độ trễ (cộng với một khoảng bù cố định, tùy ý ). Tuy nhiên, độ trễ có thể thay đổi theo thời gian do lưu lượng khác, cạnh tranh, và thay đổi tuyến đường. Để thích ứng với sự thay đổi này, ứng dụng có thể điều chỉnh điểm phát lại trong khi chạy. Tuy nhiên, nếu không làm tốt, thay đổi điểm phát lại có thể tạo ra trục trặc có thể quan sát được cho người dùng. Một cách để tránh vấn đề này cho âm thanh là điều chỉnh điểm phát lại giữa các talkpurts, trong khoảng trống trong cuộc hội thoại. Không ai sẽ nhận ra sự khác nhau giữa một khoảng im lặng ngắn và dài hơn một chút. RTP cho phép ứng dụng đặt bit đánh dấu M để chỉ ra sự bắt đầu của talkpurt mới cho mục đích này.

Nếu độ trễ tuyệt đối cho đến khi phát phương tiện là quá dài, ứng dụng trực tiếp sẽ bị ảnh hưởng. Không thể làm gì để giảm độ trễ truyền nếu một đường dẫn trực tiếp đã được dùng. Có thể kéo điểm phát lại bằng cách đơn giản chấp nhận rằng một phần lớn gói tin sẽ đến quá trễ để phát. Nếu điều này không chấp nhận được, cách duy nhất để kéo điểm phát lại là giảm jitter bằng cách dùng một dịch vụ chất lượng tốt hơn, v. d. dịch vụ phân biệt chuyển tiếp nhanh. Tức là, cần một mạng tốt hơn.

# 6.5 GIAO THỨC VẬN CHUYỂN INTERNET: TCP

UDP là một giao thức đơn giản và nó có một số ứng dụng rất quan trọng, chẳng hạn như tương tác máy chủ khách hàng và đa phương tiện, nhưng đối với hầu hết các ứng dụng Internet, cần phải phân phối đáng tin cậy, theo trình tự, vì vậy UDP sẽ không làm. UDP không thể cung cấp điều này, vì vậy một giao thức khác được yêu cầu. Nó được gọi là TCP và là con ngựa thồ chính của Internet. Bây giờ chúng ta hãy nghiên cứu nó chi tiết.

# 6.5.1 Giới thiệu về TCP

TCP (Giao thức điều khiển truyền dẫn) được thiết kế đặc biệt để cung cấp luồng byte đầu cuối đáng tin cậy qua một mạng Internet không đáng tin cậy. Một mạng Internet khác với một mạng duy nhất bởi vì các bộ phận khác nhau có thể có cấu trúc tô pô cực kỳ khác nhau, băng thông, độ trễ, kích thước gói tin và các tham số khác. TCP được thiết kế để linh hoạt thích ứng với các đặc tính của mạng Internet và mạnh mẽ khi đối mặt với nhiều loại lỗi.

TCP được định nghĩa chính thức trong RFC 793 vào tháng 9/1981. Theo thời gian, nhiều cải tiến đã được thực hiện, và nhiều lỗi và mâu thuẫn khác nhau đã được sửa chữa. Để bạn cảm nhận mức độ của TCP, các RFC quan trọng bây giờ là RFC 793+: làm rõ và sửa lỗi trong RFC 1122; phần mở rộng cho hiệu suất cao trong RFC 1323; ghi nhận chọn lọc trong RFC 2018; kiểm soát tắc nghẽn trong

Mỗi máy hỗ trợ TCP có một thực thể vận chuyển TCP, hoặc một thủ tục thư viện, một tiến trình người dùng, hay phần phổ biến nhất của hạt nhân. Trong mọi trường hợp, nó quản lý các luồng và giao diện TCP với lớp IP. Một thực thể TCP chấp nhận các luồng dữ liệu người dùng từ các tiến trình cục bộ, chia chúng ra thành các mảnh không quá 64 KB (trong thực tế, thường là 1460 byte dữ liệu để vừa trong một frame Ethernet duy nhất với các tiêu đề IP và TCP), và gửi mỗi mảnh như một datagram IP riêng. Khi các chương trình dữ liệu chứa dữ liệu TCP đến máy, chúng được đưa cho thực thể TCP, nó tái tạo các luồng byte gốc. Để đơn giản, đôi khi chúng ta sẽ dùng "TCP" để chỉ thực thể vận chuyển TCP (một phần mềm) hay giao thức TCP (một tập hợp các quy tắc ). Từ ngữ cảnh sẽ cho ta biết rõ cái nào có nghĩa. Chẳng hạn, trong "Người dùng đưa dữ liệu cho TCP", thực thể vận chuyển TCP rõ ràng có ý nghĩa.

Lớp IP không đảm bảo rằng các sơ đồ sẽ được gửi đúng cách, cũng không có bất kỳ chỉ thị nào về việc sơ đồ có thể được gửi nhanh như thế nào. TCP phụ thuộc vào việc gửi sơ đồ đủ nhanh để tận dụng dung lượng nhưng không gây ra tắc nghẽn, và phụ thuộc vào việc tạm dừng và gửi lại bất kỳ sơ đồ nào không được gửi đi. Các sơ đồ gửi đến cũng có thể làm như vậy theo thứ tự sai; TCP cũng phụ thuộc vào việc lắp ráp lại chúng thành các thông điệp theo trình tự thích hợp. Nói tóm lại, TCP phải cung cấp hiệu suất tốt với độ tin cậy mà hầu hết các ứng dụng muốn mà IP không cung cấp.

# 6.5.2 Mô hình dịch vụ TCP

Dịch vụ TCP được cung cấp bởi cả bên gửi và bên nhận tạo ra các điểm kết cuối, được gọi là ổ cắm, như đã nêu ở Mục 6.1.3. Mỗi ổ cắm có một số (địa chỉ) ổ cắm bao gồm địa chỉ IP của máy chủ và một số 16-bit cục bộ tới địa chỉ đó.

máy chủ, gọi là cổng. Một cổng là tên TCP của một TSAP. Để có được dịch vụ TCP, một kết nối phải được thiết lập rõ ràng giữa một ổ cắm trên một máy và một ổ cắm trên một máy khác. Các cuộc gọi ổ cắm được liệt kê trong Hình 6-5.

Một ổ cắm có thể được dùng cho nhiều kết nối cùng lúc. Nói cách khác, hai hay nhiều kết nối có thể kết thúc tại cùng một ổ cắm. Các kết nối được nhận diện bằng định danh ổ cắm ở hai đầu, nghĩa là (ổ cắm1, ổ cắm2). Không dùng số mạch ảo hay định danh khác.

Số cổng dưới 1024 được dành riêng cho dịch vụ chuẩn thường chỉ có thể được khởi chạy bởi người dùng có quyền đặc biệt (v. d. root trong hệ thống UNIX ). Chúng được gọi là cổng nổi tiếng. Lấy thí dụ, tiến trình nào muốn lấy thư từ xa từ máy chủ có thể kết nối đến cổng 143 của máy đích để liên lạc với trình nền IMAP của nó. Danh sách các cổng nổi tiếng được đưa ra tại www.iana.org. Hơn 700 cổng đã được chỉ định. Một vài cổng nổi tiếng hơn được liệt kê trong Hình 6-34.

<table><tr><td>Port</td><td>Protocol</td><td>Use</td></tr><tr><td>20, 21</td><td>FTP</td><td>File transfer</td></tr><tr><td>22</td><td>SSH</td><td>Remote login, replacement for Telnet</td></tr><tr><td>25</td><td>SMTP</td><td>Email</td></tr><tr><td>80</td><td>HTTP</td><td>World Wide Web</td></tr><tr><td>110</td><td>POP-3</td><td>Remote email access</td></tr><tr><td>143</td><td>IMAP</td><td>Remote email access</td></tr><tr><td>443</td><td>HTTPS</td><td>Secure Web (HTTP over SSL/TLS)</td></tr><tr><td>543</td><td>RTSP</td><td>Media player control</td></tr><tr><td>631</td><td>IPP</td><td>Printer sharing</td></tr></table>

Hình 6-34. Một số cổng được chỉ định

Các cổng khác từ 1024 đến 49151 có thể được đăng ký với IANA để sử dụng bởi những người dùng không đặc quyền, nhưng các ứng dụng có thể và chọn cổng riêng của họ.Ví dụ, ứng dụng chia sẻ tệp ngang hàng BitTorrent (không chính thức) sử dụng các cổng 6881-6887, nhưng cũng có thể chạy trên các cổng khác.

Chắc chắn là có khả năng chạy trình nền FTP tự gắn vào cổng 21 khi khởi động, trình nền SSH tự gắn vào cổng 22 khi khởi động, v. v. Tuy nhiên, làm như thế sẽ làm lộn xộn bộ nhớ với các trình nền tạm thời không hoạt động. Thay vào đó, cách thường làm là có một trình nền riêng, gọi là inetd (trình nền Internet) trong UNIX, tự gắn vào nhiều cổng và đợi kết nối đến đầu tiên. Khi đó, inetd ngắt một tiến trình mới và thực hiện trình nền thích hợp trong đó, để trình nền đó xử lý yêu cầu. Bằng cách này, trình nền khác với inetd chỉ hoạt động khi có việc cần làm. Inetd tìm hiểu cổng nào cần dùng từ tập tin cấu hình. Do đó, quản trị hệ thống có thể thiết lập hệ thống có trình nền cố định trên các cổng bận nhất (v. d. cổng 80) và inetd trên những cổng còn lại.

Mọi kết nối TCP đều là song công hoàn toàn và điểm-đến-điểm. Song công hoàn toàn có nghĩa là lưu lượng có thể đi theo cả hai hướng cùng lúc. Điểm-đến-điểm có nghĩa là mỗi kết nối có chính xác hai điểm cuối. TCP không hỗ trợ đa luồng hay phát sóng.

Một kết nối TCP là một luồng byte, không phải luồng thông điệp. Ranh giới thông điệp không được bảo tồn từ đầu đến cuối. Lấy thí dụ, nếu tiến trình gửi ghi bốn byte 512 vào một luồng TCP, dữ liệu này có thể được gửi cho tiến trình nhận dưới dạng bốn khối byte 512, hai khối byte 1024, một khối byte 2048 (xem hình 6-35), hay cách khác. Không có cách nào để thiết bị nhận phát hiện đơn vị mà dữ liệu được ghi, dù nó cố gắng đến đâu.

![](images/4296c1ff3aa56940a20bdd816de0faaca1af2758f358e0a813ab9ae2db37aef8.jpg)

<chi tiết>
<summary>text_image</summary>

IP tiêu đề
TCP tiêu đề
A B C D
(a)
A B C D
(b)
</details>

Hình 6-35. (a) Bốn phân đoạn 512 byte được gửi dưới dạng sơ đồ IP riêng biệt. (b) Dữ liệu 2048 byte được gửi đến ứng dụng trong một cuộc gọi READ duy nhất.

Tập tin trong UNIX cũng có thuộc tính này. Trình đọc tập tin không thể biết tập tin được viết một khối tại một thời điểm, một byte tại một thời điểm, hay tất cả trong một cú đấm. Cũng như tập tin UNIX, phần mềm TCP không có ý tưởng về byte có nghĩa là gì, và không quan tâm tìm hiểu. Byte chỉ là byte.

Khi một ứng dụng chuyển dữ liệu cho TCP, TCP có thể gửi nó ngay lập tức hoặc đệm nó (để thu thập một số tiền lớn hơn để gửi cùng lúc) theo ý của nó. Tuy nhiên, đôi khi ứng dụng thật sự muốn dữ liệu được gửi ngay lập tức. Lấy thí dụ, giả sử một người dùng trò chơi tương tác muốn gửi một luồng cập nhật. Điều cần thiết là các cập nhật được gửi ngay lập tức, không đệm cho đến khi có một tập hợp các cập nhật. Để ép buộc dữ liệu ra, TCP có khái niệm cờ PUSH được mang trên gói tin. Mục đích ban đầu là để cho ứng dụng bảo các triển khai TCP qua cờ PUSH không trì hoãn việc truyền tải. Tuy nhiên, ứng dụng không thể tự đặt cờ PUSH khi gửi dữ liệu theo nghĩa đen. Thay vào đó, hệ điều hành khác nhau đã phát triển các tùy chọn khác nhau để đẩy nhanh việc truyền tải (v. d. TCP\ NODELAY trong Windows và Linux).

Đối với các nhà khảo cổ học Internet, chúng tôi cũng sẽ đề cập đến một tính năng thú vị của dịch vụ TCP, vẫn còn trong giao thức, nhưng hiếm khi được dùng: dữ liệu khẩn cấp. Khi một ứng dụng có dữ liệu ưu tiên cao cần được xử lý ngay, chẳng hạn, nếu một người dùng tương tác bấm phím CTRL-C để ngắt một tính toán từ xa đã bắt đầu, ứng dụng gửi có thể đặt một số thông tin điều khiển trong luồng dữ liệu và đưa nó cho TCP cùng với cờ KHẨN CẤP. Sự kiện này làm cho TCP ngừng tích lũy dữ liệu và truyền mọi thứ nó có cho kết nối đó ngay lập tức, không trễ.

Khi nhận dữ liệu khẩn tại đích đến, ứng dụng nhận bị gián đoạn (v. d., được cung cấp một tín hiệu theo thuật ngữ UNIX) để nó có thể dừng bất cứ việc gì đang làm và đọc luồng dữ liệu để tìm dữ liệu khẩn. Kết thúc của dữ liệu khẩn được đánh dấu để ứng dụng biết khi nào nó kết thúc. Bắt đầu của dữ liệu khẩn không được đánh dấu. Việc tìm ra điều đó phụ thuộc vào ứng dụng.

Sơ đồ này cung cấp một cơ chế phát tín hiệu thô sơ và để mọi thứ khác cho ứng dụng. Tuy nhiên, trong khi dữ liệu khẩn cấp có tiềm năng hữu ích, nó không tìm thấy ứng dụng hấp dẫn nào từ rất sớm và rơi vào tình trạng không được sử dụng. Việc sử dụng nó hiện không được khuyến khích do sự khác biệt trong cách thực hiện, để các ứng dụng tự xử lý tín hiệu của chính chúng. Có lẽ các giao thức vận chuyển trong tương lai sẽ cung cấp tín hiệu tốt hơn.

# 6.5.3 Giao thức TCP

Trong phần này, chúng tôi sẽ đưa ra một cái nhìn tổng quát về giao thức TCP. Trong phần tiếp theo, chúng tôi sẽ xem xét tiêu đề giao thức, từng trường một.

Một tính năng chính của TCP, và là tính năng chi phối thiết kế giao thức, là mỗi byte trên một kết nối TCP có số thứ tự 32-bit riêng. Khi Internet bắt đầu, các đường dây giữa các bộ định tuyến hầu hết là các đường dây thuê 56kbps, nên một máy chủ chạy hết tốc độ cần hơn một tuần để đi vòng qua các số thứ tự. Ở tốc độ mạng hiện đại, các số thứ tự có thể được tiêu thụ với tốc độ đáng báo động, như chúng ta sẽ thấy sau. Các số thứ tự 32-

Việc gửi và nhận các thực thể TCP trao đổi dữ liệu dưới dạng phân đoạn. Một phân đoạn TCP bao gồm một đầu dòng cố định 20 byte (cộng với một phần tùy chọn) theo sau bởi 0 byte dữ liệu hay nhiều hơn. Phần mềm TCP quyết định phân đoạn nên lớn đến mức nào. Nó có thể tích lũy dữ liệu từ vài lần ghi vào một phân đoạn hay có thể chia dữ liệu từ một lần ghi qua nhiều phân đoạn. Có hai giới hạn hạn chế kích cỡ phân đoạn. Thứ nhất, mỗi phân đoạn, bao gồm đầu dòng TCP, phải vừa với trọng tải IP 65.515 byte. Thứ hai, mỗi liên kết có một MTU (Đơn vị truyền tối đa ). Mỗi phân đoạn phải vừa với MTU ở đầu ra và đầu vào để nó có thể được gửi và nhận trong một gói đơn, không phân mảnh. Trong thực tế, MTU thường là 1500 byte (kích cỡ trọng tải Ethernet) và do đó xác định giới hạn trên theo kích cỡ phân đoạn.

Tuy nhiên, các gói tin IP mang phân đoạn TCP vẫn có thể bị phân mảnh khi đi qua một đường dẫn mạng mà một số liên kết có MTU nhỏ. Nếu điều này xảy ra, nó làm giảm hiệu suất và gây ra các vấn đề khác (Kent và Mogul, 1987 ). Thay vào đó, các triển khai TCP hiện đại thực hiện việc phát hiện MTU đường dẫn bằng kỹ thuật được nêu trong RFC 1191. Chúng tôi mô tả trong Mục 5.5.6. Kỹ thuật này sử dụng thông báo lỗi

Giao thức cơ bản được dùng bởi thực thể TCP là giao thức cửa sổ trượt với kích cỡ cửa sổ động. Khi người gửi truyền một đoạn, nó cũng khởi chạy bộ đếm thời gian. Khi đoạn đến đích, thực thể TCP nhận gửi lại một

đoạn (có dữ liệu nếu có, và nếu không có) mang một số xác nhận bằng số dãy tiếp theo mà nó mong nhận và kích cỡ cửa sổ còn lại. Nếu bộ đếm thời gian của người gửi tắt trước khi nhận được xác nhận, người gửi truyền lại đoạn.

Mặc dù giao thức này nghe có vẻ đơn giản, đôi khi có nhiều sự xen kẽ tinh tế mà chúng ta sẽ xem xét dưới đây. Các phân đoạn có thể đến không theo thứ tự, nên byte 3072-4095 có thể đến nhưng không thể nhận ra vì byte 2048-3071 vẫn chưa xuất hiện. Các phân đoạn cũng có thể bị trì hoãn quá lâu trong quá trình chuyển tiếp đến nỗi người gửi hết thời gian và truyền lại chúng. Việc truyền lại có thể bao gồm phạm vi byte khác với truyền ban đầu, đòi hỏi quản

TCP phải được chuẩn bị để xử lý những vấn đề này và giải quyết chúng một cách hiệu quả. Một số lượng đáng kể nỗ lực đã được bỏ ra để tối ưu hoá hiệu suất của các luồng TCP, ngay cả khi đối mặt với các vấn đề mạng. Một số thuật toán được nhiều triển khai TCP sử dụng sẽ được thảo luận dưới đây.

# 6.5.4 Tiêu đề phân đoạn TCP

Hình 6-36 hiển thị bố cục của một đoạn TCP. Mỗi đoạn bắt đầu bằng một tiêu đề có định dạng cố định, 20 byte. Tiêu đề cố định có thể được theo sau bởi các tùy chọn tiêu đề. Sau các tùy chọn, nếu có, có thể theo sau tối đa 65.535-20-20 = 65.495 byte dữ liệu, trong đó 20 đầu tiên tham chiếu đến tiêu đề IP và 20 thứ hai đến tiêu đề TCP. Các đoạn không có dữ liệu nào là hợp pháp và

Hãy phân tích trường tiêu đề TCP theo trường. Trường cổng Nguồn và cổng Đích xác định điểm kết thúc cục bộ của kết nối. Một cổng TCP cộng với địa chỉ IP của máy chủ tạo thành một điểm kết thúc duy nhất 48-bit. Các điểm kết thúc nguồn và đích cùng nhau xác định kết nối. Định danh kết nối này được gọi là một bộ 5 bởi vì nó gồm có 5 thông tin: giao thức (TCP ), IP nguồn và cổng nguồn, IP đích và cổng đích.

Các trường số thứ tự và số ghi chú thực hiện chức năng thông thường của chúng. Ghi chú rằng trường sau ghi rõ byte thứ tự tiếp theo được mong đợi, không phải byte cuối cùng được nhận đúng. Nó là một ghi nhận tích lũy vì nó tóm tắt dữ liệu nhận được bằng một số duy nhất. Nó không vượt quá dữ liệu bị mất. Cả hai đều là 32 bit vì mỗi byte dữ liệu được đánh số trong một luồng TCP.

Độ dài phần đầu TCP cho biết có bao nhiêu từ 32-bit nằm trong phần đầu TCP. Thông tin này cần thiết vì trường Tùy chọn có độ dài thay đổi, nên phần đầu cũng vậy. Về mặt kỹ thuật, trường này thực sự cho biết điểm bắt đầu của dữ liệu bên trong đoạn, được đo bằng từ 32-bit, nhưng con số đó chỉ là độ dài phần đầu bằng từ, nên hiệu ứng là như nhau.

Tiếp theo là trường 4 bit không được sử dụng. Thực tế là các bit này vẫn chưa được sử dụng trong 30 năm (vì chỉ có 2 trong số 6 bit dự trữ ban đầu đã được

![](images/e90b12a3648219628972ae9f996ac99a056124fe5cf4cc4b7e53d14f9bdc4c0d.jpg)

<chi tiết>
<summary>text_image</summary>

32 Bit
Cổng nguồn
Cổng đích
Số thứ tự
Số xác nhận
TCP
tiêu đề
chiều dài
C W R E C E U R G A C K P S H R S T S Y N F I N
Kích thước cửa sổ
Tổng kiểm tra
Con trỏ khẩn cấp
Options (0 hoặc nhiều từ 32 bit)
Data (tùy chọn)
</details>

Hình 6-36. Tiêu đề TCP.

Các giao thức nhỏ hơn sẽ cần những bit này để sửa lỗi trong thiết kế ban đầu.

Giờ đến 8 cờ 1 bit. CWR và ECE được dùng để báo tắc nghẽn khi dùng ECN (Explicit Congestion Notification-Thông báo tắc nghẽn) như được chỉ ra trong RFC 3168. ECE được đặt để báo hiệu ECN-Echo đến người gửi TCP để báo chậm lại khi người nhận TCP nhận được thông báo tắc nghẽn từ mạng. CWR được đặt để báo hiệu Cửa sổ tắc nghẽn Giảm từ người gửi TCP đến người nhận TCP để biết người gửi đã chậm lại và có thể ngừng gửi ECN-Echo. Vai trò của ECN trong kiểm soát tắc nghẽn TCP ở mục 6.5.10.

URG được đặt thành 1 nếu con trỏ Khẩn cấp đang được dùng. Con trỏ Khẩn cấp được dùng để chỉ ra một khoảng bù byte từ số thứ tự chuỗi hiện thời mà tại đó dữ liệu khẩn cấp sẽ được tìm. Tiện ích này thay thế cho các thông điệp ngắt. Như đã nói ở trên, tiện ích này là một cách thô sơ cho phép người gửi tín hiệu cho người nhận mà không làm cho TCP tự nó can dự vào lý do ngắt, nhưng nó hiếm khi được dùng.

Bít ACK được đặt thành 1 để ngụ ý rằng số Chú giải là hợp lệ. Đây là trường hợp cho gần như mọi gói tin. Nếu ACK là 0, đoạn không chứa một lời ghi nhớ, thì trường số Chú giải bị bỏ qua.

Bít PSH ngụ ý dữ liệu đã được PUSH. Người nhận này yêu cầu vui lòng chuyển dữ liệu cho ứng dụng khi đến nơi, và không đệm nó cho đến khi nhận được một bộ đệm đầy đủ (nếu không thì có thể làm để tăng hiệu suất).

Cái

/$RST$
/
bit được dùng để đột ngột thiết lập lại một kết nối bị nhầm lẫn do sự cố máy chủ hoặc vì một số lý do khác. Nó cũng được dùng để từ chối một kết nối không hợp lệ

phân đoạn hay từ chối một nỗ lực mở kết nối. Nói chung, nếu bạn nhận được một phân đoạn với bit RST, bạn có một vấn đề trong tay.

Bít SYN được dùng để thiết lập kết nối. Yêu cầu kết nối có SYN = 1 và ACK = 0 để ngụ ý trường xác nhận cõng không được dùng. Tuy nhiên, đáp ứng kết nối có xác nhận, nên nó có SYN = 1 và ACK = 1. Về bản chất, bít SYN được dùng để ngụ ý cả hai điều cần thiết để kết nối lẫn điều cần thiết để kết nối, với bít ACK dùng để phân biệt hai khả năng này.

Bít FIN được dùng để nhả kết nối. Nó xác định rằng người gửi không còn dữ liệu để gửi nữa. Tuy nhiên, sau khi đóng kết nối, tiến trình đóng có thể tiếp tục nhận dữ liệu vô hạn định. Cả phân đoạn SYN và FIN đều có số thứ tự, và vì thế được đảm bảo xử lý theo đúng thứ tự.

Điều khiển luồng trong TCP được xử lý bằng một cửa sổ trượt có kích cỡ thay đổi. Trường kích cỡ cửa sổ cho biết có bao nhiêu byte có thể được gửi bắt đầu từ byte được thừa nhận. Trường kích cỡ cửa sổ 0 là hợp lệ và nói rằng các byte lên đến và bao gồm số Ghi chú-1 đã được nhận, nhưng người nhận chưa có cơ hội để tiêu thụ dữ liệu và không muốn dữ liệu thêm vào lúc này, cảm ơn. Người nhận sau đó có thể cấp phép gửi bằng cách truyền một đoạn có cùng số Ghi chú và trường kích cỡ Cửa sổ khác không.

Trong các giao thức của Chap. 3, sự thừa nhận các khung nhận được và cho phép gửi các khung mới được gắn với nhau. Đây là hệ quả của kích thước cửa sổ cố định cho mỗi giao thức. Trong TCP, sự thừa nhận và cho phép gửi dữ liệu bổ sung được tách rời hoàn toàn. Trên thực tế, một người nhận có thể nói: "Tôi đã nhận các byte lên qua k nhưng tôi không muốn thêm nữa ngay bây giờ, cảm ơn." Việc tách rời này (trên thực tế, một cửa sổ có kích thước thay đổi) cho thêm tính linh hoạt

Một kiểm tổng cũng được cung cấp để tăng độ tin cậy. Nó kiểm tổng phần đầu, dữ liệu, và một phần đầu giả khái niệm giống hệt UDP, trừ khi phần đầu giả có số giao thức cho TCP (6) và tổng kiểm tổng là bắt buộc. Vui lòng xem Mục 6.4.1 để biết chi tiết.

Trường Tùy chọn cung cấp cách thêm các khả năng không nằm trong phần đầu thông thường. Nhiều tùy chọn đã được xác định, và một số khác được dùng phổ biến. Các tùy chọn có độ dài thay đổi, lấp đầy một bội số của 32 bit bằng cách đệm các số không, và có thể mở rộng đến 40 byte để chứa phần đầu TCP dài nhất có thể được chỉ ra. Một số tùy chọn được mang khi thiết lập kết nối để thỏa hiệp hoặc thông báo khả năng cho bên kia. Các tùy chọn khác được mang trên gói tin trong suốt thời gian kết nối. Mỗi tùy chọn có bảng mã Kiểu-Sức mạnh-Giá trị.

Một tùy chọn được dùng rộng rãi là cái cho phép mỗi máy xác định kích cỡ đoạn tối đa MSS (Maximum Segment Size) mà nó sẵn sàng chấp nhận. Dùng đoạn lớn thì hiệu quả hơn dùng đoạn nhỏ, vì tiêu đề 20 byte có thể được phân bổ cho nhiều dữ liệu hơn, còn máy nhỏ có thể không xử lý được đoạn lớn. Trong khi thiết lập kết nối, mỗi bên có thể thông báo kích cỡ tối đa của nó và xem đối tác của nó. Nếu máy khác có thể sử dụng tùy chọn này, thì nó sẽ không được dùng.

không dùng tùy chọn này, mặc định là một tải trọng 536 byte. Tất cả máy chủ Mạng được yêu cầu phải chấp nhận phân đoạn TCP của

/$536 + 20 = 556$
/
byte. Kích cỡ đoạn tối đa theo hai hướng không nhất thiết phải giống nhau.

Đối với đường dây có băng thông cao, độ trễ cao, hoặc cả hai, cửa sổ 64-KB tương ứng với trường 16-bit là một vấn đề. Ví dụ, trên một đường OC-12 (khoảng 600 Mbps), nó mất ít hơn 1 msec để xuất ra một cửa sổ 64-KB đầy đủ. Nếu độ trễ truyền vòng là 50 msec (mà điển hình cho một sợi xuyên lục địa), người gửi sẽ nhàn rỗi hơn 98% thời gian chờ nhận. Một cửa sổ lớn hơn sẽ cho phép người gửi tiếp tục bơm dữ liệu ra. Tùy chọn kích cỡ cửa sổ cho phép người gửi và người nhận thỏa thuận một hệ số kích cỡ cửa sổ khi bắt đầu kết nối. Cả hai bên sử dụng hệ số kích cỡ để dịch trường kích cỡ Cửa sổ lên đến 14 bit về bên trái, do đó cho phép cửa sổ lên đến 16 bit.

/$2^{30}$
/
byte. Hầu hết các triển khai TCP đều hỗ trợ tùy chọn này.

Tùy chọn dấu thời gian mang dấu thời gian được gửi bởi người gửi và được người nhận lặp lại. Nó được bao gồm trong mọi gói tin, khi nó được thiết lập sử dụng trong khi thiết lập kết nối, và được dùng để tính toán các mẫu thời gian khứ hồi dùng để ước lượng khi nào một gói tin bị mất. Nó cũng được dùng như một phần mở rộng hợp lý của số thứ tự 32-bit. Trên một kết nối nhanh, số thứ tự có thể quấn nhanh, dẫn đến khả năng nhầm lẫn dữ liệu cũ và mới. Sơ đồ PAWS đã mô tả trước đây loại bỏ đoạn đến với dấu thời gian cũ để ngăn ngừa vấn đề này.

Cuối cùng, tùy chọn SACK (Selective ACKnowledgement) cho phép người nhận nói cho người gửi phạm vi số thứ tự mà nó đã nhận. Nó bổ sung số Ghi chú, và được dùng sau khi một gói tin bị mất, nhưng dữ liệu tiếp theo (hoặc trùng lặp) đã đến. Dữ liệu mới không được phản ánh bởi trường số Ghi chú trong tiêu đề, vì trường này chỉ cho byte thứ tự tiếp theo được mong đợi. Với SACK, người gửi nhận biết rõ ràng dữ liệu nào người nhận có, và do đó có thể xác định dữ liệu nào nên được truyền lại. SACK được định nghĩa trong RFC 2108 và RFC 2883, và ngày càng được dùng nhiều hơn. Chúng tôi mô tả cách dùng SACK cùng với kiểm soát tắc nghẽn trong Mục 6.5.10.

# 6.5.5 Thiết lập kết nối TCP

Kết nối được thiết lập trong TCP bằng cách bắt tay ba chiều được thảo luận trong Mục 6.2.2. Để thiết lập một kết nối, một bên, chẳng hạn, máy chủ, thụ động chờ đợi một kết nối đến bằng cách thực hiện các nguyên tắc LISTEN và ACCEPT theo thứ tự đó, hoặc chỉ định một nguồn cụ thể hoặc không ai cụ thể.

Mặt khác, ví dụ, trình khách, thực hiện một nguyên thuỷ CONNECT, chỉ định địa chỉ IP và cổng mà nó muốn kết nối, kích thước đoạn TCP tối đa mà nó sẵn sàng chấp nhận và tuỳ chọn một số dữ liệu người dùng (ví dụ: mật khẩu). nguyên thuỷ CONNECT gửi một đoạn TCP với bit SYN bật và bit ACK tắt và chờ phản hồi từ đầu kia.

Khi đoạn này đến đích, thực thể TCP ở đó kiểm tra xem có tiến trình nào đã thực hiện một DANH-SÁCH trên cổng đã cho trong trường Đích đến. Nếu không, nó gửi trả lời với bit RST để từ chối kết nối.

![](images/edc224a9053dad73819e28a4df871929d59c6e782fc380b04031f3068587bb9e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] -->|SYN (SEQ = x)| B["Máy chủ 2"]
B -->|SYN (SEQ = y, ACK = x + 1)| A
A -->||(SEQ = x + 1, ACK = y + 1)| B
B -->|Thời gian| A
```
</details>

(a)

![](images/3baafeaf8a8f20985f9a6c01bef07a79aa167c13b459e4bfb0bfa77a6e5ceb67.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Host 1"] -->|SYN (SEQ = x)| B["Máy chủ 2"]
B -->|SYN (SEQ = y)| A
A -->|SYN (SEQ = y, ACK = x + 1)| B
B -->|SYN (SEQ = x, ACK = y + 1)| A
```
</details>

(b)   
Hình 6-37. (a) Thiết lập kết nối TCP trong trường hợp thông thường. (b) Thiết lập kết nối đồng thời ở cả hai phía.

Nếu một tiến trình nào đó đang lắng nghe cổng, tiến trình đó được đưa ra đoạn TCP đến. Nó có thể chấp nhận hoặc từ chối kết nối. Nếu chấp nhận, một đoạn ghi nhận được gửi lại. Chuỗi các đoạn TCP được gửi trong trường hợp thông thường được hiển thị trong Hình 6-37 (a ). Ghi chú rằng một đoạn SYN tiêu thụ 1 byte không gian dãy để có thể nhận ra nó một cách rõ ràng.

Trong trường hợp hai máy chủ cùng một lúc cố gắng thiết lập kết nối giữa hai ổ cắm, chuỗi sự kiện như được minh hoạ trong Hình 6-37 (b ). Kết quả của những sự kiện này là chỉ một kết nối được thiết lập, không phải hai, vì các kết nối được xác định bởi các điểm cuối của chúng. Nếu thiết lập đầu tiên dẫn đến một kết nối được xác định bởi các điểm cuối, thì kết nối này sẽ được thiết lập bởi các điểm cuối.

/$(x, y)$
/
Và cái thứ hai cũng vậy, chỉ có một mục nhập bảng được thực hiện, cụ thể là, cho

/$(x, y)$
/
.

Hãy nhớ lại rằng số thứ tự ban đầu mà mỗi máy chủ chọn nên quay chậm, thay vì là một hằng số như 0. Quy tắc này nhằm bảo vệ chống lại các gói tin trùng lặp bị trì hoãn, như chúng ta đã thảo luận ở Mục 6.2.2. Ban đầu, việc này được thực hiện bằng một sơ đồ dựa trên đồng hồ, trong đó đồng hồ được đánh dấu 4 lần một giây.

/$\mu$
/
giây.

Tuy nhiên, một lỗ hổng khi thực hiện bắt tay ba chiều là quá trình nghe phải nhớ số thứ tự của nó ngay khi nó phản hồi với phân đoạn SYN của chính nó. Điều này có nghĩa là một người gửi độc hại có thể kết nối tài nguyên trên máy chủ bằng cách gửi một luồng phân đoạn SYN và không bao giờ theo dõi để hoàn thành kết nối. Cuộc tấn công này được gọi là lũ SYN, và nó đã làm tê liệt nhiều máy chủ Web trong những năm 1990. Bây giờ có nhiều cách được biết để bảo vệ chống lại cuộc tấn công này.

Một cách để chống lại sự tấn công này là dùng cookie SYN. Thay vì ghi nhớ số thứ tự, máy chủ chọn số thứ tự tạo ra bằng mật mã, đặt nó vào đoạn đi, rồi quên nó đi. Nếu bắt tay ba chiều hoàn tất, số thứ tự này (cộng 1) sẽ được trả lại máy chủ. Nó có thể tái tạo số thứ tự đúng bằng cách chạy cùng hàm mật mã, miễn là đầu vào của hàm đó đã được biết, v. d. địa chỉ IP và cổng của máy khác, và một bí mật cục bộ. Thủ tục này cho phép máy chủ kiểm tra xem số thứ tự đã được nhận biết có đúng hay không, mà không cần phải ghi nhớ riêng số thứ tự. Có một số cảnh báo, như không có khả năng xử lý tùy chọn TCP, vì thế cookie SYN có thể được dùng chỉ khi máy chủ bị tràn SYN. Tuy nhiên, chúng là một thay đổi thú vị về thiết lập kết nối. Để tìm thêm thông tin, xem RFC 4987 và Chanh (2002).

# 6.5.6 Phát hành kết nối TCP

Mặc dù kết nối TCP là hai chiều hoàn toàn, để hiểu cách giải phóng kết nối, tốt nhất hãy coi chúng như một cặp kết nối đơn x. Mỗi kết nối đơn x được giải phóng độc lập với anh em nó. Để giải phóng kết nối, một trong hai bên có thể gửi một đoạn TCP với thiết lập bit FIN, có nghĩa là nó không còn dữ liệu để truyền nữa. Khi FIN được thừa nhận, hướng đó bị tắt cho dữ liệu mới. Tuy nhiên, dữ liệu có thể tiếp tục chảy vô hạn định theo hướng khác. Khi cả hai hướng đều bị tắt, kết nối được giải phóng. Bình thường, cần đến bốn đoạn TCP để giải phóng kết nối: một FIN và một ACK cho mỗi hướng. Tuy nhiên, có thể chứa ACK đầu tiên và FIN thứ hai trong cùng một đoạn, giảm tổng số xuống còn ba.

Cũng giống như với các cuộc gọi điện thoại trong đó cả hai người nói lời tạm biệt và gác máy cùng một lúc, cả hai đầu của một kết nối TCP có thể gửi các đoạn FIN cùng một lúc. Mỗi đoạn này được thừa nhận theo cách thông thường, và kết nối bị tắt. Trên thực tế, không có sự khác biệt thiết yếu nào giữa hai máy chủ phát hành tuần tự hoặc đồng thời.

Để tránh vấn đề hai quân (được thảo luận trong Mục 6.2.3), người ta dùng bộ đếm thời gian. Nếu không có phản hồi nào cho một FIN trong vòng hai thời gian sống gói tối đa, người gửi FIN sẽ giải phóng kết nối. Phía bên kia cuối cùng sẽ nhận ra dường như không còn ai lắng nghe nó nữa và cũng sẽ hết thời gian. Mặc dù giải pháp này không hoàn hảo, vì trên lý thuyết không thể có giải pháp hoàn hảo, nhưng nó sẽ phải làm. Trong thực tế, vấn đề hiếm khi nảy sinh.

# 6.5.7 Mô hình quản lý kết nối TCP

Các bước cần thiết để thiết lập và giải phóng kết nối có thể được biểu diễn trong một máy trạng thái hữu hạn với 11 trạng thái được liệt kê trong Hình 6-38. Trong mỗi trạng thái, một số sự kiện nhất định là hợp pháp. Khi một sự kiện hợp pháp xảy ra, một số hành động có thể được thực hiện. Nếu một số sự kiện khác xảy ra, một lỗi được báo cáo.

<table><tr><td>State</td><td>Description</td></tr><tr><td>CLOSED</td><td>No connection is active or pending</td></tr><tr><td>LISTEN</td><td>The server is waiting for an incoming call</td></tr><tr><td>SYN RCVD</td><td>A connection request has arrived; wait for ACK</td></tr><tr><td>SYN SENT</td><td>The application has started to open a connection</td></tr><tr><td>ESTABLISHED</td><td>The normal data transfer state</td></tr><tr><td>FIN WAIT 1</td><td>The application has said it is finished</td></tr><tr><td>FIN WAIT 2</td><td>The other side has agreed to release</td></tr><tr><td>TIME WAIT</td><td>Wait for all packets to die off</td></tr><tr><td>CLOSING</td><td>Both sides have tried to close simultaneously</td></tr><tr><td>CLOSE WAIT</td><td>The other side has initiated a release</td></tr><tr><td>LAST ACK</td><td>Wait for all packets to die off</td></tr></table>

Hình 6-38. Các trạng thái được sử dụng trong máy trạng thái hữu hạn quản lý kết nối TCP.

Mỗi kết nối bắt đầu ở trạng thái ĐÓNG. Nó rời khỏi trạng thái đó khi mở thụ động (DANH-SÁCH) hoặc mở chủ động (NẾP-TỐI ). Nếu phía bên kia mở ngược lại, một kết nối được thiết lập và trạng thái trở thành được XÁC LẬP. Có thể khởi tạo việc nhả kết nối bởi mỗi bên. Khi nó hoàn tất, trạng thái trở về ĐÓNG.

Bản thân máy trạng thái hữu hạn được hiển thị trong Hình 6-39. Trường hợp phổ biến của một máy khách chủ động kết nối với một máy chủ thụ động được hiển thị với các dòng nặng-dạng rắn cho máy khách, dạng chấm cho máy chủ. Các dòng có mặt sáng là những chuỗi sự kiện khác thường. Mỗi dòng trong Hình 6-39 được đánh dấu bằng một cặp sự kiện/hành động. Sự kiện có thể là một cuộc gọi hệ thống do người dùng khởi xướng (ĐẤU NỐI, LISTEN, SEND, hoặc

Có thể hiểu sơ đồ này tốt nhất bằng cách đi theo đường dẫn của máy khách (đường thẳng đặc nặng) trước, sau đó theo đường dẫn của máy phục vụ (đường gạch gạch nặng ). Khi một chương trình ứng dụng trên máy khách đưa ra yêu cầu kết nối, thực thể TCP cục bộ tạo một bản ghi kết nối, đánh dấu nó là trạng thái gửi SYN, và bắn ra một đoạn SYN. Ghi chú rằng nhiều kết nối có thể được mở (hoặc được mở) cùng lúc thay mặt cho nhiều ứng dụng, vì thế trạng thái được ghi lại theo mỗi kết nối và trong bản ghi kết nối. Khi SYN+ACK đến, TCP gửi ACK cuối cùng của bắt tay ba chiều và chuyển sang trạng thái THÀNH LẬP. Dữ liệu bây giờ có thể được gửi và nhận.

Khi một ứng dụng kết thúc, nó thực hiện một nguyên thuỷ CLOSE, mà làm cho thực thể TCP cục bộ gửi một đoạn FIN và đợi ACK tương ứng (hộp gạch có nhãn "actually close" (đóng lại có chủ động) ). Khi ACK đến, một sự chuyển tiếp được thực hiện tới trạng thái FIN WAIT 2 và một hướng kết nối bị đóng. Khi ACK đến, một sự chuyển tiếp được thực hiện tới trạng thái FIN WAIT 2 và một hướng kết nối bị đóng.

![](images/0544af88696b997c08ab4e4eeab36ba89fa1bf2705b1df91b573caeb57622d00.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["ĐÃ ĐÓNG"] -->|BẮT ĐẦU| B["LẮNG NGHE"]
B -->|ĐÓNG/-| C["CONNECT/SYN (Bước 1 của bắt tay 3 bước)"]
C --> D["SYN SENT"]
D -->|ĐÓNG/-| B
B -->|RST/-| E["SYN RCVD"]
E -->|ĐÓNG/FIN| F["ĐỜI CUỐI 1"]
F -->|FIN/ACK| G["ĐÓNG"]
G -->|ACK/-| H["CHỜ ĐỢI"]
H -->|FIN/ACK| Tôi["ĐÃ ĐÓNG"]
Tôi -->|ACK/-| J["ACK CUỐI CÙNG"]
J -->|ĐÓNG/FIN| K["ĐÓNG chờ"]
K -->|ĐÓNG/FIN| L["FIN/ACK"]
L -->|FIN/ACK| M["FIN WAIT 2"]
M -->|FIN/ACK| N["FIN WAIT 1"]
N -->|FIN/ACK| O["ĐÃ ĐÓNG"]
O -->|Quay lại từ đầu| P["ACK/-"]
P --> Q["Trạng thái truyền DỮ LIỆU"]
Q -->|SYN/SYN + ACK| R["LẮNG NGHE"]
R -->|SYN/SYN + ACK| S["SYN RCVD"]
S -->|SYN/SYN + ACK| T["THÀNH LẬP"]
T -->|SYN + ACK/ACK| U ["Phần 3 của bắt tay 3 chiều"]
U -->|SEND/SYN| D
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu D điền:#f9f,đột quỵ:#333
kiểu E điền:#ccf,đột quỵ:#333
kiểu F điền:#cfc,đột quỵ:#333
kiểu G điền:#fcc,đột quỵ:#333
kiểu H điền:#fcc,đột quỵ:#333
kiểu tôi điền:#fcc,đột quỵ:#333
kiểu J điền:#fcc,đột quỵ:#333
kiểu K điền:#fcc,đột quỵ:#333
kiểu L tô:#fcc,đột quỵ:#333
kiểu M điền:#fcc,đột quỵ:#333
kiểu N điền:#fcc,đột quỵ:#333
kiểu O điền:#fcc,đột quỵ:#333
kiểu P điền:#fcc,đột quỵ:#333
kiểu Q điền:#fcc,đột quỵ:#333
kiểu R điền:#fcc,đột quỵ:#333
kiểu S điền:#fcc,đột quỵ:#333
kiểu chữ T điền:#fcc,đột quỵ:#333
kiểu chữ U điền:#fcc,đột quỵ:#333
tô màu kiểu V:#fcc,đột quỵ:#333
kiểu W điền:#fcc,đột quỵ:#333
kiểu X điền:#fcc,đột quỵ:#333
```
</details>

Hình 6-39. Máy quản lý kết nối TCP có trạng thái hữu hạn. Đường thẳng đặc nặng là đường dẫn thông thường cho một máy khách. Đường gạch gạch nặng là đường dẫn thông thường cho một máy phục vụ. Đường ánh sáng là những sự kiện khác thường. Mỗi sự chuyển tiếp được dán nhãn với sự kiện gây ra nó và hành động do nó, cách nhau bằng dấu gạch chéo.

bên kia cũng đóng, một FIN đi vào, mà được thừa nhận. Bây giờ cả hai bên đều đóng, nhưng TCP đợi một thời gian bằng hai lần thời gian tối đa của gói tin để đảm bảo rằng tất cả gói tin từ kết nối đã chết, chỉ trong trường hợp sự thừa nhận đã mất. Khi bộ đếm thời gian tắt, TCP xoá bản ghi kết nối.

Bây giờ hãy kiểm tra việc quản lý kết nối từ quan điểm của máy phục vụ. Máy phục vụ làm một DANH-SÁCH và ngồi xuống để xem ai xuất hiện. Khi một SYN xuất hiện, nó được thừa nhận và máy phục vụ đi đến trạng thái RCVD SYN. Khi máy phục vụ đi đến trạng thái RCVD SYN, nó được thừa nhận và được gửi đến một địa chỉ thư điện tử.

SYN được thừa nhận, bắt tay ba chiều hoàn tất và máy phục vụ đi đến trạng thái được thiết lập. Việc truyền dữ liệu bây giờ có thể xảy ra.

Khi trình khách đã truyền xong dữ liệu, nó thực hiện một ĐÓNG, làm cho một mã số FIN đến máy phục vụ (hộp gạch có dấu "đóng thụ động"). Máy phục vụ sau đó được ra tín hiệu. Khi nó cũng thực hiện một ĐÓNG, một mã số FIN được gửi đến trình khách. Khi nhận của trình khách hiện ra, máy phục vụ giải phóng kết nối và xoá bản ghi kết nối.

# 6.5.8 Cửa sổ trượt TCP

Như đã nói trước, quản lý cửa sổ trong TCP tách rời các vấn đề về nhận đúng phân đoạn và phân bổ bộ đệm của bộ nhận. Ví dụ, giả sử bộ nhận có một bộ đệm 4096 byte, như được hiển thị trong Hình 6-40. Nếu bộ gửi truyền một phân đoạn 2048 byte được nhận đúng, bộ nhận sẽ nhận phân đoạn đó. Tuy nhiên, vì bây giờ nó chỉ có 2048 byte không gian bộ đệm (cho đến khi ứng dụng loại bỏ một số dữ liệu khỏi bộ đệm), nó sẽ quảng cáo một cửa sổ 2048 bắt đầu từ byte tiếp theo được mong đợi.

Bây giờ người gửi truyền thêm 2048 byte, được thừa nhận, nhưng cửa sổ quảng cáo có kích thước 0. Người gửi phải dừng lại cho đến khi quá trình ứng dụng trên máy nhận đã loại bỏ một số dữ liệu khỏi bộ đệm, lúc đó TCP có thể quảng cáo một cửa sổ lớn hơn và nhiều dữ liệu hơn có thể được gửi.

Khi cửa sổ là 0, người gửi có lẽ không thường gửi phân đoạn, với hai ngoại lệ. Thứ nhất, dữ liệu khẩn có thể được gửi, ví dụ, để cho phép người dùng tắt tiến trình chạy trên máy ở xa. Thứ hai, người gửi có thể gửi phân đoạn 1 byte để buộc người nhận thông báo lại byte kế tiếp và kích cỡ cửa sổ. Gói này được gọi là một thăm dò cửa sổ. Chuẩn TCP cung cấp tùy chọn này một cách rõ ràng để ngăn chặn sự bế tắc nếu một bản cập nhật cửa sổ bị mất.

Người gửi không cần phải truyền dữ liệu ngay khi họ đến từ ứng dụng. Người nhận cũng không cần phải gửi xác nhận càng sớm càng tốt. Ví dụ, trong Hình 6-40, khi 2 KB dữ liệu đầu tiên đến, TCP, biết rằng nó có cửa sổ 4-KB, sẽ hoàn toàn chính xác trong việc đệm dữ liệu cho đến khi 2 KB khác đến, để có thể truyền một đoạn với tải trọng 4-KB. Sự tự do này có thể được sử dụng để cải thiện hiệu suất.

Hãy xem xét kết nối đến một thiết bị cuối ở xa, v. d. dùng SSH hay telnet, nó phản ứng mỗi phím. Trong trường hợp xấu nhất, mỗi khi ký tự đến thực thể TCP gửi đi, TCP tạo một đoạn TCP 21 byte, nó đưa cho IP để gửi dưới dạng một datagram IP 41 byte. Ở phía nhận, TCP lập tức gửi một lời xác nhận 40 byte (20 byte phần đầu TCP và 20 byte phần đầu IP ). Sau đó, khi thiết bị cuối ở xa đã đọc byte, TCP gửi một cập nhật cửa sổ, di chuyển cửa sổ 1 byte sang phải. Gói tin này cũng là 40 byte. Cuối cùng, khi thiết bị cuối ở xa đã xử lý ký tự, nó lặp lại ký tự để hiển thị cục bộ bằng gói tin 41 byte. Tổng cộng, 162 byte băng thông được tiêu thụ và không còn được dùng nữa.

![](images/3f34ec246eb7047d4fb84b774e1a3e2aced0c8dccd5e5b2b7813a230481f7c3e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Sender"] --> B["Ứng dụng ghi 2-KB"]
B --> C{ACK=2048 THẮNG=2048}
C --> D["2 KB SEQ=0"]
C --> E["2 KB SEQ=2048"]
D --> F["Bộ thu: Trống 0 4 KB"]
E --> G["Bộ thu: Đầy đủ 0 4 KB"]
H["Người gửi bị chặn"] --> I["ACK=4096 WIN=0"]
Tôi --> J["ACK=4096 THẮNG=2048"]
J --> K["Người gửi có thể gửi tối đa 2-KB"]
K --> L["1 KB SEQ=4096"]
L - > M ["Truy cập: Ứng dụng đọc 2 KB 0 4 KB"]
M --> N["Trống 0 4 KB"]
M --> O["Đầy đủ 0 4 KB"]
```
</details>

Hình 6-40. Quản lý cửa sổ trong TCP.

Khi băng thông khan hiếm, phương pháp kinh doanh này không được mong muốn.

Một cách tiếp cận mà nhiều triển khai TCP dùng để tối ưu hóa tình trạng này được gọi là sự xác nhận trễ. Ý tưởng là trì hoãn sự xác nhận và cập nhật cửa sổ lên đến 500 msec với hy vọng có được một số dữ liệu để nhờ đi nhờ. Giả sử thiết bị cuối lặp lại trong vòng 500 msec, chỉ cần một gói tin 41 byte được gửi lại từ phía xa, cắt giảm một nửa số gói tin và việc sử dụng băng thông.

Mặc dù sự xác nhận bị trễ làm giảm tải do người nhận đặt trên mạng, một người gửi gửi nhiều gói ngắn (ví dụ gói 41 byte chứa 1 byte dữ liệu) vẫn hoạt động không hiệu quả. Một cách để giảm việc sử dụng này được gọi là thuật toán Nagle (Nagle, 1984).

một đoạn TCP và bắt đầu chuyển hoán đệm lại cho đến khi đoạn tiếp theo được thừa nhận. Tức là, chỉ có một gói tin ngắn có thể tồn tại bất cứ lúc nào. Nếu nhiều mảnh dữ liệu được gửi bởi ứng dụng trong một lần khứ hồi, thuật toán Nagle sẽ đặt nhiều mảnh vào một đoạn, giảm đáng kể băng thông được sử dụng. Thuật toán cũng nói rằng một đoạn mới nên được gửi nếu đủ dữ liệu đã nhỏ giọt vào để lấp đầy một đoạn tối đa.

Thuật toán Nagle được sử dụng rộng rãi bởi các triển khai TCP, nhưng có những lúc tốt hơn để tắt nó. Đặc biệt, trong các trò chơi tương tác chạy trên Internet, người chơi thường muốn một luồng cập nhật ngắn các gói tin. Tập hợp các cập nhật để gửi chúng trong chớp nhoáng làm cho trò chơi phản ứng thất thường, làm cho người dùng không hài lòng. Một vấn đề tinh tế hơn là thuật toán Nagle đôi khi có thể tương tác với các lời cảm ơn bị trì hoãn để gây ra một bế tắc tạm thời: người nhận chờ dữ liệu để cõng một lời cảm ơn, và người gửi chờ lời cảm ơn để gửi thêm dữ liệu. Sự tương tác này có thể trì hoãn việc tải xuống các trang web. Vì những vấn đề này, thuật toán Nagle có thể bị vô hiệu hoá (được gọi là tùy chọn TCP\ NODELAY).

Một vấn đề khác có thể làm giảm hiệu suất của TCP là hội chứng cửa sổ ngớ ngẩn (Clark, 1982 ). Vấn đề này xảy ra khi dữ liệu được chuyển cho thực thể TCP gửi trong khối lớn, nhưng ứng dụng tương tác ở phía nhận đọc dữ liệu chỉ 1 byte mỗi lần. Để xem vấn đề này, xem Hình 6-41. Ban đầu, bộ đệm TCP ở phía nhận đầy (tức là, nó có cửa sổ kích cỡ 0) và người gửi biết điều này. Sau đó ứng dụng tương tác đọc một ký tự từ luồng TCP. Hành động này làm cho TCP nhận vui, nên nó gửi một bản cập nhật cửa sổ cho người gửi nói rằng gửi 1 byte là được. Người gửi bắt buộc và gửi 1 byte. Bộ đệm bây giờ đầy, nên người nhận thừa nhận đoạn 1 byte và đặt cửa sổ thành 0. Hành vi này có thể kéo dài mãi mãi.

Giải pháp của Clark là ngăn không cho bộ nhận gửi một cập nhật cửa sổ cho 1 byte. Thay vào đó, nó buộc phải đợi cho đến khi nó có một lượng không gian đủ và quảng cáo thay vào đó. Cụ thể, bộ nhận không nên gửi một cập nhật cửa sổ cho đến khi nó có thể xử lý kích thước đoạn tối đa mà nó quảng cáo khi kết nối được thiết lập hoặc cho đến khi bộ đệm của nó là một nửa trống, tùy theo cái nào nhỏ hơn. Hơn nữa, người gửi cũng có thể giúp đỡ bằng cách không gửi các đoạn nhỏ. Thay vào đó, nó nên đợi cho đến khi nó có thể gửi một đoạn đầy đủ, hoặc ít nhất một đoạn chứa một nửa kích thước bộ đệm của bộ nhận.

Thuật toán Nagle và giải pháp Clark cho hội chứng cửa sổ ngớ ngẩn bổ sung cho nhau. Nagle đang cố gắng giải quyết vấn đề gây ra bởi ứng dụng gửi gửi dữ liệu đến TCP mỗi lần một byte. Clark đang cố gắng giải quyết vấn đề ứng dụng nhận hút dữ liệu từ TCP mỗi lần một byte. Cả hai giải pháp đều hợp lệ và có thể làm việc cùng nhau. Mục tiêu là người gửi không gửi các đoạn nhỏ và người nhận không yêu cầu chúng.

TCP nhận có thể tiến xa hơn trong việc cải thiện hiệu suất hơn là chỉ thực hiện cập nhật cửa sổ trong các đơn vị lớn.Giống như TCP gửi, nó cũng có thể đệm dữ liệu, vì vậy nó

![](images/abb4e95c6cd3eb3d6c3edf23a99805f761a3272d59f56bfa99b8d878e253df58.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bộ đệm của người nhận đã đầy"] --> B["Ứng dụng đọc 1 byte"]
B --> C["Có chỗ cho một byte nữa"]
C --> D["Đã gửi phân đoạn cập nhật cửa sổ"]
D --> E["Byte mới đến"]
E --> F["Bộ đệm của máy thu đã đầy"]
G["Tiêu đề"] --> H["1 Byte"]
I["Tiêu đề"] --> J["1 Byte"]
K["Tiêu đề"] --> L["1 Byte"]
M["Tiêu đề"] --> N["1 Byte"]
O["Tiêu đề"] --> P["1 Byte"]
```
</details>

Hình 6-41. Hội chứng cửa sổ ngớ ngẩn.

có thể chặn một yêu cầu ĐỌC từ ứng dụng cho đến khi nó có một đoạn dữ liệu lớn cho nó. Làm như vậy giảm số lượng cuộc gọi đến TCP (và chi phí). nó cũng làm tăng thời gian trả lời, nhưng đối với các ứng dụng không tương tác như truyền tập tin, hiệu quả có thể quan trọng hơn thời gian trả lời cho các yêu cầu riêng lẻ.

Một vấn đề khác mà bộ nhận phải xử lý là phân đoạn có thể đến không đúng thứ tự. Bộ nhận sẽ đệm dữ liệu cho đến khi nó có thể được truyền cho ứng dụng theo thứ tự. Thật ra, sẽ không có gì xấu xảy ra nếu phân đoạn không đúng thứ tự bị loại bỏ, vì cuối cùng chúng sẽ được truyền lại bởi người gửi, nhưng sẽ lãng phí.

Chỉ có thể gửi chú thích khi nhận được mọi dữ liệu cho đến byte đã nhận. Đây là một sự ghi nhận tích lũy. Nếu người nhận nhận được phân đoạn 0, 1, 2, 4, 5, 6, và 7, nó có thể ghi nhận mọi thứ cho đến và bao gồm byte cuối cùng trong phân đoạn 2. Khi người gửi hết thời gian, nó truyền lại phân đoạn 3. Vì người nhận đã đệm các phân đoạn 4 đến 7, khi nhận phân đoạn 3, nó có thể ghi nhận mọi byte cho đến cuối phân đoạn 7.

# 6.5.9 Quản lý hẹn giờ TCP

TCP dùng nhiều bộ đếm thời gian (ít nhất là về mặt khái niệm) để làm công việc của nó. Quan trọng nhất trong số này là RTO (Retransmission TimeOut ). Khi một đoạn được gửi đi, bộ đếm thời gian truyền lại được khởi động. Nếu đoạn được nhận diện trước khi bộ đếm thời gian được gửi đi, thì bộ đếm thời gian truyền lại được khởi động.

Nếu bộ đếm thời gian hết hạn, bộ đếm thời gian sẽ bị dừng. Ngược lại, nếu bộ đếm thời gian bị tắt trước khi lời cảm ơn được gửi đi, đoạn văn sẽ được truyền lại (và bộ đếm thời gian sẽ được khởi động lại).

Vấn đề này khó khăn hơn nhiều trong lớp vận chuyển so với các giao thức liên kết dữ liệu như 802.11. Trong trường hợp sau, độ trễ mong đợi được đo bằng micro giây và có thể dự đoán cao (nghĩa là có phương sai thấp), vì vậy bộ hẹn giờ có thể được đặt để tắt chỉ một chút sau khi nhận được mong đợi, như được hiển thị trong Hình 6-42 (a). vì các nhận được hiếm khi bị trì hoãn trong lớp liên kết dữ liệu (do thiếu tắc nghẽn), sự vắng mặt của một nhận được tại thời điểm

![](images/4f7b9a1bfa9f8e3417e4cc7ebe7cce3f34983228abec8f2443c9d4c7093cc10a.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian khứ hồi (micro giây) | Xác suất |
| ------------------------------ | ----------- |
| 20 | 0,28 |
</details>

(a)

![](images/a126bd93636a3121d13a1222e9d2ec4bad293d51d1edbfe04c71f8ba080ffd5c.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Thời gian khứ hồi (mili giây) | Xác suất |
| ------------------------------ | ----------- |
| 0 | 0,0 |
| 10 | ~0,03 |
| 20 | ~0,04 |
| 30 | ~0,03 |
| 40 | ~0,01 |
| 50 | 0,0 |
</details>

(b)   
Hình 6-42. (a) Mật độ xác suất của thời gian đến nhận trong lớp liên kết dữ liệu. (b) Mật độ xác suất của thời gian đến nhận đối với TCP.

TCP phải đối mặt với một môi trường hoàn toàn khác. Hàm mật độ xác suất cho thời gian cần thiết để TCP nhận lại có vẻ giống hình 6-42 (b) hơn là hình 6-42 (a ). Nó lớn hơn và biến thiên nhiều hơn. Xác định thời gian khứ hồi đến đích là khó khăn. Ngay cả khi đã biết, việc quyết định khoảng thời gian chờ cũng khó khăn. Nếu thời gian chờ được đặt quá ngắn, chẳng hạn như 10 phút, thì bạn có thể xác định thời gian chờ quá ngắn.

/$T_{1}$
/
Trong Hình 6-42 (b), việc truyền lại không cần thiết sẽ xảy ra, gây tắc nghẽn Internet với các gói tin vô dụng. Nếu nó được đặt quá dài (ví dụ: "Trình đơn "), các gói tin sẽ bị tắc nghẽn khi truyền lại.

/$T_{2}$
/
), hiệu suất sẽ bị ảnh hưởng do sự trễ truyền lại dài bất cứ khi nào một gói tin bị mất. Hơn nữa, giá trị trung bình và phương sai của phân phối đến nhận có thể thay đổi nhanh chóng trong vòng vài giây khi sự tắc nghẽn tăng lên hoặc được giải quyết.

Giải pháp là sử dụng một thuật toán động liên tục điều chỉnh khoảng thời gian chờ, dựa trên các phép đo liên tục về hiệu suất mạng. Thuật toán thường được TCP sử dụng là do Jacobson (1988) và hoạt động như sau. Đối với mỗi kết nối, TCP duy trì một biến số, SRTT (Thời gian vòng tròn được bôi trơn), SRTT (Thời gian vòng tròn được bôi trơn), SRTT (Thời gian vòng tròn được bôi trơn), SRTT (Th

Đó là ước tính tốt nhất hiện tại về thời gian khứ hồi đến đích đến trong câu hỏi. Khi một đoạn được gửi đi, một bộ đếm thời gian được bắt đầu, để xem mất bao lâu để nhận và cũng để kích hoạt một truyền lại nếu nó mất quá lâu. Nếu nhận trở lại trước khi bộ đếm thời gian hết hạn, TCP đo lường mất bao lâu để nhận, nói R. Sau đó nó cập nhật SRTT theo công thức

$$S R T T = \alpha S R T T + (1 - \alpha) R$$

ở đâu

/$\alpha$
/
là một yếu tố làm mịn xác định các giá trị cũ bị lãng quên nhanh như thế nào.

/$\alpha = 7 / 8$
/
. Công thức này là EWMA (Exponentially Weighted Moving Average-Trung bình động có trọng số) hoặc bộ lọc thông lượng thấp để loại bỏ tiếng ồn trong mẫu.

Ngay cả khi cho giá trị tốt của SRTT, chọn thời hạn truyền lại thích hợp là một vấn đề không tầm thường. Những triển khai ban đầu của TCP sử dụng 2xRTT, nhưng kinh nghiệm cho thấy giá trị hằng số quá linh hoạt vì nó không đáp ứng khi phương sai tăng lên. Đặc biệt, các mô hình xếp hàng ngẫu nhiên (tức là Poisson) dự đoán rằng khi tải tiến gần đến dung lượng, độ trễ trở nên lớn và biến thiên cao. Điều này có thể dẫn đến việc bắn bộ đếm thời gian truyền lại và một bản sao của gói tin được truyền lại mặc dù gói tin gốc vẫn còn đang truyền qua mạng. Nó càng có nhiều khả năng xảy ra trong điều kiện tải cao, là thời gian tồi tệ nhất để gửi gói tin bổ sung vào mạng.

Để sửa chữa vấn đề này, Jacobson đề xuất làm cho giá trị thời gian chờ nhạy cảm với phương sai trong thời gian khứ hồi cũng như thời gian khứ hồi được làm mịn. Sự thay đổi này đòi hỏi phải theo dõi một biến được làm mịn khác, RTTVAR (VARiation thời gian khứ hồi) được cập nhật bằng cách sử dụng công thức

$$R T T V A R = \beta R T T V A R + (1 - \beta) | S R T T - R |$$

Đây là EWMA như trước đây và thường

/$\beta = 3 / 4$
/
. Hết thời gian truyền lại,

/$RTO$
/
, được đặt thành

$$R T O = S R T T + 4 \times R T T V A R$$

Sự lựa chọn của yếu tố 4 là hơi tùy ý, nhưng nhân với 4 có thể được thực hiện với một lần dịch chuyển, và ít hơn

/$1\%$
/
Trong tất cả các gói tin có hơn bốn độ lệch chuẩn vào cuối ngày. Lưu ý rằng RTTVAR không hoàn toàn giống với độ lệch chuẩn (nó thực sự là độ lệch trung bình) nhưng nó đủ gần trong thực tế. Bài báo của Jacobson chứa đầy những thủ thuật thông minh để tính toán thời gian chờ chỉ bằng cách sử dụng các số nguyên cộng, trừ và dịch chuyển. Nền kinh tế này không cần thiết cho các máy chủ hiện đại, nhưng nó đã trở thành một phần của văn hóa cho phép TCP chạy trên tất cả các loại thiết bị, từ siêu máy tính cho đến các thiết bị nhỏ. Cho đến nay chưa ai đặt nó trên một chip RFID, nhưng một ngày nào đó? Ai biết được.

Chi tiết hơn về cách tính thời gian chờ này, bao gồm cả cài đặt ban đầu của các biến, được đưa ra trong RFC 2988. Bộ đếm thời gian truyền lại cũng được giữ ở mức tối thiểu 1 giây, bất kể ước tính. Đây là một giá trị bảo thủ (mặc dù có phần thực nghiệm) được chọn để ngăn chặn truyền lại giả dựa trên các phép đo (Allman và Paxson, 1999).

Một vấn đề xảy ra khi thu thập các mẫu, R, của thời gian khứ hồi là phải làm gì khi một đoạn bị quá giờ và được gửi đi một lần nữa. Khi có sự thừa nhận, không rõ liệu sự thừa nhận đó có liên quan đến lần truyền đầu tiên hay sau đó. Phỏng đoán sai có thể làm hỏng nghiêm trọng thời gian chờ truyền lại. Phil Karn đã phát hiện ra vấn đề này một cách khó khăn. Karn là một người đam mê radio nghiệp dư, quan tâm đến việc truyền các gói tin TCP/IP bằng radio nghiệp dư, một phương tiện khét tiếng là không đáng tin cậy. Ông đưa ra một đề xuất đơn giản: đừng cập nhật các ước tính về bất cứ đoạn nào đã được truyền lại. Thêm vào đó, thời gian chờ sẽ tăng gấp đôi sau mỗi lần truyền lại cho đến khi đoạn đó được truyền đi lần đầu tiên. Cách sửa này được gọi là thuật toán Karn (Karn và Partridge, 1987 ). Hầu hết các ứng dụng TCP đều dùng thuật toán này.

Bộ đếm thời gian truyền lại không phải là bộ đếm thời gian duy nhất TCP dùng. Bộ đếm thời gian thứ hai là bộ đếm thời gian bền bỉ. Nó được thiết kế để ngăn chặn sự bế tắc sau đây. Đầu nhận gửi một lời xác nhận với kích cỡ cửa sổ là 0, bảo người gửi đợi. Sau đó, đầu nhận cập nhật cửa sổ, nhưng gói tin với bản cập nhật bị mất. Bây giờ người gửi và đầu nhận đang đợi người kia làm gì đó. Khi bộ đếm thời gian bền bỉ tắt, người gửi truyền một đầu dò đến đầu nhận. Đáp ứng với đầu dò cho kích cỡ cửa sổ. Nếu nó vẫn còn là 0, bộ đếm thời gian bền bỉ được đặt lại và chu kỳ lặp lại. Nếu nó khác không, dữ liệu bây giờ có thể được gửi đi.

Bộ đếm thời gian thứ ba mà một số triển khai dùng là bộ đếm thời gian giữ lại. Khi kết nối đã không hoạt động trong một thời gian dài, bộ đếm thời gian giữ lại có thể tắt để làm cho một bên kiểm tra xem bên kia còn ở đó không. Nếu nó không đáp ứng, kết nối bị chấm dứt. Tính năng này gây tranh cãi vì nó thêm chi phí và có thể chấm dứt kết nối tốt, vì phân vùng mạng thoáng qua.

Bộ đếm thời gian cuối cùng được dùng trên mỗi kết nối TCP là bộ được dùng trong trạng thái TIME WAIT trong khi đóng. Nó chạy trong thời gian tối đa gấp đôi thời gian hoạt động của gói tin để chắc chắn rằng khi đóng kết nối, mọi gói tin được tạo ra bởi nó đã chết.

# 6.5.10 Kiểm soát tắc nghẽn TCP

Chúng ta đã lưu một trong những chức năng chính của TCP cuối cùng: kiểm soát tắc nghẽn. Khi tải cung cấp cho bất kỳ mạng nào vượt quá khả năng xử lý của nó, tắc nghẽn sẽ tăng lên. Internet cũng không ngoại lệ. Lớp mạng phát hiện tắc nghẽn khi hàng đợi tăng lên tại các bộ định tuyến và cố gắng quản lý nó, nếu chỉ bằng cách thả các gói tin. Nó phụ thuộc vào lớp vận chuyển để nhận phản hồi tắc nghẽn từ lớp mạng và làm chậm tốc độ lưu lượng mà nó gửi vào mạng. Trong Internet, TCP đóng vai trò chính trong việc kiểm soát tắc nghẽn, cũng như vai trò chính trong việc vận chuyển đáng tin cậy. Đó là lý do tại sao nó là một giao thức đặc biệt.

Chúng tôi đã đề cập đến tình hình chung của kiểm soát tắc nghẽn ở Mục 6.3. Một điểm quan trọng cần nhớ là một giao thức vận tải sử dụng luật kiểm soát giảm nhân tăng phụ gia để đáp ứng với các tín hiệu tắc nghẽn nhị phân từ
