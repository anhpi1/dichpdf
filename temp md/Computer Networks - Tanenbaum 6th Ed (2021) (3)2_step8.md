Tăng lượng thông tin được gửi từ

/$b$
/
bit/giây để

/$mb$
/
chip/giây cho mỗi trạm có nghĩa là băng thông cần thiết cho CDMA lớn hơn theo hệ số

/$m$
/
Nếu chúng ta có băng tần 1MHz sẵn sàng cho 100 trạm, với FDM mỗi trạm sẽ có

/$10\mathrm{kHz}$
/
và có thể gửi với tốc độ 10 kb/g (giả sử 1 bit trên mỗi Hz ). Với CDMA, mỗi trạm sử dụng toàn bộ

/$1\mathrm{MHz}$
/
Vì vậy, tỷ lệ chip là 100 chip/bit để truyền bitrate 10 kb/g của đài trên kênh.

Trong Hình 2-22 (a) và (b), chúng ta sẽ chỉ ra các chuỗi chip được gán cho bốn trạm ví dụ và các tín hiệu mà chúng đại diện. Mỗi trạm có chuỗi chip riêng của nó. Chúng ta hãy sử dụng ký hiệu S để chỉ vector m-chip cho trạm S, và

/$\bar{S}$
/
Tất cả các chuỗi của chip là trực giao đôi, theo đó chúng ta có nghĩa là tích bên trong bình thường hoá của bất kỳ hai chuỗi chip khác biệt nào, S và T (viết là ST), là 0. Người ta biết cách tạo ra các chuỗi chip trực giao như vậy bằng cách sử dụng một phương pháp được gọi là mã Walsh.Trong thuật ngữ toán học, tính trực giao của các chuỗi chip có thể được biểu thị như sau:

$$\mathbf {S} \bullet \mathbf {T} \equiv \frac {1}{m} \sum_ {i = 1} ^ {m} S _ {i} T _ {i} = 0 \tag {2-5}$$

Trong tiếng Anh, nhiều cặp giống nhau thì khác nhau. Tính chất trực giao này sẽ chứng minh sau. Lưu ý rằng nếu

/$S \bullet T = 0$
/
, thì

/$S \bullet \bar{T}$
/
Tích bên trong chuẩn hoá của bất kỳ chuỗi chip nào với chính nó là 1:

$$\mathbf {S} \bullet \mathbf {S} = \frac {1}{m} \sum_ {i = 1} ^ {m} S _ {i} S _ {i} = \frac {1}{m} \sum_ {i = 1} ^ {m} S _ {i} ^ {2} = \frac {1}{m} \sum_ {i = 1} ^ {m} (\pm 1) ^ {2} = 1$$

0.20v Điều này xảy ra sau vì mỗi

/$m$
/
số hạng trong tích bên trong là 1, do đó tổng là

/$m$
/
. Ngoài ra, lưu ý rằng

/$\mathbf{S} \cdot \overline{\mathbf{S}} = -1$
/
.

$$A = (- 1 - 1 - 1 + 1 + 1 - 1 + 1 + 1)$$

$$B = (- 1 - 1 + 1 - 1 + 1 + 1 + 1 - 1)$$

$$C = (- 1 + 1 - 1 + 1 + 1 + 1 - 1 - 1)$$

$$D = (- 1 + 1 - 1 - 1 - 1 - 1 + 1 - 1)$$

(a)

$$\begin{array}{l} S _ {1} = C \quad = (- 1 + 1 - 1 + 1 + 1 + 1 - 1 - 1) \\ S _ {2} = B + C \quad = (- 2 0 0 0 + 2 + 2 0 - 2) \\ \mathrm{S} _ {3} = \mathrm{A} + \overline {{\mathrm{B}}} \quad = (\quad 0 \quad 0 - 2 + 2 \quad 0 - 2 \quad 0 + 2) \\ S _ {4} = A + \overline {{B}} + C = (- 1 + 1 - 3 + 3 + 1 - 1 - 1 + 1) \\ S _ {5} = A + B + C + D = (- 4 \quad 0 - 2 \quad 0 + 2 \quad 0 + 2 - 2) \\ S _ {6} = A + B + \overline {{C}} + D = (- 2 - 2 0 - 2 0 - 2 + 4 0) \\ \end{array}$$

(c)   
![](images/1741514c37b7297149364d3be0c74eed01e2796f35c42d2e76c1721e3c63112d.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Một mẫu hình học thuần túy không có chữ, số hay ký hiệu
</details>

(b)

$$\mathrm{S} _ {1} \bullet \mathrm{C} = [ 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 ] / 8 = 1$$

$$\mathrm{S} _ {2} \bullet \mathrm{C} = [ 2 + 0 + 0 + 0 + 2 + 2 + 0 + 2 ] / 8 = 1$$

$$\mathrm{S} _ {3} \cdot \mathrm{C} = [ 0 + 0 + 2 + 2 + 0 - 2 + 0 - 2 ] / 8 = 0$$

$$\mathrm{S} _ {4} \bullet \mathrm{C} = [ 1 + 1 + 3 + 3 + 1 - 1 + 1 - 1 ] / 8 = 1$$

$$\mathrm{S} _ {5} \bullet \mathrm{C} = [ 4 + 0 + 2 + 0 + 2 + 0 - 2 + 2 ] / 8 = 1$$

$$\mathrm{S} _ {6} \bullet \mathrm{C} = [ 2 - 2 + 0 - 2 + 0 - 2 - 4 + 0 ] / 8 = - 1$$

(d)

Hình 2-22. (a) Các chuỗi chip cho bốn trạm. (b) Tín hiệu các chuỗi đại diện cho (c) Sáu ví dụ về truyền dẫn. (d) Khôi phục tín hiệu của trạm C.

Trong mỗi thời gian bit, một trạm có thể truyền một số 1 (bằng cách gửi chuỗi chip của nó), nó có thể truyền một số 0 (bằng cách gửi số âm của chuỗi chip của nó), hoặc nó có thể im lặng và không truyền gì. Bây giờ chúng ta giả định rằng tất cả các trạm được đồng bộ hoá theo thời gian, vì vậy tất cả các chuỗi chip bắt đầu cùng một lúc. Khi hai hoặc nhiều trạm truyền cùng một lúc, các chuỗi lưỡng cực của chúng cộng thêm tuyến tính. Ví dụ, nếu trong một chu kỳ chip, ba trạm phát +1 và một trạm phát -1, +2 sẽ được nhận. Người ta có thể nghĩ về điều này như là các tín hiệu cộng thêm như điện áp chồng lên nhau trên kênh: ba trạm phát +1 V và một trạm phát -1 V, do đó 2 V được nhận. Ví dụ, trong Hình 2-22 (c) chúng ta thấy sáu ví dụ về một hoặc nhiều trạm truyền 1 bit cùng một lúc. Trong ví dụ đầu tiên, C truyền 1 bit, vì vậy chúng ta chỉ nhận được chuỗi chip của C. Trong ví dụ thứ hai, cả B và C truyền 1 bit, vì vậy chúng ta có tổng các chuỗi chip lưỡng cực của chúng, cụ thể là:

$$(- 1 - 1 + 1 - 1 + 1 + 1 + 1 - 1) + (- 1 + 1 - 1 + 1 + 1 + 1 - 1 - 1) = (- 2 0 0 0 + 2 + 2 0 - 2)$$

Để phục hồi luồng bit của một trạm riêng lẻ, người nhận phải biết trước chuỗi chip của trạm đó.Nó thực hiện việc phục hồi bằng cách tính tích bên trong bình thường của chuỗi chip nhận được và chuỗi chip của trạm có luồng bit mà nó đang cố phục hồi.Nếu chuỗi chip nhận được là S và người nhận đang cố gắng nghe một trạm có chuỗi chip là C, nó chỉ tính tích bên trong bình thường, SC.

Để thấy tại sao điều này hoạt động, chỉ cần tưởng tượng rằng hai trạm, A và C, đều truyền một bit cùng một lúc mà B truyền một bit 0, như trong ví dụ thứ ba.

/$S = A + \bar{B} + C$
/
, và tính toán

$$\mathbf {S} \cdot \mathbf {C} = (\mathbf {A} + \bar {\mathbf {B}} + \mathbf {C}) \cdot \mathbf {C} = \mathbf {A} \cdot \mathbf {C} + \bar {\mathbf {B}} \cdot \mathbf {C} + \mathbf {C} \cdot \mathbf {C} = 0 + 0 + 1 = 1$$

Hai số hạng đầu tiên biến mất vì tất cả các cặp chuỗi con chip đều được chọn cẩn thận để trực giao, như được biểu thị trong phương trình (2-5 ). Bây giờ ta sẽ thấy rõ tại sao đặc tính này phải được áp đặt lên các chuỗi con chip.

Để làm cho quá trình giải mã cụ thể hơn, chúng ta sẽ đưa ra sáu ví dụ trong Hình 2-22 (d ). Giả sử người nhận quan tâm đến việc trích xuất bit được gửi bởi trạm C từ mỗi trong sáu tín hiệu.

/$S_{1}$
/
thông qua

/$S_{6}$
/
Nó tính bit bằng cách tổng các tích đôi của vector S và C của Fig. 2-22 (a) và lấy 1/8 kết quả (vì m = 8 ở đây ). Các ví dụ bao gồm các trường hợp C im lặng, gửi 1 bit và gửi 0 bit, riêng lẻ và kết hợp với các truyền khác. Như đã trình bày, bit chính xác được giải mã mỗi lần. Nó giống như nói tiếng Pháp.

Về nguyên tắc, với đủ khả năng tính toán, người nhận có thể nghe tất cả những người gửi cùng một lúc bằng cách chạy thuật toán giải mã cho từng người trong số họ song song. Trong thực tế, chỉ cần nói rằng điều này nói dễ hơn làm, và biết được người gửi nào có thể đang truyền.

Trong hệ thống CDMA lý tưởng, không tiếng ồn mà chúng tôi đã nghiên cứu ở đây, số lượng trạm gửi đồng thời có thể được thực hiện lớn tùy ý bằng cách sử dụng chuỗi chip dài hơn.

/$2^{n}$
/
stations, mã Walsh có thể cung cấp

/$2^{n}$
/
chuỗi chip trực giao

có chiều dài

/$2^{n}$
/
. Tuy nhiên, một hạn chế lớn là chúng ta giả định rằng tất cả các chip đều được đồng bộ hóa kịp thời tại đầu thu. Sự đồng bộ hóa này thậm chí không xấp xỉ trong một số ứng dụng, chẳng hạn như mạng di động (trong đó CDMA đã được triển khai rộng rãi bắt đầu từ những năm 1990).

Cũng như mạng di động, CDMA được sử dụng bởi vệ tinh và mạng cáp. Chúng tôi đã bỏ qua nhiều yếu tố phức tạp trong phần giới thiệu ngắn gọn này. Các kỹ sư muốn hiểu sâu về CDMA nên đọc Viterbi (1995) và Harte et al. (2012 ). Tuy nhiên, những tài liệu tham khảo này đòi hỏi khá nhiều kiến thức nền tảng trong kỹ thuật truyền thông.

# Ghép kênh phân chia bước sóng

WDM (Wavelength Division Multiplexing) là một hình thức ghép kênh phân chia tần số, ghép nhiều tín hiệu vào một sợi quang sử dụng các bước sóng ánh sáng khác nhau. Trong Hình 2-23, bốn sợi kết hợp với nhau tại một bộ kết hợp quang học, mỗi sợi có năng lượng ở một bước sóng khác nhau. Bốn chùm tia được kết hợp vào một sợi chung duy nhất để truyền đến một điểm đến ở xa. Ở đầu xa, chùm tia được chia ra trên nhiều sợi như ở phía đầu vào. Mỗi sợi đầu ra chứa một lõi ngắn, được chế tạo

![](images/956d6ac40ecf87cef77192600b70f6db8104058926cdfb7ff51a047a73353901.jpg)  
Hình 2-23. Ghép kênh phân chia bước sóng.

Không có gì mới ở đây. Cách hoạt động này chỉ là phân chia tần số ghép kênh ở tần số rất cao, với thuật ngữ WDM đề cập đến

Mô tả kênh cáp quang theo bước sóng hoặc " màu sắc " thay vì tần số. Miễn là mỗi kênh có tần số riêng (nghĩa là bước sóng riêng) và tất cả các dải đều rời rạc, chúng có thể được ghép lại với nhau trên sợi đường dài. Sự khác biệt duy nhất với FDM điện là hệ thống quang học sử dụng lưới nhiễu xạ hoàn toàn thụ động và do đó có độ tin cậy cao.

WDM phổ biến là do năng lượng trên một kênh đơn thường chỉ rộng vài gigahertz vì đó là giới hạn hiện tại về tốc độ chuyển đổi giữa tín hiệu điện và quang. Bằng cách chạy nhiều kênh song song trên các bước sóng khác nhau, tổng băng thông được tăng tuyến tính với số lượng kênh. Vì băng thông của một băng tần sợi đơn là ca. 25.000 GHz (xem Hình 2-5), về mặt lý thuyết có khoảng trống cho 2500 kênh 10-Gbps ngay cả ở 1 bit/Hz (và tỷ

Công nghệ WDM đang phát triển với tốc độ chóng mặt, khiến công nghệ máy tính phải hổ thẹn. WDM được phát minh vào khoảng năm 1990. Các hệ thống thương mại đầu tiên có 8 kênh 2,5 Gbps/kênh; đến năm 1998, có 40 kênh 2,5 Gbps trên thị trường và nhanh chóng được áp dụng; đến năm 2006, có 192 kênh 10 Gbps và 64 kênh 40 Gbps, có khả năng lên tới 2,56 Tbps; đến năm 2019, có hệ thống có thể xử lý tới 160 kênh, hỗ trợ hơn 16 Tbps trên một cặp sợi, gấp 800 lần so với năm 1990, các kênh cũng được đóng gói chặt chẽ trên sợi, với khoảng cách 200,100 hoặc ít hơn 50 GHz.

Thu hẹp khoảng cách xuống 12,5 GHz giúp hỗ trợ 320 kênh trên một sợi đơn, tăng thêm dung lượng truyền tải. Các hệ thống như vậy với số lượng lớn kênh và khoảng cách giữa mỗi kênh ít được gọi là DWDM (Dense WDM ). Các hệ thống DWDM có xu hướng đắt hơn vì chúng phải duy trì bước sóng và tần số ổn định, do khoảng cách gần của mỗi kênh. Kết quả là, các hệ thống này điều chỉnh nhiệt độ chặt chẽ để đảm bảo tần số chính xác.

Một trong những động lực của công nghệ WDM là sự phát triển của các thành phần quang học hoàn chỉnh. Trước đây, cứ 100 km cần phải chia nhỏ tất cả các kênh và chuyển đổi từng kênh thành tín hiệu điện để khuếch đại riêng biệt trước khi chuyển đổi lại thành tín hiệu quang học và kết hợp chúng lại. Ngày nay, các bộ khuếch đại quang học hoàn chỉnh có thể tái tạo toàn bộ tín hiệu cứ sau 1000 km mà không cần chuyển đổi nhiều tín hiệu quang điện.

Trong ví dụ của Hình 2-23, chúng ta có một hệ thống bước sóng cố định. Bits từ sợi 1 đầu vào đi đến sợi 3 đầu ra, bits từ sợi 2 đầu vào đi đến sợi 1 đầu ra, v. v. Tuy nhiên, cũng có thể xây dựng các hệ thống WDM được chuyển đổi trong lĩnh vực quang học. Trong một thiết bị như thế, các bộ lọc đầu ra có thể điều chỉnh được bằng giao thoa kế Fabry-Perot hay Mach-Zehnder. Các thiết bị này cho phép các tần số đã chọn được thay đổi động bởi một máy tính điều khiển. Khả năng này cung cấp một độ linh hoạt lớn để cung cấp nhiều đường dẫn bước sóng khác nhau qua mạng điện thoại từ một tập hợp các sợi cố định. Để biết thêm thông tin về mạng quang học và WDM, xem Grobe và Eiselt (2013).

# 2.5 MẠNG ĐIỆN THOẠI CÔNG CỘNG

Khi hai máy tính gần nhau cần liên lạc, cách dễ nhất là chạy cáp giữa chúng. Mạng cục bộ (LAN) hoạt động theo cách này. Tuy nhiên, khi khoảng cách lớn hoặc có nhiều máy tính hoặc cáp phải đi qua đường công cộng hoặc quyền công cộng khác, chi phí chạy cáp riêng thường bị cấm. Hơn nữa, ở hầu hết các quốc gia trên thế giới, việc nối các đường truyền riêng vào (hoặc bên dưới) tài sản công là bất hợp pháp. Do đó, các nhà thiết kế mạng phải dựa vào các cơ sở viễn thông hiện có, chẳng hạn như mạng điện thoại, mạng di động hoặc mạng truyền hình cáp.

Từ lâu, giới hạn của mạng dữ liệu là " dặm cuối " mà khách hàng kết nối, dựa vào bất kỳ công nghệ vật lý nào, trái ngược với cơ sở hạ tầng " xương sống " cho phần còn lại của mạng truy cập. Trong thập kỷ qua, tình hình này đã thay đổi đáng kể, tốc độ 1 Gbps đến nhà ngày càng phổ biến. Mặc dù một trong những đóng góp vào tốc độ dặm cuối nhanh hơn là việc tiếp tục triển khai cáp ở rìa mạng, có lẽ đóng góp quan trọng hơn ở một số nước là kỹ thuật phức tạp của mạng điện thoại và cáp hiện có để ép băng thông ngày càng nhiều ra khỏi cơ sở hạ tầng hiện có. Hóa ra, kỹ thuật cơ sở hạ tầng vật lý hiện có để tăng tốc độ truyền dẫn rẻ hơn nhiều so với việc lắp đặt cáp mới dưới mặt đất đến nhà của mọi người. Giờ chúng ta sẽ khám phá kiến trúc và đặc điểm của từng cơ sở hạ tầng truyền thông vật lý này.

Những cơ sở hiện có này, đặc biệt là PSTN (Mạng điện thoại chuyển mạch công cộng), được thiết kế từ nhiều năm trước, với mục tiêu hoàn toàn khác: truyền giọng nói con người dưới dạng dễ nhận biết. Một đường cáp chạy giữa hai máy tính có thể truyền dữ liệu ở mức 10 Gbps hoặc hơn; mạng điện thoại có thể truyền bit với tốc độ cao. Công nghệ Đường dây Thuê bao Kỹ thuật số (DSL) ban đầu chỉ có thể truyền dữ liệu ở tốc độ vài Mbps; hiện tại, các phiên bản DSL hiện đại hơn

# 2.5.1 Cấu trúc của hệ thống điện thoại

Không lâu sau khi Alexander Graham Bell được cấp bằng sáng chế cho chiếc điện thoại vào năm 1876 (chỉ vài giờ trước đối thủ Elisha Gray), nhu cầu về phát minh mới của ông đã tăng lên. Thị trường ban đầu là bán điện thoại theo cặp. Khách hàng có thể nối một sợi dây duy nhất giữa hai chiếc điện thoại. Nếu chủ điện thoại muốn nói chuyện với người khác, họ có thể nối dây với nhau.

/$n$
/
Những người khác, những đường dây riêng biệt phải được nối với tất cả

/$n$
/
Trong vòng một năm, các thành phố bị bao phủ bởi những đường dây điện chạy qua

Trong một cuộc tranh luận gay gắt giữa các nhà và cây cối, người ta đã nhận ra ngay lập tức rằng mô hình kết nối mọi điện thoại với mọi điện thoại khác, như trong Hình 2-24 (a), sẽ không hoạt động.

![](images/9331b4162e8b18c5b068a5b214c8ed1fd2d7f70e67454d07343297cd1e3fcca2.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Sơ đồ mạng hình học với các nút và cạnh được kết nối với nhau (không có văn bản hoặc ký hiệu)
</details>

(a)

![](images/c3086cc666a1f4752003820dec00c9e8144cd0461fd11d39480bf743db35f823.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Sơ đồ trừu tượng của các nút liên kết phát ra từ một điểm trung tâm (không có văn bản hoặc nhãn)
</details>

(b)

![](images/6eda6b724165ae8c3dace8f5efcd6d34ba914225dea258d7bd66b5f162662c62.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Nút"] --> B["Nút"]
B --> C["Nút"]
C --> D["Nút"]
D --> E["Nút"]
E --> F["Nút"]
F --> G["Nút"]
G --> H["Nút"]
H --> I["Node"]
Tôi --> J["Nút"]
J --> K["Nút"]
K --> L["Nút"]
L --> M["Nút"]
M --> N["Nút"]
N --> O["Nút"]
O --> P["Nút"]
P --> Q["Nút"]
Q --> R["Nút"]
R --> S["Nút"]
S --> T["Nút"]
T --> U["Nút"]
U --> V["Nút"]
V --> W["Nút"]
W --> X["Nút"]
X --> Y["Nút"]
Y --> Z["Nút"]
```
</details>

(c)   
Hình 2-24. (a) Mạng được kết nối đầy đủ. (b) Bộ chuyển mạch tập trung. (c) Phân cấp hai cấp.

Bell sớm nhận ra vấn đề này và thành lập Công ty Điện thoại Bell, mở văn phòng chuyển mạch đầu tiên (ở New Haven, Connecticut) vào năm 1878. Công ty này chạy dây đến nhà hoặc văn phòng của khách hàng. Để gọi điện, khách hàng sẽ quay số để tạo ra tiếng chuông trong văn phòng công ty điện thoại để thu hút sự chú ý của nhân viên tổng đài, sau đó nhân viên tổng đài sẽ kết nối người gọi với máy bằng cách sử dụng cáp khởi động ngắn. Mô hình của một văn phòng chuyển mạch đơn được minh họa trong Hình 2-24 (b).

Chẳng bao lâu sau, các văn phòng chuyển mạch của Bell System xuất hiện ở khắp mọi nơi và mọi người muốn thực hiện các cuộc gọi đường dài giữa các thành phố, vì vậy Bell System bắt đầu kết nối các văn phòng chuyển mạch. Vấn đề ban đầu sớm quay trở lại: việc kết nối các văn phòng chuyển mạch với nhau bằng dây nối giữa chúng nhanh chóng trở nên khó kiểm soát, vì vậy các văn phòng chuyển mạch cấp hai được phát minh. Sau một thời gian, cần nhiều văn phòng cấp hai, như hình 2-24 (c ). Cuối cùng, hệ thống phân cấp này tăng lên năm cấp.

Đến năm 1890, ba phần chính của hệ thống điện thoại đã được thiết lập: phòng chuyển mạch, dây nối giữa khách hàng và phòng chuyển mạch (giờ đây được cân bằng, cách điện, xoắn thay vì mở dây với một vòng quay trái đất) và các kết nối đường dài giữa các phòng chuyển mạch. Để biết lịch sử kỹ thuật ngắn gọn của hệ thống điện thoại, xem Hawley (1991).

Kể từ đó, mô hình Bell System cơ bản vẫn được cải tiến trong hơn 100 năm. Mô tả sau đây đơn giản hóa nhưng vẫn mang lại hương vị thiết yếu. Mỗi điện thoại có hai dây đồng đi thẳng đến văn phòng cuối gần nhất của công ty điện thoại (còn gọi là văn phòng trung tâm địa phương ). Khoảng cách thường là khoảng 1 đến 2 km.

/$10\mathrm{km}$
/
Ở thành phố ngắn hơn ở nông thôn. Ở nông thôn, dân số tăng từ 20% lên 20%.

Chỉ riêng ở Mỹ đã có khoảng 22.000 văn phòng tổng đài. Các kết nối hai dây giữa điện thoại của mỗi thuê bao và văn phòng tổng đài được biết đến trong thương mại là vòng lặp địa phương. Nếu vòng lặp địa phương trên thế giới được kéo dài từ đầu này đến đầu kia, chúng sẽ kéo dài đến mặt trăng và quay trở lại 1000 lần.

Có thời điểm, 80% giá trị vốn của A T&T là đồng trong các vòng lặp địa phương. A T&T thực tế là mỏ đồng lớn nhất thế giới. May mắn thay, thực tế này không được cộng đồng đầu tư biết đến nhiều. Nếu được biết, một số công ty đột kích có thể đã mua A T&T, chấm dứt tất cả dịch vụ điện thoại ở Mỹ, cắt đứt tất cả dây dẫn và bán nó cho một nhà máy luyện đồng để thu hồi vốn nhanh chóng.

Nếu một thuê bao gắn với một văn phòng cuối nhất định gọi một thuê bao khác gắn với cùng một văn phòng cuối, cơ chế chuyển mạch trong văn phòng thiết lập kết nối điện trực tiếp giữa hai vòng lặp cục bộ. Kết nối này vẫn còn nguyên vẹn trong suốt thời gian gọi.

Nếu điện thoại được gọi được gắn vào một đầu cuối khác, phải sử dụng một quy trình khác. Mỗi đầu cuối có một số đường dây đi đến một hoặc nhiều trung tâm chuyển mạch gần đó, được gọi là văn phòng thu phí (hoặc, nếu chúng nằm trong cùng một địa phương, văn phòng song song).

Nếu cả văn phòng đầu cuối của người gọi và callee đều có trunk kết nối phí đến cùng một văn phòng thu phí (có khả năng xảy ra nếu chúng tương đối gần nhau), kết nối có thể được thiết lập trong văn phòng thu phí.Mạng điện thoại chỉ bao gồm điện thoại (các chấm nhỏ), văn phòng đầu cuối (các chấm lớn) và văn phòng thu phí (các ô vuông) được hiển thị trong Hình 2-24 (c).

Nếu người gọi và callee không có chung văn phòng thu phí, một đường dẫn sẽ phải được thiết lập giữa hai văn phòng thu phí. Các văn phòng thu phí giao tiếp với nhau thông qua các trung tâm liên kết băng thông rộng (còn gọi là trung tâm liên văn phòng ). Trước khi A T&T tan rã năm 1984, hệ thống điện thoại Hoa Kỳ đã sử dụng định tuyến phân cấp để tìm đường dẫn, đi đến các cấp độ cao hơn của hệ thống phân cấp cho đến khi có chung văn phòng chuyển mạch. Sau đó, hệ thống này được thay thế bằng định

![](images/fc5abf48dd9b97c7f626a0defd5926cf93a3d74ec26987269d9850a37dd8778a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Điện thoại"] --> B["Kết thúc văn phòng"]
B --> C["Văn phòng thu phí"]
C --> D["Các văn phòng chuyển mạch trung gian"]
D --> E["Văn phòng thu phí"]
E --> F["Kết thúc văn phòng"]
F --> G["Điện thoại"]
B --> H["Vòng lặp cục bộ"]
B --> I["Trục nối thu phí"]
C --> J["Đường dây liên lạc có băng thông rất cao"]
E --> K["Trống thu phí kết nối"]
F --> L["Vòng lặp cục bộ"]
```
</details>

Hình 2-25. Một tuyến đường vòng điển hình cho một cuộc gọi đường dài.

Một loạt các phương tiện truyền dẫn được sử dụng cho viễn thông.Không giống như các toà nhà văn phòng hiện đại, nơi dây điện thường là Loại 5 hoặc Loại 6, các vòng lặp cục bộ đến nhà chủ yếu bao gồm các cặp xoắn Loại 3, mặc dù một số vòng lặp cục bộ hiện cũng là sợi.Cáp đồng trục, vi sóng và đặc biệt là sợi quang được sử dụng rộng rãi giữa các văn phòng chuyển mạch.

Trước đây, truyền dẫn trong hệ thống điện thoại là tín hiệu analog, tín hiệu thoại thực tế được truyền đi dưới dạng điện áp từ nguồn đến đích. Với sự ra đời của cáp quang, điện tử kỹ thuật số và máy tính, tất cả các thân và công tắc giờ đây đều là kỹ thuật số, để lại vòng lặp cục bộ là công nghệ analog cuối cùng trong hệ thống. Truyền dẫn số được ưa chuộng vì không cần phải tái tạo chính xác một dạng sóng analog sau khi nó đã đi qua nhiều bộ khuếch đại trong một cuộc gọi dài. Chỉ cần phân biệt chính xác 0 và 1 là đủ. Đặc tính này khiến truyền dẫn số đáng tin cậy hơn analog, rẻ hơn và dễ bảo trì hơn.

Tóm lại, hệ thống điện thoại bao gồm ba thành phần chính:

1. Vòng lặp tại địa phương (cặp xoắn tương tự giữa văn phòng đầu mối với nhà, cơ sở sản xuất kinh doanh tại địa phương).
2. Thùng (liên kết cáp quang số băng thông rất rộng kết nối với các tổng đài).
3. Trạm chuyển mạch (nơi các cuộc gọi được chuyển từ máy chủ này sang máy chủ khác bằng phương tiện điện tử hoặc quang học).

Các vòng lặp cục bộ cho phép mọi người truy cập vào toàn bộ hệ thống, vì vậy chúng rất quan trọng. Không may thay, chúng cũng là mắt xích yếu nhất trong hệ thống. Thách thức chính đối với các thân máy đường dài liên quan đến việc thu thập nhiều cuộc gọi và gửi chúng qua cùng một sợi, được thực hiện bằng cách ghép kênh bước sóng (WDM ). Cuối cùng, có hai cách khác nhau về cơ bản để chuyển mạch: chuyển mạch mạch và chuyển mạch gói. Chúng ta sẽ xem xét cả hai.

# 2.5.2 Các vòng lặp cục bộ: Modem điện thoại, ADSL, và sợi

Trong phần này, chúng ta sẽ nghiên cứu vòng lặp cục bộ, cả cũ và mới. Chúng ta sẽ đề cập đến modem điện thoại, ADSL và cáp kết nối đến nhà. Ở một số nơi, vòng lặp cục bộ đã được hiện đại hóa bằng cách lắp cáp quang (hoặc ít nhất là rất gần) đến nhà. Những thiết bị này hỗ trợ mạng máy tính từ đầu, với vòng lặp cục bộ có băng thông rộng cho các dịch vụ dữ liệu. Không may là chi phí lắp đặt cáp kết nối đến nhà là rất lớn. Đôi khi, nó được thực hiện khi các đường phố địa phương được đào lên cho các mục đích khác; một số thành phố, đặc biệt là ở các khu đô thị đông dân cư, có vòng lặp cục bộ. Tuy nhiên, nhìn chung, vòng lặp cục bộ là ngoại lệ, nhưng rõ ràng là trong tương lai.

# Modem điện thoại

Hầu hết mọi người đều quen thuộc với vòng lặp địa phương hai dây từ văn phòng cuối của công ty điện thoại vào nhà. Vòng lặp địa phương cũng thường được gọi là " dặm cuối cùng ", mặc dù chiều dài có thể lên đến vài dặm. Nhiều nỗ lực đã được dành cho việc ép mạng dữ liệu ra khỏi vòng lặp địa phương bằng đồng đã được triển khai. Modem điện thoại gửi dữ liệu số giữa các máy tính qua kênh hẹp mà mạng điện thoại cung cấp cho cuộc gọi thoại. Chúng từng được sử dụng rộng rãi, nhưng phần lớn đã bị thay thế bởi các công nghệ băng thông rộng như A

Để gửi bit qua vòng lặp cục bộ, hoặc bất kỳ kênh vật lý nào khác cho vấn đề đó, chúng phải được chuyển đổi thành tín hiệu tương tự có thể được truyền qua kênh. Việc chuyển đổi này được thực hiện bằng cách sử dụng các phương pháp điều chế số mà chúng ta đã nghiên cứu trong phần trước. Ở đầu kia của kênh, tín hiệu tương tự được chuyển đổi trở lại thành bit.

Một thiết bị chuyển đổi giữa một dòng bit kỹ thuật số và tín hiệu analog đại diện cho các bit được gọi là modem, viết tắt của "bộ giải điều chế bộ điều biến." Modem có nhiều loại, bao gồm modem điện thoại, modem DSL, modem cáp và modem không dây. Trong trường hợp cáp hoặc modem DSL, thiết bị thường là một phần cứng riêng biệt nằm giữa đường dây vật lý đi vào nhà và phần còn lại của mạng trong nhà. Các thiết bị không dây thường có modem tích hợp sẵn. Theo logic, modem được chèn giữa máy tính (digital) và hệ

![](images/78ba6ace99a956cd0d673a89fb2277796f9ab06fa27d5eac8b118432a0318762.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy tính"] --> B["Modem"]
B --> C["Vòng lặp cục bộ (analog)"]
C --> D["Codec"]
D --> E["Đường trục (kỹ thuật số, cáp quang)"]
E --> F["Dòng kỹ thuật số"]
F --> G["ISP 2"]
E --> H["Dòng Analog"]
H --> I["Modem"]
Tôi --> J["ISP 1"]
D --> K["Kết thúc văn phòng"]
K --> L["Codec"]
L --> M["Modem"]
```
</details>

Hình 2-26. Việc sử dụng cả truyền tải analog và kỹ thuật số cho một cuộc gọi giữa máy tính với máy tính. Việc chuyển đổi được thực hiện bởi các modem và codec.

Modem điện thoại được sử dụng để gửi bit giữa hai máy tính qua một đường dây điện thoại cấp giọng nói, thay cho cuộc trò chuyện thường lấp đầy dòng.

Khó khăn chính trong việc làm như vậy là đường dây điện thoại cấp giọng nói bị giới hạn ở 3100 Hz, khoảng thời gian đủ để thực hiện một cuộc trò chuyện. Băng thông này nhỏ hơn bốn bậc so với băng thông được sử dụng cho Ethernet hoặc 802.11 (WiFi ). Không có gì ngạc nhiên khi tốc độ dữ liệu của modem điện thoại cũng nhỏ hơn bốn bậc so với Ethernet và 802.11.

Chúng ta hãy chạy các con số để xem tại sao lại như vậy. Định lý Nyquist cho chúng ta biết rằng ngay cả với một đường dây 3000Hz hoàn hảo (mà một đường dây điện thoại thì rõ ràng là không) thì cũng không có lý do gì để gửi các ký hiệu với tốc độ nhanh hơn 6000 baud. Ví dụ, chúng ta hãy xem xét một modem cũ gửi với tốc độ 2400 ký hiệu/giây, (2400 baud) và tập trung vào việc nhận được nhiều bit trên mỗi ký hiệu trong khi cho phép lưu lượng giao thông ở cả hai hướng cùng một lúc (bằng cách sử dụng tần số khác nhau cho các hướng khác nhau).

Modem 2400-bps khiêm tốn sử dụng 0 volt cho logic 0 và 1 volt cho logic 1, với 1 bit cho mỗi ký hiệu.Một bước tiến, nó có thể sử dụng bốn ký hiệu khác nhau, như trong bốn giai đoạn của QPSK, vì vậy với 2 bit/ký hiệu, nó có thể có được tốc độ dữ liệu là 4800 bps.

Tốc độ xử lý cao hơn đã đạt được một bước tiến dài khi công nghệ được cải tiến. Tốc độ xử lý cao hơn đòi hỏi bộ ký hiệu lớn hơn (xem Hình 2-17 ). Với nhiều ký hiệu, ngay cả một lượng nhiễu nhỏ trong biên độ hoặc pha được phát hiện cũng có thể gây ra lỗi. Để giảm nguy cơ lỗi, các chuẩn cho modem tốc độ cao sử dụng một số ký hiệu để sửa lỗi. Sơ đồ được gọi là TCM (Trellis Coded Modulation ). Một số chuẩn modem phổ biến được trình bày trong Hình 2-27.

<table><tr><td>Modem standard</td><td>Baud</td><td>Bits/symbol</td><td>Bps</td></tr><tr><td>V.32</td><td>2400</td><td>4</td><td>9600</td></tr><tr><td>V.32 bis</td><td>2400</td><td>6</td><td>14,400</td></tr><tr><td>V.34</td><td>2400</td><td>12</td><td>28,800</td></tr><tr><td>V.34 bis</td><td>2400</td><td>14</td><td>33,600</td></tr></table>

Hình 2-27. Một số tiêu chuẩn modem và tốc độ bit của chúng

Tại sao nó dừng lại ở 33.600 bps? Lý do là giới hạn Shannon cho hệ thống điện thoại là khoảng 35 kb/g dựa trên độ dài trung bình và chất lượng của các vòng lặp địa phương. Đi nhanh hơn mức này sẽ vi phạm các định luật vật lý (bộ phận nhiệt động lực học) hoặc đòi hỏi các vòng lặp địa phương mới (đang dần được thực hiện).

Tuy nhiên, có một cách để thay đổi tình hình. Tại điểm cuối của công ty điện thoại, dữ liệu được chuyển đổi sang dạng số để truyền trong mạng điện thoại (nền tảng của mạng điện thoại đã được chuyển đổi từ analog sang digital từ lâu).

Cách tiếp cận này là cách modem 56kbps hoạt động.Một đầu cuối, thường là ISP (Nhà cung cấp dịch vụ Internet), nhận được nguồn cấp dữ liệu kỹ thuật số chất lượng cao từ gần nhất

Như vậy, khi một đầu kết nối là tín hiệu chất lượng cao, như hiện nay với hầu hết các ISP, tốc độ dữ liệu tối đa có thể lên tới 70 kb/g. Giữa hai người dùng gia đình có modem và đường truyền analog, tốc độ tối đa vẫn là 33,6 kb/g.

Lý do modem 56kbps (thay vì modem 70kbps) được sử dụng có liên quan đến định lý Nyquist. Một kênh điện thoại được mang bên trong hệ thống điện thoại như các mẫu số. Mỗi kênh điện thoại có độ rộng 4000 Hz khi bao gồm cả các dải bảo vệ. Số mẫu mỗi giây cần thiết để tái tạo nó là 8000. Số bit mỗi mẫu ở Bắc Mỹ là 8, trong đó một bit được sử dụng cho mục đích kiểm soát, cho phép dữ liệu người dùng 56.000 bit/giây.

Kết quả cuối cùng là các tiêu chuẩn modem V90 và V92. Chúng cung cấp kênh hạ lưu 56kbps (ISP đến người dùng) và kênh thượng lưu 33,6kbps và 48kbps (người dùng đến ISP ). Sự bất cân xứng này là do thường có nhiều dữ liệu được truyền từ ISP đến người dùng hơn so với cách khác. Điều này cũng có nghĩa là có thể phân bổ nhiều băng thông giới hạn hơn cho kênh hạ lưu để tăng cơ hội hoạt động với tốc độ 56 kb/g.

# Đường dây thuê bao kỹ thuật số (DSL)

Khi ngành điện thoại cuối cùng cũng đạt được 56 kb/g, nó tự khen ngợi mình vì đã hoàn thành tốt công việc. Trong khi đó, ngành truyền hình cáp đang cung cấp tốc độ lên tới 10 Mbps cho các đường truyền chia sẻ. Khi truy cập Internet trở thành một phần quan trọng trong kinh doanh, các công ty điện thoại địa phương bắt đầu nhận ra họ cần một sản phẩm cạnh tranh hơn. Câu trả lời của họ là cung cấp các dịch vụ số mới qua vòng lặp địa phương.

Ban đầu, có nhiều dịch vụ tốc độ cao chồng chéo nhau, tất cả đều có tên xDSL (Digital Subscriber Line-Đường dây Thuê bao Kỹ thuật số).

Lý do khiến modem chậm đến thế là vì điện thoại được phát minh ra để truyền tải giọng nói của con người, và toàn bộ hệ thống đã được tối ưu hóa một cách cẩn thận cho mục đích này. Dữ liệu luôn là những đứa trẻ con. Tại thời điểm mỗi vòng lặp cục bộ kết thúc ở đầu cuối, dây dẫn chạy qua một bộ lọc làm suy giảm tất cả các tần số dưới 300 Hz và trên 3400 Hz. Khoảng cách giữa các điểm 300 Hz và 3400 Hz không hề ngắn-vì thế băng thông thường được trích dẫn là 400

Mẹo làm cho xDSL hoạt động là khi một khách hàng đăng ký nó, đường dây đến được kết nối với một loại công tắc khác không có điều này

Bộ lọc, do đó làm cho toàn bộ dung lượng của vòng lặp cục bộ có sẵn. Các yếu tố giới hạn sau đó trở thành vật lý của vòng lặp cục bộ, hỗ trợ khoảng 1 MHz, không phải là nhân tạo băng thông 3100 Hz tạo ra bởi bộ lọc.

Thật không may, dung lượng của vòng lặp cục bộ giảm khá nhanh theo khoảng cách từ điểm cuối đến điểm cuối vì tín hiệu ngày càng bị suy giảm dọc theo dây. Nó cũng phụ thuộc vào độ dày và chất lượng chung của cặp xoắn. Biểu đồ về băng thông tiềm năng như một hàm của khoảng cách được đưa ra trong Hình 2-28. Hình này giả định rằng tất cả các yếu tố khác đều tối ưu (dây mới, bó khiêm tốn, v. v.).

![](images/b8073ab9c909b2557dc3f3ac0f29dfe523230dba8ecb3956c430f015bd1e991f.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Mét | Mb/giây |
| :--- | :--- |
| 0 | 51 |
| 1000 | 26 |
| 1500 | 13 |
| 2700 | 8 |
| 3700 | 6 |
| 5000 | 2 |
| 5500 | 1 |
</details>

Hình 2-28. Băng thông so với khoảng cách trên UTP loại 3 cho DSL.

Kết quả này đã tạo ra vấn đề cho các công ty điện thoại. Khi chọn tốc độ, họ đồng thời chọn bán kính mà dịch vụ không thể cung cấp. Điều này có nghĩa là khi khách hàng ở xa cố gắng đăng ký dịch vụ, họ có thể được bảo rằng: "Cảm ơn rất nhiều vì sự quan tâm của bạn, nhưng bạn sống quá xa văn phòng gần nhất để có thể sử dụng dịch vụ này. Bạn có thể di chuyển được không?" Tốc độ càng thấp, bán kính càng lớn và càng có nhiều khách hàng. Nhưng tốc độ càng thấp, dịch vụ càng kém hấp dẫn và càng ít người sẵn sàng trả tiền. Đây là nơi doanh nghiệp tiếp cận với công nghệ.

Các dịch vụ xDSL đều được thiết kế với một số mục tiêu nhất định. Thứ nhất, các dịch vụ phải hoạt động trên các vòng lặp nội hạt xoắn loại 3 hiện có. Thứ hai, chúng không được ảnh hưởng đến điện thoại và máy fax hiện có của khách hàng. Thứ ba, chúng phải nhanh hơn 56 kb/g. Thứ tư, chúng phải luôn hoạt động, chỉ tính phí hàng tháng và không tính phí mỗi phút.

Để đạt được mục tiêu kỹ thuật, phổ 1,1MHz sẵn có trên vòng lặp cục bộ được chia thành 256 kênh độc lập với tần số 4312,5 Hz. Cách sắp xếp này được thể hiện trong Hình 2-29. Sơ đồ OFDM mà chúng ta đã thấy ở phần trước được sử dụng để gửi dữ liệu qua các kênh này, mặc dù nó thường được gọi là DMT (Discrete MultiTone) trong ngữ cảnh ADSL. Kênh 0 được sử dụng cho POTS (Plain Old

Dịch vụ điện thoại) Không sử dụng các kênh 1-5 để giữ cho tín hiệu thoại và dữ liệu không can thiệp lẫn nhau. Trong số 250 kênh còn lại, một kênh dùng để điều khiển ngược dòng và một kênh dùng để điều khiển xuôi dòng. Phần còn lại có sẵn cho dữ liệu người dùng.

![](images/ce554acfd9c8b059ec274ec2aad5c8b2be3b7371c9870420be78b6ad4e481c44.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| Tần số | Quyền lực |
| --------- | ----- |
| 0 | 0 |
| 25 | 256 |
| 1100 kHz | 0 |
</details>

Hình 2-29. Hoạt động của ADSL sử dụng điều chế đa âm rời rạc.

Về nguyên tắc, mỗi kênh còn lại có thể được sử dụng cho một luồng dữ liệu phức tạp đầy đủ, nhưng sóng hài, nhiễu xuyên tâm và các hiệu ứng khác giữ cho hệ thống thực tế dưới giới hạn lý thuyết. Nhà cung cấp phải xác định có bao nhiêu kênh cho thượng nguồn và bao nhiêu cho hạ nguồn. Về mặt kỹ thuật, có thể kết hợp 50/50 kênh thượng nguồn và hạ nguồn, nhưng hầu hết các nhà cung cấp phân bổ khoảng 80-90% băng thông cho kênh hạ nguồn vì hầu hết người dùng tải xuống nhiều dữ liệu hơn tải lên. Lựa chọn này tạo ra chữ "A" trong ADSL. Cách chia phổ biến là 32 kênh thượng nguồn và phần còn lại ở hạ nguồn. Cũng có thể có một vài kênh thượng nguồn cao nhất là hai chiều để tăng băng thông, mặc dù để tối ưu hoá điều này đòi hỏi phải thêm một mạch đặc biệt để triệt tiêu tiếng vang.

Chuẩn quốc tế ADSL, được gọi là G.dmt, được phê duyệt vào năm 1999. Nó cho phép tốc độ lên đến 8 Mbps xuôi dòng và 1 Mbps ngược dòng. Nó được thay thế bởi thế hệ thứ hai vào năm 2002, được gọi là ADSL2, với nhiều cải tiến khác nhau để cho phép tốc độ lên đến 12 Mbps xuôi dòng và 1 Mbps ngược dòng. ADSL2 + nhân đôi thông lượng xuống đến 24 Mbps bằng cách nhân đôi băng thông để sử dụng 2.2 MHz trên cặp xoắn.

Cải tiến tiếp theo (năm 2006) là VDSL, đẩy tốc độ dữ liệu qua vòng lặp địa phương ngắn hơn lên 52 Mbps xuôi dòng và 3 Mbps ngược dòng. Sau đó, một loạt các tiêu chuẩn mới từ năm 2007 đến năm 2011, dưới tên VDSL2, trên vòng lặp địa phương chất lượng cao được quản lý để sử dụng băng thông 12MHz và đạt được tốc độ dữ liệu 200 Mbps xuôi dòng và 100 Mbps ngược dòng. Năm 2015, Vplus được đề xuất cho vòng lặp địa phương ngắn hơn 250m. Về nguyên tắc, nó có thể đạt được 300 Mbps xuôi dòng và 100 Mbps ngược dòng, nhưng làm cho nó hoạt động trong thực tế không dễ dàng. Chúng ta có thể ở gần cuối đường dây ở đây cho các đường dây Loại 3 hiện có, ngoại trừ khoảng cách ngắn hơn.

Trong mỗi kênh, điều chế QAM được sử dụng với tốc độ khoảng 4000 ký hiệu/giây. Chất lượng dòng trong mỗi kênh được theo dõi liên tục và tốc độ dữ liệu

được điều chỉnh bằng cách sử dụng một chòm sao lớn hơn hoặc nhỏ hơn, như trong Hình 2-17. Các kênh khác nhau có thể có tốc độ dữ liệu khác nhau, với tối đa 15 bit mỗi ký hiệu được gửi trên kênh có SNR cao và xuống 2, 1 hoặc không có bit mỗi ký hiệu được gửi trên kênh có SNR thấp tùy thuộc vào tiêu chuẩn.

Một cách sắp xếp ADSL điển hình được minh hoạ trong Hình 2-30. Trong sơ đồ này, kỹ thuật viên công ty điện thoại phải lắp đặt NID (Thiết bị giao diện mạng) tại cơ sở của khách hàng. Hộp nhựa nhỏ này đánh dấu sự kết thúc tài sản của công ty điện thoại và sự bắt đầu tài sản của khách hàng. Gần NID (hoặc đôi khi kết hợp với nó) là bộ tách, một bộ lọc analog tách băng tần 0-4000 Hz mà POTS sử dụng khỏi dữ liệu. Tín hiệu

![](images/d7f77a1fb073ce71f0913560b1ad600a7863e0761f90066ef43354e7db67e047.jpg)

<chi tiết>
<summary>sơ đồ</summary>

```nàng tiên cá
đồ thị TD
A["Công tắc giọng nói"] --> B["Codec"]
B --> C["Bộ chia"]
C --> D["DSLAM"]
D --> E["Tới ISP"]
F["Văn phòng cuối công ty điện thoại"] --> G["Đường dây điện thoại"]
G --> H["NID"]
H --> I["modem ADSL"]
Tôi --> J["Ethernet"]
J --> K["Máy tính"]
L["Cơ sở khách hàng"] --> M["Điện thoại"]
M --> N["Bộ chia"]
N --> O["modem ADSL"]
O --> P["Ethernet"]
P --> Q["Máy tính"]
```
</details>

Hình 2-30. Cấu hình thiết bị ADSL điển hình.

Ở đầu kia của dây, ở phía cuối văn phòng, một bộ tách tương ứng được cài đặt. Ở đây, phần thoại của tín hiệu được lọc ra và gửi đến công tắc thoại thông thường. Tín hiệu trên 26 kHz được chuyển đến một loại thiết bị mới gọi là DSLAM (Digital Subscriber Line Access Multiplexer), chứa cùng loại bộ xử lý tín hiệu số như modem ADSL. DSLAM chuyển đổi tín hiệu thành bit và gửi gói tin đến mạng dữ liệu của nhà cung cấp dịch vụ Internet.

Sự tách biệt hoàn toàn giữa hệ thống giọng nói và ADSL làm cho việc triển khai ADSL tương đối dễ dàng cho một công ty điện thoại.Tất cả những gì cần thiết là mua một DSLAM và bộ tách và gắn các thuê bao ADSL vào bộ tách.

Các dịch vụ băng thông rộng khác được phân phối qua mạng điện thoại (ví dụ: ISDN) yêu cầu công ty điện thoại thực hiện những thay đổi lớn hơn nhiều đối với thiết bị chuyển mạch hiện có.

Bước tiến tiếp theo của việc triển khai DSL là đạt tốc độ truyền tải từ 1 Gbps trở lên. Những nỗ lực này tập trung vào nhiều kỹ thuật bổ sung, bao gồm một kỹ thuật gọi là liên kết, tạo ra một kết nối DSL ảo bằng cách kết hợp hai hoặc nhiều kết nối DSL vật lý. Rõ ràng, nếu kết hợp hai cặp xoắn, người ta có thể tăng gấp đôi băng thông. Ở một số nơi, dây điện thoại đi vào nhà sử dụng cáp có hai cặp xoắn. Ý tưởng ban đầu là cho phép hai đường dây điện thoại và số điện thoại riêng biệt trong nhà, nhưng bằng cách liên kết cặp, một kết nối Internet tốc độ cao hơn có thể đạt được. Ngày càng nhiều ISP ở châu Âu, Úc, Canada và Mỹ triển khai công nghệ G.fast sử dụng liên kết cặp. Cũng như các dạng DSL khác, hiệu suất của G.fast phụ thuộc vào khoảng cách truyền tải; các thử nghiệm gần đây cho thấy tốc độ đối xứng đạt tới 1 Gbps ở khoảng cách 100 mét. Khi kết hợp với triển khai sợi gọi là FTTdp (Fiber to the Distribution Point), đưa sợi đến điểm phân phối của vài trăm thuê bao và dùng đồng để truyền dữ liệu trên đường đến nhà (trong VDSL2, có thể lên tới 1 km, dù tốc độ thấp hơn ). FTTdp chỉ là một dạng triển khai sợi, đưa sợi từ lõi mạng đến một điểm gần cạnh mạng. Phần tiếp theo sẽ mô tả các cách triển khai sợi khác nhau.

# Fiber To The X (FTTX)

Tốc độ của mạng đường cuối thường bị hạn chế bởi cáp đồng dùng trong mạng điện thoại thông thường, không thể truyền dữ liệu với tốc độ cao trên khoảng cách dài như cáp sợi. Vì vậy, mục tiêu cuối cùng, tiết kiệm chi phí, là đưa cáp sợi đến tận nhà khách hàng, đôi khi được gọi là FTTH (Fiber to the Home ). Các công ty điện thoại tiếp tục cố gắng cải thiện hiệu suất của vòng lặp cục bộ, thường bằng cách triển khai cáp sợi đến tận nhà. Nếu không trực tiếp đến nhà, công ty có thể cung cấp FTTN (Fiber to the Node) ( hoặc khu vực lân cận), theo đó cáp được kết thúc trong tủ trên đường phố, đôi khi cách nhà khách hàng vài dặm. Cáp đến điểm phân phối (FTTdp), như đã đề cập ở trên, di chuyển cáp gần nhà khách hàng hơn một bước, thường đưa cáp đến cách vài mét. Ở giữa các lựa chọn này là FTTC (Fiber to the Curb ). Tất cả các thiết kế FTTX (Fiber to the X) đôi khi còn được gọi là "cáp trong vòng lặp " vì một lượng sợi được sử dụng trong vòng lặp cục bộ.

Một số biến thể của dạng "FTTX" (trong đó X là viết tắt của tầng hầm, lề đường hoặc khu phố) tồn tại. Chúng được sử dụng để lưu ý rằng việc triển khai sợi có thể đạt gần ngôi nhà. Trong trường hợp này, đồng (cặp xoắn hoặc cáp đồng trục) cung cấp tốc độ đủ nhanh trong khoảng cách ngắn cuối cùng. Việc lựa chọn bao xa để đặt

Sợi quang là một ngành kinh tế, cân bằng chi phí với doanh thu dự kiến. Trong mọi trường hợp, sợi quang đã vượt qua rào cản truyền thống của "km cuối cùng." Chúng ta sẽ tập trung vào FTTH trong cuộc thảo luận của chúng ta.

Giống như các dây đồng trước đó, vòng lặp cục bộ sợi quang là thụ động, có nghĩa là không cần thiết bị cấp nguồn để khuếch đại hoặc xử lý tín hiệu. Sợi quang đơn giản mang tín hiệu giữa nhà và văn phòng cuối. Điều này, đến lượt nó, giảm chi phí và cải thiện độ tin cậy. Thông thường, các sợi từ các ngôi nhà được nối lại với nhau để mỗi nhóm lên đến 100 ngôi nhà chỉ có một sợi đến văn phòng cuối. Theo hướng hạ lưu, các bộ tách quang chia tín hiệu từ văn phòng cuối để nó đến tất cả các ngôi nhà.

Kiến trúc này được gọi là PON (Mạng quang học trực tiếp) và nó được hiển thị trong Hình 2-31. Nó phổ biến để sử dụng một bước sóng được chia sẻ giữa tất cả các ngôi nhà để truyền xuôi dòng và một bước sóng khác để truyền ngược dòng.

![](images/7e674c191b9362cb6de7389ba73777d745502d4db6213a56bfcbd744336b79b8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Phần còn lại của mạng"] --> B["End office"]
B --> C["→ λ_down"]
B --> D["← λ_up"]
C --> E["Sợi"]
D --> E
E --> F["Bộ chia/kết hợp quang"]
F --> G["λ_down"]
F --> H["← λ_up"]
G --> I["Đầu Ra 1"]
H --> J["Đầu ra 2"]
Tôi --> K["Đầu Ra 3"]
J --> L["Đầu ra 4"]
```
</details>

Hình 2-31. Mạng quang thụ động cho sợi tới nhà.

Ngay cả khi chia tách, băng thông rộng và độ suy giảm của sợi cáp cũng khiến PON có thể cung cấp tốc độ cao cho người dùng ở khoảng cách lên đến 20 km. Tốc độ dữ liệu thực tế và các chi tiết khác phụ thuộc vào loại PON. Có hai loại phổ biến. GPON (PON có khả năng hoạt động gigabit) đến từ thế giới viễn thông, do đó chúng được định nghĩa theo tiêu chuẩn ITU. EPON (Ethernet PON) phù hợp hơn với thế giới mạng, do đó chúng được định nghĩa theo tiêu chuẩn IEEE. Cả hai đều chạy ở mức khoảng một gigabit và có thể mang lưu lượng truy cập cho các dịch vụ khác nhau, bao gồm Internet, video và thoại. Ví dụ, GPON cung cấp 2,4 Gbps xuôi dòng và 1,2 hoặc 2,4 Gbps ngược dòng.

Cần có thêm các giao thức để chia sẻ dung lượng của một sợi đơn tại đầu cuối giữa các nhà khác nhau. Hướng hạ lưu khá dễ dàng. Đầu cuối có thể gửi tin nhắn đến từng nhà khác nhau theo bất kỳ thứ tự nào nó muốn. Tuy nhiên, ở hướng thượng lưu, các tin nhắn từ các nhà khác nhau không thể được gửi cùng lúc, hoặc các tín hiệu khác nhau sẽ va chạm. Các nhà cũng không thể nghe được các tín hiệu truyền đi của nhau nên họ không thể nghe trước khi truyền. Giải pháp là phải có một thiết bị truyền tin duy nhất.

Để làm được điều này, có một quy trình khác nhau để điều chỉnh thời gian truyền từ nhà để tất cả các tín hiệu nhận được tại văn phòng cuối cùng được đồng bộ hóa. Thiết kế tương tự như modem cáp, chúng ta sẽ đề cập đến trong chương này. Để biết thêm thông tin về PON, xem Grobe và Elbers (2008) hoặc Andrade et al. (2014).

# 2.5.3 Đường trục và ghép kênh

Các trung tâm trong mạng điện thoại không chỉ nhanh hơn nhiều so với các vòng lặp cục bộ, chúng khác nhau ở hai khía cạnh khác. Cốt lõi của mạng điện thoại mang thông tin số, không phải thông tin tương tự; nghĩa là các bit không phải giọng nói. Điều này đòi hỏi phải chuyển đổi từ văn phòng cuối sang dạng số để truyền qua các trung tâm đường dài. Các trung tâm mang hàng nghìn, thậm chí hàng triệu cuộc gọi cùng một lúc. Việc chia sẻ này rất quan trọng để đạt được tính kinh tế theo quy mô, vì chi phí lắp đặt và duy trì trung tâm băng thông cao bằng trung tâm băng thông thấp giữa hai văn phòng chuyển mạch là bằng nhau. Nó được thực hiện với các phiên bản TDM và FDM.

Dưới đây, chúng tôi sẽ xem xét sơ qua cách thức số hóa tín hiệu thoại để có thể truyền đi bằng mạng điện thoại. Sau đó, chúng tôi sẽ xem TDM được sử dụng như thế nào để truyền bit trên thân máy, bao gồm cả hệ thống TDM dùng cho cáp quang (SONET ). Sau đó, chúng tôi sẽ chuyển sang FDM trong cáp quang, được gọi là ghép kênh bước sóng.

# Số hóa tín hiệu giọng nói

Trong giai đoạn đầu phát triển mạng điện thoại, lõi xử lý các cuộc gọi thoại như thông tin tương tự. Kỹ thuật FDM được dùng nhiều năm để ghép kênh 4000Hz (3100 Hz cộng với các băng tần bảo vệ) thành các đơn vị ngày càng lớn. Ví dụ, 12 cuộc gọi trong dải 60 kHz đến 108 kHz được gọi là nhóm, 5 nhóm (tổng cộng 60 cuộc gọi) được gọi là siêu nhóm, v. v. Các phương pháp FDM này vẫn được dùng trên một số dây đồng và kênh vi sóng. Tuy nhiên, FDM đòi hỏi mạch tương tự và không thể được xử lý bằng máy tính. Ngược lại, TDM có thể được xử lý hoàn toàn bằng điện tử kỹ thuật số, nên nó trở nên phổ biến trong những năm gần đây. Vì TDM chỉ có thể dùng cho dữ liệu số và các vòng lặp địa phương tạo tín hiệu tương tự, cần chuyển đổi từ analog sang kỹ thuật số ở văn phòng cuối, nơi tất cả các vòng lặp địa phương kết hợp với nhau để kết nối vào các thân máy.

Các tín hiệu tương tự được số hoá tại văn phòng cuối bằng một thiết bị gọi là codec (viết tắt của "bộ mã hoá-giải mã") bằng cách sử dụng một kỹ thuật được gọi là PCM (Điều chế mã xung), tạo thành trung tâm của hệ thống điện thoại hiện đại. codec tạo ra 8000 mẫu mỗi giây (125 mẫu mỗi giây).

/$\mu$
/
sec/mẫu) bởi vì định lý Nyquist nói rằng điều này là đủ để thu thập tất cả các thông tin từ kênh điện thoại 4 kHz

- Tôi không biết.-Ông nói.-Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi không biết. Tôi

/$125 \mu sec$
/
. Tốc độ dữ liệu không nén tiêu chuẩn cho một cuộc gọi thoại cấp độ giọng nói là 8 bit mỗi

/$125 \mu sec$
/
, hoặc 64 kbps.

Mỗi mẫu biên độ tín hiệu được lượng tử hoá thành một số 8 bit. Để giảm sai số do lượng tử hoá, khoảng cách các mức lượng tử hoá không đều. Một thang logarit được sử dụng để cho nhiều bit hơn cho biên độ tín hiệu nhỏ hơn và ít bit hơn cho biên độ tín hiệu lớn. Bằng cách này, sai số tỷ lệ thuận với biên độ tín hiệu. Hai phiên bản lượng tử hoá được sử dụng rộng rãi:

/$\mu$
/
-law, được sử dụng ở Bắc Mỹ và Nhật Bản, và A-law, được sử dụng ở châu Âu và phần còn lại của thế giới. Cả hai phiên bản đều được xác định trong tiêu chuẩn ITU G. 711. Một cách tương tự để suy nghĩ về quá trình này là tưởng tượng rằng dải động của tín hiệu (hay tỷ lệ giữa giá trị lớn nhất và nhỏ nhất có thể) được nén trước khi lượng tử hóa, sau đó được mở rộng khi tín hiệu tương tự được tái tạo. Vì lý do này, nó được gọi là companding. Cũng có thể nén các mẫu sau khi được số hóa để chúng đòi hỏi ít hơn 64 kb/g. Tuy nhiên, chúng ta sẽ để chủ đề này lại khi khám phá các ứng dụng âm thanh như voice over IP.

Ở đầu kia của cuộc gọi, một tín hiệu tương tự được tái tạo từ các mẫu lượng tử hóa bằng cách chơi chúng (và làm mịn chúng) theo thời gian.Nó sẽ không giống hệt như tín hiệu tương tự ban đầu, mặc dù chúng tôi đã lấy mẫu ở tốc độ Nyquist, bởi vì các mẫu đã được lượng tử hóa.

# T-Carrier: Ghép kênh tín hiệu số trên mạng điện thoại

T-Carrier là một đặc điểm kỹ thuật để truyền nhiều kênh TDM trên một mạch duy nhất. TDM với PCM được sử dụng để thực hiện nhiều cuộc gọi thoại trên các trung tâm bằng cách gửi một mẫu từ mỗi cuộc gọi cứ sau 125 giây.

/$\mu$
/
Khi truyền tải kỹ thuật số bắt đầu nổi lên như một công nghệ khả thi, ITU (sau đó gọi là CCITT) đã không thể đạt được thỏa thuận về một tiêu chuẩn quốc tế cho PCM. Do đó, một loạt các chương trình không tương thích hiện đang được sử dụng ở các quốc gia khác nhau trên thế giới.

Phương pháp được sử dụng ở Bắc Mỹ và Nhật Bản là sóng mang T1, được mô tả trong Hình 2-32. (Nói một cách kỹ thuật, định dạng được gọi là DS1 và sóng mang được gọi là T1, nhưng theo truyền thống ngành công nghiệp rộng rãi, chúng tôi sẽ không làm cho sự khác biệt tinh tế ở đây.) Sóng mang T1 bao gồm 24 kênh thoại được ghép lại với nhau. Mỗi kênh trong số 24 kênh, lần lượt, được chèn 8 bit vào luồng đầu ra. Sóng mang T1 được giới thiệu vào năm 196

Một khung bao gồm

/$24 \times 8 = 192$
/
bit cộng thêm một bit cho mục đích điều khiển, cho ra 193 bit mỗi

/$125 \mu sec$
/
. Nó cho ra một tỷ lệ tổng dữ liệu 1,544 Mbps, trong đó 8 kb/g là dành cho việc truyền tín hiệu. Bit thứ 193 được sử dụng để đồng bộ hóa khung hình và truyền tín hiệu. Trong một biến thể, bit thứ 193 được sử dụng trên một nhóm 24 khung hình được gọi là siêu khung hình mở rộng. Sáu trong số các bit, ở các vị trí thứ 4, 8, 12, 16, 20 và 24, thực hiện mô hình luân phiên 001011... Thông thường, máy thu sẽ

![](images/2368aab7e9f7fcb514105f57645c25661d3a7827951169f32077061a69e5bc08.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Kênh | Loại bit | Giá trị |
|----------|------------------------------|-------|
| 1 | Bit 1 là một mã khung | 1 |
| 1 | Kênh 1 | 0 |
| 1 | Kênh 2 | 1 |
| 1 | Kênh 2 | 0 |
| 1 | Kênh 3 | 1 |
| 1 | Kênh 3 | 0 |
| 1 | Kênh 4 | 1 |
| 2 | 7 bit dữ liệu trên mỗi kênh trên mỗi mẫu | 1 |
| 3 | Kênh 3 | 0 |
| 3 | Kênh 4 | 1 |
| 4 | Kênh 4 | 1 |
| 4 | Kênh 8 là để truyền tín hiệu | 0 |
| 24 | Kênh 24 | 1 |
| | Bit 8 là để truyền tín hiệu | 1 |
</details>

Hình 2-32. Sóng mang T1 (1,544 Mbps).

cứ kiểm tra mẫu này để chắc chắn rằng nó không mất đồng bộ. Thêm sáu bit được dùng để gửi một mã kiểm tra lỗi để giúp bộ nhận xác nhận rằng nó đã được đồng bộ. Nếu nó không đồng bộ, bộ nhận có thể quét mẫu và xác thực mã kiểm tra lỗi để được đồng bộ lại. 12 bit còn lại được dùng để điều khiển thông tin để vận hành và duy trì mạng, như báo cáo hiệu suất từ đầu ra.

Định dạng T1 có nhiều biến thể. Các phiên bản trước đó gửi thông tin tín hiệu trong băng tần, nghĩa là trong cùng một kênh với dữ liệu, bằng cách sử dụng một số bit dữ liệu. Thiết kế này là một dạng tín hiệu liên kết với kênh, bởi vì mỗi kênh có kênh tín hiệu riêng. Trong một cách sắp xếp, bit ít quan trọng nhất trong mẫu 8 bit trên mỗi kênh được sử dụng trong mỗi khung thứ sáu. Nó có tên đầy màu sắc là tín hiệu bit bị cướp. Ý tưởng là một vài bit bị cướp sẽ không quan trọng đối với cuộc gọi thoại. Không ai nghe thấy sự khác biệt.

Tuy nhiên, đối với dữ liệu thì lại là một câu chuyện khác. Ít nhất thì việc cung cấp sai bit cũng không có ích. Nếu T1 phiên bản cũ được sử dụng để truyền dữ liệu, thì chỉ có 7 trong 8 bit, hay 56 kb/g, có thể được sử dụng trong mỗi 24 kênh. Thay vào đó, T1 phiên bản mới hơn cung cấp các kênh rõ ràng, trong đó tất cả các bit có thể được sử dụng để truyền dữ liệu. Các kênh rõ ràng là điều mà các doanh nghiệp thuê đường dây T1 muốn khi họ truyền dữ liệu qua mạng điện thoại thay cho các mẫu thoại. Việc truyền tín hiệu cho bất kỳ cuộc gọi thoại nào sau đó được thực hiện ngoài băng tần, nghĩa là trong một kênh riêng biệt với dữ liệu. Thông thường, việc truyền tín hiệu được thực hiện bằng tín hiệu kênh chung, trong đó có một kênh truyền tín hiệu được chia sẻ. Một trong 24 kênh có thể được sử dụng cho mục đích này.

Bên ngoài Bắc Mỹ và Nhật Bản, các nhà mạng 2.048-Mbps E1 được sử dụng thay vì T1. Nhà mạng này có 32 mẫu dữ liệu 8 bit được đóng gói vào cơ bản 125-Mbps E1.

/$\mu$
/
Mỗi nhóm bốn khung hình cung cấp 64 bit tín hiệu, một nửa trong số đó là các bit tín hiệu của hệ thống.

được sử dụng để truyền tín hiệu (cho dù kênh liên kết hoặc kênh chung) và một nửa trong số đó được sử dụng để đồng bộ hóa khung hoặc được dành riêng cho mỗi quốc gia để sử dụng theo ý muốn.

Ghép kênh phân chia thời gian cho phép nhiều nhà mạng T1 được ghép kênh thành các nhà mạng bậc cao hơn. Hình 2-33 cho thấy cách làm điều này. Ở bên trái, chúng ta thấy bốn kênh T1 được ghép kênh thành một kênh T2. Việc ghép kênh ở T2 trở lên được thực hiện bit cho bit, thay vì byte cho byte với 24 kênh thoại tạo thành khung T1. Bốn luồng T1 ở 1,544 Mbps thực sự phải tạo ra 6,176 Mbps, nhưng T2 thực sự là 6,312 Mbps.

![](images/792c48d14148778abac6d6b173219d037982dcb147d66e9bfee5cbb0529db782.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["4 T1 phát vào"] --> B["4:1"]
C["1 T2 phát ra"] --> B
B --> D["6:5 4 3 2 1 0"]
E["7 T2 phát vào"] --> F["7:1"]
G["6 T3 phát trực tiếp"] --> H["6:1"]
H --> I["274.176 Mbps"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
kiểu E điền:#f9f,đột quỵ:#333
kiểu G tô:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu F điền:#ccf,đột quỵ:#333
kiểu H điền:#ccf,đột quỵ:#333
kiểu tôi điền:#ccf,đột quỵ:#333
```
</details>

Hình 2-33. Ghép kênh T1 vào các sóng mang cao hơn.

Ở cấp độ tiếp theo, bảy luồng T2 được kết hợp theo từng bit để tạo thành luồng T3. Sau đó, sáu luồng T3 được nối lại để tạo thành luồng T4. Tại mỗi bước, một lượng nhỏ chi phí được thêm vào để khung và phục hồi trong trường hợp đồng bộ hóa giữa người gửi và người nhận bị mất. T1 và T3 được khách hàng sử dụng rộng rãi, trong khi T2 và T4 chỉ được sử dụng trong chính hệ thống điện thoại, vì vậy chúng không được biết đến nhiều.

Cũng giống như có rất ít sự đồng thuận về các nhà mạng cơ bản giữa Hoa Kỳ và phần còn lại của thế giới, cũng có rất ít sự đồng thuận về cách nó được ghép kênh thành các nhà mạng băng thông rộng cao hơn. Kế hoạch tăng tốc của Hoa Kỳ lên 4, 7 và 6 không đánh vào tất cả mọi người khác như là cách để đi, vì vậy tiêu chuẩn ITU yêu cầu ghép kênh bốn luồng thành một luồng ở mỗi cấp độ. Ngoài ra, dữ liệu đóng khung và phục hồi khác nhau trong các tiêu chuẩn của Hoa Kỳ và ITU. Hệ thống phân cấp ITU cho 32, 128, 512, 2048 và 8192 kênh chạy ở tốc độ 2,048, 8,848, 34,304, 139,264 và 565,148 Mbps.

# Mạng quang ghép kênh: SONET/SDH

Trong những ngày đầu của cáp quang, mọi công ty điện thoại đều có hệ thống TDM quang độc quyền riêng. Sau khi chính phủ Hoa Kỳ giải thể A T&T vào năm 1984, các công ty điện thoại địa phương phải kết nối với nhiều nhà mạng đường dài, tất cả đều phải sử dụng hệ thống TDM quang.

Với các hệ thống TDM quang từ các nhà cung cấp và nhà cung cấp khác nhau, vì vậy nhu cầu tiêu chuẩn hoá trở nên rõ ràng.Năm 1985, Bellcore, chi nhánh nghiên cứu của Công ty điều hành Bell khu vực (RBOCs), bắt đầu làm việc trên một tiêu chuẩn, được gọi là SONET (Synchronous Optical NETwork).

Sau đó, ITU đã tham gia nỗ lực, dẫn đến tiêu chuẩn SONET và một bộ khuyến nghị song song của ITU (G.707, G.708 và G.709) vào năm 1989. Các khuyến nghị của ITU được gọi là SDH (Phân cấp kỹ thuật số đồng bộ) nhưng khác với SONET chỉ ở những cách nhỏ. Hầu như tất cả lưu lượng điện thoại đường dài ở Hoa Kỳ và phần lớn ở nơi khác, hiện sử dụng các thân chạy SON

Thiết kế SONET có bốn mục tiêu chính:

1. Khả năng tương tác giữa các thiết bị mang: SONET phải làm cho các thiết bị mang khác nhau có thể tương tác với nhau. Để đạt được mục tiêu này cần phải xác định một tiêu chuẩn tín hiệu chung về bước sóng, thời gian, cấu trúc khung và các vấn đề khác.
2. Thống nhất giữa các vùng miền: cần một số phương tiện để thống nhất các hệ thống kỹ thuật số của Mỹ, châu Âu và Nhật Bản, tất cả đều dựa trên các kênh PCM 64kbps nhưng kết hợp chúng theo những cách khác nhau (và không tương thích).
3. Ghép kênh số: SONET phải cung cấp một cách để ghép kênh số. Tại thời điểm SONET được phát minh, nhà mạng số có tốc độ cao nhất được sử dụng rộng rãi ở Mỹ là T3, với 44.736 Mbps. T4 được định nghĩa, nhưng không được sử dụng nhiều, và thậm chí không có gì được định nghĩa cao hơn tốc độ T4. Một phần nhiệm vụ của SONET là tiếp tục phân cấp tới gigabit/sec và hơn thế nữa. Một cách tiêu chuẩn để ghép kênh chậm hơn vào một kênh SONET cũng cần thiết.
4. Hỗ trợ quản lý: SONET phải hỗ trợ các hoạt động, quản trị và bảo trì (OAM) cần thiết để quản lý mạng. Các hệ thống trước đây không làm tốt điều này.

Một quyết định ban đầu là làm cho SONET thành một hệ thống TDM thông thường, với toàn bộ băng thông của sợi dành cho một kênh chứa các khe thời gian cho các kênh con khác nhau. Như vậy, SONET là một hệ thống đồng bộ. Mỗi người gửi và người nhận được gắn vào một đồng hồ chung. Đồng hồ chủ điều khiển hệ thống có độ chính xác khoảng 1 phần trong số các kênh con.

/$10^{9}$
/
Bits trên một dòng SONET được gửi đi trong những khoảng thời gian cực kỳ chính xác, được điều khiển bởi đồng hồ chủ.

Khung SONET cơ bản là một khối 810 byte đưa ra mỗi 125

/$\mu$
/
sec. Vì SONET đồng bộ, các khung được phát ra cho dù có dữ liệu hữu ích nào để gửi đi hay không. Có 8000 khung/giây khớp chính xác với tốc độ lấy mẫu của các kênh PCM được dùng trong mọi hệ thống điện thoại số.

Các frame SONET 810 byte được coi là một hình chữ nhật của byte, rộng 90 cột và cao 9 hàng.

/$8 \times 810 = 6480$
/
bit được truyền 8000 lần mỗi giây, với tổng tỷ lệ dữ liệu là 51.84 Mbps. Bố cục này là kênh SONET cơ bản, được gọi là STS-1 (Synchronous Transport Signal-1 ). Tất cả các trung kế SONET là bội số của STS-1.

Ba cột đầu tiên của mỗi khung được dành riêng cho thông tin quản lý hệ thống, như hình 2-34. Trong khối này, ba hàng đầu tiên chứa phần phía trên; sáu hàng tiếp theo chứa dòng phía trên. Phần phía trên được tạo và kiểm tra ở đầu và cuối mỗi phần, trong khi dòng phía trên được tạo và kiểm tra ở đầu và cuối mỗi dòng.

![](images/85460fa9645b1256f4e04e544f05ca0564a5ad8023b23be0da3af3b80bc9dd31.jpg)

<chi tiết>
<tóm tắt>bar_stacked</tóm tắt>

| Hàng | Phần trên cao | Dòng trên cao | Đường trên cao | SPE |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 |
| 18 | 0 | 0 | 0 | 0 |
| 19 | 0 | 0 | 0 | 0 |
| 20 | 0 | 0 | 0 | 0 |
| 21 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | 0 |
| 24 | 0 | 0 | 0 | 0 |
| 25 | 0 | 0 | 0 | 0 |
| 26 | 0 | 0 | 0 | 0 |
| 27 | 0 | 0 | 0 | 0 |
| 28 | 0 | 0 | 0 | 0 |
| 29 | 0 | 0 | 0 | 0 |
| 30 | 0 | 0 | 0 | 0 |
| ... | ... | ... | ... | ... |
| Chú thích: Sơ đồ cho thấy bố cục lưới với nhãn 'SPE ' trong chú thích. '3 Cột cho phía trên ' cho biết số hàng cho tổng số cột. '87 Cột ' cho biết tổng chiều dài cột. Nhãn 'Setron frame ' được cung cấp rõ ràng trong sơ đồ.
</details>

Hình 2-34. Hai khung SONET giáp lưng.

Một bộ truyền SONET gửi các khung 810 byte liên tiếp, không có khoảng trống giữa chúng, ngay cả khi không có dữ liệu (trong trường hợp này nó gửi dữ liệu giả ). Từ quan điểm của bộ nhận, tất cả những gì nó thấy là một luồng bit liên tục, vậy làm thế nào nó biết mỗi khung bắt đầu ở đâu? Câu trả lời là 2 byte đầu tiên của mỗi khung chứa một mẫu cố định mà bộ nhận tìm kiếm. Nếu nó tìm thấy mẫu này ở cùng một vị trí trong một số lượng lớn các khung liên tiếp, nó giả định rằng nó đồng bộ với người gửi. Về lý thuyết, người dùng có thể chèn mẫu này vào trọng tải một cách thông thường, nhưng trên thực tế, nó không thể được thực hiện do sự ghép nhiều người dùng vào cùng một khung và các lý do khác.

87 cột cuối cùng của mỗi khung giữ

/$87 \times 9 \times 8 \times 8000 = 50.112$
/
Mbps dữ liệu người dùng. Dữ liệu người dùng này có thể là mẫu thoại, T1 và các nhà mạng khác, hay gói tin. SONET đơn giản là một vùng chứa để truyền bit. SPE (Synchronous Payload Envelope-Bi bì tải đồng bộ), nó chứa dữ liệu người dùng không phải luôn luôn bắt đầu ở hàng 1, cột 4. SPE có thể bắt đầu ở bất cứ đâu trong khung. Một con trỏ đến byte đầu tiên được chứa trong hàng đầu tiên của dòng trên đầu. Cột đầu tiên của SPE là đường dẫn trên đầu (tức là, tiêu đề cho giao thức lớp con đường dẫn đầu-cuối).

Khả năng cho phép SPE bắt đầu bất cứ nơi nào trong khung SONET và thậm chí để trải dài hai khung, như thể hiện trong Hình 2-34, cho thêm tính linh hoạt cho hệ thống.Ví dụ, nếu một trọng tải đến nguồn trong khi một khung SONET giả đang được xây dựng, nó có thể được chèn vào khung hiện tại thay vì được giữ cho đến khi bắt đầu khung tiếp theo.

Hệ thống phân cấp đa kênh SONET/SDH được thể hiện trong Hình 2-35. Các mức giá từ STS-1 đến STS-768 đã được xác định, dao động từ khoảng một dòng T3 đến 40 Gbps. Thậm chí các mức giá cao hơn chắc chắn sẽ được xác định theo thời gian, với OC-3072 ở mức 160 Gbps là dòng tiếp theo nếu và khi nó trở nên khả thi về mặt công nghệ. Nhà mạng quang học tương ứng với STS-n được gọi là

<table><tr><td colspan="2">SONET</td><td>SDH</td><td colspan="3">Data rate (Mbps)</td></tr><tr><td>Electrical</td><td>Optical</td><td>Optical</td><td>Gross</td><td>SPE</td><td>User</td></tr><tr><td>STS-1</td><td>OC-1</td><td></td><td>51.84</td><td>50.112</td><td>49.536</td></tr><tr><td>STS-3</td><td>OC-3</td><td>STM-1</td><td>155.52</td><td>150.336</td><td>148.608</td></tr><tr><td>STS-12</td><td>OC-12</td><td>STM-4</td><td>622.08</td><td>601.344</td><td>594.432</td></tr><tr><td>STS-48</td><td>OC-48</td><td>STM-16</td><td>2488.32</td><td>2405.376</td><td>2377.728</td></tr><tr><td>STS-192</td><td>OC-192</td><td>STM-64</td><td>9953.28</td><td>9621.504</td><td>9510.912</td></tr><tr><td>STS-768</td><td>OC-768</td><td>STM-256</td><td>39813.12</td><td>38486.016</td><td>38043.648</td></tr></table>

Hình 2-35. Tốc độ ghép kênh SONET và SDH.

Như một bên, khi một nhà mạng, chẳng hạn như OC-3, không được ghép kênh, nhưng mang dữ liệu từ chỉ một nguồn duy nhất, chữ cái c (cho nối) được gắn vào chỉ định, vì vậy OC-3 chỉ ra một nhà mạng 155,52-Mbps bao gồm ba nhà mạng OC-1 riêng biệt, nhưng OC-3c chỉ ra một luồng dữ liệu từ một nguồn duy nhất với 155,52 Mbps. Ba luồng OC-1 trong một luồng OC-3c được đặt xen kẽ bởi cột-đầu tiên cột 1 từ luồng 1, sau đó cột 1 từ luồng 2, sau đó cột 1 từ luồng 3, tiếp theo cột 2 từ luồng 1, và cứ thế-dẫn đến một khung rộng 270 cột và 9 hàng sâu.

# 2.5.4 Chuyển đổi

Từ quan điểm của các kỹ sư điện thoại trung bình, hệ thống điện thoại có hai phần chính: bên ngoài nhà máy (các vòng lặp và thân máy cục bộ, vì chúng nằm ngoài văn phòng chuyển mạch) và bên trong nhà máy (các công tắc, là các bộ phận chuyển mạch).

Chúng ta vừa mới xem xét nhà máy bên ngoài. Giờ là lúc kiểm tra nhà máy bên trong.

Ngày nay, mạng lưới sử dụng hai kỹ thuật chuyển mạch khác nhau: chuyển mạch mạch và chuyển mạch gói. Hệ thống điện thoại truyền thống dựa trên chuyển mạch mạch, mặc dù công nghệ thoại qua IP dựa trên chuyển mạch gói. Chúng ta sẽ đi sâu vào chuyển mạch mạch và đối chiếu nó với chuyển mạch gói. Cả hai loại chuyển mạch đều đủ quan trọng để chúng ta sẽ quay lại với chúng khi chúng ta đến lớp mạng.

# Chuyển mạch

Theo truyền thống, khi bạn hoặc máy tính của bạn gọi điện thoại, thiết bị chuyển mạch trong hệ thống điện thoại sẽ tìm kiếm một đường dẫn vật lý từ điện thoại của bạn đến điện thoại của người nhận và duy trì nó trong suốt cuộc gọi. Kỹ thuật này được gọi là chuyển mạch mạch. Nó được thể hiện bằng hình 2-36 (a ). Mỗi hình chữ nhật trong sáu hình chữ nhật này đại diện cho một văn phòng chuyển mạch của nhà mạng (văn phòng đầu cuối, văn phòng thu phí, v. v.) Trong ví dụ này, mỗi văn phòng có ba đường đến

Trong những ngày đầu của điện thoại, việc kết nối được thực hiện bởi người điều hành bằng cách cắm cáp khởi động vào ổ cắm đầu vào và đầu ra. Trên thực tế, một câu chuyện nhỏ đáng ngạc nhiên liên quan đến việc phát minh ra thiết bị chuyển mạch tự động. Nó được phát minh bởi một người làm mai táng ở Missouri vào thế kỷ 19 tên là Almon B. Strowger. Không lâu sau khi điện thoại được phát minh, khi ai đó qua đời, một trong những người sống sót sẽ gọi cho người điều hành thị trấn và nói: "Làm ơn kết nối tôi với một người làm mai táng." Thật không may cho ông Strowger, có hai người làm mai táng trong thị trấn của ông, và vợ của người kia là người điều hành điện thoại thị trấn. Ông nhanh chóng nhận ra rằng hoặc ông sẽ phải phát minh ra thiết bị chuyển mạch điện thoại tự động hoặc ông sẽ phá sản. Ông đã chọn phương án đầu tiên. Trong gần 100 năm, thiết bị chuyển mạch được sử dụng trên toàn thế giới được gọi là thiết bị Strowger. (Lịch sử không ghi lại liệu tổng đài viên hiện không có việc làm này có được làm nhân viên điều hành thông tin hay không, khi trả lời các câu hỏi như "Số điện thoại của một người làm mai táng là gì?").

Mô hình được trình bày trong Hình 2-36 (a) tất nhiên được đơn giản hóa rất nhiều, bởi vì các phần của đường dẫn vật lý giữa hai điện thoại trên thực tế có thể là các liên kết vi sóng hoặc sợi quang, trên đó hàng nghìn cuộc gọi được ghép kênh. Tuy nhiên, ý tưởng cơ bản vẫn có giá trị: một khi cuộc gọi đã được thiết lập, một đường dẫn riêng giữa hai đầu sẽ tồn tại và sẽ tiếp tục tồn tại cho đến khi cuộc gọi kết thúc.

Một đặc tính quan trọng của chuyển mạch là cần thiết lập một đường dẫn đầu cuối trước khi gửi bất kỳ dữ liệu nào. Thời gian trôi qua giữa lúc kết thúc quay số và bắt đầu đổ chuông đôi khi có thể là 10 giây, nhiều hơn đối với các cuộc gọi đường dài hoặc quốc tế. Trong khoảng thời gian này, hệ thống điện thoại đang tìm kiếm một đường dẫn, nhưng không phải là đường dẫn cuối cùng.

![](images/9268cc0eeaee095b54da201dbf3628dd2c8b0e25ee3a59f316668cf7384e41d9.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
đồ thị con (a)
A["Máy tính"] --> B["Chuyển văn phòng"]
C ["Kết nối vật lý (đồng) được thiết lập khi cuộc gọi được thực hiện"] - - > D ["Chuyển đổi văn phòng"]
B --> E["Chuyển văn phòng"]
D --> F["Chuyển văn phòng"]
kết thúc
đồ thị con (b)
G["Máy tính"] --> H["Chuyển văn phòng"]
I ["Kết nối vật lý (đồng) được thiết lập khi cuộc gọi được thực hiện"] - - > J ["Chuyển đổi văn phòng"]
H --> K["Chuyển văn phòng"]
J --> L["Chuyển văn phòng"]
K --> M["Chuyển văn phòng"]
L --> N["Chuyển văn phòng"]
M --> O["Chuyển văn phòng"]
N --> P["Chuyển văn phòng"]
O --> Q["Chuyển văn phòng"]
P --> R["Chuyển văn phòng"]
kết thúc
kiểu (a) điền:#f9f,đột quỵ:#333
kiểu (b) điền:#ccf,đột quỵ:#333
```
</details>

Hình 2-36. (a) Chuyển mạch. (b) Chuyển mạch gói.

Như trong Hình 2-37 (a). Lưu ý rằng trước khi truyền dữ liệu có thể bắt đầu, tín hiệu yêu cầu cuộc gọi phải truyền đi tất cả các con đường đến đích và được thừa nhận. Đối với nhiều ứng dụng máy tính (ví dụ: xác minh tín dụng điểm bán), thời gian thiết lập dài là không mong muốn.

Do đường truyền được dành riêng giữa các bên gọi, một khi việc thiết lập hoàn tất, độ trễ duy nhất cho dữ liệu là thời gian truyền tín hiệu điện từ: khoảng 5 mili giây trên 1000 km. Ngoài ra, do đường truyền đã được thiết lập, không có nguy cơ bị tắc nghẽn-nghĩa là, một khi cuộc gọi đã được thực hiện, bạn sẽ không bao giờ nhận được tín hiệu bận. Tất nhiên, bạn có thể nhận được tín hiệu trước khi kết nối được thiết lập do thiếu khả năng chuyển mạch hoặc dung lượng trung kế.

# Chuyển gói

Một giải pháp thay thế cho chuyển mạch là chuyển mạch gói tin, được trình bày trong Hình 2-36 (b) và mô tả trong Chương 1. Với công nghệ này, gói tin được gửi ngay khi có sẵn. Trái ngược với chuyển mạch, không cần thiết lập đường dẫn riêng trước. Chuyển mạch gói tin tương tự như gửi một chuỗi thư bằng hệ thống bưu chính: mỗi gói tin di chuyển độc lập với các gói tin khác. Tùy thuộc vào các bộ định tuyến.

![](images/64d92b9f9a5ec02da30dc4d73bab5ac63939f914de1b5bc25c6535fbb94f2acb.jpg)  
Hình 2-37. Thời gian của các sự kiện trong (a) chuyển mạch mạch, (b) chuyển mạch gói.

để sử dụng truyền lưu-và-chuyển-tiếp để gửi mỗi gói tin trên đường nó đi tới đích một cách riêng rẽ. Thủ tục này không giống như chuyển mạch, trong đó kết quả của thiết lập kết nối là việc dành riêng băng thông trên đường đi từ bên gửi đến bên nhận và tất cả dữ liệu trên mạch theo đường này. Trong chuyển mạch, có tất cả dữ liệu theo cùng một đường dẫn có nghĩa là nó không thể đến sai trật tự. Với chuyển mạch gói, không có đường dẫn cố định, vì vậy các gói tin khác nhau có thể đi theo các đường dẫn khác nhau, tùy thuộc vào điều kiện mạng tại thời điểm chúng được gửi đi, và chúng có thể đến sai trật tự.

Mạng chuyển gói đặt giới hạn trên chặt chẽ về kích thước gói tin. Điều này đảm bảo rằng không ai có thể độc quyền bất kỳ đường truyền nào trong thời gian rất dài (ví dụ, nhiều mili giây), để mạng chuyển gói có thể xử lý lưu lượng tương tác. Nó cũng giảm độ trễ vì gói tin đầu tiên của một tin nhắn dài có thể được chuyển tiếp trước khi gói tin thứ hai đến đầy đủ. Tuy nhiên, độ trễ lưu trữ và chuyển tiếp của việc tích luỹ gói tin trong bộ nhớ của bộ định tuyến trước khi nó được gửi đến bộ định tuyến tiếp theo

vượt quá khả năng chuyển mạch. Với chuyển mạch, các bit chỉ chảy qua dây liên tục. Không có gì được lưu trữ và chuyển tiếp sau đó.

Gói tin và chuyển mạch mạch cũng khác nhau theo cách khác. Vì không có băng thông được dành riêng với chuyển mạch gói tin, gói tin có thể phải đợi để được chuyển tiếp. Điều này gây ra trễ hàng đợi và tắc nghẽn nếu nhiều gói tin được gửi cùng lúc. Mặt khác, không có nguy cơ nhận tín hiệu bận và không thể sử dụng mạng. Vì thế, tắc nghẽn xảy ra vào thời điểm khác nhau với chuyển mạch mạch (ở thời điểm thiết lập) và chuyển mạch gói tin (khi gói tin được gửi).

Nếu mạch điện được dành riêng cho một người dùng cụ thể và không có lưu lượng, băng thông của nó sẽ bị lãng phí. Nó không thể được sử dụng cho lưu lượng khác. Chuyển mạch gói không lãng phí băng thông và do đó hiệu quả hơn từ góc độ hệ thống. Hiểu được sự cân bằng này là rất quan trọng để hiểu được sự khác biệt giữa chuyển mạch mạch và chuyển mạch gói. Sự cân bằng là giữa dịch vụ được đảm bảo và lãng phí tài nguyên so với dịch vụ không đảm bảo và không lãng phí tài nguyên.

Chuyển mạch gói tin có khả năng chịu lỗi cao hơn chuyển mạch mạch. Thực tế, đó là lý do nó được phát minh. Nếu một công tắc bị tắt, tất cả các mạch sử dụng nó sẽ bị ngắt và không còn lưu lượng nào có thể được gửi trên bất kỳ mạch nào. Với chuyển mạch gói tin, các gói tin có thể được định tuyến xung quanh các công tắc chết.

Một điểm khác biệt nữa giữa mạch và gói là cách tính phí lưu lượng. Với chuyển mạch (ví dụ, gọi thoại qua mạng PSTN), tính phí trước đây dựa vào khoảng cách và thời gian. Với thoại di động, khoảng cách không quan trọng, trừ các cuộc gọi quốc tế, còn thời gian chỉ đóng vai trò nhỏ (ví dụ, gói gọi 2000 phút miễn phí tốn nhiều hơn một phút, và đôi khi là các buổi tối hoặc cuối tuần rẻ).

Sự khác biệt giữa chuyển mạch và chuyển mạch gói được tóm tắt trong Hình 2-38. Theo truyền thống, các mạng điện thoại sử dụng chuyển mạch để cung cấp các cuộc gọi điện thoại chất lượng cao, còn các mạng máy tính sử dụng chuyển mạch gói để đơn giản và hiệu quả. Tuy nhiên, có những ngoại lệ đáng chú ý. Một số mạng máy tính cũ hơn đã được chuyển mạch dưới vỏ bọc (ví dụ: các mạng máy tính cũ hơn đã được chuyển mạch dưới vỏ bọc).

X. 25) và một số mạng điện thoại mới hơn sử dụng chuyển mạch gói với công nghệ thoại qua IP. Điều này trông giống như một cuộc gọi điện thoại tiêu chuẩn ở bên ngoài đối với người dùng, nhưng bên trong mạng các gói dữ liệu thoại được chuyển đổi. Cách tiếp cận này đã cho phép khởi động lại thị trường các cuộc gọi quốc tế giá rẻ thông qua thẻ gọi, mặc dù có lẽ chất lượng cuộc gọi thấp hơn so với các công ty hiện tại.

<table><tr><td>Item</td><td>Circuit switched</td><td>Packet switched</td></tr><tr><td>Call setup</td><td>Required</td><td>Not needed</td></tr><tr><td>Dedicated physical path</td><td>Yes</td><td>No</td></tr><tr><td>Each packet follows the same route</td><td>Yes</td><td>No</td></tr><tr><td>Packets arrive in order</td><td>Yes</td><td>No</td></tr><tr><td>Is a switch crash fatal</td><td>Yes</td><td>No</td></tr><tr><td>Bandwidth available</td><td>Fixed</td><td>Dynamic</td></tr><tr><td>Time of possible congestion</td><td>At setup time</td><td>On every packet</td></tr><tr><td>Potentially wasted bandwidth</td><td>Yes</td><td>No</td></tr><tr><td>Store-and-forward transmission</td><td>No</td><td>Yes</td></tr><tr><td>Charging</td><td>Per minute</td><td>Per byte</td></tr></table>

Hình 2-38. So sánh mạng chuyển mạch kênh và mạng chuyển mạch gói.

# 2.6 MẠNG DI ĐỘNG

Ngay cả khi một ngày nào đó hệ thống điện thoại thông thường có được cáp kết nối đa gigabit, mọi người vẫn mong đợi được gọi điện, sử dụng điện thoại để kiểm tra email, lướt Web từ máy bay, ô tô, bể bơi, và trong khi chạy bộ trong công viên. Do đó, có rất nhiều sự quan tâm (và đầu tư) đến điện thoại không dây.

Hệ thống điện thoại di động được sử dụng để liên lạc bằng giọng nói và dữ liệu trên diện rộng. Điện thoại di động (đôi khi còn được gọi là điện thoại di động) đã trải qua năm thế hệ khác nhau, được gọi rộng rãi là 1G, 2G, 3G, 4G và 5G. Ba thế hệ đầu tiên cung cấp giọng nói analog, giọng nói kỹ thuật số, giọng nói kỹ thuật số và dữ liệu (Internet, email, v.v.). 4G bổ sung thêm khả năng, bao gồm kỹ thuật truyền lớp vật lý (ví

# 2.6.1 Các khái niệm phổ biến: Ô, Chuyển giao, Phân trang

Trong tất cả các hệ thống điện thoại di động, một khu vực địa lý được chia thành các ô, đó là lý do tại sao các thiết bị cầm tay đôi khi được gọi là điện thoại di động. Mỗi ô sử dụng một số tần số không được sử dụng bởi bất kỳ người hàng xóm nào. Ý tưởng chính mang lại cho hệ thống di động nhiều công suất hơn nhiều so với các hệ thống trước đây là sử dụng các ô tương đối nhỏ và tái sử dụng tần số truyền dẫn ở các ô gần đó (nhưng không liền kề ). Thiết kế tế bào làm tăng công suất hệ thống khi các ô nhỏ hơn. Hơn nữa, các ô nhỏ hơn có nghĩa là cần ít năng lượng hơn, dẫn đến các máy phát và thiết bị cầm tay nhỏ hơn và rẻ hơn.

Các ô cho phép tái sử dụng tần số, được minh họa trong Hình 2-39 (a).

![](images/682daeb84a6568ab4707e60a2adc4fd40f34fc1219727c43bad06fe092903e94.jpg)

<chi tiết>
<summary>text_image</summary>

B
G C
A D
F E
B
G C
A D
E E
</details>

(a)

![](images/198b32f15f148a0bb6bd1b04ac54cc03460e8cd80ff82659b6bfe7be3c8f9e68.jpg)

<chi tiết>
<tóm tắt>hình ảnh tự nhiên</tóm tắt>

Lưới hình lục giác với một cụm tròn ở giữa (không có chữ hoặc ký hiệu)
</details>

(b)   
Hình 2-39. (a) Tần số không được tái sử dụng trong các tế bào liền kề. (b) Để thêm nhiều người dùng hơn, có thể sử dụng các tế bào nhỏ hơn.

Trong một khu vực mà số lượng người dùng đã phát triển đến mức hệ thống bị quá tải, năng lượng có thể được giảm và các tế bào quá tải chia thành các tế bào nhỏ hơn để cho phép tái sử dụng tần số nhiều hơn, như được thể hiện trong Hình 2-39 (b). các công ty điện thoại đôi khi tạo ra các tế bào tạm thời, sử dụng tháp di động với liên kết vệ tinh tại các sự kiện thể thao, buổi hòa nhạc rock và những nơi khác nơi số lượng lớn người dùng di động tụ tập trong vài giờ.

Ở trung tâm của mỗi ô là một trạm gốc mà tất cả các điện thoại trong ô truyền đến. Trạm gốc bao gồm một máy tính và máy phát/bộ thu được kết nối với một ăng-ten. Trong một hệ thống nhỏ, tất cả các trạm gốc được kết nối với một ăng-ten.

Một thiết bị đơn lẻ được gọi là MSC (Trung tâm chuyển mạch di động) hoặc MTSO (Trung tâm chuyển mạch điện thoại di động ). Trong một thiết bị lớn hơn, có thể cần đến nhiều MSC, tất cả đều được kết nối với MSC cấp hai, v. v. Các MSC về cơ bản là các văn phòng cuối cùng như trong hệ thống điện thoại, và trên thực tế được kết nối với ít nhất một văn phòng cuối cùng của hệ thống điện thoại. Các MSC giao tiếp với các trạm cơ sở, với nhau

Vào bất kỳ thời điểm nào, mỗi điện thoại di động đều được đặt trong một buồng riêng biệt và dưới sự kiểm soát của trạm gốc của buồng đó. Khi một chiếc điện thoại di động rời khỏi buồng, trạm gốc của nó sẽ nhận thấy tín hiệu của điện thoại mờ dần và hỏi tất cả các trạm gốc xung quanh xem họ đang nhận được bao nhiêu điện năng từ nó. Khi câu trả lời xuất hiện trở lại, trạm gốc sẽ chuyển quyền sở hữu cho buồng nhận tín hiệu mạnh nhất; trong hầu hết các điều kiện, đó là buồng điện thoại mà chiếc điện thoại đang đặt. Sau đó, chiếc điện thoại được thông báo về chủ mới của mình, và nếu một cuộc gọi đang diễn ra, nó sẽ được yêu cầu chuyển sang kênh mới (vì kênh cũ không được sử dụng lại ở bất kỳ buồng nào liền kề ). Quá trình này, được gọi là chuyển giao, mất khoảng 300 mili giây. Việc chuyển kênh được thực hiện bởi MSC, trung tâm thần kinh của hệ thống. Các trạm gốc thực sự chỉ là các rơ le vô tuyến ngu ngốc.

Tìm kiếm các vị trí cao trên không để đặt ăng-ten trạm cơ sở là một vấn đề lớn.Vấn đề này đã khiến một số nhà mạng viễn thông liên minh với Giáo hội Công giáo La Mã, vì Giáo hội Công giáo La Mã sở hữu một số lượng đáng kể các địa điểm ăng-ten tiềm năng trên toàn thế giới, tất cả đều thuận tiện dưới sự quản lý duy nhất.

Mạng di động thường có bốn loại kênh. Kênh điều khiển (từ cơ sở đến di động) được sử dụng để quản lý hệ thống. Kênh nhắn tin (từ cơ sở đến di động) cảnh báo người dùng di động gọi cho họ. Kênh truy cập (hướng) được sử dụng để thiết lập cuộc gọi và phân bổ kênh. Cuối cùng, kênh dữ liệu (hướng) mang thoại, fax hoặc dữ liệu.

# 2.6.2 Công nghệ thế hệ thứ nhất (1G): Thoại Analog

Hãy cùng xem xét công nghệ mạng di động, bắt đầu với hệ thống đầu tiên. Điện thoại di động được sử dụng không thường xuyên cho liên lạc hàng hải và quân sự trong những thập kỷ đầu của thế kỷ 20. Năm 1946, hệ thống đầu tiên cho điện thoại trên ô tô được thiết lập tại St. Louis. Hệ thống này sử dụng một máy phát lớn duy nhất trên nóc một tòa nhà cao tầng và có một kênh duy nhất, dùng cho cả việc gửi và nhận. Để nói chuyện, người dùng phải nhấn nút cho phép máy phát và vô hiệu hóa thiết bị nhận. Những hệ thống như vậy, được gọi là hệ thống đẩy-để-nói, được lắp đặt bắt đầu từ những năm 1950. Taxi và xe cảnh sát thường sử dụng công nghệ này.

Vào thập niên 1960, IMTS (Improved Mobile Telephone System-Hệ thống điện thoại di động được phê duyệt) được lắp đặt. Nó cũng sử dụng một máy phát công suất lớn (200 watt) đặt trên đỉnh đồi nhưng có hai tần số, một để gửi và một để nhận, vì thế nút bấm chuyển tiếp không còn cần thiết nữa. Vì tất cả liên lạc từ điện thoại di động đều đi vào một kênh khác với tín hiệu đi ra, người dùng di động không thể nghe thấy nhau (không giống như hệ thống chuyển tiếp được sử dụng trong các taxi cũ).

IMTS hỗ trợ 23 kênh trải rộng từ 150 MHz đến 450 MHz. Do số lượng kênh nhỏ, người dùng thường phải đợi một thời gian dài trước khi nhận được âm quay số. Ngoài ra, do công suất lớn của máy phát trên đỉnh đồi, các hệ thống liền kề phải cách nhau vài trăm km để tránh nhiễu. Nói chung, công suất hạn chế khiến hệ thống không thực tế.

AMPS (Advanced Mobile Phone System-Hệ thống điện thoại di động nâng cao) là một hệ thống tương tự được Bell Labs phát minh và triển khai lần đầu tiên tại Mỹ vào năm 1983, làm tăng đáng kể dung lượng của mạng di động. Nó cũng được sử dụng ở Anh, nơi nó được gọi là TACS, và ở Nhật Bản, nơi nó được gọi là MCS-L1. AMPS chính thức ngừng hoạt động vào năm 2008, nhưng chúng ta sẽ xem xét nó để hiểu bối cảnh của các hệ thống 2G và 3G đã cải tiến nó. Trong AMPS, các tế bào thường có đường kính 10 đến 20 km; trong các hệ thống kỹ thuật số, các tế bào nhỏ hơn. Trong khi một hệ thống IMTS có đường kính 100 km chỉ có thể có một cuộc gọi trên mỗi tần số, một hệ thống AMPS có thể có 100 tế bào dài 10 km trong cùng một khu vực và có thể có 10 đến 15 cuộc gọi trên mỗi tần số, trong các tế bào tách biệt rộng rãi.

AMPS sử dụng FDM để tách các kênh. Hệ thống sử dụng 832 kênh hoàn toàn phức tạp, mỗi kênh bao gồm một cặp kênh đơn. Sự sắp xếp này được gọi là FDD (Phân chia tần số song song). 832 kênh đơn từ 824 đến 849 MHz được sử dụng để truyền từ trạm di động đến trạm cơ sở, và 832 kênh đơn từ 869 đến 894 MHz được sử dụng để truyền từ trạm cơ sở đến trạm di động. Mỗi kênh đơn này rộng 30

832 kênh trong AMPS được chia thành bốn loại.Kể từ khi cùng một tần số không thể được tái sử dụng trong các ô gần đó và 21 kênh được dành riêng trong mỗi ô để kiểm soát, số lượng kênh thoại thực tế có sẵn trên mỗi ô nhỏ hơn nhiều so với 832, thường là khoảng 45.

# Quản lý cuộc gọi

Mỗi điện thoại di động trong AMPS có một số sê-ri 32 bit và một số điện thoại 10 chữ số trong bộ nhớ chỉ đọc có thể lập trình được. Số điện thoại ở nhiều quốc gia được biểu diễn dưới dạng mã vùng 3 chữ số trong 10 bit và số thuê bao 7 chữ số trong 24 bit. Khi điện thoại được bật, nó quét một danh sách 21 kênh điều khiển đã được lập trình sẵn để tìm tín hiệu mạnh nhất. Điện thoại sau đó phát số sê-ri 32 bit và số điện thoại 34 bit của nó. Giống như tất cả thông tin điều khiển trong AMPS, gói tin này được gửi dưới dạng kỹ thuật số, nhiều lần và với mã sửa lỗi, mặc dù các kênh thoại tương tự.

Khi trạm cơ sở nghe thông báo, nó sẽ báo cho MSC, nơi ghi lại sự tồn tại của khách hàng mới và cũng thông báo cho MSC tại nhà của khách hàng về vị trí hiện tại của anh ta.Trong hoạt động bình thường, điện thoại di động đăng ký lại khoảng 15 phút một lần.

Để thực hiện cuộc gọi, người dùng di động sẽ bật điện thoại, (ít nhất là về mặt khái niệm) nhập số sẽ được gọi trên bàn phím và nhấn nút CALL.Sau đó điện thoại truyền số sẽ được gọi và danh tính của chính nó trên quyền truy cập

Nếu cuộc gọi xảy ra ở đó, nó sẽ thử lại sau. Khi trạm gốc nhận được yêu cầu, nó thông báo cho MSC. Nếu người gọi là khách hàng của công ty MSC (hoặc một trong các đối tác của nó), MSC sẽ tìm kênh chờ cho cuộc gọi. Nếu tìm thấy kênh chờ, số kênh sẽ được gửi trở lại kênh điều khiển. Điện thoại di động sau đó sẽ tự động chuyển sang kênh thoại đã chọn và chờ cho đến khi bên được gọi nhấc điện thoại lên.

Cuộc gọi đến hoạt động khác nhau. Đầu tiên, tất cả điện thoại nhàn rỗi liên tục nghe kênh phân trang để phát hiện tin nhắn hướng đến họ. Khi cuộc gọi được chuyển đến điện thoại di động (từ điện thoại cố định hoặc điện thoại di động khác), gói tin sẽ được gửi đến MSC tại nhà của callee để tìm ra vị trí của nó. Gói tin sau đó được gửi đến trạm gốc trong ô hiện tại của nó, nơi gửi tín hiệu trên kênh phân trang với dạng "Đơn vị 14, bạn có ở đó không?" Điện thoại được gọi trả lời "Đồng ý" trên kênh truy cập. Sau đó, trạm gốc sẽ nói điều gì đó như: "Đơn vị 14, gọi cho bạn trên kênh 3." Lúc này, điện thoại được gọi chuyển sang kênh 3 và bắt đầu rung (hoặc chơi một giai điệu nào đó mà người sở hữu được tặng như một món quà sinh nhật).

# 2.6.3 Công nghệ thế hệ thứ hai (2G): Giọng nói kỹ thuật số

Thế hệ điện thoại di động đầu tiên là analog; thế hệ thứ hai là digital. Chuyển sang digital có nhiều ưu điểm. Nó giúp tăng dung lượng bằng cách số hóa và nén tín hiệu thoại. Nó cải thiện tính bảo mật bằng cách cho phép mã hóa tín hiệu thoại và điều khiển. Điều này, đến lượt nó, ngăn chặn gian lận và nghe trộm, dù là do cố ý quét hoặc dội lại các cuộc gọi khác do truyền RF. Cuối cùng, nó cho phép các dịch vụ mới như tin nhắn văn bản.

Cũng như thế hệ thứ nhất, thế hệ thứ hai cũng không có chuẩn toàn cầu. Nhiều hệ thống khác nhau được phát triển, và ba hệ thống đã được triển khai rộng rãi. D-AMPS (Digital Advanced Mobile Phone System-Hệ thống điện thoại di động nâng cao kỹ thuật số) là phiên bản số của AMPS, cùng tồn tại với AMPS và sử dụng TDM để thực hiện nhiều cuộc gọi trên cùng một kênh tần số. Nó được mô tả trong tiêu chuẩn quốc tế IS-54 và kế nhiệm IS-136. GSM (Global System for Mobile Communication-Hệ thống toàn cầu cho liên lạc di động) trở thành hệ thống thống trị, và dù chậm được biết đến ở Mỹ, nhưng nó được sử dụng ở khắp nơi trên thế giới. Giống D-AMPS, GSM dựa trên sự kết hợp giữa FDM và TDM. CDMA (Code Division Multiple Access-Sự phân chia mã số đa truy cập) được mô tả trong tiêu chuẩn quốc tế IS-95, là một hệ thống hoàn toàn khác, không dựa trên FDM hay TDM. CDMA không trở thành hệ thống 2G thống trị, nhưng nó trở thành nền tảng cho 3G.

Ngoài ra, tên PCS (Personal Communications Services) đôi khi được sử dụng trong tài liệu tiếp thị để chỉ hệ thống thế hệ thứ hai (nghĩa là kỹ thuật số ). Ban đầu, nó có nghĩa là điện thoại di động sử dụng băng tần 1900 MHz, nhưng sự khác biệt đó hiếm khi được thực hiện.Hệ thống 2G thống trị trên hầu hết thế giới là GSM mà bây giờ chúng ta mô tả chi tiết.

# 2.6.4 GSM: Hệ thống thông tin di động toàn cầu

GSM ra đời vào thập niên 1980 như một nỗ lực để tạo ra một chuẩn 2G duy nhất cho châu Âu. Nhiệm vụ này được giao cho một nhóm viễn thông có tên (tiếng Pháp) Groupe Specialé Mobile. Các hệ thống GSM đầu tiên được triển khai từ năm 1991 và thành công nhanh chóng. Rõ ràng GSM sẽ không chỉ thành công ở châu Âu, với sự tiếp nhận rộng rãi đến các quốc gia xa xôi như Úc, vì vậy GSM được đổi tên để có sức hấp dẫn trên toàn thế giới.

GSM và các hệ thống điện thoại di động khác mà chúng ta sẽ nghiên cứu vẫn giữ lại từ các hệ thống 1G một thiết kế dựa trên các tế bào, tái sử dụng tần số qua các tế bào và tính di động khi người đăng ký di chuyển. Chi tiết ở đây khác nhau. Ở đây, chúng ta sẽ thảo luận ngắn gọn một số đặc tính chính của GSM. Tuy nhiên, tiêu chuẩn in GSM dài hơn 5000 trang. Một phần lớn tài liệu này liên quan đến các khía cạnh kỹ thuật của hệ thống, đặc biệt là thiết kế máy thu

Hình 2-40 cho thấy kiến trúc GSM tương tự như kiến trúc AMPS, mặc dù các thành phần có tên khác nhau. Bản thân thiết bị di động hiện được chia thành điện thoại và chip có thể tháo rời với thông tin tài khoản và thuê bao được gọi là thẻ SIM, viết tắt của Mô-đun nhận dạng thuê bao. Đó là thẻ SIM kích hoạt điện thoại và chứa các bí mật cho phép điện thoại và mạng nhận dạng lẫn nhau và mã hóa các cuộc hội thoại. Thẻ SIM có thể được gỡ bỏ và cắm vào một thiết bị khác để biến điện thoại đó thành điện thoại di động theo cách liên quan đến mạng.

![](images/2637e63f7eff16c29ef8e03490b4535b4a24f255f498be4d0c2361f7abfc2c45.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Giao diện không khí"] --> B["BSC"]
C["Thẻ SIM"] --> D["BSC"]
E["Thiết bị cầm tay"] --> F["BSC"]
G["Tháp di động và trạm gốc"] --> H["BSC"]
I["HLR"] --> J["MSC"]
K["VLR"] --> L["PSTN"]
B --> J
D --> J
F --> J
H --> J
J --> L
```
</details>

Hình 2-40. Kiến trúc mạng di động GSM.

Các cuộc gọi di động đến các trạm cơ sở di động trên giao diện không khí mà chúng ta sẽ mô tả trong một thời gian ngắn. Các trạm cơ sở di động được kết nối với một BSC (Base Station Controller-Bộ điều khiển trạm cơ sở) kiểm soát tài nguyên vô tuyến của các tế bào và xử lý việc chuyển giao. BSC lần lượt được kết nối với một MSC (như trong AMPS) để định tuyến các cuộc gọi và kết nối với PSTN (Mạng điện thoại chuyển mạch công cộng).

Để có thể định tuyến các cuộc gọi, MSC cần biết hiện có thể tìm thấy điện thoại di động ở đâu. Nó duy trì một cơ sở dữ liệu về các điện thoại di động gần đó có liên quan đến

cơ sở dữ liệu này được quản lý trong các ô. Cơ sở dữ liệu này được gọi là VLR (Visitor Location Register ). Cũng có một cơ sở dữ liệu trong mạng di động cung cấp vị trí cuối cùng đã biết của mỗi di động. Nó được gọi là HLR (Home Location Register ). Cơ sở dữ liệu này được dùng để định tuyến các cuộc gọi đến đúng vị trí. Cả hai cơ sở dữ liệu phải được cập nhật khi di động di chuyển từ ô này sang ô khác.

Bây giờ chúng ta sẽ mô tả giao diện không khí một cách chi tiết. GSM chạy trên một dải tần số trên toàn thế giới, bao gồm 900, 1800, và

/$1900\mathrm{MHz}$
/
. Nhiều phổ được phân bổ hơn cho AMPS để hỗ trợ số lượng người dùng lớn hơn nhiều. GSM là một hệ thống di động song song phân chia tần số, giống như AMPS. Tức là, mỗi di động truyền trên một tần số và nhận trên một tần số khác, tần số cao hơn (cao hơn 55 MHz đối với GSM so với 80 MHz đối với AMPS ). Tuy nhiên, không giống như với AMPS, với GSM một cặp tần số được phân chia bằng cách ghép kênh phân

Để xử lý nhiều điện thoại di động, các kênh GSM rộng hơn nhiều so với các kênh AMPS (200 kHz so với 30 kHz ). Một kênh 200 kHz được minh họa trong hình 2-41. Một hệ thống GSM hoạt động trong vùng 900 MHz có 124 cặp kênh đơn x. Mỗi kênh đơn x rộng 200 kHz và hỗ trợ tám kết nối riêng biệt trên đó, sử dụng ghép kênh phân chia thời gian. Mỗi trạm đang hoạt động được gán một khe thời gian trên một cặp kênh. Về mặt lý thuyết, có thể hỗ trợ 992 kênh trong mỗi ô, nhưng không có nhiều kênh trong số đó, để tránh xung đột tần số với các ô lân cận. Trong hình 2-41, tám khe thời gian được tô màu đều thuộc cùng một kết nối, mỗi hướng bốn khe. Việc truyền và nhận không xảy ra trong cùng một khe thời gian vì các bộ đàm GSM không thể truyền và nhận cùng một lúc và phải mất thời gian để chuyển từ kênh này sang kênh khác. Nếu thiết bị di động được gán kênh 890,4/935,4 MHz và khe thời gian 2 muốn truyền đến trạm gốc, nó sẽ sử dụng bốn khe mờ thấp hơn (và các khe theo dõi kịp thời) để đưa một số dữ liệu vào mỗi khe cho đến khi tất cả dữ liệu được gửi đi.

Các khe TDM được hiển thị trong Hình 2-41 là một phần của hệ thống phân cấp khung phức tạp. Mỗi khe TDM có cấu trúc cụ thể, và các nhóm khe TDM tạo thành nhiều khung hình, cũng có cấu trúc cụ thể. Một phiên bản đơn giản của hệ thống phân cấp này được hiển thị trong Hình 2-42. Ở đây chúng ta có thể thấy mỗi khe TDM bao gồm một khung dữ liệu 148 bit chiếm kênh cho các khung hình.

/$577\mu \mathrm{sec}$
/
(bao gồm một

/$30 - \mu \mathrm{sec}$
/
mỗi khung dữ liệu bắt đầu và kết thúc với ba bit 0, cho mục đích phân định khung. Nó cũng chứa hai trường Thông tin 57-bit, mỗi trường có một bit điều khiển cho biết trường Thông tin tiếp theo là cho giọng nói hay dữ liệu. Giữa các trường Thông tin là một trường Đồng bộ (đào tạo) 26-bit được người nhận sử dụng để đồng bộ hóa với ranh giới khung của người gửi.

Một khung dữ liệu được truyền trong 547

/$\mu$
/
sec, nhưng một máy phát chỉ được phép gửi một khung dữ liệu trong mỗi 4.615 msec, vì nó chia sẻ kênh với bảy trạm khác. Tổng tốc độ của mỗi kênh là 270.833 bps, chia cho tám người dùng. Tuy nhiên, như với AMPS, chi phí tiêu tốn chiếm một phần lớn băng thông, cuối cùng để lại 24,7 kb/g giá trị tải trọng trên mỗi người dùng trước khi áp dụng sửa lỗi. Sau khi sửa lỗi, 13 kb/g được để lại cho lời nói. Mặc dù đây là một lỗi nghiêm trọng, nhưng nó có thể được sửa chữa trong một vài trường hợp.

![](images/6f17d4b20ea66dfcd155896adfcae6f919923ef6bad65c25a56f7658a97adaf7.jpg)

<chi tiết>
<tóm tắt>khác</tóm tắt>

| Tần số | Cơ sở đến di động | Di động đến cơ sở |
| --------------- | -------------- | -------------- |
| 959,8 MHz | 124 | - |
| 935,4 MHz | 2 | - |
| 935,2 MHz | 1 | - |
| 914,8 MHz | - | 124 |
| 890,4 MHz | - | 2 |
| 890,2 MHz | - | 1 |
</details>

Hình 2-41. GSM sử dụng 124 kênh tần số, mỗi kênh sử dụng một hệ thống TDM tám khe.

Ít hơn đáng kể so với PCM 64 kb/g cho các tín hiệu thoại không nén trong mạng điện thoại cố định, nén trên thiết bị di động có thể đạt đến mức này mà chất lượng ít bị mất đi.

![](images/ba5f7aeb580cf432a1187788b3bf8aedc3ba5f579f58125ed6f12d7c985a4e61.jpg)

<chi tiết>
<tóm tắt>khác</tóm tắt>

| Kiểu bit | Bits | Đồng bộ | Thông tin | Tiếng nói/dữ liệu bit |
| :--- | :--- | :--- | :--- | :--- |
| 0 | 3 | 57 | 000 | 000 |
| 1 | 3 | 57 | 000 | 000 |
| 2 | 3 | 57 | 000 | 000 |
| 3 | 3 | 57 | 000 | 000 |
| 4 | 3 | 57 | 000 | 000 |
| 5 | 3 | 57 | 000 | 000 |
| 6 | 3 | 57 | 000 | 000 |
| 7 | 3 | 57 | 000 | 000 |
| 8 | 3 | 57 | 000 | 000 |
| 9 | 3 | 57 | 000 | 000 |
| 10 | 3 | 57 | 000 | 000 |
| 11 | 3 | 57 | 000 | 000 |
| 12 | 3 | 57 | 000 | 000 |
| 13 | 3 | 57 | 000 | 000 |
| 14 | 3 | 57 | 000 | 000 |
| 15 | 3 | 57 | 000 | 000 |
| 16 | 3 | 57 | 000 | 000 |
| 17 | 3 | 57 | 000 | 000 |
| 18 | 3 | 57 | 000 | 000 |
| 19 | 3 | 57 | 000 | 000 |
| 20 | 3 | 57 | 000 | 000 |
| 21 | 3 | 57 | 000 | 000 |
| 22 | 3 | 57 | 000 | 000 |
| 23 | 3 | 57 | 000 | 000 |
| 24 | 3 | 57 | 000 | 000 |
Dành cho sử dụng trong tương lai; Phạm vi phủ sóng: 125 đến 4.615 msec; Phạm vi phủ sóng: 8.25-32 giây; Thời gian bảo vệ: (3) giây
</details>

Hình 2-42. Một phần của cấu trúc khung GSM.

Như có thể thấy từ Fig. 2-42, tám khung dữ liệu tạo thành một khung TDM và 26 khung TDM tạo thành một khung đa chiều 120-msec. Trong số 26 khung TDM trong một khung TDM, có 26 khung TDM được tạo thành từ các khung TDM khác nhau.

đa khung, khe 12 được sử dụng để điều khiển và khe 25 được dành riêng cho sử dụng trong tương lai, vì vậy chỉ có 24 có sẵn cho lưu lượng người dùng.

Tuy nhiên, ngoài khung đa dạng 26-slot được hiển thị trong Hình 2-42, một khung đa dạng 51-slot (không hiển thị) cũng được sử dụng. Một số khe cắm này được sử dụng để giữ một số kênh điều khiển được sử dụng để quản lý hệ thống. Kênh điều khiển phát sóng là một luồng đầu ra liên tục từ trạm gốc chứa nhận dạng của trạm gốc và trạng thái kênh. Tất cả các trạm di động theo dõi cường độ tín hiệu của chúng để xem khi chúng đã di chuyển vào một ô mới.

Kênh điều khiển chuyên dụng được sử dụng để cập nhật vị trí, đăng ký và thiết lập cuộc gọi. Đặc biệt, mỗi BSC duy trì cơ sở dữ liệu của các trạm di động hiện đang thuộc quyền quản lý của mình, VLR. Thông tin cần thiết để duy trì VLR được gửi trên kênh điều khiển chuyên dụng.

Hệ thống cũng có một kênh điều khiển chung, được chia thành ba kênh con hợp lý. Kênh con đầu tiên là kênh phân trang, mà trạm gốc dùng để thông báo cuộc gọi đến. Mỗi trạm di động theo dõi liên tục để xem cuộc gọi nào sẽ trả lời. Kênh thứ hai là kênh truy cập ngẫu nhiên, cho phép người dùng yêu cầu một khe trên kênh điều khiển chuyên dụng. Nếu hai yêu cầu va chạm, chúng sẽ bị cắt xén và phải thử lại sau. Sử dụng khe kênh điều khiển chuyên dụng, trạm có thể thiết lập một cuộc gọi. Khe được chỉ định được thông báo trên kênh con thứ ba, kênh cấp quyền truy cập.

Cuối cùng, GSM khác với AMPS trong cách xử lý chuyển giao. Trong AMPS, MSC quản lý nó hoàn toàn không cần thiết bị di động trợ giúp. Với các khe thời gian trong GSM, thiết bị di động hầu như không gửi cũng không nhận. Các khe nhàn rỗi là cơ hội cho thiết bị di động đo chất lượng tín hiệu đến các trạm cơ sở gần đó. Nó làm như vậy và gửi thông tin này đến BSC. BSC có thể dùng nó để xác định khi nào một thiết bị di động rời khỏi một tế bào và đi vào một tế bào khác để nó có thể thực hiện chuyển giao. Thiết kế này được gọi là MAHO (Mobile hỗ trợ chuyển giao).

# 2.6.5 Công nghệ thế hệ thứ ba (3G): Dữ liệu và thoại kỹ thuật số

Thế hệ đầu tiên của điện thoại di động là giọng nói analog, và thế hệ thứ hai là giọng nói kỹ thuật số. Thế hệ thứ ba, hay 3G, là giọng nói và dữ liệu kỹ thuật số. Một vài yếu tố đã thúc đẩy ngành công nghiệp này chuyển sang công nghệ 3G. Đầu tiên, trong khoảng thời gian 3G xuất hiện, lưu lượng dữ liệu bắt đầu vượt quá lưu lượng thoại trên mạng cố định; các thiết bị di động cũng bắt đầu có xu hướng tương tự. Thứ hai, điện thoại, Internet và dịch vụ video bắt đầu hội tụ. Sự phát triển của điện thoại thông minh, bắt đầu với iPhone của Apple, được ra mắt lần đầu năm 2007, đã thúc đẩy sự chuyển đổi sang dữ liệu di động. Khối lượng dữ liệu đang tăng mạnh cùng với sự phổ biến của iPhone. Khi iPhone ra mắt lần đầu tiên, nó sử dụng mạng 2,5G (cường độ 2G nâng cao) nhưng không đủ dung lượng dữ liệu. Người dùng iPhone thiếu dữ liệu tiếp tục chuyển sang công nghệ 3G, để hỗ trợ tốc độ truyền dữ liệu cao hơn. Một năm sau, năm 2008, Apple tung ra một phiên bản iPhone mới có thể sử dụng mạng dữ liệu 3G.

Các nhà khai thác ban đầu đã bước từng bước nhỏ theo hướng 3G bằng cách đi đến cái đôi khi được gọi là 2,5G. Một hệ thống như vậy là EDGE (Enhanced Data rates for GSM Evolution), về cơ bản là GSM với nhiều bit hơn trên mỗi ký hiệu. Vấn đề là, nhiều bit hơn trên mỗi ký hiệu cũng có nghĩa là nhiều lỗi hơn trên mỗi ký hiệu, vì vậy EDGE có chín sơ đồ điều chế và sửa lỗi khác nhau, khác nhau về việc bao nhiêu băng thông được dành để sửa lỗi do tốc

ITU đã cố gắng cụ thể hơn một chút về tầm nhìn 3G bắt đầu từ khoảng năm 1992. Họ đã đưa ra một kế hoạch chi tiết để đạt được điều đó được gọi là IMT-2000, trong đó IMT là viết tắt của International Mobile Telecommunications. Các dịch vụ cơ bản mà mạng IMT-2000 được cho là cung cấp cho người dùng của mình là:

1. Truyền giọng nói chất lượng cao.   
2. Nhắn tin (thay thế email, fax, SMS, trò chuyện, v.v.).   
3. Đa phương tiện (phát nhạc, xem video, phim, truyền hình, v.v.).   
4. Truy cập Internet (Tìm kiếm trên mạng, kể cả các trang có âm thanh, hình ảnh).

Các dịch vụ bổ sung có thể là hội nghị truyền hình, hội nghị từ xa, chơi trò chơi nhóm và thương mại điện tử (đẩy điện thoại của bạn tại quầy thu ngân để thanh toán trong cửa hàng).

ITU đã hình dung ra một công nghệ toàn cầu duy nhất cho IMT-2000, để các nhà sản xuất có thể chế tạo một thiết bị duy nhất có thể được bán và sử dụng ở bất cứ đâu trên thế giới.Có một công nghệ duy nhất cũng sẽ làm cho cuộc sống đơn giản hơn nhiều cho các nhà khai thác mạng và sẽ khuyến khích nhiều người sử dụng các dịch vụ.

Hóa ra, điều này có phần lạc quan. Con số 2000 đại diện cho ba điều: ( 1) năm mà nó được cho là sẽ đi vào hoạt động, (2) tần số mà nó được cho là hoạt động (theo MHz), và (3) băng thông mà dịch vụ nên có (theo kbit/s ). Nó không đạt được bất kỳ một trong ba chỉ số. Không có gì được thực hiện vào năm 2000. ITU khuyến nghị rằng tất cả các chính phủ nên dành riêng băng thông ở 2 GHz để các thiết bị có thể di chuyển liên tục từ quốc gia này sang quốc gia khác. Trung Quốc dành riêng băng thông cần thiết nhưng không ai khác làm vậy. Cuối cùng, người ta nhận ra rằng 2 Mbps không khả thi đối với những người dùng quá di động (do khó khăn trong việc thực hiện chuyển giao đủ nhanh ). Thực tế hơn là 2 Mbps cho những người dùng trong nhà, 384 kbps cho những người đi bộ, và 144 kbps cho các kết nối trong xe hơi.

Mặc dù những thất bại ban đầu, rất nhiều thứ đã được hoàn thành kể từ đó. Một số đề xuất IMT-2000 đã được thực hiện và sau một số sàng lọc, nó đã giảm xuống còn hai đề xuất chính: (1) WCDMA (Wideband CDMA), do Ericsson đề xuất.

và được thúc đẩy bởi Liên minh châu Âu, được gọi là UMTS (Hệ thống viễn thông di động phổ quát) và (2) CDMA2000, được đề xuất bởi Qualcomm tại Hoa Kỳ

Cả hai hệ thống này giống nhau hơn là khác nhau; cả hai đều dựa trên băng thông rộng CDMA. WCDMA sử dụng kênh 5 MHz và CDMA2000 sử dụng kênh 1,25 MHz. Nếu các kỹ sư của Ericsson và Qualcomm được đưa vào một căn phòng và được yêu cầu thiết kế chung, họ có thể tìm ra một thiết kế trong vòng một giờ. Vấn đề không phải là kỹ thuật mà là chính trị (như thường lệ ). Châu Âu muốn một hệ thống có thể kết nối với GSM, trong khi Mỹ muốn một hệ thống tương thích với một hệ thống đã được triển khai rộng rãi ở Mỹ (IS-95 ). Mỗi bên (tất nhiên) cũng hỗ trợ công ty địa phương của mình (Ericsson có trụ sở tại Thụy Điển, Qualcomm ở California ). Cuối cùng, Ericsson và Qualcomm đã dính vào nhiều vụ kiện về bằng sáng chế CDMA của họ. Để làm tăng thêm sự nhầm lẫn, UMTS trở thành một chuẩn 3G duy nhất với nhiều tùy chọn không tương thích, bao gồm CDMA2000. Sự thay đổi này là một nỗ lực để thống nhất các tổ chức, nhưng nó chỉ là tài liệu về sự khác biệt kỹ thuật và che khuất trọng tâm của những nỗ lực đang diễn ra. Chúng ta sẽ dùng UMTS để chỉ WCDMA, khác với CDMA2000.

Một cải tiến khác của WCDMA so với chương trình CDMA đơn giản mà chúng ta đã mô tả ở trên là cho phép nhiều người dùng gửi dữ liệu với tốc độ khác nhau, độc lập với nhau. Thủ thuật này được thực hiện một cách tự nhiên trong CDMA bằng cách cố định tốc độ truyền chip và gán cho những người dùng khác nhau các chuỗi chip có độ dài khác nhau. Ví dụ, trong WCDMA, tốc độ chip là 3,84 Mchips/giây và mã truyền thay đổi từ 4 đến 256 chip. Với mã 256 chip, khoảng 12 kb

Chúng ta sẽ bàn về việc sử dụng CDMA trong mạng di động, vì đây là đặc điểm phân biệt của cả hai hệ thống. CDMA không phải là FDM hay TDM, mà là một dạng hỗn hợp mà mỗi người dùng gửi cùng một băng tần cùng một lúc. Khi CDMA được đề xuất cho hệ thống di động, ngành công nghiệp này đã phản ứng tương tự như phản ứng của Columbus khi bà đề xuất đến Ấn Độ bằng cách đi sai hướng. Tuy nhiên, nhờ sự kiên trì của một công ty duy nhất, Qualcomm, CDMA

Để CDMA hoạt động trong thiết lập điện thoại di động đòi hỏi nhiều hơn kỹ thuật CDMA cơ bản mà chúng tôi đã mô tả ở Mục 2.4. Cụ thể, chúng tôi mô tả một hệ thống gọi là CDMA đồng bộ, trong đó các chuỗi chip trực giao. Thiết kế này hoạt động khi tất cả người dùng được đồng bộ hóa vào thời điểm bắt đầu chuỗi chip, như trong trường hợp trạm gốc truyền tín hiệu đến điện thoại di động. Trạm gốc có thể truyền các chuỗi chip cùng lúc để các tín hiệu trực giao và có thể tách rời. Tuy

truyền của họ sẽ đến trạm gốc ở những thời điểm khác nhau, không có đảm bảo trực giao. Để cho phép điện thoại di động gửi đến trạm gốc mà không đồng bộ hóa, chúng tôi muốn các chuỗi mã là trực giao với nhau ở tất cả các offset có thể, không chỉ đơn giản là khi chúng được liên kết tại đầu.

Trong trường hợp tổng quát này, ta không thể tìm ra những chuỗi nào chính xác là trực giao. Những chuỗi giả ngẫu nhiên dài cũng đủ gần. Chúng có đặc tính là, với xác suất cao, chúng có một tương quan chéo thấp với nhau ở mọi độ lệch. Điều này có nghĩa là khi một chuỗi được nhân với một chuỗi khác và tổng hợp lại để tính tích bên trong, kết quả sẽ nhỏ; nó sẽ bằng không nếu chúng trực giao. (Theo trực giác, các chuỗi ngẫu nhiên luôn trông khác nhau. Khi nhân chúng với nhau, ta sẽ tạo ra một tín hiệu ngẫu nhiên, tín hiệu này sẽ tổng hợp thành một kết quả nhỏ.) Điều này cho phép một bộ nhận lọc những truyền không mong muốn ra khỏi tín hiệu nhận được. Tương tự, tương quan tự động của các chuỗi giả ngẫu nhiên cũng nhỏ, với xác suất cao, ngoại trừ ở một độ lệch bằng không. Điều này có nghĩa là khi một chuỗi được nhân với một bản sao bị trễ của chính nó và tổng hợp lại, kết quả sẽ nhỏ, ngoại trừ khi độ trễ bằng không. (Theo trực giác, một chuỗi ngẫu nhiên bị trễ trông giống như một chuỗi ngẫu nhiên khác, và chúng ta quay lại với trường hợp tương quan chéo.) Điều này cho phép bộ nhận khóa vào đầu của sự truyền muốn trong tín hiệu nhận được.

Việc sử dụng các chuỗi giả ngẫu nhiên cho phép trạm gốc nhận các thông điệp CDMA từ các điện thoại di động không được đồng bộ hóa. Tuy nhiên, một giả định ngầm trong thảo luận của chúng ta về CDMA là các mức công suất của tất cả các điện thoại di động đều như nhau ở đầu thu. Nếu không, một tương quan chéo nhỏ với một tín hiệu mạnh có thể áp đảo một tương quan tự động lớn với một tín hiệu yếu. Như vậy, công suất truyền trên điện thoại di động phải được kiểm soát để giảm thiểu nhiễu giữa các tín hiệu cạnh tranh.

Mức điện năng nhận được tại trạm gốc phụ thuộc vào khoảng cách xa của các máy phát cũng như lượng điện năng truyền tải. Có thể có nhiều trạm di động ở các khoảng cách khác nhau từ trạm gốc. Một phép thử tốt để cân bằng điện năng nhận được là cho mỗi trạm di động truyền đến trạm gốc ở nghịch đảo với mức điện năng nhận được từ trạm gốc. Nói cách khác, một trạm di động nhận tín hiệu yếu từ trạm gốc sẽ sử dụng nhiều điện năng hơn một trạm nhận tín hiệu mạnh. Để chính xác hơn, trạm gốc cũng cho mỗi thông tin phản hồi di động tăng, giảm hoặc giữ ổn định điện năng truyền tải của nó. Thông tin phản hồi thường xuyên (1500 lần mỗi giây) vì kiểm soát điện năng tốt rất quan trọng để giảm thiểu nhiễu.

Giờ hãy mô tả những lợi thế của CDMA. Đầu tiên, CDMA có thể cải thiện năng lực bằng cách tận dụng những khoảng thời gian nhỏ khi một số máy phát im lặng. Trong các cuộc gọi thoại lịch sự, một bên im lặng trong khi bên kia nói chuyện. Trung bình, đường dây chỉ bận 40% thời gian. Tuy nhiên, khoảng lặng có thể nhỏ và khó dự đoán. Với các hệ thống TDM hoặc FDM, không thể sắp xếp lại khe thời gian hoặc kênh tần số đủ nhanh để hưởng lợi từ khoảng lặng nhỏ này. Tuy nhiên

và có khả năng một phần nhỏ người dùng sẽ không truyền trong một tế bào bận tại bất kỳ thời điểm nào.Do đó, CDMA tận dụng thời gian im lặng dự kiến để cho phép số lượng cuộc gọi đồng thời lớn hơn.

Thứ hai, với CDMA, mỗi tế bào sử dụng cùng một tần số. Không giống GSM và AMPS, FDM không cần thiết để phân tách việc truyền tín hiệu của những người dùng khác nhau. Điều này giúp loại bỏ các công việc lập kế hoạch tần số phức tạp và tăng dung lượng. Nó cũng giúp trạm gốc dễ dàng sử dụng nhiều ăng ten định hướng, hoặc ăng ten theo nhánh, thay vì ăng ten đa hướng. Ăng ten định hướng tập trung tín hiệu theo hướng dự định và giảm tín hiệu (và nhiễu) theo hướng khác. Điều này lại tăng dung lượng. Thiết kế ba lĩnh vực phổ biến. Trạm gốc phải theo dõi thiết bị di động khi di chuyển từ lĩnh vực này sang lĩnh vực khác. Với CDMA, việc theo dõi dễ dàng vì tất cả tần số đều được dùng trong mọi lĩnh vực.

Thứ ba, CDMA tạo điều kiện cho việc chuyển giao mềm, trong đó điện thoại được trạm gốc mới thu nhận trước khi trạm trước đó tắt. Bằng cách này, không mất tính liên tục. Chuyển giao mềm được minh họa trong Hình 2-43. CDMA dễ dàng thực hiện vì tất cả tần số đều được sử dụng trong mỗi ô. Lựa chọn thay thế là chuyển giao cứng, trong đó trạm gốc cũ bỏ cuộc gọi trước khi trạm mới thu nhận nó. Nếu trạm mới không thể thu nhận được (ví dụ, vì không có tần số sẵn có), cuộc

![](images/c752842962cf578a2c58d1a800f5a183719adeb80e1cd40351dff922cf820467.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

(a)
...
(b)
...
(c)
</details>

Hình 2-43. Sự chuyển giao mềm (a) trước, (b) trong và (c) sau.

# 2.6.6 Công nghệ thế hệ thứ tư (4G): Chuyển mạch gói

Năm 2008, ITU chỉ định một bộ tiêu chuẩn cho hệ thống 4G. 4G, đôi khi còn được gọi là IMT Advanced, hoàn toàn dựa trên công nghệ mạng chuyển mạch gói, bao gồm cả những người tiền nhiệm. Người tiền nhiệm trực tiếp của nó là một công nghệ thường được gọi là LTE (Tiến hoá dài hạn). một tiền thân và công nghệ liên quan khác của 4G là 3GPP LTE, đôi khi được gọi là "4G LTE." Thuật ngữ hơi khó hiểu, vì "4G" ám chỉ một thế hệ truyền thông di động, nơi mà bất kỳ thế hệ nào trên thực tế có thể có nhiều tiêu chuẩn. Ví dụ, ITU coi IMT Advanced là tiêu chuẩn 4G, mặc dù nó cũng chấp nhận LTE là tiêu chuẩn 4G. Các công nghệ khác như WiMAX (IEEE) bị huỷ diệt

802.16) cũng được coi là công nghệ 4G.Về mặt kỹ thuật, LTE và 4G "đúng" là các bản phát hành khác nhau của tiêu chuẩn 3GPP (lần lượt là 8 và 10).

Đổi mới chính của 4G so với các hệ thống 3G trước đó là mạng 4G sử dụng chuyển mạch gói, trái ngược với chuyển mạch mạch. Đổi mới cho phép chuyển mạch gói được gọi là EPC (Evolved Packet Core ), về cơ bản là mạng IP đơn giản hóa, tách lưu lượng thoại và dữ liệu trong các gói IP. Mạng EPC mang cả giọng nói và dữ liệu trong các gói IP. Do đó, nó là mạng Voice over IP (VoIP ), với các tài nguyên được phân bổ bằng cách ghép kênh thống kê như đã

Kiến trúc LTE bao gồm các yếu tố sau đây như là một phần của Lõi gói phức tạp, như được thể hiện trong Chap. 1 như Hình 1-19.

1. Phục vụ Gateway (S-GW ). SGW chuyển tiếp gói tin dữ liệu để đảm bảo rằng gói tin vẫn tiếp tục được chuyển tiếp đến thiết bị của người dùng khi chuyển đổi từ eNodeB này sang eNodeB khác.
2. MME (Mobility Management Entity ). MME theo dõi, truy cập trang thiết bị sử dụng và chọn SGW cho thiết bị khi kết nối mạng lần đầu, cũng như trong quá trình bàn giao. MME cũng xác thực thiết bị của người sử dụng.
3. Gateway mạng dữ liệu gói tin (P-GW) : Giao diện mạng dữ liệu gói tin PDN GW giữa thiết bị người dùng và mạng dữ liệu gói tin (tức là mạng chuyển gói tin) và có thể thực hiện các chức năng như phân bổ địa chỉ cho mạng đó (ví dụ qua DHCP), giới hạn tốc độ, lọc, kiểm tra gói tin sâu, chặn lưu lượng hợp pháp. Thiết bị người dùng thiết lập dịch vụ định hướng kết nối với cổng kết nối gói tin bằng cách sử dụng một dịch vụ mang EPS được thiết lập
4. HSS (Home Subscriber Server): Doanh nghiệp bán hàng đa cấp truy vấn HSS để xác định thiết bị sử dụng dịch vụ tương ứng với một thuê bao hợp lệ.

Mạng 4G cũng có một Mạng truy cập vô tuyến (RAN) đã phát triển.Mạng truy cập vô tuyến cho LTE giới thiệu một nút truy cập được gọi là eNodeB, thực hiện các hoạt động ở lớp vật lý (như chúng ta tập trung vào trong chương này), cũng như MAC (Medium Access Control), RLC (Radio Link Control) và PDCP

(Giao thức điều khiển dữ liệu gói) các lớp, nhiều trong số đó là cụ thể cho kiến trúc mạng di động. eNodeB thực hiện quản lý tài nguyên, kiểm soát nhập học, lập lịch, và các chức năng mặt phẳng điều khiển khác.

Trên các mạng 4G, lưu lượng thoại có thể được truyền qua EPC bằng cách sử dụng công nghệ VoLTE (Loạn qua LTE), giúp các nhà mạng có thể truyền lưu lượng thoại qua mạng chuyển mạch gói và loại bỏ bất kỳ phụ thuộc nào vào mạng thoại chuyển mạch cũ.

# 2.6.7 Công nghệ thế hệ thứ năm (5G)

Khoảng năm 2014, hệ thống LTE đạt đến độ chín, và mọi người bắt đầu nghĩ về điều gì sẽ xảy ra tiếp theo. Rõ ràng, sau 4G là 5G. Câu hỏi thực sự, tất nhiên, là "5G sẽ là gì?" mà Andrews và cộng sự (2014) đã thảo luận kỹ lưỡng. Nhiều năm sau, 5G mang nhiều nghĩa khác nhau, tùy thuộc vào khán giả và người sử dụng thuật ngữ này. Về cơ bản, thế hệ công nghệ mạng di động tiếp theo tập trung vào hai yếu tố chính: tốc độ dữ

Hiệu suất mạng thường được đo bằng tốc độ dữ liệu tổng hợp hoặc dung lượng diện tích, là tổng lượng dữ liệu mà mạng có thể phục vụ theo bit trên một đơn vị diện tích.Một mục tiêu của 5G là cải thiện dung lượng diện tích của mạng theo ba bậc độ lớn (hơn 1000 lần so với 4G), sử dụng kết hợp các công nghệ:

1. Cực kỳ dày đặc và giảm tải. Một trong những cách đơn giản nhất để cải thiện dung lượng mạng là tăng số lượng tế bào trên mỗi diện tích. Trong khi kích thước tế bào 1G có thể lên đến hàng trăm km vuông, 5G lại hướng đến kích thước tế bào nhỏ hơn, bao gồm tế bào hình trụ (các tế bào có đường kính nhỏ hơn 100 mét) và thậm chí tế bào hình trụ cao tần (các tế bào có phạm vi tương tự WiFi lên đến hàng chục mét ). Một trong những lợi ích quan trọng nhất của việc thu nhỏ kích thước tế bào là khả năng tái sử dụng quang phổ trong một khu vực địa lý nhất định, từ đó giảm số lượng người dùng đang cạnh tranh nguồn tài nguyên tại bất kỳ trạm cơ sở nào. Tất nhiên, việc thu nhỏ kích thước tế bào đi kèm với nhiều phức tạp, bao gồm quản lý di động và chuyển giao phức tạp hơn.

2. Băng thông tăng với sóng mm. Hầu hết phổ từ các công nghệ trước đây đều nằm trong khoảng vài trăm MHz đến vài GHz, tương ứng với bước sóng nằm trong khoảng từ centimet đến khoảng một mét. Phổ này ngày càng trở nên đông đúc, đặc biệt là ở các thị trường lớn vào giờ cao điểm. Có một lượng đáng kể phổ không sử dụng trong dải sóng mm 20-300 GHz, với bước sóng dưới 10 milimet. Cho đến gần đây, phổ này không được coi là phù hợp cho truyền dẫn không dây.

Một trong những cách mà những thách thức truyền thông đang được giải quyết là bằng cách sử dụng các mảng lớn của ăng-ten định hướng, đó là một sự thay đổi kiến trúc đáng kể từ các thế hệ trước của mạng di động: tất cả mọi thứ từ các đặc tính giao thoa đến quá trình kết nối người dùng với trạm cơ sở là khác nhau.

3. Nâng cao hiệu quả phổ thông thông qua các tiến bộ trong công nghệ MIMO (Multiple Input Multiple Output ). MIMO nâng cao khả năng liên kết vô tuyến bằng cách sử dụng nhiều ăng ten phát và thu để tận dụng khả năng truyền đa đường truyền, tín hiệu vô tuyến truyền đến đầu thu qua hai hoặc nhiều đường dẫn. MIMO được đưa vào công nghệ truyền thông WiFi và 3G vào khoảng năm 2006. MIMO có một số biến thể; các chuẩn di động trước đó đã tận dụng MU-MIMO (Multi User MIMO ). Nhìn chung, các công nghệ này tận dụng sự đa dạng không gian của người dùng để loại bỏ nhiễu ở hai đầu của đường truyền không dây. MIMO khổng lồ là một loại MU-MIMO làm tăng số lượng ăng ten trạm gốc để có nhiều ăng ten hơn các điểm đầu cuối. Thậm chí có khả năng sử dụng mảng ăng ten ba chiều, gọi là FD-MIMO (Full-Dimension MIMO).

Một khả năng khác đi kèm với 5G là cắt mạng, cho phép các nhà mạng tạo ra nhiều mạng ảo trên cùng một cơ sở hạ tầng vật lý chung, dành một phần mạng cho các trường hợp sử dụng cụ thể của khách hàng. Các phần khác nhau của mạng (và các tài nguyên của nó) có thể dành riêng cho các nhà cung cấp ứng dụng khác nhau, nơi các ứng dụng khác nhau có thể có các yêu cầu khác nhau. Ví dụ, các ứng dụng đòi hỏi thông lượng cao có thể được phân bổ cho một lát mạng khác với các ứng dụng không đòi hỏi thông lượng cao.

# 2.7 MẠNG CÁP

Hệ thống điện thoại cố định và không dây rõ ràng sẽ đóng vai trò quan trọng trong mạng lưới trong tương lai, nhưng mạng cáp cũng sẽ đóng vai trò quan trọng trong mạng truy cập băng thông rộng trong tương lai. Ngày nay, nhiều người có thể sử dụng dịch vụ truyền hình, điện thoại và Internet qua cáp. Trong các phần sau, chúng ta sẽ xem truyền hình cáp như một mạng lưới chi tiết hơn, đối chiếu với hệ thống điện thoại chúng ta vừa nghiên cứu. Để biết thêm thông tin, xem Harte (2017 ). Tiêu chuẩn DOCSIS 20

# 2.7.1 Lịch sử mạng cáp: Truyền hình ăng ten cộng đồng

Truyền hình cáp được hình thành vào cuối những năm 1940 như một cách để cung cấp khả năng thu truyền hình tốt hơn cho người dân sống ở nông thôn hoặc miền núi. Hệ thống ban đầu bao gồm một ăng ten lớn trên đỉnh đồi để gảy tín hiệu truyền hình ra khỏi không khí, một bộ khuếch đại, được gọi là đầu nối, để tăng cường nó và một cáp đồng trục để đưa nó đến nhà của người dân, như được minh họa trong Hình 2-44.

![](images/e54b34989c9099aea3afa1439e067527a986f022a59a1a8547aa0ae40ea8517d.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Ăng-ten thu tín hiệu ở xa
Đầu cuối
Nhấn
Cáp đồng trục
Thả cáp
</details>

Hình 2-44. Một hệ thống truyền hình cáp đầu tiên.

Trong những năm đầu, truyền hình cáp được gọi là CATV (Community Antenna Television-Truyền hình ăng ten cộng đồng ). Nó hoạt động theo mô hình gia đình-con cái; bất cứ ai có kỹ năng điện tử đều có thể thiết lập dịch vụ cho thành phố của mình, và người dùng sẽ đóng góp để trả phí. Khi số lượng thuê bao tăng lên, các cáp được nối thêm vào cáp gốc và các bộ khuếch đại được thêm vào khi cần thiết. Truyền dẫn là một cách, từ đầu đến người dùng. Đến năm 1970, có hàng nghìn hệ thống độc lập.

Năm 1974, Time Inc. bắt đầu một kênh mới, Home Box Office, với nội dung mới (phim) chỉ được phát trên truyền hình cáp. Tiếp theo là các kênh truyền hình cáp khác, tập trung vào tin tức, thể thao, nấu ăn, lịch sử, phim ảnh, khoa học, trẻ em và nhiều chủ đề khác. Sự phát triển này dẫn đến hai thay đổi trong ngành. Thứ nhất, các tập đoàn lớn bắt đầu mua lại hệ thống truyền hình cáp hiện tại và lắp đặt cáp mới để thu hút thuê bao mới. Thứ hai, cần phải kết nối nhiều hệ thống, thường ở các thành phố xa nhau, để phân phối các kênh truyền hình cáp mới. Các công ty truyền hình cáp bắt đầu lắp đặt cáp giữa các thành phố để kết nối tất cả thành một hệ thống. Mô hình này tương tự như trong ngành điện thoại 80 năm trước, với việc kết nối các văn phòng đầu cuối bị cô lập để có thể gọi điện thoại đường dài.

# 2.7.2 Truy cập Internet băng thông rộng qua cáp: Mạng HFC

Trong quá trình nhiều năm, hệ thống cáp đã phát triển và cáp giữa các thành phố khác nhau đã được thay thế bằng cáp băng thông cao, tương tự như những gì đã xảy ra trong hệ thống điện thoại. Một hệ thống với cáp cho đường dài và cáp đồng trục

Hệ thống cáp HFC (Hybrid Fiber Coax) là kiến trúc chủ yếu của mạng cáp ngày nay. Xu hướng di chuyển cáp đến gần nhà thuê bao hơn vẫn tiếp tục, như mô tả ở phần trước trên FTTX. Các bộ chuyển đổi quang điện giao tiếp giữa các bộ phận quang và điện của mạng được gọi là các nút sợi. Do băng thông của sợi lớn hơn nhiều so với cáp coax, một nút sợi đơn có thể cung cấp nhiều cáp đồng trục. Một phần của hệ thống HFC hiện đại được minh họa trong Hình 2-45 (a)

![](images/dba27e6950fe825dd62873e08dd431a335b8d8d914085f33b250ad0b7438ece8.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Head-end"] --> B["Switch"]
A --> C["Đường trục cáp quang băng thông cao"]
C --> D["Nút sợi quang"]
D --> E["Cáp đồng trục"]
A --> F["Sợi"]
F --> G["Nhấn"]
A --> H["Nhà"]
H --> I["Cáp đồng trục"]
```
</details>

(a)

![](images/47d144240f76f21ec3826a2fbf71dfff404844d62a1d1f54bd6082d657a77cde.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Văn phòng thu phí"] --> B["Đường trục cáp quang băng thông cao"]
B --> C["Sợi"]
C --> D["Kết thúc văn phòng"]
D --> E["Cặp xoắn đồng"]
E --> F["Vòng lặp cục bộ"]
F --> G["Nhà"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#f9f,đột quỵ:#333
kiểu C điền:#ccf,đột quỵ:#333
kiểu D điền:#cfc,đột quỵ:#333
kiểu E điền:#fcc,đột quỵ:#333
kiểu F điền:#fcf,đột quỵ:#333
kiểu G điền:#cff,đột quỵ:#333
```
</details>

(b)   
Hình 2-45. (a) Mạng cáp quang sợi kép-Coax. (b) Hệ thống điện thoại cố định.

Vào cuối những năm 1990, nhiều nhà khai thác cáp bắt đầu tham gia vào kinh doanh truy cập Internet cũng như kinh doanh điện thoại.Sự khác biệt kỹ thuật giữa cáp

Trong khi đó, Internet thông qua hệ thống cáp ban đầu sử dụng mạng truyền hình cáp để truyền tải hạ nguồn và kết nối quay số qua mạng điện thoại để truyền tải ngược dòng. Đó là một điều khá mơ hồ nếu có, nhưng nó khá hiệu quả.

Việc bỏ tất cả các kênh truyền hình và sử dụng cáp để truy cập Internet có thể sẽ khiến một lượng lớn khách hàng tức giận (chủ yếu là những người lớn tuổi, vì nhiều người trẻ tuổi đã cắt cáp), vì vậy các công ty cáp rất do dự khi làm điều này. Hơn nữa, hầu hết các thành phố đều quy định rất chặt chẽ những gì trên cáp, vì vậy các nhà khai thác cáp sẽ không được phép làm điều này ngay cả khi họ thực sự muốn. Kết quả là, họ cần tìm cách để truyền hình và Internet cùng tồn tại một cách hòa bình trên cùng một cáp.

Giải pháp là xây dựng trên sự phân chia tần số. Các kênh truyền hình cáp ở Bắc Mỹ có tần số nằm trong khoảng 54-550 MHz (trừ đài FM, từ 88 đến 108 MHz ). Các kênh này có băng rộng 6 MHz, bao gồm cả băng bảo vệ, và có thể mang một kênh truyền hình analog truyền thống hoặc một số kênh truyền hình kỹ thuật số. Ở châu Âu, băng thấp thường ở khoảng 65 MHz và các kênh có băng rộng 6-8 MHz để có độ phân giải cao hơn theo yêu cầu của PAL và SECAM, nhưng nếu không thì cách phân bổ cũng tương tự. Phần thấp của băng tần không được sử dụng. Các cáp hiện đại cũng có thể hoạt động trên 550 MHz, thường lên đến 750 MHz hoặc hơn. Giải pháp được chọn là đưa các kênh ngược dòng vào băng tần 5-42 MHz (cao hơn một chút ở châu Âu) và sử dụng tần số ở đầu cao tần cho tín hiệu xuôi dòng. Phổ cáp được minh hoạ trong Hình 2-46.

![](images/7a016d2530733d885313da325ef5de81c37237b7fdf8c0789f98a876991523f1.jpg)

<chi tiết>
<tóm tắt>bar_stacked</tóm tắt>

| Phân loại | Dữ liệu ngược | TV | FM | Dữ liệu xuôi dòng |
| ------------------ | ------------- | ---- | ---- | --------------- |
| Tần số ngược | 0 | 5 | 42 | 5 |
| Tần số hạ nguồn | 750 MHz | 550 | 750 MHz | 88 |
</details>

Hình 2-46. Phân bổ tần số trong một hệ thống truyền hình cáp điển hình được sử dụng để truy cập Internet.

Bởi vì các tín hiệu truyền hình đều là hạ nguồn, có thể sử dụng các bộ khuếch đại ngược chỉ hoạt động trong vùng 5-42 MHz và các bộ khuếch đại xuôi dòng chỉ hoạt động ở 54 MHz trở lên, như trong hình. Do đó, chúng ta có được sự bất đối xứng trong băng thông ngược và xuôi dòng vì phổ nhiều hơn

Các nhà khai thác cáp không hài lòng với thực tế này. Như chúng ta đã thấy trước đó, các công ty điện thoại thường cung cấp dịch vụ DSL không đối xứng, mặc dù họ không có lý do kỹ thuật nào để làm như vậy. Ngoài việc nâng cấp bộ khuếch đại, nhà khai thác cũng phải nâng cấp đầu ra, từ một bộ khuếch đại câm thành một hệ thống máy tính kỹ thuật số thông minh với giao diện sợi băng thông rộng thành một ISP. Đầu ra được nâng cấp này đôi khi được gọi là CMTS (Cable Modem Termination System-Hệ thống chấm dứt modem cáp ). CMTS và đầu ra đề cập đến cùng một thành phần.

# 2.7.3 TÀI LIỆU

Các công ty cáp vận hành mạng bao gồm công nghệ lớp vật lý HFC cho kết nối dặm cuối cùng, cũng như kết nối dặm cuối cùng bằng cáp quang và không dây.Phần HFC của các mạng đó được triển khai rộng rãi trên khắp Hoa Kỳ, Canada, Châu Âu và các thị trường khác và sử dụng các tiêu chuẩn DOCSIS (Data Over Cable Service Interface Specification) của CableLabs.

DOCSIS phiên bản 1.0 được phát hành vào năm 1997. DOCSIS 1.0 và 1.1 có giới hạn làm việc là 38 Mbps xuôi dòng và 9 Mbps ngược dòng DOCSIS 2.0 vào năm 2001 dẫn đến tăng gấp ba băng thông ngược dòng.Sau đó, DOCSIS 3.0 (2006) giới thiệu hỗ trợ cho IPv6 và cho phép liên kết kênh cho truyền thông xuôi dòng và ngược dòng, tăng đáng kể dung lượng tiềm năng cho mỗi nhà phục vụ đến hàng trăm megabit mỗi giây.DOCSIS 3.1 (2013), giới thiệu Orthogonal Frequency Division Multiplexing (OFDM), băng thông kênh rộng hơn và hiệu quả cao hơn, cho phép hơn 1 Gbps dung lượng xuôi dòng trên mỗi nhà.Thêm vào DOCSIS 3.1 đã được thêm thông qua các bản cập nhật cho tiêu chuẩn DOCSIS 3.1, bao gồm hoạt động Full Duplex (2017), sẽ cho phép dung lượng ngược dòng và xuôi dòng đối xứng multigigabit, cũng như DOCSIS Low Latency (2018) và các tính năng khác để giảm độ trễ.

Ở lớp đồng trục sợi lai (HFC ), mạng rất năng động, với các nhà khai thác mạng cáp thực hiện tách nút sợi thường xuyên, đẩy sợi đến gần nhà hơn và giảm số lượng nhà được phục vụ bởi mỗi nút, do đó làm cho nhiều công suất có sẵn cho mỗi nhà được phục vụ.Trong một số trường hợp, dặm cuối cùng của HFC được thay thế bằng sợi cho nhà, và nhiều xây dựng mới cũng là sợi cho nhà.

Các thuê bao Internet cáp cần một modem cáp DOCSIS để làm giao diện giữa mạng gia đình và mạng ISP. Mỗi modem cáp gửi dữ liệu trên một kênh ngược và một kênh xuôi. Mỗi kênh được phân bổ bằng FDM. DOCSIS 3.0 sử dụng nhiều kênh. Phương án thông thường là lấy mỗi kênh xuôi 6 hoặc 8 MHz và điều chỉnh nó bằng QAM-64 hoặc, nếu chất lượng cáp đặc biệt tốt, QAM-256; kênh 6 MHz và QAM-64 cho

Giao diện mạng từ modem đến nhà rất đơn giản: thường là kết nối Ethernet. Ngày nay, nhiều người dùng Internet tại nhà kết nối modem cáp với điểm truy cập WiFi để thiết lập mạng không dây tại nhà. Trong một số trường hợp, nhà cung cấp dịch vụ Internet của người dùng (ISP) cung cấp một thiết bị phần cứng duy nhất kết hợp modem cáp và điểm truy cập không dây. Giao diện giữa modem cáp và phần còn lại của mạng ISP phức tạp hơn, vì nó liên quan đến việc phối hợp chia sẻ tài nguyên giữa nhiều thuê bao cáp có thể được kết nối với cùng một đầu vào. Về mặt kỹ thuật, chia sẻ tài nguyên này diễn ra ở lớp liên kết, không phải lớp vật lý, mặc dù chúng ta sẽ đề cập đến nó trong chương này vì mục đích liên tục.

# 2.7.4 Chia sẻ tài nguyên trong mạng DOCSIS: Các nút và các nút thông tin nhỏ

Có một điểm khác biệt cơ bản giữa hệ thống HFC của Fig. 2-45 (a) và hệ thống điện thoại của Fig. 2-45 (b ). Trong một khu dân cư, nhiều nhà dùng chung một sợi cáp, trong khi ở hệ thống điện thoại, mỗi nhà có một vòng lặp riêng. Khi các sợi cáp này được dùng để truyền hình, việc chia sẻ là điều tự nhiên. Tất cả các chương trình được truyền trên cáp và không quan trọng là có 10 hay 10.000 người xem. Tuy nhiên, khi cùng một sợi cáp được dùng để truy cập Internet, sẽ rất quan trọng nếu có 10 hay 10.000 người dùng. Nếu một người dùng quyết định tải một tập tin rất lớn hoặc truyền tải một bộ phim 8K, băng thông đó sẽ không có sẵn cho những người dùng khác. Càng nhiều người dùng chia sẻ một sợi cáp sẽ càng tạo ra sự cạnh tranh về băng thông của sợi cáp. Hệ thống điện thoại không có đặc tính đặc biệt này: tải một tập tin lớn qua đường truyền ADSL không làm giảm băng thông của người hàng xóm. Mặt khác, băng thông của cáp đồng trục cao hơn nhiều so với băng thông của các cặp xoắn. Về bản chất, băng thông mà một thuê bao nhận được tại một thời điểm phụ thuộc khá nhiều vào việc sử dụng của những thuê bao tình cờ dùng chung một sợi cáp, như chúng ta sẽ mô tả chi tiết dưới đây.

Các ISP dùng cáp đã giải quyết vấn đề này bằng cách chia nhỏ các cáp dài và nối trực tiếp vào nút sợi. Băng thông từ đầu đến nút sợi rất lớn, miễn là không có quá nhiều thuê bao trên mỗi đoạn cáp, lưu lượng truy cập có thể kiểm soát. Kích thước nút điển hình cách đây 10-15 năm là 500-2000 nhà, mặc dù số nhà trên mỗi nút tiếp tục giảm khi các đường viền tiếp tục được xây dựng để tăng tốc độ cho thuê bao. Sự gia tăng số thuê bao Internet cáp trong thập kỷ qua, cùng với nhu cầu lưu lượng truy cập từ thuê bao tăng lên, đã tạo ra nhu cầu ngày càng chia nhỏ các cáp này và thêm nhiều nút sợi hơn. Đến năm 2019, kích thước nút điển hình là khoảng 300-500 nhà, mặc dù ở một số khu vực, ISP đang xây dựng kiến trúc N+0 HFC (hay còn gọi là "Fiber Deep"), có thể giảm con số này xuống còn 70, loại bỏ việc phải ghép nối bộ khuếch đại tín hiệu và chạy cáp trực tiếp từ đầu mạng đến các nút ở đoạn cuối của cáp đồng trục.

Khi một bộ điều giải cáp được cắm vào và bật nguồn, nó quét các kênh hạ lưu tìm một gói tin đặc biệt mà đầu ra định kỳ gửi đi, cung cấp các tham số hệ thống cho các bộ điều giải vừa trực tuyến. Khi nhận gói tin này, bộ điều giải mới thông báo sự hiện diện của nó trên một trong các kênh thượng nguồn. Đầu ra phản hồi bằng cách gán cho bộ điều giải một kênh thượng nguồn và một kênh hạ nguồn. Những gán này có thể được thay đổi sau này nếu đầu ra thấy cần thiết để cân bằng tải.

Có nhiều nhiễu RF hơn theo hướng ngược dòng vì hệ thống ban đầu không được thiết kế cho dữ liệu và nhiễu từ nhiều thuê bao được phễu đến đầu ra, vì vậy modem truyền bằng cách tiếp cận thận trọng hơn. Điều này dao động từ QPSK đến QAM-128, trong đó một số ký hiệu được sử dụng để bảo vệ lỗi với điều chế mã hóa lưới mắt cáo. Với ít bit hơn trên mỗi ký hiệu ở ngược dòng, sự bất đối xứng giữa tốc độ ngược dòng và xuôi dòng nhiều hơn nhiều so với đề xuất của Fig. 2-46

Modem DOCSIS ngày nay yêu cầu thời gian để truyền, rồi CMTS cấp một hay nhiều lần để bộ điều giải có thể truyền, tùy vào tính sẵn có; người dùng đồng thời đều tranh giành quyền truy cập ngược dòng và xuôi dòng. Mạng dùng TDM để chia sẻ băng thông ngược dòng cho nhiều thuê bao. Thời gian được chia thành các minislot; mỗi thuê bao gửi một minislot khác nhau. Phần đầu thông báo định kỳ một vòng minislot mới bắt đầu, nhưng không nghe đồng thời thông báo bắt đầu của mỗi minislot ở tất cả các modem, do thời gian truyền tín hiệu xuống cáp. Bằng cách biết nó cách phần đầu bao xa, mỗi modem có thể tính xem minislot đầu tiên thực sự bắt đầu bao lâu rồi.

Điều quan trọng là bộ điều giải cần biết khoảng cách đến đầu vào để có thời gian đúng. Đầu tiên bộ điều giải xác định khoảng cách của nó đến đầu vào bằng cách gửi nó một gói tin đặc biệt, và xem nó cần bao lâu để nhận đáp ứng. Quá trình này được gọi là khoảng cách. Mỗi gói tin ngược dòng phải vừa một hay nhiều minislot liên tiếp tại đầu vào khi nó được nhận. Chiều dài minislot phụ thuộc vào mạng. Một trọng tải điển hình là 8 byte.

Trong khi khởi tạo, phần đầu gán mỗi bộ điều giải cho một bộ điều giải nhỏ để dùng để yêu cầu băng thông ngược dòng. Khi máy tính muốn gửi gói tin, nó truyền gói tin cho bộ điều giải, bộ điều giải này yêu cầu số lượng bộ điều giải nhỏ cần thiết cho nó. Nếu yêu cầu được chấp nhận, phần đầu đặt một sự xác nhận trên kênh ngược dòng, cho bộ điều giải biết bộ điều giải đã dành riêng các bộ điều giải nhỏ nào cho gói tin của nó. Gói tin sau đó được gửi, bắt đầu từ bộ điều giải nhỏ đã gán cho nó. Có thể yêu cầu gói tin thêm bằng trường trong phần đầu.

Theo lệ thường, nhiều bộ điều giải sẽ được gán cùng một minislot, dẫn đến sự tranh cãi (nhiều bộ điều giải cố gởi dữ liệu ngược dòng cùng lúc ). CDMA có thể cho phép nhiều thuê bao chia sẻ cùng một minislot, mặc dù nó giảm tỷ lệ mỗi thuê bao. Một cách khác là không dùng CDMA, trong trường hợp này có thể không có sự chấp nhận yêu cầu vì sự va chạm. Trong trường hợp này, khi va chạm xảy ra, bộ điều giải chỉ đợi một thời gian ngẫu nhiên rồi thử lại. Sau mỗi lần thất bại liên tiếp, thời gian ngẫu nhiên được nhân đôi. (Đối với bạn đọc không thể dùng CDMA để gửi dữ liệu ngược dòng ). Do not translate the keyword between brackets (e. g. ServerName, ServerAdmin, etc. )

thuật toán này chỉ được đặt vào vị trí ALOHA với sự lùi lại theo hàm mũ nhị phân. Ethernet không thể được dùng trên cáp vì các trạm không thể cảm nhận được môi trường. Chúng ta sẽ quay lại vấn đề này trong Chương 4.).

Các kênh hạ nguồn được quản lý khác với kênh thượng nguồn. Đối với người mới bắt đầu, chỉ có một người gửi (đầu cuối) nên không có tranh chấp và không cần minislots. Đối với người khác, lưu lượng truy cập hạ nguồn thường lớn hơn nhiều so với thượng nguồn, nên kích thước gói cố định là 204 byte được sử dụng. Một phần trong đó là mã sửa lỗi Reed-Solomon và một số chi phí khác, để lại một tải trọng người dùng là 184 byte. Những con số này được chọn để tương thích với truyền hình kỹ thuật

![](images/21d4848cbcaf8ba5fa93a25307630fbcd940f38145a174bb943818ce7e96c58e.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
ISP -->|Fiber| Đầu cuối
Đầu cuối -->|cáp trục|Dưới kênh (DownstreamChannel) ["Kênh dưới dòng không có tranh chấp: 27 Mbps sử dụng QAM-64 và tải trọng 184 byte"]
Đầu cuối -->|Packet| UpstreamChannel ["Kênh Upstream với mâu thuẫn: 9 Mbps sử dụng QPSK và 8 byte minislots"]
Đầu cuối --> Modem
```
</details>

Hình 2-47. Chi tiết điển hình của các kênh thượng nguồn và hạ nguồn ở Bắc Mỹ.

# 2.8 VỆ TINH TRUYỀN THÔNG

Vào những năm 1950 và đầu những năm 1960, người ta đã cố gắng thiết lập các hệ thống thông tin liên lạc bằng cách bật tín hiệu từ các khinh khí cầu thời tiết bằng kim loại. Thật không may, các tín hiệu nhận được quá yếu để có thể sử dụng thực tế. Sau đó, Hải quân Mỹ đã phát hiện ra một loại khinh khí cầu thời tiết vĩnh cửu trên bầu trời-mặt trăng-và xây dựng một hệ thống hoạt động để liên lạc từ tàu đến bờ bằng cách bật tín hiệu từ nó.

Những tiến bộ hơn nữa trong lĩnh vực truyền thông thiên thể phải chờ cho đến khi vệ tinh truyền thông đầu tiên được phóng lên. Sự khác biệt chính giữa một vệ tinh nhân tạo và một vệ tinh thực là vệ tinh nhân tạo có thể khuếch đại tín hiệu trước khi gửi chúng trở lại, biến một sự tò mò kỳ lạ thành một hệ thống truyền thông mạnh mẽ.

Các vệ tinh truyền thông có một số tính chất thú vị khiến chúng hấp dẫn cho nhiều ứng dụng. Ở dạng đơn giản nhất, một vệ tinh truyền thông có thể được coi là một bộ lặp vi sóng lớn trên bầu trời. Nó chứa một số bộ tiếp sóng, mỗi bộ lắng nghe một phần của quang phổ, khuếch đại

Các tín hiệu phát ra từ ống dẫn có thể rộng, bao phủ một phần đáng kể bề mặt trái đất, hoặc hẹp, chỉ có diện tích vài trăm km.

Theo định luật Kepler, chu kỳ quỹ đạo của một vệ tinh thay đổi theo bán kính quỹ đạo với

/$3/2$
/
Các vệ tinh có quỹ đạo thấp sẽ đi ra khỏi tầm nhìn khá nhanh (do chuyển động của vệ tinh), vì vậy cần có nhiều vệ tinh để có tầm nhìn liên tục và các ăng-ten mặt đất phải theo dõi chúng. Ở độ cao khoảng 100 m, các vệ tinh có quỹ đạo thấp sẽ đi ra khỏi tầm nhìn khá nhanh.

/$35,800\mathrm{km}$
/
Ở độ cao 1000 mét, khoảng thời gian đó là 24 giờ.

/$384,000\mathrm{km}$
/
Khoảng thời gian khoảng 1 tháng, bất cứ ai quan sát mặt trăng thường xuyên đều có thể làm chứng.

Chu kỳ của một vệ tinh rất quan trọng, nhưng nó không phải là vấn đề duy nhất trong việc xác định vị trí đặt nó. Một vấn đề khác là sự hiện diện của vành đai Van Allen, các lớp hạt tích điện cao bị từ trường của trái đất giữ lại. Bất kỳ vệ tinh nào bay trong chúng sẽ bị phá hủy khá nhanh bởi các hạt. Những yếu tố này dẫn đến ba khu vực mà các vệ tinh có thể được đặt an toàn. Những khu vực này và một số tính chất của chúng được minh họa trong Hình 2-48. Dưới đây, chúng tôi sẽ mô tả ngắn

# 2.8.1 Vệ tinh địa tĩnh

Năm 1945, nhà văn khoa học viễn tưởng Arthur C. Clarke tính toán rằng một vệ tinh ở độ cao 35.800 km trên quỹ đạo xích đạo tròn sẽ dường như bất động trên bầu trời, vì vậy nó sẽ không cần phải được theo dõi (Clarke, 1945 ). Ông tiếp tục mô tả một hệ thống thông tin hoàn chỉnh sử dụng các vệ tinh địa tĩnh (người lái ), bao gồm quỹ đạo, tấm pin mặt trời, tần số vô tuyến và quy trình phóng. Thật không may, ông kết luận rằng các vệ tinh là không thực

Việc phát minh ra bóng bán dẫn đã thay đổi tất cả, và vệ tinh truyền thông nhân tạo đầu tiên, Telstar, được phóng vào tháng 7 năm 1962. Kể từ đó, các vệ tinh truyền thông đã trở thành ngành kinh doanh trị giá hàng tỷ đô la và là khía cạnh duy nhất của không gian ngoài vũ trụ có lợi nhuận cao. Những vệ tinh bay cao này thường được gọi là vệ tinh quỹ đạo Trái đất GEO.

Với công nghệ hiện tại, nó là không khôn ngoan về mặt công nghệ để có các vệ tinh địa tĩnh cách xa hơn 2 độ trong 360 độ xích đạo mặt phẳng, để

![](images/854bb0ac93eeef08d11ed91e4074dbaec50799e3968c431e6805120c936b9563.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Cao độ (km) | Kiểu | Thời gian chờ (ms) | Số giây cần thiết |
|---|---|---|---|
| 35.000 | ĐỊA LÝ | 270 | 3 |
| 15.000 | Upper Van Allen belt | 35-85 | 10 |
| 10.000 | MEO | 35-85 | 10 |
| 5.000 | Thắt lưng Van Allen thấp hơn | 1-7 | 50 |
Biểu đồ hiển thị một thanh duy nhất cho mỗi độ cao. Chú giải chỉ ra các giá trị 'Sats cần thiết ': GEO = 3, Vành đai Van Allen trên, MEO = 10, Vành đai Van Allen dưới, GEO = 1-7. Dữ liệu được trình bày theo định dạng bảng.
</details>

Hình 2-48. Các vệ tinh liên lạc và một số tính chất của chúng, bao gồm độ cao trên trái đất, thời gian trễ vòng và số lượng vệ tinh cần thiết cho việc phủ sóng toàn cầu.

Với khoảng cách 2 độ, chỉ có thể có 360/2 = 180 vệ tinh trên bầu trời cùng một lúc. Tuy nhiên, mỗi transponder có thể sử dụng nhiều tần số và phân cực để tăng băng thông có sẵn.

Để ngăn chặn sự hỗn loạn trên bầu trời, việc phân bổ khe quỹ đạo được ITU thực hiện. Quá trình này mang tính chính trị cao, với các quốc gia gần như không tồn tại ở thời kỳ đồ đá yêu cầu các khe quỹ đạo "của họ " (với mục đích cho người trả giá cao nhất thuê chúng).

Các vệ tinh hiện đại có thể khá lớn, nặng hơn 5000 kg và tiêu thụ vài kilowatt điện năng do các tấm pin mặt trời tạo ra. Ảnh hưởng của trọng lực mặt trời, mặt trăng và hành tinh có xu hướng di chuyển chúng ra khỏi các vị trí và hướng quỹ đạo được chỉ định, một hiệu ứng được chống lại bởi động cơ tên lửa trên tàu. Hoạt động tinh chỉnh này được gọi là giữ trạm. Tuy nhiên, khi nhiên liệu cho động cơ đã cạn kiệt (thường là sau khoảng 10 năm), vệ tinh trôi dạt và rơi bất lực, vì vậy nó phải được tắt đi. Cuối cùng, quỹ đạo phân rã và vệ tinh quay trở lại bầu khí quyển và cháy hoặc (rất hiếm khi) rơi xuống đất.

Khe quỹ đạo không phải là vấn đề duy nhất gây tranh cãi. Tần số cũng là một vấn đề, bởi vì truyền tải liên kết xuống gây cản trở cho những người dùng vi sóng hiện có. Do đó, ITU đã phân bổ một số dải tần số nhất định cho người dùng vệ tinh. Những dải tần số chính được liệt kê trong Hình 2-49. Dải C là dải đầu tiên được cung cấp cho lưu lượng vệ tinh thương mại. Hai dải tần số được chỉ định trong đó, dải thấp hơn dành cho lưu lượng vệ tinh thương mại.

Để cho phép lưu lượng đi cả hai chiều cùng một lúc, cần có hai kênh. Những kênh này đã quá đông đúc vì chúng cũng được các hãng hàng không thông thường sử dụng cho các liên kết vi sóng mặt đất. Băng L và S đã được thêm vào theo thỏa thuận quốc tế vào năm 2000. Tuy nhiên, chúng hẹp và cũng đông đúc.

<table><tr><td>Band</td><td>Downlink</td><td>Uplink</td><td>Bandwidth</td><td>Problems</td></tr><tr><td>L</td><td>1.5 GHz</td><td>1.6 GHz</td><td>15 MHz</td><td>Low bandwidth; crowded</td></tr><tr><td>S</td><td>1.9 GHz</td><td>2.2 GHz</td><td>70 MHz</td><td>Low bandwidth; crowded</td></tr><tr><td>C</td><td>4.0 GHz</td><td>6.0 GHz</td><td>500 MHz</td><td>Terrestrial interference</td></tr><tr><td>Ku</td><td>11 GHz</td><td>14 GHz</td><td>500 MHz</td><td>Rain</td></tr><tr><td>Ka</td><td>20 GHz</td><td>30 GHz</td><td>3500 MHz</td><td>Rain, equipment cost</td></tr></table>

Hình 2-49. Các băng tần vệ tinh chính

Băng thông cao nhất tiếp theo dành cho các nhà mạng viễn thông thương mại là băng thông Ku (K dưới ). Băng thông này chưa bị tắc nghẽn, và ở tần số cao hơn, vệ tinh có thể cách nhau gần 1 độ; tốc độ truyền trong băng thông này có thể đạt hơn 500 Mbps. Tuy nhiên, một vấn đề khác tồn tại: mưa. Nước hấp thụ những sóng vi ba ngắn này tốt. May mắn thay, những cơn bão lớn thường được định vị, nên sử dụng nhiều trạm mặt đất riêng biệt thay vì chỉ một trạm, nhưng với giá của ăng-ten phụ, cáp phụ, và thiết bị điện tử phụ để chuyển đổi giữa các trạm. Băng thông cũng được phân bổ trong băng thông Ka (K trên) dành cho lưu lượng vệ tinh thương mại, nhưng thiết bị cần thiết để sử dụng nó rất đắt đỏ. Ngoài những băng thông thương mại này, nhiều băng thông của chính phủ và quân đội cũng tồn tại.

Một vệ tinh hiện đại có khoảng 40 bộ thu tín hiệu, thường là với băng thông 36MHz. Thông thường, mỗi bộ thu tín hiệu hoạt động như một ống cong, nhưng các vệ tinh gần đây có một số khả năng xử lý trên tàu, cho phép hoạt động phức tạp hơn. Trong các vệ tinh sớm nhất, việc phân chia các bộ thu tín hiệu thành các kênh là tĩnh: băng thông chỉ đơn giản được chia thành các dải tần số cố định. Ngày nay, mỗi chùm tia thu tín hiệu được chia thành các khe thời gian, với nhiều người dùng khác nhau lần lượt

Các vệ tinh địa tĩnh đầu tiên có một chùm tia không gian duy nhất chiếu sáng khoảng 1/3 bề mặt trái đất, được gọi là dấu chân của nó. Với sự giảm đáng kể về giá, kích thước và nhu cầu năng lượng của vi điện tử, một chiến lược phát sóng phức tạp hơn nhiều đã trở nên khả thi. Mỗi vệ tinh được trang bị nhiều ăng-ten và nhiều bộ thu phát. Mỗi chùm tia xuống có thể tập trung vào một khu vực địa lý nhỏ, vì vậy nhiều lần truyền lên và xuống có thể xảy ra đồng thời. Thông thường, những cái gọi là chùm điểm này có hình elip, và có thể nhỏ tới vài trăm km đường kính. Một vệ tinh truyền thông của Hoa Kỳ thường có một chùm tia rộng cho 48 bang tiếp giáp, cộng với các chùm điểm cho Alaska và Hawaii.

Một phát triển quan trọng trong thế giới truyền thông vệ tinh là các máy vi tính giá rẻ, đôi khi được gọi là VSAT (Very Small Aperture Terminals) ( Abbramson, 2000 ). Những thiết bị đầu cuối nhỏ bé này có ăng ten 1m hoặc nhỏ hơn (so với 10 m cho ăng ten GEO tiêu chuẩn) và có thể cung cấp khoảng 1 watt năng lượng. Kết nối lên thường tốt lên đến 1 Mbps, nhưng kết nối xuống thường lên đến vài megabit/giây. Truyền hình vệ tinh truyền hình trực tiếp sử dụng công

Trong nhiều hệ thống VSAT, các máy vi tính không có đủ điện để giao tiếp trực tiếp với nhau (tất nhiên là qua vệ tinh ). Thay vào đó, cần có một trạm mặt đất đặc biệt, trung tâm, với ăng ten lớn, khuếch đại cao để chuyển tiếp lưu lượng giữa các VSAT, như hình 2-50. Trong chế độ hoạt động này, người gửi hoặc người nhận có ăng ten lớn và bộ khuếch đại mạnh. Sự đánh đổi là độ trễ dài hơn để đổi lấy các trạm người dùng cuối rẻ hơn.

![](images/300f60cc4a63702daaf99db2e82eb3e4d2f2565b50ce60dfe6fd6b6d6d0fca08.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Truyền thông
vệ tinh
1
2
3
4
Hub
VSAT
</details>

Hình 2-50. VSAT sử dụng hub.

VSAT có tiềm năng lớn ở các vùng nông thôn, đặc biệt là ở các nước đang phát triển. Phần lớn thế giới không có điện thoại cố định hoặc tháp di động. Việc nối dây điện thoại đến hàng ngàn ngôi làng nhỏ vượt xa ngân sách của các chính phủ các nước đang phát triển. Lắp tháp di động dễ dàng hơn, nhưng tháp di động cần kết nối có dây với mạng điện thoại quốc gia. Tuy nhiên, lắp đặt chảo VSAT 1 mét chạy bằng pin mặt trời thường khả thi. VSAT cung cấp công nghệ có thể kết nối toàn thế giới.

Các vệ tinh truyền thông có một số tính chất khác biệt hoàn toàn với các liên kết điểm-điểm trên mặt đất. Để bắt đầu, mặc dù tín hiệu đến và đi từ vệ tinh di chuyển với tốc độ ánh sáng (gần 300.000 km/giây), khoảng cách khứ hồi dài mang lại một độ trễ đáng kể cho các vệ tinh GEO. Tùy thuộc vào khoảng cách giữa người dùng và trạm mặt đất và độ cao của vệ tinh trên đường chân trời, độ trễ đầu-cuối là từ 250 đến 300 msec. Một giá

Để so sánh, các liên kết vi sóng mặt đất có độ trễ lan truyền khoảng

/$3 \mu sec/km$
/
, và cáp đồng trục hoặc liên kết sợi quang có độ trễ xấp xỉ

/$5 \mu sec/km$
/
. Cái sau chậm hơn cái trước vì tín hiệu điện từ truyền trong không khí nhanh hơn trong vật liệu rắn.

Một đặc tính quan trọng khác của vệ tinh là chúng vốn là phương tiện phát sóng. Để gửi một tin nhắn đến hàng ngàn trạm trong phạm vi của một bộ phát sóng thì không tốn kém hơn so với việc gửi đến một trạm. Đối với một số ứng dụng, đặc tính này rất hữu ích. Ví dụ, người ta có thể tưởng tượng một vệ tinh phát các trang web phổ biến vào bộ nhớ đệm của một số lượng lớn máy tính trải rộng trên một khu vực rộng lớn. Ngay cả khi việc phát sóng có thể được mô phỏng bằng các đường điểm-điểm, việc phát sóng vệ tinh có thể rẻ hơn nhiều. Mặt khác, từ góc độ bảo mật, vệ tinh là một thảm họa hoàn toàn: mọi người đều có thể nghe thấy mọi thứ. Mã hóa là điều cần thiết cho tính bảo mật.

Các vệ tinh cũng có đặc tính là chi phí truyền tin nhắn độc lập với khoảng cách đi qua. Một cuộc gọi qua đại dương không tốn kém hơn một cuộc gọi qua đường phố. Các vệ tinh cũng có tỷ lệ lỗi tuyệt vời và có thể được triển khai gần như ngay lập tức, một sự cân nhắc lớn cho ứng phó thiên tai và liên lạc quân sự.

# 2.8.2 Vệ tinh quỹ đạo Trái đất trung bình

Ở độ cao thấp hơn nhiều, giữa hai vành đai Van Allen, chúng ta thấy các vệ tinh MEO (quỹ đạo trung bình của Trái đất ). Nhìn từ Trái đất, những vệ tinh này trôi chậm theo kinh độ, mất khoảng 6 giờ để đi vòng quanh Trái đất. Theo đó, chúng phải được theo dõi khi di chuyển trên bầu trời. Vì chúng thấp hơn GEO, chúng có một vùng bao phủ nhỏ hơn trên mặt đất và cần ít máy phát hơn để tiếp cận chúng. Hiện tại, chúng được sử dụng cho các hệ thống định vị hơn là viễn thông, vì vậy chúng tôi sẽ không xem xét chúng thêm ở đây. Chòm sao của khoảng 30 vệ tinh GPS (Hệ thống Định vị Toàn cầu) quay quanh quỹ đạo ở khoảng 20.200 km là ví dụ về các vệ tinh MEO.

# 2.8.3 Vệ tinh quỹ đạo Trái đất thấp

Di chuyển xuống độ cao, chúng ta đến với các vệ tinh LEO (quỹ đạo Trái đất thấp ). Do chuyển động nhanh, cần một số lượng lớn các vệ tinh này để xây dựng một hệ thống hoàn chỉnh. Mặt khác, vì các vệ tinh này ở rất gần Trái đất, nên mặt đất cần một số lượng lớn các vệ tinh LEO.

Các trạm không cần nhiều năng lượng, và độ trễ khứ hồi ít hơn nhiều: khi triển khai, độ trễ khứ hồi là từ 40 đến 150 mili giây. Chi phí phóng cũng rẻ hơn đáng kể. Trong phần này, chúng ta sẽ kiểm tra hai ví dụ về chòm sao vệ tinh được sử dụng cho dịch vụ thoại: Iridium và Globalstar.

Trong 30 năm đầu tiên của kỷ nguyên vệ tinh, các vệ tinh quỹ đạo thấp hiếm khi được sử dụng vì chúng bay vào và bay ra quá nhanh. Năm 1990, Motorola đã mở ra một bước đột phá mới bằng cách nộp đơn xin phép FCC để phóng 77 vệ tinh quỹ đạo thấp cho dự án Iridi (nguyên tố 77 là iridi ). Kế hoạch sau đó được sửa đổi để chỉ sử dụng 66 vệ tinh, vì vậy dự án nên được đổi tên thành Dysprosi (nguyên tố 66 ), nhưng điều đó nghe có vẻ quá giống một căn bệnh. Ý tưởng là ngay khi một vệ tinh bị bay ra khỏi tầm nhìn, một vệ tinh khác sẽ thay thế nó. Đề xuất này đã gây ra cơn sốt điên cuồng trong giới truyền thông. Đột nhiên, mọi người đều muốn phóng một chuỗi các vệ tinh quỹ đạo thấp.

Sau bảy năm hợp tác và tài trợ, dịch vụ truyền thông bắt đầu được cung cấp vào tháng 11 năm 1998. Không may là nhu cầu thương mại đối với điện thoại vệ tinh lớn và nặng không đáng kể vì mạng điện thoại di động đã phát triển ngoạn mục từ năm 1990. Kết quả là Iridium không sinh lời và bị buộc phải phá sản vào tháng 8 năm 1999, một trong những công ty phát triển ngoạn mục nhất trong lịch sử. Các vệ tinh và các tài sản khác (trị giá 100 triệu đô-la) được sử dụng để cung cấp dịch vụ truyền thông.

/$5 billion) were later purchased by an investor for \$
/
25 triệu đô la trong một gara ngoài trái đất.

Dịch vụ Iridi được khởi động lại vào tháng 3 năm 2001 và đã phát triển kể từ đó. Nó cung cấp dịch vụ thoại, dữ liệu, nhắn tin, fax và định vị ở khắp mọi nơi trên đất liền, trên không và trên biển, thông qua các thiết bị cầm tay giao tiếp trực tiếp với các vệ tinh Iridi. Khách hàng bao gồm các ngành hàng hải, hàng không và thăm dò dầu khí, cũng như những người đi du lịch ở các khu vực trên thế giới thiếu cơ sở hạ tầng viễn thông (ví dụ: sa mạc, núi, Nam Cực

Các vệ tinh Iridi được định vị ở độ cao 670 km, theo quỹ đạo cực tròn. Chúng được sắp xếp theo vòng cổ bắc-nam, với một vệ tinh cách 32 độ vĩ độ, như trong Hình 2-51. Mỗi vệ tinh có tối đa 48 ô (ván điểm) và dung lượng 3840 kênh, một số được sử dụng để phân trang và định vị, trong khi những vệ tinh khác được sử dụng cho dữ liệu và giọng nói.

Với sáu vòng đeo vệ tinh, toàn bộ trái đất được bao phủ, như hình 2-51 đã đề xuất. Một đặc tính thú vị của Iridi là sự liên lạc giữa các khách hàng ở xa diễn ra trong không gian, như hình 2-52 (a ). Ở đây chúng ta thấy một người gọi ở Bắc Cực liên lạc trực tiếp với một vệ tinh trên đầu. Mỗi vệ tinh có bốn vệ tinh lân cận có thể liên lạc, hai trong cùng một vòng cổ (hiển thị) và hai trong vòng đeo kề (không hiển thị ). Các vệ tinh chuyển tiếp cuộc

Một thiết kế thay thế cho Iridi là Globalstar.Nó dựa trên 48 vệ tinh LEO nhưng sử dụng một sơ đồ chuyển đổi khác với sơ đồ được sử dụng bởi Iridi.Trong khi rơle Iridi gọi từ vệ tinh này sang vệ tinh khác, đòi hỏi phải chuyển đổi phức tạp

![](images/503bfd938d72b6ee1018389b6e3e93c62f294e269ef333756723d8bd914b922b.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Mỗi vệ tinh có
bốn người hàng xóm
</details>

Hình 2-51. Các vệ tinh Iridi tạo thành sáu vòng tròn quanh trái đất.

![](images/30ca8fcb59f3f123855dd70b02e592e4f9e779af0832c88d00114e9c6cd8c2bf.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Vệ tinh chuyển mạch trong không gian"] --> B["Vệ tinh ống cong"]
B --> C["Chuyển mạch trên mặt đất"]
C --> D["Vệ tinh có các vệ tinh quay quanh"]
D --> E["Thế giới với Trái đất"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu B điền:#ccf,đột quỵ:#333
kiểu C điền:#cfc,đột quỵ:#333
kiểu D điền:#fcc,đột quỵ:#333
```
</details>

Hình 2-52. (a) Chuyển tiếp trong không gian. (b) Chuyển tiếp trên mặt đất.

Trong khi đó, các thiết bị của vệ tinh, Globalstar sử dụng thiết kế ống cong truyền thống. Cuộc gọi bắt nguồn từ Bắc Cực trong Hình 2-52 (b) được gửi trở lại trái đất và được thu nhận bởi một trạm mặt đất lớn tại Xưởng của ông già Noel. Sau đó, cuộc gọi được chuyển qua mạng lưới mặt đất đến trạm mặt đất gần nhất và được truyền đi bằng kết nối ống cong như trong hình. Ưu điểm của phương pháp này là nó tạo ra nhiều sự phức tạp trên mặt đất, nơi dễ quản lý hơn nhiều. Ngoài ra, việc sử dụng các ăng-ten trạm mặt đất lớn có thể phát ra tín hiệu mạnh và nhận tín hiệu yếu có nghĩa là có thể sử dụng điện thoại công suất thấp hơn. Xét cho cùng, điện thoại chỉ tiêu thụ một vài miliwatt điện năng, do đó tín hiệu quay trở lại trạm mặt đất khá yếu, ngay cả sau khi được khuếch đại bởi vệ tinh.

Các vệ tinh tiếp tục được phóng với tốc độ khoảng 20 vệ tinh mỗi năm, bao gồm các vệ tinh lớn hơn bao giờ hết, hiện nặng hơn 5000 kg. Nhưng cũng có những vệ tinh rất nhỏ cho các tổ chức có ngân sách cao hơn. Để làm cho nghiên cứu không gian dễ tiếp cận hơn, các nhà nghiên cứu học thuật từ Đại học Bách khoa California và Stanford đã cùng nhau xác định một tiêu chuẩn cho các vệ tinh thu nhỏ và một bệ phóng liên quan sẽ giảm đáng kể chi phí phóng (Nugent et al., 2008).

/$10 \, cm \times 10 \, cm \times 10 \, cm$
/
Nó là một cái ống có thể chứa tới ba khối lập phương và dùng lò xo để phóng chúng vào quỹ đạo. Khoảng 20 khối lập phương đã được phóng cho đến nay, với nhiều khối khác đang hoạt động. Hầu hết chúng liên lạc với các trạm mặt đất trên băng tần UHF và VHF.

Một triển khai khác của vệ tinh LEO là một mạng lưới mạng lưới mạng lưới Internet dựa trên vệ tinh, triển khai của OneWeb ban đầu sẽ liên quan đến một chòm sao vài trăm vệ tinh. Nếu thành công, dự án hứa hẹn sẽ mang lại truy cập Internet tốc độ cao đến những nơi có thể không có nó. Các vệ tinh sẽ hoạt động trong băng Ku và sẽ sử dụng một kỹ thuật gọi là "progressive pitch", theo đó các vệ tinh được quay nhẹ để tránh nhiễu với các vệ tinh địa tĩnh đang truyền trong cùng băng tần.

# 2.9 SO SÁNH CÁC MẠNG TRUY CẬP KHÁC NHAU

Bây giờ hãy so sánh các tính chất của các loại mạng truy cập khác nhau mà chúng tôi đã khảo sát.

# 2.9.1 Mạng truy cập mặt đất: Cáp, cáp quang và ADSL

Cáp, FTTH và ADSL giống nhau hơn nhiều so với khác biệt. Chúng cung cấp dịch vụ tương đương, và khi cạnh tranh gay gắt, có lẽ giá cả cũng tương đương. Tất cả các công nghệ truy cập mạng, bao gồm cáp, ADSL và Fiber to the Home, đều sử dụng sợi trục; chúng khác nhau ở công nghệ truy cập dặm cuối cùng ở các lớp vật lý và liên kết. Các nhà cung cấp sợi và ADSL có xu hướng cung cấp băng thông ổn định hơn cho mỗi thuê bao vì mỗi người dùng đều có dung lượng riêng

Khi một mạng truy cập ADSL hoặc FTTH có được nhiều người dùng hơn, số lượng ngày càng tăng của họ ít ảnh hưởng đến người dùng hiện tại, vì mỗi người dùng có một kết nối chuyên dụng đến nhà.Mặt khác, các thuê bao truyền hình cáp chia sẻ dung lượng của một nút duy nhất; kết quả là, khi một hoặc nhiều người dùng trên một nút tăng mức sử dụng, những người dùng khác có thể gặp phải tắc nghẽn.Do đó, các nhà cung cấp truyền hình cáp hiện nay

DOCSIS 3.0 hiện đại hơn yêu cầu modem cáp có khả năng liên kết ít nhất bốn kênh, để đạt được khoảng 170 Mbps xuôi dòng và 120 Mbps ngược dòng (với khoảng 10% thông lượng đó dành riêng cho tín hiệu chi phí).

Cuối cùng, tốc độ tối đa mà một thuê bao truyền hình cáp có thể đạt được bị giới hạn bởi dung lượng của cáp đồng trục, và lượng phổ sử dụng trong cáp sẽ lớn hơn nhiều. Với cáp, khi càng nhiều thuê bao đăng ký dịch vụ Internet, hiệu suất của những người dùng khác trong cùng nút sẽ bị ảnh hưởng. Đáp lại, các ISP sẽ tách các cáp bận, kết nối trực tiếp từng cáp với một nút mạng (thường được gọi là tách nút. Như đã thảo luận trước đó, số lượng nhà trên mỗi nút tiếp tục giảm dần khi các ISP tiếp tục xây dựng cáp gần với rìa mạng hơn.

Cáp, cáp quang và ADSL có sẵn ở các khu vực khác nhau, và hiệu suất của các mạng này khác nhau tùy theo bản thân công nghệ và cách triển khai của từng công nghệ. Hầu hết người dùng tại nhà ở các nước phát triển có thể có một đường dây điện thoại nếu họ muốn, nhưng không phải tất cả người dùng đều có đủ gần văn phòng để có được ADSL. Một số người bị mắc kẹt với đường dây quay số 56kbps, đặc biệt là ở các vùng nông thôn. Trên thực tế, ngay cả ở Mỹ, có những khu vực rộng lớn mà đường truyền T1 1,544 Mbps là một sự xa xỉ không thể đạt được. Ở châu Âu, với mật độ dân số cao hơn, Internet cáp quang 500 Mbps phổ biến ở các thành phố lớn. Một số thậm chí còn có dịch vụ 1-Gbps sẵn có.

Ngoài ra, không phải ai cũng có cáp. Nếu bạn có cáp và công ty cung cấp dịch vụ truy cập Internet, bạn có thể có được nó; khoảng cách đến điểm kết nối hoặc đầu cuối của cáp không phải là vấn đề. Tuy nhiên, sự sẵn có của cáp và cáp ở một số khu vực, đặc biệt là khu vực đông dân cư, vẫn là một mối quan tâm. Cuối cùng, truy cập Internet tốc độ cao ngày nay vẫn phụ thuộc vào việc triển khai cáp đến các hộ gia đình. Trong trường hợp mạng cáp, việc chia tách các điểm kết nối đòi hỏi phải triển khai cáp xa hơn vào khu vực lân cận, thay vì dựa vào cơ sở hạ tầng cáp đồng trục hiện có. Ngay cả trong trường hợp ADSL, tốc độ giảm đáng kể cách văn phòng trung tâm vài km, vì vậy ngay cả ADSL cũng cần một số loại cáp ở rìa (ví dụ FTTN) để cung cấp tốc độ cao cho các khu vực đông dân cư. Tất cả những điều này đều là những đề xuất đắt tiền.

Trong lịch sử, cơ sở hạ tầng điện thoại (và mạng DSL) nói chung đáng tin cậy hơn cáp, mặc dù dữ liệu từ dự án MBA của FCC cho thấy khoảng cách đã thu hẹp, với hầu hết dịch vụ cáp và DSL đạt được ít nhất "hai con số chín" độ tin cậy (nghĩa là 99% thời gian hoạt động, hoặc hàng chục giờ chết một năm). mạng không dây vệ tinh và khu vực đô thị hoạt động ít đáng tin cậy hơn. Để so sánh, mạng điện thoại thông thường đạt được "năm con số chín

Là một môi trường điểm-điểm, ADSL vốn đã an toàn hơn cáp. Bất kỳ người dùng cáp có thể dễ dàng đọc tất cả các gói tin đi xuống cáp, không có vấn đề cho ai họ dự định. Vì lý do này, bất kỳ nhà cung cấp cáp tử tế sẽ mã hóa tất cả các gói tin

Tuy nhiên, để người hàng xóm của bạn nhận được tin nhắn mã hóa của bạn vẫn còn ít an toàn hơn là để anh ta không nhận được bất cứ điều gì cả.

# 2.9.2 Vệ tinh so với mạng mặt đất

Một so sánh giữa mạng truyền thông vệ tinh và mạng truyền thông mặt đất sẽ có ích. Cách đây một thời gian, có vẻ như các vệ tinh truyền thông có thể là tương lai của truyền thông. Xét cho cùng, hệ thống điện thoại đã thay đổi rất ít trong 100 năm trước và không có dấu hiệu thay đổi nào trong 100 năm tới. Sự thay đổi băng giá này một phần là do môi trường pháp lý, trong đó các công ty điện thoại được kỳ vọng sẽ cung cấp dịch vụ thoại tốt với giá hợp lý (mà họ đã làm được) và đổi lại họ sẽ có lợi nhuận đảm bảo từ khoản đầu tư của mình. Đối với những người có dữ liệu để truyền tải, modem 1200-bps đã có sẵn. Đó là tất cả những gì có được.

Sự ra đời của cạnh tranh trong ngành viễn thông vào năm 1984 tại Mỹ và sau đó là châu Âu đã thay đổi hoàn toàn tình hình. Các công ty điện thoại bắt đầu thay thế mạng đường dài bằng cáp quang và giới thiệu các dịch vụ băng thông rộng như ADSL. Họ cũng ngừng việc tính giá cao giả tạo cho người dùng đường dài để trợ cấp cho dịch vụ nội hạt. Đột nhiên, cáp quang mặt đất trở thành đối thủ cạnh tranh.

Tuy nhiên, các vệ tinh truyền thông có một số thị trường ngách mà cáp không thể xử lý được. Thứ nhất, khi việc triển khai nhanh chóng là rất quan trọng, các vệ tinh dễ dàng giành chiến thắng. Phản ứng nhanh rất hữu ích cho các hệ thống thông tin quân sự trong thời chiến và phản ứng với thiên tai trong thời bình. Ví dụ, sau trận động đất Sumatra năm 2004 và sóng thần, các vệ tinh truyền thông có thể khôi phục liên lạc cho các đội phản ứng đầu tiên trong vòng 24 giờ. Phản ứng nhanh có thể thực hiện được vì có một thị trường phát triển, trong đó các đối thủ lớn, như Intelsat với hơn 50 vệ tinh, có thể thuê dung lượng ở bất cứ nơi nào cần thiết. Đối với khách hàng sử dụng mạng vệ tinh hiện tại, một vệ tinh VSAT chạy bằng năng lượng mặt trời có thể được thiết lập dễ dàng và nhanh chóng để cung cấp liên kết megabit/giây.

Một thị trường ngách thứ hai là cho truyền thông ở những nơi mà cơ sở hạ tầng mặt đất kém phát triển. Ngày nay, nhiều người muốn liên lạc ở bất cứ nơi nào họ đến. Mạng điện thoại di động bao gồm những địa điểm có mật độ dân số tốt, nhưng không làm được một công việc đầy đủ ở những nơi khác (ví dụ, trên biển hoặc trong sa mạc).

Một thị trường thứ ba là khi phát sóng là cần thiết. Một thông điệp được gửi bởi vệ tinh có thể được nhận bởi hàng ngàn đài mặt đất cùng một lúc. Vệ tinh được sử dụng để phân phối nhiều chương trình truyền hình mạng cho các đài địa phương vì lý do này. Hiện nay có một thị trường lớn cho việc phát sóng trực tiếp TV và radio kỹ thuật số qua vệ tinh.

Một tổ chức có thể truyền tải một dòng giá cổ phiếu, trái phiếu hay hàng hóa tới hàng ngàn đại lý, nhưng một hệ thống vệ tinh sẽ rẻ hơn nhiều so với mô phỏng phát sóng trên mặt đất.

Hoa Kỳ có một số nhà cung cấp Internet dựa trên vệ tinh cạnh tranh, bao gồm Hughes (thường được bán trên thị trường là DISH, trước đây là EchoStar) và Viasat, vận hành các vệ tinh chủ yếu ở địa tĩnh hoặc MEO, với một số nhà cung cấp chuyển sang LEO.Vào năm 2016, dự án Đo lường Băng thông rộng Mỹ của FCC báo cáo rằng các nhà cung cấp dựa trên vệ tinh này nằm trong số ít các Nhà cung cấp Dịch vụ Internet đang thấy hiệu suất giảm theo thời gian, có thể là do tăng thuê bao và băng thông hạn chế.Báo cáo cho thấy các nhà cung cấp này không thể cung cấp tốc độ hơn 10 Mbps.

Tuy nhiên, trong những năm gần đây, truy cập Internet qua vệ tinh ngày càng được quan tâm, đặc biệt là ở các thị trường ngách như truy cập Internet trên máy bay. Một số truy cập Internet trên máy bay liên quan đến giao tiếp trực tiếp với các tháp băng thông rộng di động, nhưng đối với các chuyến bay trên đại dương, phương pháp này không hiệu quả. Một phương pháp khác giúp đối phó với băng thông hạn chế trên máy bay liên quan đến truyền dữ liệu đến một tập hợp các vệ tinh trong quỹ đạo địa tĩnh. Các công ty khác bao gồm OneWeb, như đã thảo luận ở trên, và Boeing đang xây dựng một đường xương sống Internet dựa trên vệ tinh sử dụng các vệ tinh LEO. Các thị trường vẫn sẽ thích hợp, vì thông lượng sẽ khoảng 50 Mbps, thấp hơn nhiều so với Internet trên mặt đất.

Tóm lại, có vẻ như truyền thông chủ đạo trong tương lai sẽ là cáp quang mặt đất kết hợp với mạng di động, nhưng với một số mục đích chuyên biệt, vệ tinh sẽ tốt hơn. Tuy nhiên, có một lưu ý: về mặt kinh tế. Mặc dù cáp quang cung cấp nhiều băng thông hơn, nhưng truyền thông mặt đất và vệ tinh có thể cạnh tranh mạnh mẽ về giá cả trên một số thị trường. Nếu công nghệ tiên tiến cắt giảm triệt để chi phí triển khai vệ tinh (ví dụ, một số tàu vũ trụ trong tương lai có thể ném hàng chục vệ tinh trong một lần phóng) hoặc các vệ tinh quỹ đạo thấp bắt kịp thị trường, không chắc cáp quang sẽ chiếm lĩnh được tất cả thị trường.

# 2.10 CHÍNH SÁCH TẠI LỚP VẬT LÝ

Các khía cạnh khác nhau của lớp vật lý liên quan đến các quyết định điều tiết và chính sách, cuối cùng ảnh hưởng đến cách các công nghệ này được sử dụng và phát triển. Chúng ta sẽ thảo luận ngắn gọn về hoạt động chính sách đang diễn ra trong cả mạng mặt đất (ví dụ: mạng điện thoại và cáp) và mạng không dây.

# 2.10.1 Phân bổ phổ

Thách thức lớn nhất liên quan đến phổ điện từ là thực hiện phân bổ phổ một cách hiệu quả và công bằng. Nếu nhiều bên có thể truyền dữ liệu trong cùng một phần của phổ trong cùng một khu vực địa lý, thì có một thách thức lớn hơn.

Để ngăn chặn tình trạng hỗn loạn, có những thỏa thuận quốc gia và quốc tế về việc ai được sử dụng tần số nào. Bởi vì ai cũng muốn có tỷ lệ dữ liệu cao hơn, ai cũng muốn có nhiều tần số hơn. Chính phủ các quốc gia phân bổ tần số cho đài phát thanh, truyền hình và điện thoại di động AM và FM, cũng như cho các công ty điện thoại, cảnh sát, hàng hải, hàng hải, quân sự, chính phủ và nhiều đối tượng sử dụng cạnh tranh khác. Trên toàn thế giới, một cơ quan của ITU-R (WRC) cố gắng phối hợp phân bổ này để các thiết bị hoạt động ở nhiều quốc gia có thể được sản xuất. Tuy nhiên, các quốc gia không bị ràng buộc bởi các khuyến nghị của ITU-R và FCC, cơ quan phân bổ cho Hoa Kỳ, đôi khi từ chối các khuyến nghị của ITU-R (thường là vì họ yêu cầu một số nhóm có thế lực chính trị từ bỏ một số phần của tần số).

Ngay cả khi một phần của dải tần đã được phân bổ cho một mục đích sử dụng cụ thể, chẳng hạn như điện thoại di động, vẫn có thêm vấn đề công ty nào được phép sử dụng tần số nào. Ba thuật toán đã được sử dụng rộng rãi trong quá khứ. Thuật toán cũ nhất, thường được gọi là cuộc thi sắc đẹp, yêu cầu mỗi nhà mạng giải thích tại sao đề xuất của họ lại phục vụ lợi ích công cộng tốt nhất. Sau đó các quan chức chính phủ quyết định họ thích câu chuyện nào nhất. Có một tài sản của chính phủ trị giá hàng tỷ đô-la trao cho công ty yêu thích của mình thường dẫn đến hối lộ, tham nhũng, gia đình trị, và tệ hơn nữa. Hơn nữa, ngay cả một quan chức chính phủ trung thực một cách cẩn trọng, người nghĩ rằng một công ty nước ngoài có thể làm tốt hơn bất kỳ công ty quốc gia nào, cũng sẽ phải giải thích rất nhiều.

Quan sát này đã dẫn đến giải pháp thứ hai: tổ chức một cuộc xổ số giữa các công ty quan tâm. Vấn đề của xổ số là các công ty không quan tâm đến việc sử dụng phổ vé số có thể tham gia vào cuộc chơi. Giả sử, một nhà hàng hamburger hoặc chuỗi cửa hàng giày thắng, công ty có thể bán lại phổ vé số cho người vận chuyển với lợi nhuận khổng lồ và không có rủi ro.

Phát đi những quả táo rơi vào tình trạng báo động nhưng các công ty ngẫu nhiên khác đã bị chỉ trích nặng nề bởi nhiều người, dẫn đến cách tiếp cận thứ ba: đấu giá tần số cho người trả giá cao nhất. Khi chính phủ Anh đấu giá tần số cần thiết cho các hệ thống di động 3G vào năm 2000, họ dự kiến sẽ đạt được khoảng \

/$4 billion. It actually received about \$
/
40 tỷ vì các hãng vận tải bị cuốn vào cơn điên cuồng, sợ hãi đến chết vì mất tàu di động. Sự kiện này đã chuyển đổi các bit tham lam của các chính phủ khác và truyền cảm hứng cho họ tổ chức đấu giá riêng. Nó đã thành công, nhưng nó cũng để lại một số hãng vận tải nợ quá nhiều đến nỗi họ gần phá sản. Ngay cả trong trường hợp tốt nhất, sẽ mất nhiều năm để thu hồi các khoản phí cấp phép này.

Một cách tiếp cận hoàn toàn khác để phân bổ tần số là không phân bổ tần số. Thay vào đó, để mọi người tự do truyền phát, nhưng điều chỉnh công suất sử dụng sao cho các trạm có phạm vi ngắn đến mức chúng không can thiệp vào nhau. Theo đó, hầu hết các chính phủ đã để một số băng tần, được gọi là băng tần ISM (Công nghiệp, Khoa học, Y tế) cho việc sử dụng không có giấy phép. Các bộ mở cửa nhà để xe, điện thoại không dây, đồ chơi điều khiển bằng radio, chuột không dây và nhiều thiết bị gia dụng không dây khác đều sử dụng băng tần ISM. Để giảm thiểu sự can thiệp giữa các trạm, các nhà cung cấp dịch vụ không dây có thể sử dụng băng tần ISM.

FCC yêu cầu tất cả các thiết bị trong dải ISM giới hạn công suất phát (ví dụ, đến 1 watt) và sử dụng các kỹ thuật để truyền tín hiệu của chúng trên một dải tần số.Các thiết bị cũng có thể cần phải cẩn thận để tránh can thiệp vào các thiết lập radar.

Vị trí của các băng tần này thay đổi một chút giữa các quốc gia. Ví dụ, ở Hoa Kỳ, các băng tần mà các thiết bị mạng sử dụng trong thực tế mà không cần giấy phép FCC được hiển thị trong Hình 2-53. Băng tần 900 MHz được sử dụng cho các phiên bản đầu tiên của 802.11, nhưng nó rất đông. Băng tần 2,4 GHz có sẵn ở hầu hết các quốc gia và được sử dụng rộng rãi cho 802.11b/g và Bluetooth, mặc dù nó có thể bị nhiễu từ lò vi sóng và thiết bị radar. Phần 5 GHz của phổ bao gồm băng tần U-NII (Unlicensed National Information Infrastructure ). Băng tần 5 GHz tương đối chưa phát triển, nhưng vì chúng có nhiều băng thông nhất và được sử dụng bởi các thông số kỹ thuật WiFi như 802.11ac, chúng cũng trở nên phổ biến và đông đúc.

![](images/0746ba29e5cbf20a19fa551c6e8af59c7af3651b66fd4a817909d77254807aa9.jpg)

<chi tiết>
<tóm tắt>thanh</tóm tắt>

| Băng Loại | Tần số (MHz) | Chiều rộng băng (MHz) |
|-------------|-----------------|-------------------|
| Ban nhạc ISM | 26 | 100 |
| Ban nhạc ISM | 83,5 | 255 |
| Ban nhạc U-NII | 5,25 | 100 |
| Ban nhạc U-NII | 5,35 | 100 |
| Ban nhạc U-NII | 5,47 | 100 |
| Ban nhạc U-NII | 5.725 | 100 |
| Ban nhạc U-NII | 5.825 | 100 |
</details>

Hình 2-53. Băng tần ISM và U-NII được sử dụng ở Hoa Kỳ bởi các thiết bị không dây.

Các dải tần không giấy phép đã thành công vang dội trong nhiều thập kỷ qua. Khả năng sử dụng phổ tự do đã mở ra một bước tiến lớn trong mạng LAN và PAN không dây, bằng chứng là việc triển khai rộng rãi các công nghệ 802.11 và Bluetooth. Thậm chí một số ISP cũng đang tham gia vào cuộc chơi với các công nghệ như LTE-U, bao gồm việc triển khai mạng di động LTE trong dải tần không giấy phép. Công nghệ này có thể cho phép thiết bị di động hoạt động trong dải tần không giấy phép này, ngoài các phần của dải tần được phân bổ rõ ràng cho các mạng di động. LTE-U có thể cho phép các ISP đường truyền cố định đang triển khai các điểm truy cập WiFi tại hàng trăm triệu hộ gia đình biến mạng lưới các điểm truy cập thành mạng lưới các trạm cơ sở di động. Tất nhiên, việc cho phép điện thoại di động sử dụng dải tần không giấy phép đi kèm với một loạt các phức tạp. Ví dụ, các thiết bị hoạt động trong dải tần không giấy phép phải tôn trọng các thiết bị khác đang sử dụng cùng dải tần và phải có trách nhiệm với các thiết bị khác.

cố gắng không can thiệp vào cái gọi là thiết bị " nằm ". LTE-U cũng có thể phải đối mặt với những thách thức về độ tin cậy và hiệu suất của riêng mình vì nó phải lùi lại để tương tác một cách độc đáo với các thiết bị khác sử dụng phổ không được cấp phép, từ các thiết bị WiFi khác đến màn hình em bé.

Trong 10 năm qua, nhiều bước phát triển trong chính sách tiếp tục cho phép công nghệ không dây đổi mới hơn. Một trong những bước phát triển ở Mỹ là khả năng phân bổ phổ không giấy phép trong tương lai. Năm 2009, FCC quyết định cho phép sử dụng không gian trắng khoảng 700 MHz. Không gian trắng là dải tần số đã được phân bổ nhưng không được sử dụng tại địa phương. Việc chuyển đổi từ truyền hình tương tự sang truyền hình kỹ thuật số ở Mỹ năm 2010 đã giải phóng không gian trắng khoảng 700 MHz. Một thách thức là để sử dụng không gian trắng, các thiết bị không giấy phép phải có khả năng phát hiện các máy phát được cấp phép gần đó, bao gồm cả micro không dây, những thiết bị đầu tiên có quyền sử dụng băng tần. FCC cũng mở rộng dải tần 57 GHz sang 64 GHz để hoạt động không giấy phép vào năm 2001. Dải tần này là một phần rất lớn của phổ, nhiều hơn tất cả các dải ISM cộng lại, do đó nó có thể hỗ trợ các mạng tốc độ cao cần thiết để truyền TV độ nét cao qua không khí trong phòng khách. Ở tần số 60 GHz, sóng vô tuyến bị oxy hấp thụ, có nghĩa là tín hiệu không truyền đi xa, nên rất phù hợp với các mạng tầm ngắn. Tần số cao (60 GHz nằm trong dải tần cực cao hay " milimet ", chỉ dưới bức xạ hồng ngoại) là thách thức ban đầu đối với các nhà sản xuất thiết bị, nhưng hiện tại các sản phẩm đã có mặt trên thị trường.

Tại Hoa Kỳ, các băng tần khác cũng được chuyển đổi mục đích và đấu giá cho các nhà mạng, bao gồm 2,5 và 2,9 GHz, băng tần C (trước đây được sử dụng cho truyền thông vệ tinh) trong dải tần 3,7-4,2 GHz, cũng như các băng tần khác, bao gồm 3,5, 6, 24, 28, 37 và 49 GHz. FCC cũng đang xem xét việc sử dụng một số băng tần rất cao cho truyền thông tầm ngắn, chẳng hạn như dải tần 95 GHz. Cuối năm 2018, FCC đã phát động đấu giá 5G đầu tiên, với nhiều cuộc đấu giá được lên kế hoạch cho những năm tới. Các cuộc đấu giá này sẽ mở ra một lượng đáng kể băng tần cho băng thông di động, cho phép băng thông cao hơn cần thiết cho các ứng dụng video phát trực tuyến và Internet vạn vật. Phổ 24 và 28 GHz có khoảng 3.000 giấy phép được bán. FCC cũng giảm giá cho các doanh nghiệp nhỏ và các nhà cung cấp nông thôn. Đấu giá cho các băng tần 37, 39 và 49 GHz cũng được lên kế hoạch. Ở các quốc gia khác, một số băng tần này có thể hoạt động như băng tần không có giấy phép. Ví dụ, ngành công nghiệp ô tô ở Đức đã vận động thành công để cho phép các doanh nghiệp tư nhân sử dụng băng tần 3,5 GHz; các nước châu Âu khác có thể sẽ làm theo.

# 2.10.2 Mạng di động

Thật thú vị khi các quyết định chính trị và marketing nhỏ bé có thể có tác động to lớn đến việc triển khai mạng di động ở Hoa Kỳ và Châu Âu. Hệ thống di động đầu tiên được A T&T phát minh ở Mỹ và sau đó được uỷ quyền cho

Kết quả là, toàn bộ nước Mỹ có một hệ thống (tương tự) duy nhất và một điện thoại di động mua ở California cũng hoạt động ở New York.Ngược lại, khi điện thoại di động đến châu Âu, mọi quốc gia đều nghĩ ra hệ thống riêng của mình, dẫn đến thất bại.

Châu Âu đã rút ra bài học từ sai lầm của mình và khi kỹ thuật số xuất hiện, các thiết bị PTT do chính phủ điều hành đã tập hợp lại và được tiêu chuẩn hóa trên một hệ thống duy nhất (GSM ), vì thế bất kỳ chiếc điện thoại di động nào ở châu Âu cũng có thể hoạt động ở bất kỳ đâu ở châu Âu. Vào thời điểm đó, Mỹ đã quyết định rằng chính phủ không nên tiêu chuẩn hóa, vì vậy họ đã để kỹ thuật số lại với thị trường. Quyết định này dẫn đến việc các nhà sản xuất thiết bị khác nhau sản xuất ra các loại điện thoại di động khác nhau. Kết quả là, ở Mỹ, hai hệ thống điện thoại di động kỹ thuật số chính-và hoàn toàn không tương thích-đã được triển khai, cũng như các hệ thống nhỏ khác.

Mặc dù Mỹ dẫn đầu, nhưng việc sở hữu và sử dụng điện thoại di động ở châu Âu hiện nay lớn hơn nhiều so với Mỹ. Một phần lý do là do có một hệ thống duy nhất hoạt động ở bất cứ đâu ở châu Âu và với bất cứ nhà cung cấp nào, nhưng còn nhiều lý do khác nữa. Điểm khác biệt thứ hai giữa Mỹ và châu Âu là vấn đề số điện thoại khiêm tốn. Ở Mỹ, điện thoại di động lẫn với điện thoại thường (cố định ). Do đó, không có cách nào để người gọi xem liệu (212) 234-5678 là điện thoại cố định (giá rẻ hoặc miễn phí) hay điện thoại di động (cuộc gọi đắt tiền).

Vấn đề thứ ba có ảnh hưởng lớn đến việc nhận nuôi là việc sử dụng rộng rãi điện thoại di động trả trước ở châu Âu (ở một số khu vực lên tới 75% ), có thể mua ở nhiều cửa hàng, thậm chí trên mạng. Những thẻ này được nạp sẵn số dư, ví dụ 20 hoặc 50 euro và có thể sạc lại (sử dụng mã PIN bí mật) khi số dư giảm xuống 0. Kết quả là, trên thực tế, mọi thiếu niên và trẻ nhỏ ở châu Âu đều có điện thoại di động (thường là trả trước) để bố mẹ có thể định vị chúng mà không phải lo lắng về việc đứa trẻ phải trả hóa đơn khổng lồ. Nếu điện thoại chỉ thỉnh thoảng được sử dụng, việc sử dụng về cơ bản là miễn phí vì không có phí hàng tháng hoặc phí cho các cuộc gọi đến.

Việc đấu giá các dải phổ 5G đáng thèm muốn, cùng với nhiều tiến bộ công nghệ đã được thảo luận trong chương này, sẵn sàng làm rung chuyển cạnh tranh mạng di động trong vài năm tới. Chúng ta đang chứng kiến sự gia tăng của các MVNO (Mobile Virtual Network Operators-Trường điều hành mạng ảo di động) là các nhà mạng không dây không sở hữu cơ sở hạ tầng mạng mà họ cung cấp dịch vụ cho khách hàng. Khi kích thước tế bào tiếp tục thu hẹp với tần số cao hơn và phần cứng cho các tế bào nhỏ tiếp tục được hàng hóa hóa

Các MVNO vận hành các thành phần riêng của họ trong một kiến trúc LTE hoặc sử dụng cơ sở hạ tầng thuộc sở hữu của nhà mạng bên dưới. Các MVNO vận hành mạng lõi của riêng họ đôi khi được gọi là MVNO " đầy đủ ".Các công ty bao gồm Qualcomm và Intel đang cùng nhau thiết kế các thiết bị tham khảo cho phần cứng điện thoại di động nhỏ có thể dẫn đến sự tách biệt hoàn toàn của các cạnh mạng, đặc biệt là khi kết hợp với việc sử dụng phổ không được cấp phép.Công nghiệp cũng đang bắt đầu chuyển hướng tới cơ sở hạ tầng với các eNodeB " hộp trắng " kết nối với văn phòng trung tâm có dịch vụ EPC ảo; dự án M-CORD của Tổ chức Mạng Mở đã triển khai một kiến trúc như vậy.

# 2.10.3 Mạng điện thoại

Trong nhiều thập kỷ trước năm 1984, Hệ thống Bell cung cấp dịch vụ cả trong nước và đường dài trên khắp nước Mỹ. Vào những năm 1970, chính phủ liên bang Mỹ tin rằng đây là sự độc quyền bất hợp pháp và đã kiện để phá vỡ nó. Chính phủ đã thắng kiện và vào ngày 1 tháng 1 năm 1984, A T&T được chia thành A T&T Long Lines, 23 BOCs (Công ty điều hành Bell) và một vài công ty khác. 23 BOCs được chia thành bảy BOC khu vực (RBOCs) để có thể hoạt động kinh tế. Toàn bộ bản chất của viễn thông ở Mỹ đã bị thay đổi chỉ sau một đêm theo lệnh của tòa án (không phải theo đạo luật của Quốc hội).

Các thông số kỹ thuật chính xác của việc thoái vốn được mô tả trong cái gọi là MFJ (Modification of Final Judgment-Điều chỉnh phán đoán cuối cùng ), một nghịch lý nếu có. Sự kiện này dẫn đến cạnh tranh gia tăng, dịch vụ tốt hơn và tỷ lệ đường dài thấp hơn cho người tiêu dùng và doanh nghiệp. Tuy nhiên, giá dịch vụ địa phương tăng lên khi trợ cấp chéo từ các cuộc gọi đường dài bị loại bỏ và dịch vụ địa phương phải tự hỗ trợ. Nhiều quốc gia khác hiện đã đưa ra cạnh tranh theo hướng tương tự.

Điều liên quan trực tiếp đến nghiên cứu của chúng tôi là khung cạnh tranh hoàn toàn mới đã tạo ra một đặc điểm kỹ thuật quan trọng được thêm vào kiến trúc mạng điện thoại. Để làm rõ ai có thể làm gì, nước Mỹ được chia thành 164 LATA (Local Access and Transport Areas-vùng tiếp cận và vận chuyển địa phương ). Một LATA có diện tích bằng diện tích được bao phủ bởi một mã vùng. Trong mỗi LATA, có một LEC (Local Exchange Carrier-nhà cung cấp dịch vụ trao đổi địa phương) độc quyền về dịch vụ điện thoại truyền thống trong khu vực của mình. Các LEC quan trọng nhất là BOC, mặc dù một số LATA có một hoặc nhiều hơn trong số 1500 công ty điện thoại độc lập hoạt động như LEC.

Tính năng mới là tất cả lưu lượng liên kết LATA đều được xử lý bởi một công ty khác, IXC (IntereXchange Carrier ). Ban đầu, A T&T Long Lines là IXC duy nhất, nhưng giờ đây, có những đối thủ cạnh tranh mạnh mẽ như Verizon và Sprint trong lĩnh vực IXC. Một trong những mối quan tâm khi chia tay là đảm bảo tất cả các IXC sẽ được đối xử bình đẳng về chất lượng dòng, thuế quan và số chữ số mà khách hàng phải quay số để sử dụng. Cách xử lý được minh

với một số văn phòng cuối.LATAs 2 và 3 cũng có một hệ thống phân cấp nhỏ với các văn phòng song song (văn phòng thu phí nội bộ LATA).

![](images/1840fa077d24356ec50d22fb65653d2a24733882f4d80f468c9b97940f5e96be.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
subgraph_LATA_1["Tới vòng lặp cục bộ"]
A1["1"] --> B1["2"]
A2["1"] --> B2["2"]
A3["1"] --> B3["2"]
A4["1"] --> B4["2"]
A5["1"] --> B5["2"]
A6["1"] --> B6["2"]
A7["1"] --> B7["2"]
A8["1"] --> B8["2"]
A9["1"] --> B9["2"]
A10["1"] --> B10["2"]
A11["1"] --> B11["2"]
A12["1"] --> B12["2"]
A13["1"] --> B13["2"]
A14["1"] --> B14["2"]
A15["1"] --> B15["2"]
A16["1"] --> B16["2"]
A17["1"] --> B17["2"]
A18["1"] --> B18["2"]
A19["1"] --> B19["2"]
A20["1"] --> B20["2"]
A21["1"] --> B21["2"]
A22["1"] --> B22["2"]
A23["1"] --> B23["2"]
A24["1"] --> B24["2"]
A25["1"] --> B25["2"]
A26["1"] --> B26["2"]
A27["1"] --> B27["2"]
A28["1"] --> B28["2"]
A29["1"] --> B29["2"]
A30["1"] --> B30["2"]
A31["1"] --> B31["2"]
A32["1"] --> B32["2"]
A33["1"] --> B33["2"]
A34["1"] --> B34["2"]
A35["1"] --> B35["2"]
A36["1"] --> B36["2"]
A37["1"] --> B37["2"]
A38["1"] --> B38["2"]
A39["1"] --> B39["2"]
A40["1"] --> B40["2"]
A41["1"] --> B41["2"]
A42["1"] --> B42["2"]
A43["1"] --> B43["2"]
A44["1"] --> B44["2"]
A45["1"] --> B45["2"]
A46["1"] --> B46["2"]
A47["1"] --> B47["2"]
A48["1"] --> B48["2"]
A49["1"] --> B49["2"]
A50["1"] --> B50["2"]
A51["1"] --> B51["2"]
A52["1"] --> B52["2"]
A53["1"] --> B53["2"]
A54["1"] --> B54["2"]
A55["1"] --> B55["2"]
A56["1"] --> B56["2"]
A57["1"] --> B57["2"]
A58["1"] --> B58["2"]
A59["1"] --> B59["2"]
A60["1"] --> B60["2"]
A61["1"] --> B61["2"]
A62["1"] --> B62["2"]
A63["1"] --> B63["2"]
A64["1"] --> B64["2"]
A65["1"] --> B65["2"]
A66["1"] --> B66["2"]
A67["1"] --> B67["2"]
A68["1"] --> B68["2"]
A69["1"] --> B69["2"]
A70["1"] --> B70["2"]
A71["1"] --> B71["2"]
A72["1"] --> B72["2"]
A73["1"] --> B73["2"]
A74["1"] --> B74["2"]
A75["1"] --> B75["2"]
A76["1"] --> B76["2"]
A77["1"] --> B77["2"]
A78["1"] --> B78["2"]
A79["1"] --> B79["2"]
A80["Cuối văn phòng"]
kết thúc
subgraph_LATA_3["Văn phòng song song"]
C
D
E
F
G
H
Tôi
J
K
L
M
N
O
P
Q
R
S
T
Bạn
V
W
X
Y
Z
AA
AB
AC
AD
AE
AF
AG
À
AI
AJ
AK
AL
AM
AN
AO
AP
Q
AR
NHƯ
TẠI
AU
AV
AW
AX
AZ
BA
BB
TCN
BD
ĐƯỢC
BF
BG
BH
BI
BJ
BK
BL
BM
BN
BỘ
BP
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
BPB
kết thúc
```
</details>

Hình 2-54. Mối quan hệ giữa LATA, LEC và IXC. Tất cả các vòng tròn đều là các văn phòng chuyển mạch LEC. Mỗi hình lục giác thuộc về IXC có số nằm trong đó.

Bất kỳ IXC nào muốn xử lý cuộc gọi bắt nguồn từ LATA có thể xây dựng một phòng chuyển mạch gọi là POP (điểm hiện diện) ở đó. LEC cần kết nối mỗi IXC đến mọi phòng cuối, trực tiếp như trong LATA 1 và 3, hoặc gián tiếp như trong LATA 2. Hơn nữa, điều kiện kết nối, cả kỹ thuật và tài chính, phải giống nhau cho mọi IXC. Yêu cầu này cho phép một thuê bao trong LATA 1 chọn IXC nào để gọi thuê bao trong LATA 3.

Là một phần của MFJ, IXC bị cấm cung cấp dịch vụ điện thoại nội hạt và LEC bị cấm cung cấp dịch vụ điện thoại liên LATA, mặc dù cả hai đều được tự do tham gia vào bất kỳ ngành nghề nào khác, chẳng hạn như kinh doanh nhà hàng gà rán. Năm 1984, đó là một tuyên bố khá rõ ràng. Thật không may, công nghệ đã làm cho luật này trở nên lỗi thời. Cả truyền hình cáp và điện thoại di động đều không được thỏa thuận bảo vệ. Khi truyền hình cáp chuyển từ một chiều sang hai chiều và điện thoại di động bùng nổ, cả LEC và IXC đều bắt đầu mua lại hoặc sáp nhập với các nhà khai thác cáp và di động.

Đến năm 1995, Quốc hội nhận thấy rằng việc cố gắng duy trì sự khác biệt giữa các loại hình công ty không còn khả thi nữa và soạn thảo một dự luật để bảo vệ khả năng tiếp cận cho cạnh tranh nhưng cho phép các công ty truyền hình cáp, công ty điện thoại địa phương, nhà mạng đường dài và nhà khai thác di động tham gia vào hoạt động kinh doanh của nhau. Ý tưởng là bất kỳ công ty nào sau đó cũng có thể cung cấp cho khách hàng một gói tích hợp duy nhất chứa truyền hình cáp, điện thoại, dịch vụ thông tin và các dịch vụ khác.

Dự luật này được ban hành thành luật vào tháng 2 năm 1996 như một sự thay đổi lớn về quy định viễn thông. Kết quả là, một số BOC đã trở thành IXC và một số công ty khác, chẳng hạn như các nhà khai thác truyền hình cáp, bắt đầu cung cấp dịch vụ điện thoại địa phương cạnh tranh với LEC.

Một đặc tính thú vị của luật năm 1996 là yêu cầu các LEC phải thực hiện tính di động của số địa phương. Điều này có nghĩa là khách hàng có thể thay đổi các công ty điện thoại địa phương mà không cần phải có số điện thoại mới. Tính di động của số điện thoại di động (và giữa đường dây cố định và di động) được áp dụng vào năm 2003. Những điều khoản này đã loại bỏ rào cản lớn đối với nhiều người, khiến họ có xu hướng chuyển đổi LEC. Kết quả là, viễn thông Mỹ trở nên cạnh tranh hơn rất nhiều, và các quốc gia khác cũng làm theo. Thường thì các quốc gia khác sẽ chờ xem thử nghiệm này sẽ diễn ra như thế nào ở Mỹ. Nếu nó hoạt động tốt, họ sẽ làm như vậy; nếu nó không hiệu quả, họ sẽ thử cách khác.

Trong những năm gần đây, chính sách viễn thông tương đối yên tĩnh đối với các công ty điện thoại, với hầu hết hành động và hoạt động chuyển sang các nhà cung cấp dịch vụ Internet. Tuy nhiên, hai phát triển gần đây liên quan đến hoạt động chính sách xung quanh sự bất an của giao thức truyền tín hiệu SS7 (Signaling System 7), giao thức cho phép các mạng di động nói chuyện với nhau. Giao thức này không an toàn, và Quốc hội đã yêu cầu FCC hành động để giải quyết một số bất an này. Một phát triển thú vị khác liên quan đến Đạo luật Viễn thông năm 1996 là cách phân loại tin nhắn văn bản; không giống như lưu lượng thoại qua mạng điện thoại, được phân loại là dịch vụ truyền thông (như gọi điện thoại), tin nhắn SMS ("tin nhắn văn bản ") được phân loại là dịch vụ thông tin (giống như tin nhắn nhanh hoặc các dịch vụ truyền thông Internet khác), điều này buộc chúng phải tuân theo các quy định rất khác nhau liên quan đến mọi thứ, từ cách lập hóa đơn cho đến các quy tắc bảo mật chi phối tin nhắn.

# 2.11 TÓM TẮT

Lớp vật lý là nền tảng của tất cả các mạng lưới. Tự nhiên đặt ra hai giới hạn cơ bản cho tất cả các kênh, và chúng quyết định băng thông của chúng. Những giới hạn này là giới hạn Nyquist, liên quan đến các kênh không tiếng ồn, và giới hạn Shannon, liên quan đến các kênh ồn ào.

Phương tiện truyền dẫn có thể được dẫn hướng hoặc không dẫn hướng. Phương tiện dẫn hướng chính là cáp xoắn, cáp đồng trục và cáp quang. Phương tiện không dẫn hướng bao gồm vô tuyến mặt đất, vi sóng, hồng ngoại, laser qua không khí và vệ tinh.

Các phương pháp điều chế số gửi bit qua môi trường có hướng dẫn và không có hướng dẫn như tín hiệu tương tự. Mã dòng hoạt động ở băng cơ sở, và tín hiệu có thể được đặt trong băng thông bằng cách điều chỉnh biên độ, tần số và pha của sóng mang. Các kênh có thể được chia sẻ giữa người dùng với việc ghép kênh thời gian, tần số và phân chia mã.

Một yếu tố quan trọng trong nhiều mạng lưới diện rộng là hệ thống điện thoại. Các thành phần chính của nó là các vòng lặp cục bộ, các trung tâm và các bộ chuyển mạch. ADSL cung cấp tốc độ lên tới 40 Mbps qua vòng lặp cục bộ bằng cách chia nó thành nhiều đường truyền con chạy song song. Điều này vượt xa tốc độ của modem điện thoại. PON mang các đường truyền đến nhà với tốc độ truy cập thậm chí còn lớn hơn cả ADSL. Các trung tâm mang thông tin số. Chúng được ghép kênh với WDM để cung cấp nhiều liên kết dung lượng cao qua các sợi riêng lẻ, cũng như với TDM để chia sẻ từng liên kết tốc độ cao giữa người dùng. Cả hai việc chuyển mạch và chuyển mạch gói đóng một vai trò.

Một hệ thống truy cập mạng khác là cơ sở hạ tầng cáp, đã dần dần phát triển từ cáp đồng trục sang cáp lai, trong đó nhiều nhà cung cấp dịch vụ Internet cáp hiện cung cấp thuê bao lên tới 1 Gbps (và trong vài năm tới, có thể là 10 Gbps ). Tuy nhiên, kiến trúc của các mạng này khá khác nhau, ở chỗ dung lượng của mạng được chia sẻ giữa các thuê bao trong cùng một nút dịch vụ.

Đối với các ứng dụng thiết bị di động, hệ thống điện thoại cố định không phù hợp. Điện thoại di động đang được sử dụng rộng rãi cho thoại và dữ liệu; vì 4G, tất cả các cuộc gọi thực tế đều được truyền qua mạng chuyển mạch gói. Thế hệ đầu tiên, 1G, tương tự và bị AMPS thống trị. 2G là kỹ thuật số, với GSM hiện là hệ thống điện thoại di động được triển khai rộng rãi nhất trên thế giới. 3G là kỹ thuật số và dựa trên CDMA băng thông rộng. Đổi mới chính của

Nhiều khía cạnh của lớp vật lý cuối cùng được xác định không chỉ bởi chính các công nghệ, mà còn bởi các tổ chức chính sách, chẳng hạn như các cơ quan tiêu chuẩn và cơ quan quản lý. Một lĩnh vực của lớp vật lý khá năng động trong lĩnh vực chính sách là phổ không dây, phần lớn trong số đó được quy định cao. Khi nhu cầu về băng thông cho truyền thông dữ liệu tăng lên, các cơ quan quản lý đang tích cực tìm cách sử dụng phổ hiện có hiệu quả hơn, chẳng hạn như tái chiếm và đấu giá các phần phổ được phân bổ trước đó.

# VẤN ĐỀ

1. Một đường ống dẫn dầu có phải là một hệ thống đơn giản, một hệ thống nửa phức hợp, một hệ thống toàn phức hợp hay không? Còn một con sông hay một hệ thống liên lạc kiểu bộ đàm thì sao?
2. Ưu điểm của sợi quang so với đồng trong truyền dẫn là gì? Có bất kỳ nhược điểm nào của việc sử dụng sợi quang so với đồng không?
3. Có bao nhiêu băng thông trong 0,1 micron phổ ở bước sóng 1 micron?
4. Yêu cầu gửi một chuỗi hình ảnh màn hình máy tính qua một sợi quang. Màn hình được thiết kế để có thể gửi được một chuỗi hình ảnh trên một sợi quang.

/$3840 \times 2160$
/
Mỗi pixel là 24 bit. Có 50 hình ảnh màn hình mỗi giây. Tốc độ dữ liệu cần thiết là gì?

5. Trong Hình 2-5, dải băng bên trái hẹp hơn các dải băng khác. Tại sao vậy?
6. Ăng ten vô tuyến thường hoạt động tốt nhất khi đường kính ăng ten bằng bước sóng vô tuyến. Ăng ten hợp lý có đường kính từ 1 cm đến 1 mét. Ăng ten có tần số bao phủ trong khoảng nào?
7. Mất màu đa đường được tối đa hóa khi hai chùm tia đến lệch pha 180 độ. Cần bao nhiêu độ lệch đường để tối đa hóa sự mất màu cho một liên kết vi sóng 1 GHz dài 100km?
8. Một chùm tia laser rộng 1mm nhằm vào một máy dò rộng 1mm cách xa 100m trên mái nhà. Cần phải có bao nhiêu độ lệch góc (theo độ) để tia laser không bắn trượt máy dò?
9. Tính hệ số Fourier cho hàm

/$f(t) = t \quad (0 \leq t \leq 1)$
/
.   
10. Xác định ba đặc tính vật lý làm hạn chế tốc độ truyền dữ liệu tối đa của các kênh truyền thông số sử dụng trong thực tế. Giải thích các câu trả lời của bạn.
11. Lấy mẫu một kênh 10kHz không tiếng cứ mỗi 1 msec. Tốc độ dữ liệu tối đa là bao nhiêu?
12. Định lý Nyquist đúng với sợi quang một chế độ chất lượng cao hay chỉ đúng với dây đồng?
13. Kênh truyền hình có băng rộng 6 MHz. Có thể gửi được bao nhiêu bit/giây nếu dùng tín hiệu số 4 mức? Giả sử kênh không tiếng.
14. Nếu một tín hiệu nhị phân được gửi qua một kênh tần số 3 kHz với tỷ lệ tín hiệu trên nhiễu là 20 dB, tỷ lệ dữ liệu tối đa có thể đạt được là bao nhiêu?
15. Bạn cần phải chọn một mã dòng chỉ được dùng để gửi các chuỗi bit 10101010 và 00111100. Mã dòng nào trong số các mã dòng được minh họa trong Hình 2-14 không phải là một ứng cử viên sáng giá? Hãy cân nhắc cả hiệu quả băng thông lẫn khả năng phục hồi đồng hồ.
16. Băng thông tối thiểu cần thiết để đạt được tốc độ dữ liệu B bit/giây nếu tín hiệu được truyền đi bằng cách sử dụng mã hóa NRZ, MLT-3 và Manchester là bao nhiêu? Hãy giải thích.
17. Chứng minh rằng trong dữ liệu ánh xạ 4B/5B với mã hóa NRZI, một sự chuyển tiếp tín hiệu sẽ xảy ra ít nhất bốn bit một lần.
18. Sơ đồ chòm sao hiện đại tương tự như Hình 2-17 có các điểm dữ liệu tại

/$(0,1)$
/
và

/$(0,2)$
/
. Modem có dùng điều chế pha hay điều chế biên độ không?
19. Trong một sơ đồ chòm sao, tất cả các điểm nằm trên một vòng tròn có tâm là gốc tọa độ. Loại điều chế nào đang được sử dụng?
20. Mười tín hiệu, mỗi tín hiệu yêu cầu

/$4000\mathrm{Hz}$
/
, được ghép kênh vào một kênh đơn bằng FDM. Băng thông tối thiểu cần thiết cho kênh ghép kênh là bao nhiêu? Giả sử rằng các băng bảo vệ là

/$400\mathrm{Hz}$
/
rộng.   
21. Giả sử rằng

/$A, B$
/
, và

/$C$
/
đang đồng thời truyền 0 bit, sử dụng một hệ thống CDMA với các chuỗi chip của Fig. 2-22 (a).
22. Trong thảo luận về tính trực giao của chuỗi chip CDMA, đã nêu rằng nếu

/$\mathbf{S} \cdot \mathbf{T} = 0$
/
rồi

/$\mathbf{S} \cdot \bar{\mathbf{T}}$
/
cũng bằng 0. Chứng minh điều này.   
23. Xem xét một cách nhìn khác về tính chất trực giao của chip CDMA

giới hạn. Mỗi bit trong một cặp chuỗi có thể khớp hay không khớp. Biểu thị tính chất trực giao dưới dạng khớp và không khớp.

24. Máy thu CDMA có các chip sau:

/$(-1 + 1 - 3 + 1 - 1 - 3 + 1 + 1)$
/
. Giả sử các chuỗi chip được định nghĩa trong Hình 2-22 (a), các trạm nào được truyền đi, và mỗi trạm đã gửi những bit nào?
Hình 2-22: Có bốn trạm có thể truyền tín hiệu. Giả sử thêm bốn trạm nữa được thêm vào. Hãy cung cấp trình tự các trạm này trên chip.
26. Trạm cơ sở đặt lịch cho một khe đơn cho các thiết bị A và B để gửi dữ liệu bằng các chuỗi chip tương ứng của chúng như Hình 2-22. Trong thời gian này, các trạm khác vẫn im lặng. Do nhiễu, một số chip bị mất. Trạm cơ sở nhận được chuỗi sau: (0, 0, ?, 2, ?, ?, 0,-2).
Có bao nhiêu mã văn phòng trước năm 1984, khi mỗi văn phòng được đặt tên theo mã vùng ba chữ số và ba chữ số đầu tiên của số địa phương? Mã địa phương bắt đầu bằng một chữ số trong khoảng 2-9, có 0 hoặc 1 là chữ số thứ hai, và kết thúc bằng bất kỳ chữ số nào. Hai chữ số đầu tiên của một số địa phương luôn nằm trong khoảng 2-9. Chữ số thứ ba có thể là bất kỳ chữ số nào.
28. Một hệ thống điện thoại đơn giản bao gồm hai phòng đầu cuối và một phòng thu phí duy nhất, mỗi phòng đầu cuối được kết nối với nhau bằng một đường trung kế 1MHz. Điện thoại trung bình được sử dụng để thực hiện bốn cuộc gọi trong một ngày làm việc 8 giờ. Thời gian trung bình của các cuộc gọi là 6 phút. 10% các cuộc gọi là đường dài (ví dụ, đi qua phòng thu phí ). Số lượng điện thoại tối đa mà một phòng đầu cuối có thể hỗ trợ là bao nhiêu? ( Giả sử 4 kHz trên một mạch ). Giải thích tại sao một công ty điện thoại có thể quyết định hỗ trợ ít điện thoại hơn số điện thoại tối đa này tại phòng đầu cuối.
29. Một công ty điện thoại khu vực có 15 triệu thuê bao. Mỗi chiếc điện thoại được kết nối với một văn phòng trung tâm bằng một cặp xoắn bằng đồng. Chiều dài trung bình của cặp xoắn này là 10 km. Lượng đồng trong các vòng xoắn địa phương có giá trị bao nhiêu? Giả sử mặt cắt ngang của mỗi sợi có đường kính 1 mm, mật độ đồng là 9,0 gram/cm.

/$^{3}$
/
, and that copper sells for \$6 per kilogram.   
30. Tỷ lệ bit tối đa có thể đạt được trong một modem tiêu chuẩn V. 32 là bao nhiêu nếu tỷ lệ baud là 9600 và không sử dụng sửa lỗi?
31. Chi phí cho một bộ vi xử lý nhanh đã giảm xuống đến mức bây giờ có thể đặt một bộ vi xử lý trong mỗi modem. Điều đó ảnh hưởng như thế nào đến việc xử lý lỗi đường dây điện thoại? Nó có phủ nhận việc kiểm tra/sửa chữa lỗi trong lớp 2 không?
32. Hệ thống ADSL sử dụng DMT phân bổ 3/4 kênh dữ liệu sẵn có cho đường dẫn hạ lưu. Sử dụng điều chế QAM-64 cho mỗi kênh. Dung lượng của đường dẫn hạ lưu là bao nhiêu?
33. Tại sao thời gian lấy mẫu của PCM được ấn định là 125 ngày

/$\mu$
/
giây?   
34. Cần có tỷ số tín hiệu/nhiễu nào để đặt một máy phát T1 trên một đường dây 200 kHz?
35. So sánh tốc độ dữ liệu tối đa của kênh 4kHz không tiếng sử dụng (a) mã hóa tương tự (ví dụ QPSK) với 2 bit cho mỗi mẫu.
(b) Hệ thống T1 PCM.

36. Nếu hệ thống mang T1 bị trượt và mất dấu vị trí, nó sẽ cố gắng đồng bộ lại bằng bit đầu tiên trong mỗi frame. Trung bình cần phải kiểm tra bao nhiêu frame để có thể đồng bộ lại với xác suất 0,001 là sai?
37. Phần trăm chi phí trên một hệ thống truyền tải T1 là bao nhiêu? Đó là, phần trăm nào của 1.544 Mbps không được truyền đến người dùng cuối? Nó liên quan như thế nào đến phần trăm chi phí trên các dòng OC-1 hay OC-768?
38. Đồng hồ SONET có độ lệch khoảng 1 phần trong

/$10^{9}$
/
Mất bao lâu để độ lệch này bằng chiều rộng của 1 bit? Bạn có thấy ý nghĩa thực tế nào của phép tính này không? Nếu có thì là gì?
39. Trong Hình 2-35, tỷ lệ dữ liệu người dùng cho OC-3 được cho là 148.608 Mbps. Cho thấy con số này có thể được bắt nguồn từ các tham số SONET OC-3. Tổng, SPE, và tỷ lệ dữ liệu người dùng của một dòng OC-3072 sẽ là gì?
40. Để chứa được tốc độ dữ liệu thấp hơn STS-1, SONET có hệ thống các nhánh ảo (VTs ). VT là một phần trọng tải có thể được chèn vào một khung STS-1 và kết hợp với các trọng tải riêng phần khác để điền vào khung dữ liệu. VT1.5 sử dụng 3 cột, VT2 sử dụng 4 cột, VT3 sử dụng 6 cột, và VT6 sử dụng 12 cột của một khung STS-1. VT có thể chứa được các phần trọng tải riêng lẻ của hệ thống STS-1.

(a) Dịch vụ DS-1 (1,544 Mbps)?

(b) Dịch vụ CEPT-1 Châu Âu (2,048 Mbps)?

(c) Dịch vụ DS-2 (6,312 Mbps)?

41. Băng thông người dùng sẵn có trong kết nối OC-12c là bao nhiêu?
42. Nếu có thì sự khác biệt giữa phần giải điều chế của modem và phần mã hóa của codec là gì? (Tóm lại, cả hai đều chuyển đổi tín hiệu analog sang tín hiệu số).
43. Ba mạng chuyển mạch gói, mỗi mạng chứa n nút. Mạng đầu tiên có cấu trúc liên kết sao với một công tắc trung tâm, mạng thứ hai là một vòng (hướng ), và mạng thứ ba được kết nối hoàn toàn với nhau, với một dây từ mỗi nút đến mọi nút khác. Những đường truyền tốt nhất, trung bình nhất và xấu nhất trong các bước nhảy là gì?
44. So sánh độ trễ gửi một thông điệp x-bit qua đường k-hop trong mạng chuyển mạch và trong mạng chuyển mạch gói (ít tải ). Thời gian thiết lập mạch là s sec, độ trễ lan truyền là d sec mỗi hop, kích thước gói là p bit, và tốc độ truyền dữ liệu là b bps. Trong điều kiện nào mạng gói có độ trễ thấp hơn? Đồng thời giải thích điều kiện nào cho thấy mạng chuyển mạch gói thích hợp hơn mạng chuyển mạch.
45. Giả sử rằng x bit dữ liệu người dùng được truyền qua một đường dẫn k-hop trong một mạng chuyển mạch gói dưới dạng một chuỗi các gói tin, mỗi gói chứa các bit dữ liệu p và bit tiêu đề h, với các bit dữ liệu p và h được truyền qua một đường dẫn k-hop.

/$x \gg p + h$
/
. Tốc độ bit của đường dây là b bps và độ trễ lan truyền không đáng kể. Giá trị p tối thiểu hóa tổng độ trễ là bao nhiêu?
46. Trong một hệ thống điện thoại di động điển hình có các ô lục giác, cấm sử dụng lại một băng tần trong một ô liền kề. Nếu có 840 tần số thì có thể sử dụng bao nhiêu tần số trong một ô nhất định?
47. Bố cục thực tế của các ô hiếm khi được chính xác như trong Hình 2-39. Ngay cả các ô có kích thước nhỏ cũng không được bố trí chính xác như trong Hình 2-39.

Các hình dạng của các tế bào riêng lẻ thường không đều. Hãy đưa ra một lý do tại sao điều này có thể là như vậy. Làm thế nào những hình dạng không đều này ảnh hưởng đến việc gán tần số cho mỗi tế bào?

48. Ước tính sơ bộ số lượng tế bào PCS

/$100\mathrm{m}$
/
Đường kính của nó sẽ bao phủ toàn bộ San Francisco (120 km vuông).
49. Đôi khi khi một người dùng di động vượt qua ranh giới từ một tế bào này sang tế bào khác, cuộc gọi hiện tại bị chấm dứt đột ngột, mặc dù tất cả các thiết bị phát và nhận đều hoạt động hoàn hảo. Tại sao?
50. Ở đầu dưới, hệ thống điện thoại có hình ngôi sao, với tất cả các vòng lặp địa phương trong một khu phố hội tụ về một văn phòng cuối. Ngược lại, truyền hình cáp bao gồm một sợi cáp dài uốn lượn đi qua tất cả các ngôi nhà trong cùng một khu phố. Giả sử rằng một sợi cáp truyền hình trong tương lai là sợi 10-Gbps thay vì đồng. Liệu nó có thể được sử dụng để mô phỏng mô hình điện thoại của tất cả mọi người có đường dây riêng đến văn phòng cuối? Nếu vậy, có bao nhiêu ngôi nhà một điện thoại có thể được nối với một sợi cáp duy nhất?
51. Một công ty truyền hình cáp quyết định cung cấp dịch vụ truy cập Internet qua cáp trong khu vực có 5000 hộ dân cư. Công ty sử dụng phân bổ cáp đồng trục và phổ cho phép băng thông dòng hạ lưu 100 Mbps cho mỗi cáp. Để thu hút khách hàng, công ty quyết định đảm bảo tối thiểu 2 Mbps băng thông dòng hạ lưu cho mỗi hộ dân tại mọi thời điểm. Mô tả công ty truyền hình cáp cần làm gì để đảm bảo điều này.
52. Sử dụng phân bổ phổ của Hình 2-46 và thông tin được đưa ra trong văn bản, có bao nhiêu Mbps một hệ thống cáp phân bổ cho thượng nguồn và bao nhiêu Mbps cho hạ nguồn?
53. Một người dùng cáp có thể nhận dữ liệu nhanh đến mức nào nếu mạng không hoạt động? Giả sử giao diện người dùng là

(a) Ethernet 10 Mbps

(b) Ethernet 100 Mbps

(c) Không dây 54-Mbps.

54.66 vệ tinh quỹ đạo thấp trong dự án Iridium được chia thành sáu vòng quanh trái đất. Ở độ cao mà chúng đang sử dụng, thời gian là 90 phút. Khoảng thời gian trung bình để chuyển giao cho một máy phát tĩnh là bao nhiêu?
55. Xem xét một vệ tinh ở độ cao của các vệ tinh địa tĩnh nhưng mặt phẳng quỹ đạo nghiêng một góc so với mặt phẳng xích đạo

/$\phi$
/
. Với một người sử dụng đứng yên trên bề mặt trái đất ở vĩ độ bắc

/$\phi$
/
Nếu không, hãy mô tả chuyển động của nó.
56. Tính thời gian vận chuyển từ đầu đến cuối cho một gói cho cả hai vệ tinh GEO (cao độ: 35.800 km), MEO (cao độ: 18.000 km) và LEO (cao độ: 750 km).
57. Độ trễ của một cuộc gọi bắt nguồn từ Bắc Cực đến Nam Cực là bao nhiêu nếu cuộc gọi được chuyển qua các vệ tinh Iridi? Giả sử thời gian chuyển mạch tại các vệ tinh là 10 micro giây và bán kính trái đất là

/$6371\mathrm{km}$
/
.   
58. Mất bao lâu để truyền một tập tin 1-GB từ VSAT này sang VSAT khác bằng cách sử dụng một trung tâm như hình 2-50? Giả sử rằng liên kết lên là 1 Mbps, liên kết xuống là 7 Mbps, và chuyển mạch được sử dụng với thời gian thiết lập mạch 1.2 sec.
59. Tính thời gian truyền trong bài toán trước nếu sử dụng chuyển mạch gói để thay thế.

Giả sử kích thước gói là 64 KB, độ trễ chuyển đổi trong vệ tinh và trung tâm là 10 micro giây và kích thước đầu gói là 32 byte.

60. Việc ghép nhiều luồng dữ liệu STS-1, gọi là các nhánh, đóng một vai trò quan trọng trong SONET. Một bộ ghép kênh 3: 1 ghép ba nhánh STS-1 đầu vào vào một luồng STS-3 đầu ra. Việc ghép kênh này được thực hiện bằng byte cho byte. Tức là, ba byte đầu ra tương ứng là byte đầu tiên của các nhánh 1, 2, và 3. Ba byte tiếp theo là byte thứ hai của các nhánh 1, 2, và 3, v. v. Viết một chương trình mô phỏng bộ ghép kênh 3: 1 này. Chương trình của bạn nên bao gồm năm tiến trình. Tiến trình chính tạo ra bốn tiến trình, một cho ba nhánh STS-1 và một cho bộ ghép kênh. Mỗi tiến trình nhánh đọc một khung STS-1 từ một tập tin đầu vào dưới dạng một chuỗi 810 byte. Chúng gửi các khung (byte theo byte) cho bộ ghép kênh. Bộ ghép kênh nhận các byte này và xuất ra một khung STS-3 (byte theo byte) bằng cách ghi nó ra đầu ra tiêu chuẩn. Dùng ống dẫn để liên lạc giữa các tiến trình.
61. Viết một chương trình để thực hiện CDMA. Giả sử rằng chiều dài của một chuỗi chip là tám và số trạm truyền là bốn. Chương trình của bạn bao gồm ba bộ quy trình: bốn quy trình truyền (t0, t1, t2 và t3), một quy trình liên kết và bốn quy trình thu (r0, r1, r2 và r3 ). Chương trình chính, cũng hoạt động như quy trình liên kết, đầu tiên đọc bốn chuỗi chip (ký hiệu lưỡng cực) từ đầu vào tiêu chuẩn và một chuỗi 4 bit (1 bit cho mỗi quy trình truyền) và tách ra bốn cặp quy trình truyền và nhận. Mỗi cặp quy trình truyền/nhận (t0, r0; t1, r1; t2, r2; t3, r3) được gán một chuỗi chip và mỗi quy trình truyền được gán 1 bit (bit đầu tiên cho t0, bit thứ hai cho t1, v. v.) Tiếp theo, mỗi quy trình truyền tính tín hiệu sẽ được truyền (một chuỗi 8 bit) và gửi nó đến quy trình liên kết. Sau khi nhận tín hiệu từ cả bốn quy trình truyền, quy trình liên kết kết hợp các tín hiệu và gửi tín hiệu kết hợp đến bốn quy trình thu. Mỗi quy trình thu sau đó tính toán bit nhận được và in nó ra đầu ra tiêu chuẩn. Sử dụng các đường ống để liên lạc giữa các quy trình.

# 3

# LỚP LIÊN KẾT DỮ LIỆU

Trong chương này, chúng ta sẽ nghiên cứu các nguyên tắc thiết kế cho lớp thứ hai trong mô hình của chúng ta, lớp liên kết dữ liệu. Nghiên cứu này đề cập đến các thuật toán nhằm đạt được sự truyền thông hiệu quả, đáng tin cậy của toàn bộ các đơn vị thông tin gọi là các khung (chứ không phải các bit riêng lẻ như trong lớp vật lí) giữa hai máy kề nhau. Khi nói kề nhau, chúng ta có ý nói rằng hai máy được kết nối bằng một kênh truyền thông hoạt động về mặt khái niệm như một dây (chẳng hạn như cáp đồng trục, đường

Ban đầu, bạn có thể nghĩ rằng vấn đề này quá nhỏ nhặt nên chẳng có gì để nghiên cứu-máy A chỉ đặt các bit lên dây dẫn, và máy B chỉ việc tháo chúng ra. Thật không may, các kênh truyền thông đôi khi lại có lỗi. Hơn nữa, chúng chỉ có tốc độ truyền dữ liệu hữu hạn và có độ trễ truyền khác không giữa thời gian một bit được gửi và thời gian nhận. Những hạn chế này có ý nghĩa quan trọng đối với hiệu quả của việc truyền dữ liệu. Các giao thức được sử dụng cho truyền thông phải xem xét tất cả các yếu tố này. Những giao thức này là chủ đề của chương này.

Sau phần giới thiệu về các vấn đề thiết kế chính có trong lớp liên kết dữ liệu, chúng ta sẽ bắt đầu nghiên cứu các giao thức của nó bằng cách xem xét bản chất của các lỗi và cách phát hiện và sửa chữa chúng. Sau đó chúng ta sẽ nghiên cứu một loạt các giao thức ví dụ ngày càng phức tạp, mỗi giao thức sẽ giải quyết ngày càng nhiều vấn đề có trong lớp này. Cuối cùng, chúng ta sẽ kết thúc bằng một số ví dụ về các giao thức liên kết dữ liệu.

# 3.1 VẤN ĐỀ THIẾT KẾ LỚP LIÊN KẾT DỮ LIỆU

Lớp liên kết dữ liệu sử dụng các dịch vụ của lớp vật lý bên dưới nó để gửi và nhận bit trên các kênh truyền thông (có thể không đáng tin cậy) có thể mất dữ liệu.Nó có một số chức năng, bao gồm:

1. Cung cấp giao diện dịch vụ rõ ràng cho lớp mạng (Sec. 3.1.1).
2. Chuỗi khung của byte dạng phân đoạn khép kín (Sec. 3.1.2).
3. Phát hiện và sửa lỗi truyền tải (Phần 3.1.3).   
4. Điều tiết luồng dữ liệu để các máy nhận chậm không bị các máy gửi nhanh làm nhiễu (Chính thanh 3.1.4).

Để đạt được mục tiêu này, lớp liên kết dữ liệu lấy các gói tin từ lớp mạng và đóng gói chúng thành các khung để truyền tải. Mỗi khung chứa một tiêu đề khung, một trường trọng tải để giữ gói tin và một đoạn giới thiệu khung, như minh họa ở Hình 3-1. Quản lý khung là trung tâm của lớp liên kết dữ liệu. Trong các phần sau, chúng ta sẽ xem xét chi tiết tất cả các vấn đề trên. Ngoài ra, khi các mạng không dây không đáng tin cậy đang được sử dụng, việc sử dụng các giao thức để cải thiện liên kết dữ liệu sau

![](images/bd9166d509fcafff59b48a9709ff82fe0dc0b1591032adf36328a47c77e347e2.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Máy gửi"] --> B["Gói"]
B --> C["Tiêu đề"]
C --> D["Trường tải trọng"]
D --> E["Trailer"]
F["Máy nhận"] --> G["Gói"]
G --> H["Tiêu đề"]
H --> I["Trường tải trọng"]
Tôi --> J["Trailer"]
C --> K["Khung"]
Tôi --> K
```
</details>

Hình 3-1. Mối quan hệ giữa gói và khung.

Mặc dù chương này chủ yếu nói về lớp liên kết dữ liệu và các giao thức của nó, nhiều nguyên tắc mà chúng ta sẽ nghiên cứu ở đây, như kiểm soát lỗi và kiểm soát dòng chảy, được tìm thấy trong vận chuyển và các giao thức khác cũng như trong một số mạng. Đó là vì độ tin cậy là một mục tiêu tổng thể, và nó đạt được khi tất cả các lớp cùng hoạt động. Trên thực tế, trong nhiều mạng, các chức năng này được tìm thấy chủ yếu ở các lớp trên, với lớp liên kết dữ liệu làm công việc tối thiểu là "đủ tốt.

# 3.1.1 Dịch vụ được cung cấp cho Lớp Mạng

Chức năng của lớp liên kết dữ liệu là cung cấp dịch vụ cho lớp mạng. Dịch vụ chính của lớp liên kết là truyền dữ liệu từ lớp mạng trên máy nguồn sang lớp mạng trên máy đích. Trên máy nguồn là một thực thể, gọi là tiến trình, trong lớp mạng truyền gói tin đến lớp liên kết dữ liệu để truyền đến đích. Công việc của lớp liên kết dữ liệu là truyền dữ liệu đến máy đích để chúng có thể được chuyển đến lớp mạng ở đó, như trong Hình 3-2 (a ). Việc truyền thực tế theo đường của Hình 3-2 (b ), nhưng sẽ dễ hơn nếu nghĩ về hai tiến trình lớp liên kết dữ liệu giao tiếp với nhau bằng giao thức liên kết dữ liệu. Vì lý do này, chúng ta sẽ ngầm sử dụng mô hình của Hình 3-2 (a) trong suốt chương này.

![](images/0e4176ba5e126104c1ea8c85c590ad60d325e425412f1475dd5ae9a29111fd9b.jpg)

<chi tiết>
<summary>text_image</summary>

Chủ nhà 1
4
3
2
1
ảo
đường dẫn dữ liệu
Chủ nhà 2
4
3
2
1
</details>

(a)

![](images/aa2cb68da892ec2e2d119cf345e6521997ad52baef2d81a04e35cc685f597639.jpg)

<chi tiết>
<summary>text_image</summary>

Chủ nhà 1
4
3
2
1
Thực tế
đường dẫn dữ liệu
Chủ nhà 2
4
3
2
1
</details>

(b)   
Hình 3-2. (a) Giao tiếp ảo. (b) Giao tiếp thực tế.

Lớp liên kết dữ liệu có thể được thiết kế để cung cấp các dịch vụ khác nhau. Các dịch vụ thực tế được cung cấp khác nhau tuỳ theo giao thức. Ba khả năng hợp lý mà chúng ta sẽ xem xét lần lượt là:

1. Dịch vụ không kết nối không được thừa nhận.   
2. Dịch vụ không kết nối được thừa nhận   
3. Dịch vụ hướng kết nối được thừa nhận.

Dịch vụ không kết nối không được công nhận bao gồm việc có máy nguồn gửi các khung độc lập tới máy đích mà không có đích đến

máy thừa nhận chúng. Ethernet là một ví dụ hay về lớp liên kết dữ liệu cung cấp lớp dịch vụ này. Không có kết nối logic nào được thiết lập trước hoặc được phát hành sau đó. Nếu một frame bị mất do nhiễu trên đường dây, không có nỗ lực nào được thực hiện để phát hiện sự mất mát hay khôi phục từ nó trong lớp liên kết dữ liệu. Lớp dịch vụ này thích hợp khi tỷ lệ lỗi rất thấp, nên việc khôi phục được để lại cho các lớp cao hơn. Nó cũng thích hợp cho lưu lượng thời gian thực, như thoại hay video, trong đó dữ liệu muộn tệ hơn dữ liệu xấu.

Bước tiếp theo về độ tin cậy là dịch vụ không kết nối được thừa nhận. Khi dịch vụ này được cung cấp, vẫn không có kết nối logic nào được sử dụng, nhưng mỗi khung được gửi được thừa nhận riêng. Bằng cách này, người gửi biết liệu khung đã đến đúng hay bị mất. Nếu nó không đến trong một khoảng thời gian xác định, nó có thể được gửi lại. Dịch vụ này hữu ích trên các kênh không đáng tin cậy, chẳng hạn như các hệ thống không dây. 802.11 (WiFi) là một ví dụ điển hình của loại dịch vụ lớp liên kết này.

Có lẽ cần nhấn mạnh rằng việc cung cấp lời xác nhận trong lớp liên kết dữ liệu chỉ là một sự tối ưu hóa. Nó không bao giờ là một yêu cầu. Lớp mạng luôn luôn có thể gửi một gói tin và đợi nó được đồng đẳng của nó trên máy ở xa nhận diện. Nếu không nhận được sự xác nhận trước khi hết hạn bộ đếm thời gian truyền lại, người gửi chỉ có thể gửi lại toàn bộ tin nhắn. Vấn đề với chiến lược này là nó có thể không hiệu quả. Các liên kết thường có độ dài khung tối đa nghiêm ngặt do phần cứng áp đặt, và sự trễ truyền đã biết. Lớp mạng không biết các tham số này. Nó có thể gửi một gói tin lớn bị chia nhỏ thành, chẳng hạn, mười khung hình, trong đó trung bình hai khung bị mất. Sau đó sẽ mất rất nhiều thời gian để gói tin đi qua. Thay vào đó, nếu từng khung hình riêng lẻ được nhận diện và truyền lại, thì lỗi có thể được sửa trực tiếp và nhanh hơn. Trên các kênh đáng tin cậy, như cáp quang, chi phí của giao thức lớp liên kết dữ liệu nặng có thể không cần thiết, nhưng trên các kênh không dây (không đáng tin cậy một cách nhất quán) thì chi phí này thường đáng giá.

Trở lại với dịch vụ của chúng tôi, dịch vụ phức tạp nhất lớp liên kết dữ liệu có thể cung cấp cho lớp mạng là dịch vụ hướng kết nối. Với dịch vụ này, máy nguồn và máy đích thiết lập kết nối trước khi truyền dữ liệu. Mỗi khung gửi qua kết nối được đánh số, và lớp liên kết dữ liệu đảm bảo rằng mỗi khung gửi thực sự được nhận. Hơn nữa, nó đảm bảo mỗi khung nhận đúng một lần và mọi khung nhận theo đúng thứ tự. Dịch vụ hướng kết nối cung cấp cho lớp mạng các tiến trình tương đương với luồng bit đáng tin cậy. Nó thích hợp với các liên kết dài, không đáng tin cậy như kênh vệ tinh hay mạch điện thoại đường dài. Nếu sử dụng dịch vụ không có kết nối được thừa nhận, có thể hiểu rằng sự thừa nhận bị mất có thể khiến một khung được gửi và nhận nhiều lần, gây lãng phí băng thông.

Khi dịch vụ hướng kết nối được sử dụng, việc truyền đi trải qua ba giai đoạn riêng biệt. Trong giai đoạn đầu tiên, kết nối được thiết lập bằng cách có cả hai bên khởi tạo các biến và các bộ đếm cần thiết để theo dõi các khung nào đã được

nhận được và không nhận. Trong pha thứ hai, một hay nhiều khung thực sự được truyền đi. Trong pha thứ ba và cuối cùng, kết nối được phát hành, giải phóng các biến, bộ đệm, và các tài nguyên khác được dùng để duy trì kết nối.

# 3.1.2 Đóng khung

Để cung cấp dịch vụ cho lớp mạng, lớp liên kết dữ liệu phải dùng dịch vụ được lớp vật lý cung cấp cho nó. Lớp vật lý chấp nhận luồng bit thô và cố gửi nó đến đích. Nếu kênh nhiễu, như với phần lớn liên kết không dây và có dây, lớp vật lý sẽ thêm một số dư vào tín hiệu của nó, để giảm tỷ lệ lỗi bit đến mức có thể chấp nhận được. Tuy nhiên, luồng bit nhận được bởi lớp liên kết dữ liệu không phải đảm bảo không có lỗi. Một số bit có thể có giá trị khác nhau, và số bit nhận được có thể ít hơn, bằng, hoặc nhiều hơn số bit được truyền. Tùy thuộc vào lớp liên kết dữ liệu để phát hiện và sửa chữa lỗi, nếu cần thiết.

Phương pháp thông thường là để lớp liên kết dữ liệu chia luồng bit thành các frame rời rạc, tính một thẻ bài ngắn gọi là checksum (tổng kiểm tra) cho mỗi frame, và bao gồm checksum trong frame khi nó được truyền đi. (Các thuật toán checksum sẽ được thảo luận sau trong chương này.) Khi một frame đến đích, receiver sẽ tính toán lại checksum dựa trên frame nhận được.Nếu checksum mới được tính khác với checksum chứa trong frame, lớp liên kết dữ liệu biết rằng một lỗi đã xảy ra và thực hiện các bước để xử lý nó (ví dụ, loại bỏ frame xấu và cũng có thể gửi lại một báo cáo lỗi).

Chia luồng bit thành các khung hình khó hơn lúc đầu. Một thiết kế tốt phải làm cho người nhận dễ dàng tìm thấy điểm bắt đầu của các khung hình mới trong khi sử dụng ít băng thông kênh. Chúng ta sẽ xem xét bốn phương pháp:

1. Số byte.   
2. Gắn cờ byte bằng cách nhồi byte.   
3. Gắn cờ các bit bằng cách nhồi bit.   
4. Vi phạm mã hóa lớp vật lý.

Phương pháp đóng khung đầu tiên dùng trường trong tiêu đề để chỉ định số byte trong khung. Khi lớp liên kết dữ liệu tại đích thấy số byte, nó biết có bao nhiêu byte theo sau và do đó kết thúc khung ở đâu. Kỹ thuật này được hiển thị trong Hình 3-3 (a) cho bốn khung mẫu nhỏ có kích thước 5, 5, 8, và 8 byte, tương ứng.

Vấn đề với thuật toán này là số lượng có thể bị cắt xén bởi một lỗi truyền. Ví dụ, nếu số lượng byte 5 trong khung thứ hai của Hình 3-3 (b) trở thành 7 do một bit lật, đích sẽ thoát khỏi đồng bộ hóa. Sau đó nó sẽ không thể xác định điểm bắt đầu chính xác của khung tiếp theo. Ngay cả khi tổng kiểm tra không chính xác để đích biết khung là xấu, nó vẫn không có

![](images/0db5ee7abc0814a7f607c88f19496112ddd8c4a6cdf3c8e7d13b8353ca6fafc9.jpg)

<chi tiết>
<summary>text_image</summary>

Số byte
5 1 2 3 4 5 6 7 8 9 8 0 1 2 3 4 5 6 8 7 8 9 0 1 2 3
Khung 1 Khung 2 Khung 3 Khung 4
5 byte 5 byte 8 byte 8 byte
Một byte
</details>

(a)

![](images/367c0e69c87dff8711afd327026ac0e55e06c42bebca959cbcfb3ccff627c33d.jpg)

<chi tiết>
<summary>text_image</summary>

Lỗi
5 1 2 3 4 7 6 7 8 9 8 0 1 2 3 4 5 6 8 7 8 9 0 1 2 3
Frame 1 Frame 2 (Sai) Bây giờ là số byte
</details>

(b)   
Hình 3-3. Một luồng byte. (a) Không có lỗi. (b) Chỉ có một lỗi.

cách để biết khung kế tiếp bắt đầu ở đâu. Gửi một khung về nguồn để yêu cầu truyền lại cũng không có ích, vì đích không biết phải bỏ qua bao nhiêu byte để đến điểm bắt đầu truyền lại. Vì lý do này, phương pháp đếm byte hiếm khi được dùng.

Phương pháp khung thứ hai giải quyết vấn đề tái đồng bộ hoá sau một lỗi bằng cách đặt mỗi khung bắt đầu và kết thúc bằng các byte đặc biệt. Thường thì cùng một byte, gọi là byte cờ, được dùng làm dấu phân cách bắt đầu và kết thúc. Byte này được hiển thị trong Hình 3-4 (a) như FLAG. Hai byte cờ liên tiếp chỉ kết thúc của một khung và bắt đầu của khung kế tiếp. Như vậy, nếu bộ nhận mất đồng bộ hoá, nó chỉ cần tìm hai byte cờ để tìm kết thúc của khung hiện tại

Tuy nhiên, vẫn còn một vấn đề. Có thể xảy ra khi byte cờ xuất hiện trong dữ liệu, đặc biệt khi dữ liệu nhị phân như ảnh hay bài hát đang được truyền đi. Tình trạng này sẽ cản trở việc đóng khung. Một cách để giải quyết vấn đề này là để lớp liên kết dữ liệu của người gửi chèn một byte thoát đặc biệt (ESC) ngay trước mỗi byte cờ "tai nạn" trong dữ liệu. Như vậy, một byte cờ đóng khung có thể được phân biệt với một byte trong dữ liệu bởi sự vắng mặt hay có mặt của một byte thoát trước nó. Lớp liên kết dữ liệu ở đầu nhận gỡ bỏ các byte thoát trước khi đưa dữ liệu vào lớp mạng. Kỹ thuật này được gọi là nhồi byte.

Tất nhiên, câu hỏi tiếp theo là: điều gì xảy ra nếu một byte thoát xuất hiện ở giữa dữ liệu? Câu trả lời là nó cũng bị nhồi bởi một byte thoát. Ở đầu nhận, byte thoát đầu tiên bị gỡ bỏ, để lại byte dữ liệu theo sau nó (có thể là một byte thoát khác hoặc byte cờ ). Một số ví dụ được hiển thị trong Hình 3-4 (b ). Trong mọi trường hợp, dãy byte được gửi sau khi hủy giống hệt với dãy byte ban đầu. Chúng ta vẫn có thể tìm kiếm một biên khung bằng

![](images/65b852a31ec633dd827feaf12710a12ee001ed65dfb52ec98efacb0c212bf63a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Byte gốc"] --> B1["A FLAG B"]
B1 --> C1["A ESC B"]
C1 --> D1["A ESC B"]
D1 --> E1["A ESC B"]
E1 --> F1["A ESC B"]
F1 --> G1["A ESC B"]

H["Sau khi nhồi"] --> I1["A ESC B"]
I1 --> J1["A ESC B"]
J1 --> K1["E5 CỜ B"]

kiểu A điền:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
```
</details>

Hình 3-4. (a) Một khung được phân cách bởi các byte cờ. (b) Bốn ví dụ về chuỗi byte trước và sau khi nhồi byte.

Sơ đồ chèn byte mô tả trong Hình 3-4 là một sự đơn giản hóa nhẹ của sơ đồ thực sự được sử dụng trong PPP (Giao thức điểm-điểm) được sử dụng để mang gói tin qua các liên kết truyền thông và phổ biến trên Internet. Chúng ta sẽ thảo luận về PPP ở Mục 3.5.1.

Phương pháp thứ ba để phân định luồng bit tránh được nhược điểm của việc nhồi byte, mà nó được gắn với việc sử dụng byte 8-bit. Việc định khung cũng có thể được thực hiện ở cấp bit, để các khung có thể chứa một số bit tùy ý được tạo thành từ các đơn vị có kích cỡ nào. Nó được phát triển cho giao thức HDLC (High-level Data Link Control-Kiểm soát liên kết dữ liệu cấp cao ). Mỗi khung bắt đầu và kết thúc bằng một mẫu bit đặc biệt, 01111110 hay 0x7E theo thập lục phân. Mẫu này là một byte cờ. Mỗi khi lớp liên kết dữ liệu của người gửi gặp năm số 1 liên tiếp trong dữ liệu, nó tự động nhồi 0 bit vào luồng bit đi ra. Việc nhồi bit này tương tự như nhồi byte, trong đó một byte thoát được nhồi vào luồng ký tự đi ra trước byte cờ trong dữ liệu. Nó cũng đảm bảo mật độ chuyển tiếp tối thiểu để giúp lớp vật lý duy trì sự đồng bộ hóa. USB (Bus nối tiếp phổ thông) dùng việc nhồi bit vì lý do này.

Khi bộ nhận thấy năm bit liên tiếp đến, theo sau là một bit 0, nó tự động hủy (tức là xóa) bit 0. Cũng như việc nhồi byte hoàn toàn trong suốt với lớp mạng trong cả hai máy tính, việc nhồi bit cũng vậy. Nếu dữ liệu người dùng chứa mẫu cờ, 01111110, cờ này được truyền đi như 011111010 nhưng được cất giữ trong bộ nhớ của bộ nhận như 01111110. Các lớp trên hoàn toàn không biết rằng việc nhồi bit đang được dùng. Hình 3-5 đưa ra một ví dụ về nhồi bit.

![](images/bbb6b6b6bad14497f835f943790185b25031d8c21efea17de03ada59b0481ced.jpg)

<chi tiết>
<summary>text_image</summary>

(a) 0 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 0
(b) 0 1 1 0 1 1 1 1 0 1 1 1 1 0 1 1 1 0 1 0 0 1 0
Các bit được nhồi
(c) 0 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 0
</details>

Hình 3-5. Chèn bit. (a) Dữ liệu gốc. (b) Dữ liệu khi chúng xuất hiện trên dòng. (c) Dữ liệu khi chúng được lưu trong bộ nhớ của bộ nhận sau khi hủy.

Với việc nhồi bít, ranh giới giữa hai khung có thể được nhận diện rõ ràng bởi mẫu cờ. Do đó, nếu bộ nhận mất dấu vết về vị trí của nó, nó chỉ cần quét đầu vào để tìm chuỗi cờ, vì chúng chỉ có thể xảy ra tại ranh giới khung và không bao giờ trong dữ liệu.

Với cả chèn bit và byte, một hiệu ứng phụ là độ dài khung giờ phụ thuộc vào nội dung dữ liệu nó mang. Chẳng hạn, nếu không có byte cờ trong dữ liệu, 100 byte có thể được mang trong một khung khoảng 100 byte. Tuy nhiên, nếu dữ liệu chỉ chứa byte cờ, mỗi byte cờ sẽ được thoát ra và khung sẽ trở nên dài khoảng 200 byte. Với chèn bit, sự tăng lên sẽ là khoảng 12.5% khi thêm 1 bit vào mỗi byte.

Phương pháp khung cuối cùng là sử dụng một lối tắt từ lớp vật lý. Chúng ta đã thấy trong chương 2 rằng việc mã hoá bit như tín hiệu thường bao gồm sự dư thừa để giúp người nhận. Sự dư thừa này có nghĩa là một số tín hiệu sẽ không xảy ra trong dữ liệu thông thường. Ví dụ, trong mã dòng 4B/5B, 4 bit dữ liệu được ánh xạ tới 5 bit tín hiệu để đảm bảo chuyển tiếp bit đủ. Điều này có nghĩa là không sử dụng 16 trong số 32 khả năng tín hiệu. Chúng ta có thể sử dụng một số tín hiệu dành riêng để chỉ ra điểm bắt đầu và kết thúc của khung. Trên thực tế, chúng ta đang sử dụng " vi phạm mã hoá " (ký tự không hợp lệ) để phân định khung. Cái hay của sơ đồ này là vì chúng là tín hiệu dành riêng, nên dễ dàng tìm thấy điểm bắt đầu và kết thúc của khung và không cần nhồi dữ liệu.

Nhiều giao thức liên kết dữ liệu sử dụng một tổ hợp các phương pháp này để đảm bảo an toàn. Một mẫu phổ biến dùng cho Ethernet và 802.11 là có một frame bắt đầu bằng một pattern đã xác định rõ gọi là preamble (giới thiệu ). Mẫu này có thể khá dài (72 bit là điển hình cho 802.11) để cho phép bộ nhận chuẩn bị cho một packet đến. Sau đó, preamble được theo sau bởi một field length (tức là count) trong header dùng để định vị cuối của frame.

# 3.1.3 Kiểm soát lỗi

Sau khi giải quyết vấn đề đánh dấu đầu và cuối của mỗi frame, chúng ta đi đến vấn đề tiếp theo: làm thế nào để đảm bảo rằng tất cả các frame cuối cùng được chuyển đến lớp mạng tại đích và theo thứ tự thích hợp. Giả sử tại thời điểm đó người nhận có thể nói liệu một frame mà nó nhận có chứa đúng

hoặc thông tin bị lỗi (chúng tôi sẽ xem mã được dùng để phát hiện và sửa lỗi truyền trong Mục 3.2 ). Đối với dịch vụ không kết nối không được công nhận, có thể ổn nếu người gửi chỉ xuất khung hình mà không cần biết chúng có đến đúng hay không. Nhưng đối với dịch vụ đáng tin cậy, hướng kết nối thì không ổn chút nào.

Cách thông thường để đảm bảo sự truyền tin đáng tin cậy là cung cấp cho người gửi một số phản hồi về những gì đang xảy ra ở đầu dây bên kia. Thông thường, giao thức yêu cầu người nhận gửi lại các khung kiểm soát đặc biệt mang các lời xác nhận tích cực hoặc tiêu cực về các khung đến. Nếu người gửi nhận được một xác nhận tích cực về một khung, họ biết khung đã đến một cách an toàn. Mặt khác, một xác nhận tiêu cực có nghĩa là có điều gì đó không đúng và khung phải được truyền lại.

Một sự phức tạp thêm xuất phát từ khả năng các sự cố phần cứng có thể làm cho khung biến mất hoàn toàn (v. d. trong một vụ nổ nhiễu). trong trường hợp này, bộ nhận sẽ không phản ứng gì cả, vì nó không có lý do để phản ứng. Tương tự, nếu khung ghi nhận bị mất, người gửi sẽ không biết cách tiếp tục. Cần phải rõ ràng rằng một giao thức trong đó người gửi truyền một khung và chờ đợi một ghi nhận, tích cực hay tiêu cực, sẽ treo mãi mãi nếu một khung bị mất do, ví dụ, phần cứng bị trục trặc hoặc kênh liên lạc bị lỗi.

Khả năng này được xử lý bằng cách đưa bộ đếm thời gian vào lớp liên kết dữ liệu. Khi người gửi truyền một khung, nó thường cũng khởi chạy bộ đếm thời gian. Bộ đếm thời gian được đặt để hết hạn sau một khoảng thời gian đủ dài để khung đến đích, được xử lý ở đó, và có sự xác nhận truyền lại cho người gửi. Bình thường, khung sẽ được nhận đúng cách và sự xác nhận sẽ được trả lại trước khi bộ đếm thời gian hết, trong trường hợp này bộ đếm thời gian sẽ bị hủy.

Tuy nhiên, nếu khung gốc hoặc sự xác nhận bị mất, bộ đếm thời gian sẽ tắt, cảnh báo người gửi về một vấn đề tiềm tàng. Giải pháp hiển nhiên là chỉ truyền khung lại. Tuy nhiên, khi các khung có thể được truyền nhiều lần, có nguy cơ là người nhận sẽ chấp nhận cùng một khung hai hoặc nhiều lần và truyền nó đến lớp mạng nhiều lần. Để ngăn chặn điều này xảy ra, cần phải gán số thứ tự cho các khung đi, để người nhận có thể phân biệt sự truyền lại với các khung gốc.

Toàn bộ vấn đề quản lý các thời gian và số thứ tự để đảm bảo rằng mỗi khung cuối cùng được truyền đến lớp mạng tại đích chính xác một lần, không hơn không kém, là một phần quan trọng trong nhiệm vụ của lớp liên kết dữ liệu (và các lớp cao hơn ). Trong chương này, chúng ta sẽ xem xét một loạt các ví dụ ngày càng phức tạp để xem cách quản lý này được thực hiện như thế nào.

# 3.1.4 Kiểm soát luồng

Một vấn đề thiết kế quan trọng khác xảy ra trong lớp liên kết dữ liệu (và các lớp cao hơn) là phải làm gì với một người gửi mà một cách có hệ thống muốn truyền các khung hình nhanh hơn người nhận có thể chấp nhận chúng.Tình trạng này có thể xảy ra khi

Người gửi đang chạy trên một máy tính nhanh, mạnh và người nhận đang chạy trên một máy tính chậm, cấp thấp. Một tình huống phổ biến là khi một chiếc điện thoại thông minh yêu cầu một trang web từ một máy chủ mạnh hơn nhiều, sau đó bật vòi cứu hỏa và thổi dữ liệu vào chiếc điện thoại nghèo nàn không thể giúp đỡ cho đến khi nó hoàn toàn bị ngập nước. Ngay cả khi việc truyền tải không có lỗi, người nhận có thể không thể xử lý các khung hình nhanh như khi chúng đến và sẽ mất một số.

Rõ ràng, cần phải làm gì đó để ngăn chặn tình trạng này. Có hai cách tiếp cận thường được sử dụng. Trong cách thứ nhất, điều khiển dòng chảy dựa trên phản hồi, người nhận gửi lại thông tin cho người gửi để cho phép họ gửi thêm dữ liệu, hoặc ít nhất là cho người gửi biết người nhận đang làm gì. Trong cách thứ hai, điều khiển dòng chảy dựa trên tỷ lệ, giao thức có cơ chế tích hợp giới hạn tỷ lệ mà người gửi có thể truyền dữ liệu, mà không cần sử dụng phản hồi từ người nhận.

Trong chương này, chúng ta sẽ nghiên cứu các lược đồ điều khiển dòng chảy dựa trên phản hồi, chủ yếu bởi vì các lược đồ dựa trên tỷ lệ chỉ được xem như một phần của lớp vận chuyển (Chap. 5 ). Các lược đồ dựa trên phản hồi được thấy ở cả lớp liên kết và các lớp cao hơn. Lớp cao hơn phổ biến hơn trong thời đại ngày nay, trong trường hợp đó phần cứng của lớp liên kết được thiết kế để chạy đủ nhanh mà không gây tổn thất. Ví dụ, việc triển khai phần cứng của lớp liên kết như NIC (Chứng

Có nhiều sơ đồ điều khiển dòng chảy dựa trên phản hồi, nhưng hầu hết đều sử dụng cùng một nguyên tắc cơ bản. Giao thức chứa các quy tắc được xác định rõ về thời điểm người gửi có thể truyền frame tiếp theo. Các quy tắc này thường cấm gửi frame cho đến khi người nhận cấp phép, có thể ngầm hoặc rõ ràng. Ví dụ, khi một kết nối được thiết lập, người nhận có thể nói: "Bạn có thể gửi cho tôi n frame bây giờ, nhưng sau khi chúng đã được gửi, đừng gửi thêm nữa cho đến khi tôi bảo bạn tiếp tục." Chúng ta

# 3.2 PHÁT HIỆN VÀ SỬA LỖI

Chúng ta đã thấy trong Chương 2 rằng các kênh truyền thông có nhiều đặc điểm. Một số kênh, như cáp quang trong mạng viễn thông, có tỷ lệ lỗi rất nhỏ nên lỗi truyền dẫn là hiếm gặp. Nhưng các kênh khác, đặc biệt là các liên kết không dây và các vòng lặp nội hạt cũ, có tỷ lệ lỗi lớn hơn nhiều. Đối với các liên kết này, lỗi truyền dẫn là chuẩn mực. Chúng không thể tránh khỏi với chi phí hoặc chi phí hợp lý về hiệu suất. Kết luận là lỗi truyền dẫn sẽ còn tồn tại. Chúng ta phải học cách xử lý chúng.

Các nhà thiết kế mạng đã phát triển hai chiến lược cơ bản để xử lý lỗi. Cả hai đều thêm thông tin dư thừa vào dữ liệu được gửi đi. Một chiến lược là bao gồm đủ thông tin dư thừa để người nhận có thể suy ra những gì

dữ liệu đã truyền phải là như vậy. Cách khác là chỉ bao gồm dư thừa vừa đủ để cho phép người nhận suy ra lỗi nào đã xảy ra (nhưng không phải lỗi nào) và yêu cầu nó truyền lại. Chiến lược trước dùng mã sửa lỗi còn chiến lược sau dùng mã phát hiện lỗi. Việc dùng mã sửa lỗi thường được gọi là FEC (Forward Error Correction-Chỉnh sửa lỗi chuyển tiếp).

Mỗi kỹ thuật này chiếm một ổ sinh thái khác nhau. Trên các kênh có độ tin cậy cao, chẳng hạn như sợi, sẽ rẻ hơn khi sử dụng mã phát hiện lỗi và chỉ truyền lại khối thỉnh thoảng bị lỗi. Tuy nhiên, trên các kênh như liên kết không dây gây ra nhiều lỗi, tốt hơn là thêm dự phòng cho mỗi khối để người nhận có thể tìm ra khối được truyền ban đầu là gì. FEC được sử dụng trên các kênh nhiễu vì truyền lại có khả năng bị lỗi như truyền đầu tiên.

Một điều cần xem xét chính cho các mã này là loại lỗi có thể xảy ra. Cả mã sửa lỗi lẫn mã phát hiện lỗi đều không xử lý được mọi lỗi có thể xảy ra, vì các bit dư có khả năng bảo vệ cũng có khả năng nhận lỗi như các bit dữ liệu (có thể làm tổn hại đến khả năng bảo vệ của chúng ). Sẽ tốt nếu kênh xử lý các bit dư khác với bit dữ liệu, nhưng không phải vậy. Chúng chỉ là các bit với kênh. Điều này có nghĩa là để tránh các lỗi không được phát hiện, mã phải đủ mạnh để xử lý các lỗi mong đợi.

Một mô hình cho rằng sai số được tạo ra bởi các giá trị cực lớn của nhiễu nhiệt, chúng lấn át tín hiệu trong một thời gian ngắn và đôi khi, tạo ra các sai số đơn bit. Một mô hình khác cho rằng các sai số có xu hướng xuất hiện trong các vụ nổ chứ không phải là đơn lẻ. Mô hình này xuất phát từ các quá trình vật lý tạo ra chúng-chẳng hạn như sự phai mờ sâu trên một kênh không dây hoặc sự can thiệp điện ngắn trên một kênh có dây.

Cả hai mô hình đều quan trọng trong thực tế và chúng có những đánh đổi khác nhau. Sai số xuất hiện trong các vụ nổ có cả ưu điểm và nhược điểm so với các lỗi đơn bit bị cô lập. Về mặt ưu điểm, dữ liệu máy tính luôn được gửi theo khối bit. Giả sử kích thước khối là 1000 bit và tỷ lệ sai số là 0,001 bit/bit. Nếu các lỗi độc lập, hầu hết các khối đều chứa lỗi. Tuy nhiên, nếu các lỗi xuất hiện trong các vụ nổ 100 bit, trung bình chỉ có một khối trong 100 bit bị ảnh hưởng. Nhược điểm của các lỗi bùng nổ là khi chúng xảy ra, việc sửa chữa khó khăn hơn nhiều so với các lỗi cô lập.

Cũng tồn tại các loại lỗi khác. Đôi khi, vị trí của lỗi sẽ được biết, có lẽ vì lớp vật lý nhận được một tín hiệu tương tự mà nó khác xa giá trị mong đợi cho một số 0 hay 1 và tuyên bố bit bị mất. Tình huống này được gọi là kênh xóa. Sửa lỗi trong kênh xóa dễ dàng hơn trong kênh lật bit, vì ngay cả khi giá trị bit bị mất, ít nhất chúng ta cũng biết bit nào bị lỗi. Tuy nhiên, chúng ta thường không có lợi ích của việc xóa.

Tiếp theo chúng ta sẽ kiểm tra cả mã sửa lỗi lẫn mã phát hiện lỗi. Xin hãy ghi nhớ hai điểm. Trước hết, chúng ta bao quát các mã này trong lớp liên kết, vì đây là nơi đầu tiên chúng ta gặp vấn đề truyền nhóm bit đáng tin cậy. Tuy nhiên, các mã này được dùng rộng rãi vì độ tin cậy là một mối quan tâm chung. Các mã sửa lỗi cũng thường thấy trong lớp liên kết.

Lớp vật lý, đặc biệt cho các kênh nhiễu, và trong các lớp cao hơn, đặc biệt cho phương tiện thời gian thực và phân phối nội dung.Mã phát hiện lỗi thường được sử dụng trong các lớp liên kết, mạng và vận chuyển.

Điểm thứ hai cần ghi nhớ là mã lỗi là một dạng toán học ứng dụng. Trừ khi bạn đặc biệt thành thạo các trường Galois hoặc các thuộc tính của các ma trận thưa thớt, bạn nên lấy các mã có thuộc tính tốt từ một nguồn đáng tin cậy thay vì tự tạo ra. Trên thực tế, đây là điều mà nhiều tiêu chuẩn giao thức làm, với các mã tương tự được đưa ra hết lần này đến lần khác. Trong tài liệu dưới đây, chúng ta sẽ nghiên cứu chi tiết một mã đơn giản và sau đó mô tả ngắn gọn các mã nâng cao. Bằng cách này, chúng ta có thể hiểu được sự đánh đổi từ mã đơn giản và nói về các mã được sử dụng trong thực tế thông qua các mã nâng cao.

# 3.2.1 Mã sửa lỗi

Chúng ta sẽ kiểm tra bốn mã sửa lỗi khác nhau:

1. Mã Hamming.   
2. Mã chập nhị phân.   
3. Mã Reed-Solomon.   
4. Mã kiểm tra chẵn lẻ mật độ thấp.

Tất cả các mã này thêm vào thông tin được gửi. Một khung bao gồm các bit dữ liệu m (tức là thông điệp) và các bit thừa r (tức là kiểm tra ). Trong một mã khối, các bit kiểm tra r được tính toán chỉ như là một hàm của các bit dữ liệu m mà chúng được liên kết với, như thể các bit m được tra trong một bảng lớn để tìm các bit kiểm tra r tương ứng. Trong một mã hệ thống, các bit dữ liệu m được gửi trực tiếp cùng với các bit kiểm tra, chứ không phải được tự mã hoá trước khi chúng được gửi đi. Trong một mã tuyến tính, các bit kiểm tra r được tính như là một hàm tuyến tính của các bit dữ liệu m. Phép cộng độc quyền OR (XOR) hay modulo 2 là một lựa chọn phổ biến. Điều này có nghĩa là việc mã hoá có thể được thực hiện với các thao tác như phép nhân ma trận hay mạch logic đơn giản. Các mã mà chúng ta sẽ xem xét trong phần này là các mã khối tuyến tính, có hệ thống, trừ phi có ghi chú khác.

Đặt tổng chiều dài của một khối là n (tức là,

/$n = m + r$
/
). Chúng tôi sẽ mô tả điều này như một

/$(n, m)$
/
Mã hóa. Một đơn vị n-bit chứa dữ liệu và các bit kiểm tra được gọi là một mã hóa n-bit. Tỷ lệ mã hóa, hay đơn giản là tỷ lệ, là phần của mã hóa chứa thông tin không dư thừa, hay m/n. Tỷ lệ được sử dụng trong thực tế rất khác nhau. Chúng có thể là 1/2 đối với một kênh nhiễu, trong trường hợp đó một nửa thông tin nhận được là dư thừa, hoặc gần bằng 1 đối với một kênh chất lượng cao, chỉ có một số nhỏ các bit kiểm tra được thêm vào một thông điệp lớn.

Để hiểu được cách xử lý các sai sót, trước hết chúng ta cần xem xét kỹ lưỡng xem một sai sót thực sự là gì. Với bất kỳ hai từ mã nào có thể được truyền đi hoặc nhận về-chẳng hạn, 10001001 và 10110001-chúng ta có thể xác định được có bao nhiêu sai sót trong hai từ mã này.

các bit tương ứng khác nhau. Trong trường hợp này, 3 bit khác nhau. Để xác định có bao nhiêu bit khác nhau, chỉ cần XOR hai mã và đếm số bit trong kết quả. Ví dụ:

10001001
10110001
00111000

Số vị trí bit mà hai từ mã khác nhau được gọi là khoảng cách Hamming, đặt theo tên của Richard Hamming (Hamming, 1950 ). Ý nghĩa của nó là nếu hai từ mã cách nhau d khoảng cách Hamming, sẽ cần d lỗi bit đơn để chuyển đổi từ này sang từ kia.

Với thuật toán tính toán các bit kiểm tra, có thể xây dựng một danh sách hoàn chỉnh các từ mã hợp pháp, và từ danh sách này để tìm hai từ mã có khoảng cách Hamming nhỏ nhất.Khoảng cách này là khoảng cách Hamming của mã hoàn chỉnh.

Trong hầu hết các ứng dụng truyền dữ liệu, tất cả

/$2^{m}$
/
thông điệp dữ liệu có thể là hợp lệ, nhưng do cách tính toán các bit kiểm tra, không phải tất cả các

/$2^{n}$
/
Trong thực tế, khi có r kiểm tra bit, chỉ một phần nhỏ của

/$2^{m}/2^{n}$
/
hoặc

/$1/2^{r}$
/
trong số các thông điệp có thể sẽ là các từ mã hợp pháp. Chính sự tinh tế mà thông điệp được nhúng trong không gian của các từ mã cho phép người nhận phát hiện và sửa lỗi.

Đặc tính phát hiện lỗi và sửa lỗi của mã khối phụ thuộc vào khoảng cách Hamming của nó. Để phát hiện một cách đáng tin cậy d lỗi, bạn cần một khoảng cách

/$d + 1$
/
mã vì với một mã như vậy, không có cách nào để các lỗi d bit có thể thay đổi một từ mã hợp lệ thành một từ mã hợp lệ khác. Khi người nhận thấy một từ mã bất hợp lệ, nó có thể nói rằng một lỗi truyền đã xảy ra. Tương tự, để sửa chữa các lỗi d, bạn cần một khoảng cách

/$2d + 1$
/
bởi vì bằng cách đó các từ mã hợp pháp cách nhau quá xa đến nỗi ngay cả với d thay đổi từ mã gốc vẫn gần hơn bất kỳ từ mã nào khác.Điều này có nghĩa là từ mã gốc có thể được xác định duy nhất dựa trên giả định rằng số lượng lỗi lớn hơn ít có khả năng xảy ra hơn.

Một ví dụ đơn giản về một mã sửa lỗi, hãy xem xét một mã chỉ có bốn từ mã hợp lệ:

0000000000, 0000011111, 1111100000 và 1111111111

Đoạn mã này có khoảng cách 5, có nghĩa là nó có thể sửa lỗi kép hoặc phát hiện lỗi bốn lần. Nếu mã 0000000111 đến và ta mong đợi chỉ có lỗi một hoặc hai bit, thì người nhận sẽ biết rằng bản gốc phải là 0000011111. Tuy nhiên, nếu một lỗi ba thay đổi 00000000000 thành 0000000111, thì lỗi sẽ không được sửa đúng. Hoặc, nếu ta mong đợi tất cả các lỗi này, ta có thể phát hiện chúng. Không có từ mã nào nhận được là từ mã hợp pháp, nên lỗi phải xảy ra. Rõ ràng là trong ví dụ này, ta không thể vừa sửa lỗi kép vừa phát hiện lỗi bốn lần, vì điều này đòi hỏi ta phải giải thích một từ mã nhận được theo hai cách khác nhau.

Trong ví dụ của chúng ta, nhiệm vụ giải mã bằng cách tìm ra từ mã hợp pháp gần nhất với từ mã nhận được có thể được thực hiện bằng cách kiểm tra. Thật không may, trong trường hợp tổng quát nhất, khi tất cả các từ mã cần được đánh giá là ứng cử viên, nhiệm vụ này có thể tốn thời gian tìm kiếm. Thay vào đó, các mã thực tế thường được thiết kế để có các phím tắt để tìm ra những gì có khả năng là từ mã gốc.

Tưởng tượng rằng chúng ta muốn thiết kế một mã với m bit thông điệp và r kiểm tra bit sẽ cho phép tất cả các lỗi đơn lẻ để được sửa chữa. Mỗi trong số các

/$2^{m}$
/
các thông điệp hợp pháp có n mã từ bất hợp pháp ở khoảng cách 1 từ nó. Chúng được hình thành bằng cách đảo ngược một cách có hệ thống từng bit trong n bit mã từ được hình thành từ nó. Như vậy, mỗi bit trong số các mã từ hợp pháp được tạo thành từ nó sẽ được gọi là " chuỗi ".

/$2^{m}$
/
thông điệp pháp lý yêu cầu

/$n + 1$
/
các mẫu bit dành riêng cho nó. Vì tổng số các mẫu bit là

/$2^{n}$
/
, chúng ta phải có

/$(n + 1)2^{m} \leq 2^{n}$
/
. sử dụng

/$n = m + r$
/
, yêu cầu này trở thành

$$(m + r + 1) \leq 2 ^ {r} \tag {3-1}$$

Cho

/$m$
/
, điều này đặt một giới hạn thấp hơn về số bit kiểm tra cần thiết để sửa lỗi đơn lẻ.

Trên thực tế, giới hạn dưới lí thuyết này có thể đạt được bằng một phương pháp do Hamming (1950) đề xuất. Trong các mã Hamming, các bit của đoạn mã được đánh số liên tiếp, bắt đầu bằng bit 1 ở đầu bên trái, bit 2 ở ngay bên phải, v. v. Các bit có lũy thừa 2 (1, 2, 4, 8, 16, v. v.) là các bit kiểm tra. Phần còn lại (3, 5, 6, 7, 9, v. v.) được lấp đầy bằng các bit dữ liệu m. Mô hình này được minh họa cho một mã Hamming (11,7) với 7 bit dữ liệu và 4 bit kiểm tra như hình 3-6. Mỗi bit kiểm tra buộc tổng modulo 2, hay tính chẵn lẻ, của một tập hợp các bit, bao gồm cả chính nó, phải chẵn (hoặc lẻ ). Một bit có thể được bao gồm trong nhiều tính toán bit kiểm tra. Để xem bit dữ liệu ở vị trí k đóng góp vào bit kiểm tra nào, ta viết lại k như một tổng lũy thừa 2. Chẳng hạn, một bit kiểm tra có thể được bao gồm trong một tập hợp các bit dữ liệu.

/$11 = 1 + 2 + 8$
/
và

/$29 = 1 + 4 + 8 + 16$
/
. Một bit được kiểm tra bởi chỉ những bit kiểm tra xảy ra trong bản mở rộng của nó (ví dụ: bit 11 được kiểm tra bởi các bit 1, 2 và 8). trong ví dụ, các bit kiểm tra được tính toán cho các tổng chẵn chẵn cho một thông điệp là chữ cái ASCII "A."

![](images/a6c818681c07db33d685ad55d46c7f2bacf8431ce7464e57393992f6b22482ce.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Tin nhắn 1000001"] --> B["Đã gửi từ mã"]
B --> C["Kiểm tra bit"]
C - -> D ["Kênh 0 0 1 0 0 0 0 1 0 0 1"]
D --> E["Đã nhận được từ mã"]
E --> F["Hội chứng 0 1 0 1"]
F --> G["Kiểm tra kết quả"]
G --> H["Lật bit 5"]
H --> I["Tin nhắn 1000001"]
kiểu A điền:#f9f,đột quỵ:#333
kiểu tôi điền:#f9f,đột quỵ:#333
```
</details>

Hình 3-6. Ví dụ về một mã Hamming (11, 7) sửa một lỗi đơn bit.

Cấu trúc này cho mã có khoảng cách Hamming là 3, có nghĩa là nó có thể sửa lỗi đơn (hoặc phát hiện lỗi kép) Lý do cho việc đánh số rất cẩn thận của thông điệp và kiểm tra bit sẽ trở nên rõ ràng trong việc giải mã

tiến trình. Khi một từ mã đến, người nhận thực hiện lại các tính toán bit kiểm tra, bao gồm cả giá trị của các bit kiểm tra nhận được. Chúng tôi gọi đây là kết quả kiểm tra. Nếu các bit kiểm tra đúng, thì với tổng chẵn chẵn, mỗi kết quả kiểm tra phải bằng không. Trong trường hợp này, từ mã được chấp nhận là hợp lệ.

Tuy nhiên, nếu kết quả kiểm tra không phải tất cả đều bằng 0 thì đã phát hiện ra sai số. Tập hợp các kết quả kiểm tra tạo thành hội chứng sai số được sử dụng để xác định và sửa lỗi. Trong Hình 3-6, một sai số đơn bit xảy ra trên kênh nên kết quả kiểm tra lần lượt là 0, 1, 0 và 1 cho k = 8, 4, 2 và 1. Điều này cho kết quả hội chứng 0101 hoặc 0101.

/$4 + 1 = 5$
/
. Theo thiết kế của sơ đồ, điều này có nghĩa là bit thứ năm đã bị lỗi. Việc lần lại bit không chính xác (có thể là bit kiểm tra hoặc bit dữ liệu) và loại bỏ các bit kiểm tra sẽ cho ra thông điệp chính xác của ASCII "A".

Khoảng cách Hamming rất có giá trị để hiểu mã khối, và mã Hamming được dùng trong bộ nhớ sửa lỗi. Tuy nhiên, phần lớn mạng sử dụng mã mạnh hơn. Mã thứ hai chúng ta sẽ xem là mã tích chập. Mã này là mã duy nhất chúng ta sẽ xem không phải là mã khối. Trong mã tích chập, bộ mã hóa xử lý một dãy các bit đầu vào và tạo ra một dãy các bit đầu ra. Không có kích cỡ thông điệp tự nhiên hay biên mã như trong mã khối. Đầu ra phụ thuộc vào các bit đầu vào hiện tại và trước đó. Tức là bộ mã hóa có bộ nhớ. Số bit trước đó mà đầu ra phụ thuộc được gọi là độ dài ràng buộc của mã. Mã tích chập được chỉ định theo tốc độ và độ dài ràng buộc.

Mã tích chập được sử dụng rộng rãi trong các mạng được triển khai, ví dụ, như một phần của hệ thống điện thoại di động GSM, trong liên lạc vệ tinh, và trong 802.11. Ví dụ, một mã tích chập phổ biến được trình bày trong Hình 3-7. Mã này được gọi là mã tích chập của NASA r = 1/2 và k = 7, kể từ khi nó được sử dụng lần đầu tiên cho các sứ mệnh không gian của Voyager bắt đầu từ năm 1977. Kể từ đó, nó đã được tái sử

![](images/897307403e8f965560fa8b9d03924eb7107ab77e1f576c842982cb809dd4132f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
A["Input bit"] --> B["S₁"]
B --> C["S₂"]
C --> D["S₃"]
D --> E["S₄"]
E --> F["S₅"]
F --> G["S₆"]
G --> H["Đầu ra bit 1"]
B --> I["Σ"]
C --> Tôi
D --> Tôi
E --> J["Σ"]
F --> J
G --> K["Σ"]
H --> L["Đầu ra bit 2"]
I --> M["Đầu ra bit 1"]
J --> N["Đầu ra bit 2"]
K --> O["Đầu ra bit 2"]
```
</details>

Hình 3-7. Mã tích chập nhị phân của NASA được sử dụng trong 802.11.

Trong Hình 3-7, mỗi bit đầu vào ở phía bên trái tạo ra hai bit đầu ra ở phía bên phải là tổng XOR của đầu vào và trạng thái bên trong. Vì nó liên quan đến các bit và thực hiện các phép toán tuyến tính, đây là một mã tích chập nhị phân, tuyến tính. Vì 1 bit đầu vào tạo ra 2 bit đầu ra, tỷ lệ mã là 1/2. Nó không có hệ thống vì không có bit đầu ra nào đơn giản là bit đầu vào.

Trạng thái bên trong được giữ trong sáu thanh ghi bộ nhớ. Mỗi lần một bit nhập vào, giá trị trong các thanh ghi được dịch sang phải. Lấy thí dụ, nếu 111 là đầu vào và trạng thái đầu tiên là tất cả các số không, thì trạng thái bên trong, được ghi từ trái sang phải, sẽ trở thành 100000, 110000, và 111000 sau khi bit thứ nhất, thứ hai, và thứ ba là đầu vào. Các bit đầu ra sẽ là 11, theo sau là 10, và sau đó là 01. Phải cần đến bảy lần dịch để đẩy dữ liệu đầu vào ra ngoài hoàn toàn, để nó không ảnh hưởng đến đầu ra. Chiều dài ràng buộc của mã này là k = 7.

Một mã tích chập được giải mã bằng cách tìm dãy các bit đầu vào có nhiều khả năng tạo ra dãy các bit đầu ra quan sát được (bao gồm bất kỳ sai số nào ). Đối với các giá trị nhỏ của k, điều này được thực hiện bằng một thuật toán được sử dụng rộng rãi do Viterbi phát triển (Forney, 1973 ). Thuật toán đi theo dãy quan sát, giữ lại cho mỗi bước và cho mỗi trạng thái bên trong khả dĩ dãy đầu vào có thể tạo ra dãy quan sát với ít sai số nhất. Dãy đầu vào đòi hỏi ít sai số nhất

Mã tích chập đã được phổ biến trong thực tế vì nó dễ dàng để yếu tố bất định của một bit là 0 hoặc 1 vào giải mã.Ví dụ, giả sử -1V là mức logic 0 và +1V là mức logic 1, chúng ta có thể nhận được 0,9V và -0,1V cho 2 bit. Thay vì ánh xạ các tín hiệu này đến 1 và 0 ngay lập tức, chúng ta muốn xử lý 0,9V là "rất có thể là 1" và -0,1V là "có thể là 0" và sửa dãy như một toàn thể. Phần mở rộng của thuật toán Viterbi có thể làm việc với những bất định này để cung cấp sửa lỗi mạnh hơn. Cách tiếp cận làm việc với sự bất định của một bit được gọi là giải mã quyết định mềm. Ngược lại, quyết định xem mỗi bit là 0 hoặc 1 trước khi sửa lỗi tiếp theo được gọi là giải mã quyết định cứng.

Loại mã sửa lỗi thứ ba mà chúng ta sẽ mô tả là mã Reed-Solomon. Giống như mã Hamming, mã Reed-Solomon là mã khối tuyến tính, và chúng cũng thường có hệ thống. Không giống như mã Hamming, hoạt động trên các bit riêng lẻ, mã Reed-Solomon hoạt động trên các ký hiệu m bit. Đương nhiên, toán học liên quan nhiều hơn, vì vậy chúng ta sẽ mô tả hoạt động của chúng bằng phép loại suy.

Mã Reed-Solomon dựa trên thực tế là mọi đa thức bậc n đều được xác định duy nhất bởi

/$n + 1$
/
điểm. Ví dụ: một dòng có dạng

/$ax + b$
/
Nếu một trong hai điểm bị nhận sai, chúng ta vẫn có thể khôi phục các điểm dữ liệu bằng cách nối một đường thẳng với các điểm nhận. Ba điểm sẽ nằm trên đường thẳng, và một điểm, điểm bị lỗi, sẽ không nằm trên đường thẳng. Bằng cách tìm đường thẳng, chúng ta đã sửa được lỗi.

Mã Reed-Solomon thực sự được định nghĩa là các đa thức hoạt động trên các trường hữu hạn, nhưng chúng hoạt động theo cách tương tự. Đối với các ký hiệu m-bit, các từ mã là

/$2^{m}-1$
/
dài ký hiệu. Một lựa chọn phổ biến là đặt m=8 để ký hiệu là byte. Một từ mã thì dài 255 byte. Mã (255, 233) được dùng rộng rãi; nó thêm 22 ký hiệu thừa vào 233 ký hiệu dữ liệu. Giải mã với sửa lỗi là

thực hiện với một thuật toán được phát triển bởi Berlekamp và Massey có thể thực hiện hiệu quả nhiệm vụ phù hợp cho các mã có độ dài vừa phải (Massey, 1969).

Mã Reed-Solomon được sử dụng rộng rãi trong thực tế vì đặc tính sửa lỗi mạnh mẽ của chúng, đặc biệt là đối với các lỗi bùng nổ. Chúng được sử dụng cho DSL, dữ liệu qua cáp, liên lạc vệ tinh và có lẽ phổ biến nhất trên đĩa CD, DVD và Blu-ray. Bởi vì chúng dựa trên các mã này, chúng có thể được sử dụng để xử lý các lỗi nghiêm trọng.

/$m$
/
-ký hiệu bit, lỗi bit đơn và lỗi

/$m$
/
Lỗi "-bit burst " được xử lý đơn giản như là một lỗi ký hiệu. Khi

/$2t$
/
ký hiệu thừa được thêm vào, một mã Reed-Solomon có thể sửa tới

/$t$
/
lỗi trong bất kỳ ký hiệu nào được truyền đi. Chẳng hạn, điều này có nghĩa là mã (255, 233), có 32 ký hiệu dư thừa, có thể sửa tới 16 lỗi ký hiệu. Vì các ký hiệu có thể liên tiếp và mỗi ký hiệu là 8 bit, nên có thể sửa một vụ nổ lỗi lên tới 128 bit. Tình hình còn tốt hơn nếu mô hình lỗi là một trong những sự xoá bỏ (v. d. một vết xước trên đĩa CD làm mất đi một số ký hiệu).

/$2t$
/
lỗi có thể được sửa chữa.

Mã Reed-Solomon thường được dùng kết hợp với mã khác như mã tích chập. Cách nghĩ như sau. Mã tích chập có hiệu quả trong việc xử lý lỗi bit cô lập, nhưng chúng sẽ thất bại, có thể với một loạt lỗi, nếu có quá nhiều lỗi trong luồng bit nhận được. Bằng cách thêm một mã Reed-Solomon vào trong mã tích chập, việc giải mã Reed-Solomon có thể dọn dẹp các vụ nổ lỗi, một nhiệm vụ mà nó rất tốt. Mã tổng thể sau đó cung cấp sự bảo vệ tốt chống lại cả lỗi đơn lẻ và lỗi bùng phát.

Mã sửa lỗi cuối cùng mà chúng ta sẽ đề cập đến là mã LDPC (Low-Density Parity Check-Kiểm tra tính chẵn lẻ mật độ thấp ). Mã LDPC là mã khối tuyến tính được Robert Gallagher phát minh ra trong luận án tiến sĩ của ông (Gallagher, 1962 ). Giống như hầu hết các luận án khác, chúng nhanh chóng bị lãng quên và chỉ được tái phát minh vào năm 1995 khi những tiến bộ trong công nghệ máy tính đã khiến chúng trở nên thiết thực.

Trong một mã LDPC, mỗi bit đầu ra được tạo thành chỉ từ một phần nhỏ các bit đầu vào. Điều này dẫn đến một biểu diễn ma trận của mã có mật độ 1s thấp, do đó tên cho mã. Các từ mã nhận được được giải mã bằng thuật toán xấp xỉ mà cải tiến lặp lại sự phù hợp tốt nhất của dữ liệu nhận được với một từ mã hợp pháp. Điều này sửa các lỗi.

Mã LDPC có thể ứng dụng cho các kích thước khối lớn và có khả năng sửa lỗi tuyệt vời, vượt trội so với nhiều mã khác (bao gồm cả các mã chúng ta đã xem xét) trong thực tế. Vì lý do này, chúng đang nhanh chóng được đưa vào các giao thức mới. Chúng là một phần của chuẩn phát sóng video kỹ thuật số, Ethernet 10 Gbps, mạng đường dây điện và phiên bản mới nhất của 802.11. Mong đợi sẽ thấy nhiều mã LDPC hơn trong các mạng trong tương lai.

# 3.2.2 Mã phát hiện lỗi

Mã sửa lỗi được dùng rộng rãi trên các liên kết không dây, vốn nổi tiếng ồn ào và dễ bị lỗi khi so sánh với các sợi quang. Nếu không có mã sửa lỗi, sẽ khó lấy được gì qua chúng. Tuy nhiên, trên sợi quang hay các sợi quang khác, các mã sửa lỗi sẽ không được dùng.

đồng chất lượng cao, tỷ lệ lỗi thấp hơn nhiều, vì vậy phát hiện lỗi và truyền lại thường hiệu quả hơn ở đó để xử lý các lỗi thỉnh thoảng.

Chúng ta sẽ kiểm tra ba mã phát hiện lỗi khác nhau. Tất cả chúng đều là các mã khối tuyến tính, có hệ thống:

1. Sự ngang bằng.   
2. Tổng kiểm tra.   
3. Kiểm tra dự phòng theo chu kỳ (CRC).

Để thấy chúng có thể hiệu quả hơn các mã sửa lỗi như thế nào, hãy xem xét mã phát hiện lỗi đầu tiên, trong đó một bit chẵn lẻ được thêm vào dữ liệu. Bit chẵn lẻ được chọn sao cho số 1 bit trong bộ mã là chẵn (hoặc lẻ ). Làm như vậy tương đương với tính bit chẵn lẻ (chẵn) như tổng modulo 2 hay XOR của các bit dữ liệu. Chẳng hạn, khi 1011010 được gửi với chẵn lẻ, một bit được thêm vào cuối để thành 10110100. Với chẵn lẻ, 1011010 trở thành 10110101. Một mã có một bit chẵn lẻ có khoảng cách là 2, vì bất kỳ lỗi đơn-bit nào cũng tạo ra một bộ mã có chẵn lẻ sai. Điều này có nghĩa là nó có thể phát hiện lỗi đơn-bit.

Xem xét một kênh mà trên đó các lỗi được cô lập và tỷ lệ lỗi là

/$10^{-6}$
/
mỗi bit. Có vẻ như tỷ lệ lỗi rất nhỏ, nhưng tốt nhất là một tỷ lệ hợp lý cho một dây cáp dài. Các liên kết LAN điển hình cung cấp tỷ lệ lỗi bit là

/$10^{-10}.2$
/
Hãy đặt kích thước khối là 1000 bit. Để cung cấp sự sửa chữa sai số cho các khối 1000 bit, chúng ta biết từ phương trình (3-1) rằng cần 10 bit kiểm tra. Như vậy, một megabit dữ liệu sẽ đòi hỏi 10.000 bit kiểm tra. Để chỉ phát hiện một khối có sai số 1 bit, một bit chẵn lẻ trên mỗi khối là đủ. Cứ sau 1000 khối, một khối sẽ được phát hiện là sai số và một khối dư (1001 bit) sẽ phải được truyền đi để sửa sai số. Tổng chi phí cho phương pháp phát hiện và truyền lại sai số chỉ là 2001 bit trên một megabit dữ liệu, so với 10.000 bit cho một mã Hamming.

Một khó khăn với sơ đồ này là một bit chẵn lẻ chỉ có thể phát hiện một cách đáng tin cậy một lỗi đơn-bit trong khối. Nếu khối bị xén đi một cách tệ hại bởi một lỗi nổ dài, xác suất để phát hiện lỗi chỉ là 0,5, điều này khó mà chấp nhận được. Tỷ lệ có thể được cải thiện đáng kể nếu mỗi khối được gửi được coi như một ma trận hình chữ nhật rộng n bit và cao k bit. Bây giờ, nếu chúng ta tính toán và gửi một bit chẵn lẻ cho mỗi hàng, thì các lỗi lên đến k bit sẽ được phát hiện một cách đáng tin cậy miễn là có nhiều nhất một lỗi trong mỗi hàng.

Tuy nhiên, có một điều khác chúng ta có thể làm để bảo vệ tốt hơn chống lại lỗi bùng nổ: chúng ta có thể tính toán các bit chẵn lẻ trên dữ liệu theo một thứ tự khác với thứ tự mà các bit dữ liệu thực sự được truyền qua kênh truyền thông. Làm như vậy được gọi là interleaving (tạm dịch: chuyển tiếp ). Trong trường hợp này, chúng ta sẽ tính toán một bit chẵn lẻ cho mỗi cột n và gửi tất cả các bit dữ liệu theo k hàng, gửi các hàng từ trên xuống dưới và các bit trong mỗi hàng từ trái sang phải như bình thường. Ở hàng cuối cùng, chúng ta gửi n bit chẵn lẻ. Thứ tự truyền này được minh họa trong Hình 3-8 cho n = 7 và k = 7.

![](images/47ca5d3d5a4d0ae223480057ddfe1f10aa77359aaca58b344e67c55b409cc3bc.jpg)

<chi tiết>
<summary>text_image</summary>

N 1001110
e 1100101
t 1110100
w 1110111
o 1101111
r 1110010
k 1101011
↓↓↓↓↓↓↓↓
↓↓↓↓↓↓↓↓
1011110
bit chẵn lẻ
Truyền tải
đặt hàng
Kênh
N 1001110
c 1100011
l 1101100
w 1110111
o 1101111
r 1110010
k 1101011
↓↓↓↓↓↓↓↓
↓↓↓↓↓↓↓↓
Lỗi chẵn lẻ
</details>

Hình 3-8. Bỏ qua các bit chẵn lẻ để phát hiện lỗi nổ.

Chuyển tiếp là một kỹ thuật chung để chuyển đổi một mã phát hiện (hoặc sửa) các lỗi cô lập thành một mã phát hiện (hoặc sửa) các lỗi bùng nổ. Trong Hình 3-8, khi xảy ra một lỗi bùng nổ có chiều dài n = 7, các bit bị lỗi được trải rộng trên các cột khác nhau. (Một lỗi bùng nổ không ngụ ý rằng tất cả các bit đều sai; nó chỉ ngụ ý rằng ít nhất các bit đầu tiên và cuối cùng đều sai. Trong Hình 3-8, 4 bit được lật trên một phạm vi 7 bit.) Tối đa

Một sự bùng nổ về chiều dài

/$n + 1$
/
sẽ không bị phát hiện, tuy nhiên, nếu bit đầu tiên bị đảo ngược, bit cuối cùng bị đảo ngược, và tất cả các bit khác đều đúng. Nếu khối bị cắt xén một cách tệ hại bởi một vụ nổ dài hoặc bởi nhiều vụ nổ ngắn hơn, xác suất mà bất kỳ cột nào trong n cột sẽ có tính chẵn lẻ chính xác một cách tình cờ là 0,5, vì vậy xác suất một khối sai được chấp nhận khi nó không nên là

/$2^{-n}$
/
.

Loại mã phát hiện lỗi thứ hai, checksum, có quan hệ gần gũi với nhóm các bit chẵn lẻ. Từ "checksum" thường được dùng để chỉ một nhóm các bit kiểm tra liên kết với một thông điệp, bất kể các bit đó được tính toán như thế nào. Một nhóm các bit chẵn lẻ là một ví dụ của checksum. Tuy nhiên, có những checksum khác mạnh hơn dựa trên tổng các bit dữ liệu đang chạy của thông điệp. Checksum thường được đặt ở cuối thông điệp, như là phần bù của hàm tổng. Bằng cách này, các lỗi có thể được phát hiện bằng cách tổng tất cả các mã nguồn nhận được, cả hai bit dữ liệu và checksum. Nếu kết quả là không, không có lỗi nào được phát hiện.

Một ví dụ về tổng kiểm là tổng kiểm tra Internet 16-bit được dùng trên mọi gói tin Internet như một phần của giao thức IP (Braden et al. , 1988 ). Tổng kiểm này là tổng các bit thông điệp chia thành các từ 16-bit. Vì phương pháp này hoạt động trên các từ chứ không phải trên các bit, như trong tính chẵn lẻ, các lỗi mà không thay đổi tính chẵn lẻ vẫn có thể thay đổi tổng và được phát hiện. Ví dụ, nếu bit có thứ tự thấp nhất trong hai từ khác nhau được lật từ 0 sang 1, một kiểm tra chẵn lẻ trên các bit này sẽ không phát hiện ra lỗi. Tuy nhiên, hai số 1 sẽ được thêm vào tổng kiểm tra 16-bit để cho kết quả khác. Sai số sau đó có thể được phát hiện.

Tổng kiểm tra Internet được tính toán trong số học bổ sung thay vì là modulo

/$2^{16}$
/
Trong số học bổ sung của một số, một số âm là bổ sung bitwise của đối tác dương của nó. Các máy tính hiện đại thường sử dụng số học bổ sung của hai, trong đó một số âm là bổ sung của một cộng với một. Trên một máy tính bổ sung của hai, tổng bổ sung của một số tương đương với lấy tổng modulo

/$2^{16}$
/
và thêm bất kỳ tràn nào của các bit bậc cao trở lại vào các bit bậc thấp. Thuật toán này cho độ bao phủ dữ liệu đồng đều hơn bởi các bit tổng kiểm tra. Nếu không, hai bit bậc cao có thể được thêm vào, tràn vào, và bị mất mà không thay đổi tổng. Cũng có một lợi ích khác. Phần bù của một có hai biểu diễn bằng không, tất cả các số 0 và tất cả các số 1. Điều này cho phép một giá trị (ví dụ, tất cả các số 0) chỉ ra rằng không có tổng kiểm tra, mà không cần một trường khác.

Trong nhiều thập kỷ, người ta luôn giả định rằng các khung được kiểm tra tổng có chứa các bit ngẫu nhiên. Tất cả các phân tích về thuật toán kiểm tra tổng đều được thực hiện theo giả định này. Kiểm tra dữ liệu thực của Partridge et al. (1995) đã cho thấy giả định này là khá sai. Hệ quả là, trong một số trường hợp, các lỗi không bị phát hiện phổ biến hơn nhiều so với những gì người ta nghĩ trước đây.

Đặc biệt, kiểm tra tổng thể Internet rất hiệu quả và đơn giản, nhưng trong một số trường hợp nó bảo vệ yếu, chính xác vì nó là một tổng đơn giản. Nó không phát hiện việc xóa hay thêm dữ liệu bằng không, cũng không hoán đổi các phần của thư, và nó bảo vệ yếu chống lại các liên kết thư trong đó các phần của hai gói tin được ghép lại với nhau. Những lỗi này có vẻ rất khó xảy ra bởi các tiến trình ngẫu nhiên, nhưng chúng chỉ là loại lỗi có thể xảy ra với phần cứng có lỗi.

Một lựa chọn tốt hơn là kiểm tra tổng thể của Fletcher (Fletcher, 1982 ). Nó bao gồm một thành phần vị trí, thêm tích của dữ liệu và vị trí của nó vào tổng đang chạy. Điều này cung cấp khả năng phát hiện mạnh hơn các thay đổi về vị trí của dữ liệu.

Mặc dù hai lược đồ trước đôi khi có thể thích hợp ở các lớp cao hơn, nhưng trong thực tế, một loại mã phát hiện lỗi thứ ba mạnh hơn đang được sử dụng rộng rãi ở lớp liên kết: CRC (Cyclic redundancy Check ), còn được gọi là mã đa thức. Các mã đa thức dựa trên việc xử lí các chuỗi bit như là biểu diễn của các đa thức chỉ có hệ số 0 và 1. Một khung k-bit được coi như danh sách hệ số cho một đa thức có k số hạng, dao động từ 0 đến 1.

/$x^{k-1}$
/
đến

/$x^{0}$
/
. Một đa thức như vậy được gọi là bậc k-1. Bit bậc cao (bên trái) là hệ số của

/$x^{k-1}$
/
, bit tiếp theo là hệ số của

/$x^{k-2}$
/
Ví dụ, 110001 có 6 bit và do đó biểu diễn một đa thức sáu số hạng với các hệ số 1, 1, 0, 0, 0, và

/$1:1x^{5} + 1x^{4} + 0x^{3} + 0x^{2} + 0x^{1} + 1x^{0}$
/
.

Số học đa thức được thực hiện theo mô đun 2, theo các quy tắc của lý thuyết trường đại số.Nó không có mang cho phép cộng hoặc mượn cho phép trừ.Cả cộng và trừ đều giống hệt nhau với OR loại trừ.Ví dụ:

$$\begin{array}{c c c c} 1 0 0 1 1 0 1 1 & 0 0 1 1 0 0 1 1 & 1 1 1 1 0 0 0 0 & 0 1 0 1 0 1 0 1 \\ +   1 1 0 0 1 0 1 0 & +   1 1 0 0 1 1 0 1 & -   1 0 1 0 0 1 1 0 & -   1 0 1 0 1 1 1 1 \\ \hline \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & - \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -     \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & \underline {{\quad}} & \underline {{\quad}} \\ \hline \underline {} & \underline {{\quad}} & {\overline {{\quad}}} & {\overline {{\quad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\quad}}} & {\overline {{\quad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\quad}}} & {\overline {{\quad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\quad}}} & {\overline {{\quad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\qquad}}} & {\overline {{\qquad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\qquad}}} & {\overline {{\qquad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\qquad}}} & {\overline {{\qquad}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\qquad}}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q�}}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q�}}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q�}}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} & {\overline {{\q�}}} ^ {2} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} ^ {2} & {\overline {{\q�}}} ^ {2} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} ^ {2} & {\overline {{\q�}}} ^ {2} \\ \hline \underline {} & {\overline {{\quad}}} & {\overline {{\q� }}} ^ {2} & {\overline {{\q�}}} ^ {2} \\ \hline (\text {空}) = (x) ^ {2} + (y) ^ {2}, y = (x) ^ {2} + (y) ^ {2}. \\ (\text {空}) = (x) ^ {2} + (y) ^ {2}. \\ (\text {空}) = (x) ^ {2} + (y) ^ {2}. \\ (\text {空}) = (x) ^ {2} + (y) ^ {2}. \\ (\text {空}) = (x) ^ {2} + (y) ^ {2}. \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x) ^ {2} + (y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2} + y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (\text {空}) = (x. ^ {2}, y). \\ (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (- x, y) = (- x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ x, y), (+ x, y) = (+ s, s) \\ (- s, s) = (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s) = (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s), (- s, s) = (- s, s), (- s, s), (- s, s), (- s, s), (- s, t) \\ (- s, t) = (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t) = (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t), (- s, t) = (- s, t), (- s, t), (- s, t), (- s, t), (- s, t) = (-s, t). \\ (- x, y) = (- x, y). \\ (\text {空}) = (\text {空}) _ {(x)} + (\text {空}) _ {(y)} + (\text {空}) _ {(z)} + (\text {空}) _ {(t)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(w)} + (\text {空}) _ {(x)} + (\text {空}) _ {(y)} + (\text {空}) _ {(z)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(w)} + (\text {空}) _ {(x)} + (\text {空}) _ {(y)} + (\text {空}) _ {(z)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(w)} + (\text {空}) _ {(z)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(w)} + (\text {空}) _ {(x)} + (\text {空}) _ {(y)} + (\text {空}) _ {(z)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(z)} + (\text {空}) _ {(u)} + (\text {空}) _ {(v)} + (\text {空}) _ {(z)}, (+ x) _ {(x)}, (+ x) _ {(y)}, (+ x) _ {(z)}, (+ x) _ {(u)}, (+ x) _ {(v)}, (+ x) _ {(w)}, (+ x) _ {(x)}, (+ x) _ {(y)}, (+ x) _ {(z)}, (+ x) _ {(u)}, (+ x) _ {(v)}, (+ x) _ {(z)}, (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}, (+ u) _ {(w)}, (+ u) _ {(x)}, (+ u) _ {(v)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}, (+ u) _ {(w)}, (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}, (+ u) _ {(w)}, (+ u) _ {(x)}, (+ u) _ {(v)}, (+ u) _ {(z)} + ((u)) _ {(x)}, ((u)) _ {(y)}, ((u)) _ {(z)}, ((u)) _ {(u)}, ((u)) _ {(z)}, ((u)) _ {(x)}, ((u)) _ {(y)}, ((u)) _ {(z)}, ((u)) _ {(u)}, ((u)) _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}, (+ u) _ {(w)}, (+ u) _ {(x)}, (+ u) _ {(v)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}, (+ u) _ {(w)}, (+ u) _ {(x)}, (+ u) _ {(v)}, (+ u) _ {(z)}, (+ u) _ {(u)}, (+ u) _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u _ {(z)}, (+ u _ {(u)}, (+ u _ {(v)}, (+ u _ {(w)}, (+ u _ {(x)}, (+ u _ {(v)}, (+ u _ {(z)}, (+ u _ {(u)}, (+ u _ {(v)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u _ {(z)}, (+ u _ {(u)}, (+ u _ {(v)}, (+ u _ {(w)}, (+ u _ {(x)}, (+ u _ {(v)}, (+ u _ {(z)}, (+ u _ {(u)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u _ {(z)}, (+ u _ {(u)}, (+ u _ {(v)}, (+ u _ {(w)}, (+ u _ {(x)}, (+ u _ {(v)}, (+ u _ {(z)}. \\ (+ u) _ {(x)}, (+ u) _ {(y)}, (+ u _ {(z)}, (+ u _ {(u)}, (+ u _ {(v)}, (+ u _ {(w)}, (+ u _ {(x)}, (+ u _ {(v)}. \\ (- x / v): <   | x | > | v | > | w | > | e | > | f | > | g | > | h | > | i | > | j | > | k | > | l | > | m | > | n | > | o | > | p | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | r | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | q | > | r | > | w | > | t | > | p | | (\text {空}) = (\text {空})_ {[x ]}, (\text {空})_ {[y ]}, (\text {空})_ {[z ]}, (\text {空})_ {[a ]}, (\text {空})_ {[b ]}, (\text {空})_ {[c ]}, (\text {空})_ {[d ]}, (\text {空})_ {[e ]}, (\text {空})_ {[f ]}, (\text {空})_ {[g ]}, (\text {空})_ {[h ]}, (\text {空})_ {[i ]}, (\text {空})_ {[j ]}, (\text {空})_ {[k ]}, (\text {空})_ {[l ]}, (\text {空})_ {[m ]}, (\text {空})_ {[n ]}, (\text {空})_ {[o ]}, (\text {空})_ {[p ]}, (\text {空})_ {[q ]}, (\text {空})_ {[r ]}, (\text {空})_ {[s ]}, (\text {空})_ {[t ]}, (\text {空})_ {[u ]}, (\text {空})_ {[v ]}, (\text {空})_ {[w ]}, (\text {空})_ {[x ]}, (\text {空})_ {[y ]}, (\text {空})_ {[z ]}, (\text {空})_ {[t ]}, (\text {空})_ {[u ]}, (\text {空})_ {[v ]}, (\text {空})_ {[w ]}, (\text {空})_ {[x ]}, (\text {空})_ {[y ]}, (\text {空})_ {[z ]}, (\text {空})_ {[u ]}, (\text {空})_ {[v ]}, (\text {空})_ {[z ]}, (\text {空})_ {[u ]}, (\text {空})_ {[v ]}, (\text {-}$$

Phép chia dài được thực hiện chính xác như trong nhị phân trừ việc phép trừ lại được thực hiện theo modulo 2. một ước được gọi là "đi vào" một số bị chia nếu số bị chia có số bit bằng số bị chia.

Khi sử dụng phương pháp mã đa thức, người gửi và người nhận phải thoả thuận về một đa thức sinh,

/$G(x)$
/
, trước. Cả hai bit bậc cao và bậc thấp của bộ sinh phải bằng 1. Để tính CRC cho một số frame có m bit tương ứng với đa thức

/$M(x)$
/
, khung phải dài hơn đa thức sinh.Ý tưởng là thêm một CRC vào cuối khung sao cho đa thức được biểu diễn bởi khung tổng kiểm có thể chia hết cho

/$G(x)$
/
. Khi máy nhận được khung kiểm tra, nó sẽ cố gắng chia nó cho

/$G(x)$
/
. Nếu còn số dư thì có lỗi truyền tải.

Thuật toán tính CRC như sau:

1. Gọi r là bậc của

/$G(x)$
/
. Phụ thêm r bit thứ 0 vào cuối thứ tự thấp của frame để nó chứa

/$m + r$
/
bits và tương ứng với đa thức

/$x^{r} M(x)$
/
.   
2. Chia chuỗi bit tương ứng với

/$G(x)$
/
vào chuỗi bit tương ứng với

/$x^{r} M(x)$
/
, sử dụng phép chia modulo 2.   
3. Trừ đi phần còn lại (luôn là r hoặc ít hơn bit) từ chuỗi bit tương ứng với

/$x^{r}M(x)$
/
sử dụng phép trừ modulo 2. Kết quả là hệ quy chiếu tổng kiểm tra sẽ được truyền đi. Gọi đa thức của nó là

/$T(x)$
/
.

Hình 3-9 minh họa cách tính toán cho khung 110101111 sử dụng máy phát điện

/$G(x) = x^4 + x + 1$
/
.

Phải rõ ràng rằng

/$T(x)$
/
chia hết (modulo 2) cho

/$G(x)$
/
. Trong bất kỳ phép chia nào, nếu bạn lấy số bị chia trừ đi số dư, phần còn lại sẽ chia hết cho số chia. Ví dụ, trong cơ số 10, nếu bạn chia 210.278 cho 10.941, phần dư sẽ là 2399. Nếu sau đó bạn lấy 210.278 trừ đi 2399, phần còn lại (207.879) sẽ chia hết cho 10.941.

Bây giờ chúng ta hãy phân tích sức mạnh của phương pháp này. Những loại lỗi nào sẽ được phát hiện? Tưởng tượng rằng một lỗi truyền xảy ra, do đó, thay vì chuỗi bit cho

/$T(x)$
/
đang đến,

/$T(x) + E(x)$
/
đến. Mỗi 1 bit trong

/$E(x)$
/
tương ứng với một bit đã bị đảo ngược. Nếu có k bit trong

/$E(x)$
/
, k lỗi bit đơn đã xảy ra. Một lỗi bùng nổ đơn được đặc trưng bởi một số 1 ban đầu, một hỗn hợp của các số 0 và 1, và một số 1 cuối cùng, với tất cả các bit khác là 0.

Khi nhận được khung kiểm tra tổng, người nhận chia nó cho

/$G(x)$
/
; tức là nó tính toán

/$[T(x) + E(x)]/G(x)$
/
.

/$T(x)/G(x)$
/
là 0, do đó, kết quả tính toán là đơn giản

/$E(x)/G(x)$
/
. Những sai số xảy ra tương ứng với đa thức chứa

/$G(x)$
/
như một yếu tố sẽ trượt qua; tất cả các lỗi khác sẽ được bắt.

Nếu có lỗi một bit,

/$E(x) = x^{i}$
/
, nơi tôi xác định bit nào là sai. Nếu

/$G(x)$
/
chứa hai hay nhiều số hạng, nó sẽ không bao giờ được chia cho

/$E(x)$
/
, do đó tất cả các lỗi bit đơn sẽ được phát hiện.

![](images/abf4f1e1d03718d070ef5b5af093fd07d56375b65edd9057cc753c5a628428dc.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Hình khung truyền tải: 1 1 0 1 0 1 1 1 1 1"] - -> B ["Người tạo: 1 0 0 1 1"]
B - - > C ["Khung: 1 1 0 1 0 1 1 1 1"]
C --> D["Thương (vứt đi)"]
D --> E["Khung có bốn số 0 được thêm vào"]
E --> F["Phần dư"]
F --> G["Khung có bốn số 0 được thêm vào trừ phần còn lại"]
G - - > H ["Hệ quy chiếu: 1 1 0 1 0 1 1 1 1 0 0 1 0"]
H --> I["Khung có bốn số 0 được thêm vào"]
```
</details>

Hình 3-9. Ví dụ tính toán CRC.

Nếu có hai lỗi bit đơn bị cô lập,

/$E(x) = x^{i} + x^{j}$
/
, với i > gì. Hoặc, nó có thể được viết là

/$E(x) = x^{j}(x^{i-j} + 1)$
/
. Nếu chúng ta cho rằng

/$G(x)$
/
không chia hết cho x, một điều kiện đủ để tất cả các sai số kép được phát hiện là

/$G(x)$
/
không chia

/$x^{k} + 1$
/
cho bất kỳ k nào đến giá trị tối đa của i-j (tức là, đến độ dài khung tối đa). đơn giản, đa thức bậc thấp mà cung cấp bảo vệ cho các khung dài được biết đến.Ví dụ,

/$x^{15} + x^{14} + 1$
/
sẽ không chia

/$x^{k} + 1$
/
với mọi giá trị k dưới 32.768.

Nếu có một số lẻ bit bị lỗi,

/$E(X)$
/
chứa một số lẻ các thuật ngữ (ví dụ:

/$x^{5} + x^{2} + 1$
/
, nhưng không phải

/$x^{2} + 1$
/
Điều thú vị là không có đa thức nào có số số hạng lẻ.

/$x + 1$
/
là một yếu tố trong hệ thống mô-đun 2. Bằng cách tạo ra các mô-đun mô-đun 2, các mô-đun mô-đun 2 được tạo ra từ các mô-đun mô-đun 2.

/$x + 1$
/
một hệ số của

/$G(x)$
/
, chúng ta có thể bắt tất cả các lỗi với một số lẻ bit đảo ngược. Theo thống kê, chỉ riêng điều đó đã bắt được một nửa trường hợp.

Cuối cùng, và quan trọng, một mã đa thức với r kiểm tra bit sẽ phát hiện tất cả các lỗi nổ có độ dài

/$\leq r$
/
. Một lỗi bùng nổ có độ dài k có thể được biểu diễn bằng

/$x^{i}(x^{k-1} + \ldots + 1)$
/
, nơi tôi xác định khoảng cách từ đầu bên phải của khung nhận được đến vị trí của chớp. Nếu

/$G(x)$
/
chứa một

/$x^{0}$
/
term, nó sẽ không có

/$x^{i}$
/
như là một yếu tố, vì vậy nếu mức độ của biểu thức trong ngoặc đơn là nhỏ hơn mức độ của

/$G(x)$
/
, số dư không bao giờ bằng 0.

Nếu độ dài cụm là

/$r + 1$
/
, phần dư của phép chia cho

/$G(x)$
/
sẽ bằng không khi và chỉ khi vụ nổ giống hệt

/$G(x)$
/
. Theo định nghĩa của một vụ nổ, các bit đầu tiên và cuối cùng phải là 1, vì vậy việc nó có khớp hay không phụ thuộc vào các bit trung gian r-1. Nếu tất cả các tổ hợp được coi là có khả năng như nhau, xác suất một khung không chính xác như vậy được chấp nhận là hợp lệ là

/$1/2^{r-1}$
/
.

Nó cũng có thể được hiển thị rằng khi một lỗi nổ dài hơn

/$r + 1$
/
bit xảy ra hoặc khi nhiều chớp tắt xảy ra, xác suất một frame xấu đi qua mà không bị chú ý là

/$\frac{1}{2}r$
/
, giả sử rằng tất cả các mẫu bit đều có khả năng như nhau.

Một số đa thức đã trở thành chuẩn quốc tế.Đại thức được sử dụng trong IEEE 802 theo ví dụ của Ethernet và là

$$x ^ {3 2} + x ^ {2 6} + x ^ {2 3} + x ^ {2 2} + x ^ {1 6} + x ^ {1 2} + x ^ {1 1} + x ^ {1 0} + x ^ {8} + x ^ {7} + x ^ {5} + x ^ {4} + x ^ {2} + x ^ {1} + 1$$

Trong số các thuộc tính mong muốn khác, nó có thuộc tính phát hiện tất cả các vụ nổ có độ dài ít hơn hoặc bằng 32 và tất cả các vụ nổ ảnh hưởng đến một số lẻ bit. Nó đã được sử dụng rộng rãi từ những năm 1980. Tuy nhiên, điều này không có nghĩa nó là lựa chọn tốt nhất. Sử dụng một tìm kiếm tính toán toàn diện, Castagnoli et al. (1993) và Koopman (2002) đã tìm thấy các CRC tốt nhất. Những CRC này có khoảng cách Hamming

Mặc dù việc tính toán CRC có vẻ phức tạp, nhưng dễ dàng tính toán và xác minh CRC trong phần cứng bằng các mạch đăng ký dịch chuyển đơn giản (Peterson và Brown, 1961).

# 3.3 GIAO THỨC LIÊN KẾT DỮ LIỆU CƠ BẢN

Để giới thiệu chủ đề của các giao thức, chúng ta sẽ bắt đầu bằng cách xem xét ba giao thức có độ phức tạp ngày càng tăng. Trước khi chúng ta xem xét các giao thức, nó là hữu ích để làm rõ một số giả định bên dưới mô hình giao tiếp.

# 3.3.1 Giả định đơn giản hóa ban đầu

Quá trình độc lập. Để bắt đầu, chúng ta giả định rằng lớp vật lý, lớp liên kết dữ liệu và lớp mạng là các quá trình độc lập giao tiếp bằng cách truyền tin nhắn qua lại. Một cách thực hiện phổ biến được hiển thị trong Hình 3-10. Quá trình lớp vật lý và một số quá trình lớp liên kết dữ liệu chạy trên phần cứng chuyên dụng gọi là NIC (Thẻ giao diện mạng). phần còn lại của quá trình lớp liên kết và quá trình lớp mạng chạy trên CPU chính như một phần của hệ điều hành, với phần mềm cho

Trong một số trường hợp, việc xem xét ba lớp như các quy trình riêng biệt sẽ làm cho cuộc thảo luận về mặt khái niệm trở nên rõ ràng hơn và cũng nhằm nhấn mạnh tính độc lập của các lớp.

![](images/bbb7271d34d96b70974e9a2c5e0fea735b90c979f6cb165ae82c3992efcbe1c5.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Ứng dụng"] --> B["Mạng"]
B --> C["Liên kết"]
C --> D["PHY"]
D --> E["Cáp (trung bình)"]
F["Máy tính"] --> A
G["Hệ điều hành"] --> B
H["Driver"] --> C
I["Thẻ giao diện mạng (NIC)"] --> D
```
</details>

Hình 3-10. Việc triển khai các lớp vật lý, liên kết dữ liệu và mạng.

Giao tiếp một chiều. Một giả định quan trọng khác là máy A muốn gửi một dòng dữ liệu dài tới máy B, sử dụng một dịch vụ đáng tin cậy, hướng đến kết nối. Sau này, chúng ta sẽ xem xét trường hợp B cũng muốn gửi dữ liệu tới A cùng một lúc. A được giả định là có một nguồn dữ liệu vô hạn sẵn sàng để gửi và không bao giờ phải chờ dữ liệu được tạo ra. Thay vào đó, khi lớp liên kết dữ liệu của A yêu cầu dữ liệu, lớp mạng luôn có thể tuân thủ ngay lập tức. (Chức năng hạn chế này cũng sẽ được bỏ qua sau này).

Máy móc và quy trình đáng tin cậy. Chúng tôi cũng giả định rằng máy móc không bị hỏng. Nghĩa là, các giao thức này xử lý các lỗi liên lạc, nhưng không phải các vấn đề gây ra bởi máy tính bị hỏng và khởi động lại.

Theo như lớp liên kết dữ liệu có liên quan, gói tin được truyền qua giao diện đến nó từ lớp mạng là dữ liệu thuần tuý, mà mỗi bit sẽ được gửi đến lớp mạng của đích.Thực tế là lớp mạng của đích có thể giải thích một phần của gói tin như là một header không liên quan đến lớp liên kết dữ liệu.

# 3.3.2 Truyền và nhận cơ bản

Khi lớp liên kết dữ liệu chấp nhận một gói tin từ lớp mạng tại người gửi, nó gói gói tin trong một khung bằng cách thêm một tiêu đề liên kết dữ liệu và đoạn giới thiệu vào nó (xem Hình 3-1 ). Như vậy, một khung bao gồm một gói tin nhúng, một số thông tin điều khiển (trong tiêu đề) và một tổng kiểm tra (trong đoạn giới thiệu ). Khung này sau đó được truyền đến lớp liên kết dữ liệu trên máy khác. Chúng ta sẽ giả định rằng có tồn tại các thủ tục thư viện thích hợp để \ " lớp vật lý\ " gửi một khung và từ \ " lớp vật lý\ " nhận một khung. Các thủ tục này tính toán và phụ thêm hoặc kiểm tra tổng kiểm tra (thường được thực hiện trong phần cứng) để chúng ta không cần phải lo lắng về việc có một gói tin hay không.

Chúng có thể sử dụng thuật toán CRC đã thảo luận trong phần trước.

Ban đầu, bộ nhận không có gì để làm. Nó chỉ ngồi chờ điều gì đó xảy ra. Trong các giao thức ví dụ trong suốt chương này, chúng ta sẽ chỉ ra rằng lớp liên kết dữ liệu đang chờ điều gì đó xảy ra bằng cách gọi thủ tục chờ đợi sự kiện (& sự kiện).

Khi một khung đến máy nhận, máy nhận tính tổng kiểm tra. Nếu tổng kiểm tra trong khung không đúng (tức là có lỗi truyền), lớp liên kết dữ liệu được thông báo (event = cksum\err). Nếu khung đến không bị hư hại, lớp liên kết dữ liệu cũng được thông báo (event = frame\ arrival) để nó có thể có được khung để kiểm tra sử dụng từ lớp vật lý. Ngay khi lớp liên kết dữ liệu nhận đã có một khung không bị hư hại, nó kiểm tra thông tin điều khiển trong tiêu đề, và nếu mọi thứ đều ổn, chuyển phần gói tin cho lớp mạng. Trong mọi trường hợp, không có tiêu đề khung nào được đưa cho lớp mạng.

Có một lý do chính đáng tại sao lớp mạng không bao giờ được đưa ra bất kỳ phần nào của tiêu đề khung: để giữ cho các giao thức liên kết mạng và dữ liệu hoàn toàn tách biệt. Miễn là lớp mạng không biết gì về giao thức liên kết dữ liệu hoặc định dạng khung, những điều này có thể được thay đổi mà không cần thay đổi phần mềm của lớp mạng. Điều này xảy ra bất cứ khi nào một NIC mới được cài đặt trong máy tính. Cung cấp một giao diện cứng nhắc giữa các lớp liên kết mạng và dữ liệu sẽ đơn giản hóa rất nhiều nhiệm vụ thiết kế vì các giao thức truyền thông trong các lớp khác nhau có thể phát triển độc lập.

Hình 3-11 cho thấy một số khai báo (trong C) chung cho nhiều giao thức sẽ thảo luận sau. Ở đây có 5 cấu trúc dữ liệu được định nghĩa: boolean, seq\ nr, packet, frame\ type, và frame. Boolean là một kiểu được liệt kê và có thể lấy giá trị đúng và sai. Seq\ nr là một số nguyên nhỏ được dùng để đánh số các frame để chúng ta có thể phân biệt chúng. Những số dãy này chạy từ 0 đến và bao gồm MAX\ SEQ, được định nghĩa trong mỗi giao thức cần nó. Packet là đơn vị thông tin trao đổi giữa lớp mạng và lớp liên kết dữ liệu trên cùng một máy, hoặc giữa các lớp mạng ngang hàng. Trong mô hình của chúng ta, nó luôn luôn chứa MAX\ PKT byte, nhưng thực tế hơn nó có độ dài thay đổi.

Một frame có bốn trường: kind, seq, ack, và info, ba trường đầu chứa thông tin điều khiển và trường cuối chứa dữ liệu thực tế cần truyền.Các trường điều khiển này được gọi chung là frame header.

```c
# define MAX PKT 1024 /* xác định kích cỡ gói tin tính bằng byte */
typedef enum {false, true} boolean;    /*kiểu boolean*/
typedef (đánh máy) không ký số thứ tự tập tin int seq nr; /* dãy số hoặc số ack */
cấu trúc typedef {dữ liệu ký tự không dấu [MAX PKT];} gói tin; /* định nghĩa gói tin */
typedef enum {data, ack, nak} khung kiểu; /* định nghĩa kiểu kiểu */

typedef cấu trúc {
khung kiểu kiểu; /* khung được vận chuyển trong lớp này */
seq nr seq; / * khung hình gì vậy? */
seq_nr ack;    /* số thứ tự */
thông tin gói;    /*số xác nhận */
} khung;
/* Chờ một sự kiện xảy ra; trả lại loại của nó trong sự kiện. */
void wait_for_event(event_type *event);

/* Lấy một gói tin từ lớp mạng để truyền trên kênh. */
void from_network_layer(gói *p);

/* Chuyển thông tin từ khung nhập về lớp mạng. */
void to_network_layer(gói *p);

/* Đi lấy một khung nhập cảnh từ lớp vật lý và sao chép nó vào r. */
void from_physical_layer(frame *r);

/* Chuyển khung tới lớp vật lý để truyền. */
void to_physical_layer(frame *s);

/* Bắt đầu đồng hồ chạy và bật sự kiện quá giờ. */
void start_timer(seq_nr k);

/* Dừng đồng hồ và tắt sự kiện quá giờ. */
void stop_timer(seq_nr k);

/* Khởi chạy bộ đếm thời gian phụ trợ và bật sự kiện ack timeout. */
void start_ack_timer(void);

/* Dừng bộ đếm thời gian phụ trợ và tắt sự kiện ack timeout. */
void stop_ack_timer(void);

/* Cho phép lớp mạng gây ra sự kiện sẵn sàng lớp mạng. */
void Enable_network_layer(void);

/* Cấm lớp mạng gây ra sự kiện sẵn sàng lớp mạng. */
void vô hiệu hóa_network_layer(void);

/* Macro inc được mở rộng trực tiếp: tăng k vòng tròn. */
# define inc (k) nếu (k < MAX SEQ) k = k + 1; nếu không k = 0
```  
Hình 3-11. Một số định nghĩa cần thiết trong các giao thức để làm theo. Những định nghĩa này nằm trong giao thức tập tin. h.

Trường loại cho biết liệu có dữ liệu nào trong frame hay không, bởi vì một số giao thức phân biệt các frame chỉ chứa thông tin điều khiển với các frame chứa dữ liệu.Trường seq và ack được sử dụng cho các dãy số và các acknowledgement, tương ứng; cách sử dụng chúng sẽ được mô tả chi tiết hơn sau.

Trường thông tin của khung dữ liệu chứa một gói tin riêng lẻ; trường thông tin của khung điều khiển không được dùng. Một sự thực hiện thực tế hơn sẽ dùng trường thông tin có độ dài thay đổi, bỏ qua nó hoàn toàn cho các khung điều khiển.

Một lần nữa, cần phải hiểu mối quan hệ giữa gói tin và frame (xem hình 3-1 ). Lớp mạng xây dựng một gói tin bằng cách lấy một thông điệp từ lớp vận chuyển và thêm tiêu đề layer mạng vào nó. Gói tin này được chuyển đến lớp liên kết dữ liệu để đưa vào trường thông tin của frame đi. Khi frame đến đích, lớp liên kết dữ liệu tách gói tin từ frame và chuyển gói tin đến layer mạng. Bằng cách này, lớp mạng có thể hoạt động như máy có thể trao đổi gói tin trực tiếp.

Một số thủ tục cũng được liệt kê trong Hình 3-11. Đây là những thói quen thư viện mà chi tiết của chúng phụ thuộc vào việc thực hiện và hoạt động bên trong của chúng sẽ không làm chúng ta quan tâm thêm trong những thảo luận sau. Thủ tục chờ đợi sự kiện nằm trong một vòng lặp chặt chẽ chờ đợi điều gì đó xảy ra, như đã đề cập trước đây. Các thủ tục đến mạng và từ mạng được lớp liên kết dữ liệu sử dụng để chuyển các gói tin đến lớp mạng và nhận các gói tin từ lớp mạng, tương ứng. Lưu ý rằng từ lớp vật lý và từ lớp vật lý chuyển các khung giữa lớp liên kết dữ liệu và lớp vật lý. Nói cách khác, đến mạng và từ mạng xử lý giao diện giữa các lớp 2 và 3, trong khi từ lớp vật lý và lớp vật lý xử lý giao diện giữa các lớp 1 và 2.

Trong hầu hết các giao thức, chúng ta giả định rằng kênh không đáng tin cậy và thỉnh thoảng mất toàn bộ khung hình. Để có thể phục hồi từ những tai họa như thế, lớp liên kết dữ liệu gửi phải khởi động bộ đếm thời gian nội bộ hay đồng hồ bất cứ khi nào nó gửi một khung hình. Nếu không nhận được trả lời trong một khoảng thời gian định trước nào đó, thì đồng hồ sẽ hết thời gian và lớp liên kết dữ liệu nhận được tín hiệu ngắt.

Trong giao thức của chúng ta, điều này được xử lý bằng cách cho phép thủ tục đợi sự kiện trả về sự kiện = thời gian chờ. Các thủ tục bắt đầu thời gian chờ và dừng thời gian chờ bật và tắt đồng hồ hẹn giờ. Tất nhiên, các sự kiện thời gian chờ chỉ có thể xảy ra khi đồng hồ hẹn giờ đang chạy, và trước khi gọi thời gian chờ dừng. Nó được phép rõ ràng để gọi thời gian chờ trong khi đồng hồ hẹn giờ đang chạy; một cuộc gọi như thế chỉ đơn giản đặt lại đồng hồ để gây ra thời gian chờ tiếp theo sau khi khoảng thời gian chờ hết đã trôi qua (trừ khi nó được đặt lại hoặc tắt).

Các thủ tục bắt đầu\ack\timer và dừng\ack\timer điều khiển một bộ đếm thời gian phụ trợ được sử dụng để tạo ra các lời cảm ơn trong một số điều kiện nhất định.

Thủ tục bật\ mạng\ lớp và tắt\ mạng\ lớp được dùng trong giao thức phức tạp hơn, nơi chúng ta không còn giả định rằng lớp mạng luôn luôn có gói tin cần gửi. Khi lớp liên kết dữ liệu bật lớp mạng, lớp mạng được phép ngắt khi nó có gói tin cần gửi. Chúng tôi chỉ ra điều này với event = network\ layer\ sẵn sàng. Khi lớp mạng bị tắt, nó có thể không gây ra sự kiện như thế. Bằng cách cẩn thận về thời điểm bật và tắt lớp mạng của nó, lớp liên kết dữ liệu có thể ngăn cản lớp mạng nén nó với gói tin mà nó không có không gian đệm.

Số thứ tự dãy khung luôn luôn nằm trong phạm vi 0 đến MAX\ SEQ (bao gồm ), trong đó MAX\ SEQ khác nhau cho các giao thức khác nhau. Thường cần phải nâng cao một số thứ tự bằng 1 vòng tròn (tức là MAX\ SEQ được theo sau bằng 0).

Các khai báo của Hình 3-11 là một phần của mỗi giao thức mà chúng ta sẽ thảo luận ngắn gọn. Để tiết kiệm không gian và để cung cấp một tham chiếu thuận tiện, chúng đã được trích xuất và liệt kê cùng nhau, nhưng về mặt khái niệm chúng nên được hợp nhất với chính các giao thức. Trong C, việc hợp nhất này được thực hiện bằng cách đặt các định nghĩa trong một tập tin tiêu đề đặc biệt, trong trường hợp này là giao thức.h, và sử dụng tiện ích # include của bộ tiền xử lý C để bao gồm chúng trong các tập tin giao thức

# 3.3.3 Giao thức lớp liên kết đơn giản

Trong phần này, chúng ta sẽ xem xét ba giao thức đơn giản, mỗi giao thức có thể xử lý một tình huống thực tế hơn so với giao thức trước.

# Utopia: Không kiểm soát luồng hoặc sửa lỗi

Lấy ví dụ đầu tiên, chúng ta sẽ xem xét một giao thức đơn giản nhất có thể, vì nó không lo lắng về khả năng có gì đó không ổn. Dữ liệu được truyền đi theo một hướng duy nhất. Cả hai lớp mạng truyền và nhận luôn sẵn sàng. Thời gian xử lý có thể bị bỏ qua. Không gian bộ đệm vô hạn có sẵn. Và tốt nhất là kênh liên lạc giữa các lớp liên kết dữ liệu không bao giờ làm hỏng hoặc mất khung. Giao thức hoàn toàn phi thực tế này, mà chúng ta sẽ đặt tên là "Utopia", chỉ đơn giản là hiển thị cấu trúc cơ bản mà chúng ta sẽ xây dựng. Việc thực hiện nó được hiển thị trong Hình 3-12.

Giao thức bao gồm hai thủ tục riêng biệt, một người gửi và một người nhận. Người gửi chạy trong lớp liên kết dữ liệu của máy nguồn, và người nhận chạy trong lớp liên kết dữ liệu của máy đích. Không có số thứ tự dãy hay lời cảm ơn nào được dùng ở đây, vì thế không cần MAX\ SEQ. Kiểu sự kiện duy nhất có thể là frame\ arrival (tức là sự đến của một frame không bị hư hại).

Người gửi ở trong một vòng vô hạn trong khi vòng lặp chỉ bơm dữ liệu ra dòng nhanh nhất có thể. Phần thân của vòng lặp bao gồm ba hành động: đi lấy một gói tin từ lớp mạng (luôn luôn bắt buộc ), xây dựng một khung ra bằng biến s, và gửi khung đi. Giao thức này chỉ dùng trường thông tin của khung, vì các trường khác phải làm việc với lỗi và điều khiển luồng, và không có lỗi hay hạn chế điều khiển luồng ở đây.

Đầu tiên, nó chờ đợi một cái gì đó xảy ra, khả năng duy nhất là sự xuất hiện của một khung hình không bị hư hại. Cuối cùng, khung hình đó sẽ bị hư hại.

```c
/* Giao thức 1 (Utopia) cung cấp truyền dữ liệu chỉ theo một hướng, từ người gửi đến người nhận. Kênh liên lạc được giả định là không có lỗi và người nhận được giả định là có thể xử lý tất cả các đầu vào một cách vô hạn nhanh chóng. Do đó, người gửi chỉ ngồi trong một vòng lặp bơm dữ liệu ra đường dây nhanh nhất có thể. */
typedef enum {frame_arrival} event_type;
#include "giao thức.h"
void sender1(void)
{
khung s;    /* vùng đệm cho khung gửi đi */
bộ đệm gói;    /* vùng đệm cho gói gửi đi */
while (đúng) {
from_network_layer(&buffer);    /*đi lấy gì đó để gửi*/
s.info = bộ đệm; / * sao chép nó vào s để truyền */
to_physical_layer(&s);    /* gửi nó đi */
}
/ * Ngày mai, ngày mai, ngày mai, Creeps trong nhịp điệu nhỏ bé này từ ngày này sang ngày khác đến âm tiết cuối cùng của thời gian được ghi lại.
- Macbeth, V, v */
}
void thu1(void)
{
khung r;
event kiểu sự kiện; /* được điền bằng lệnh chờ, nhưng không được dùng ở đây */
while (đúng) {
wait_for_event(&event);    /* khả năng duy nhất là frame_arrival */
from_physical_layer(&r);    /*đi lấy khung gửi đến */
tới lớp mạng (&r.info); /* chuyển dữ liệu tới lớp mạng */
}
} 
```  
Hình 3-12. Một giao thức đơn giản không tưởng.

arrives và thủ tục đợi\ event\ return, với sự kiện được đặt thành frame\ arrival (mà dù sao cũng bị bỏ qua ). Cuộc gọi đến từ\ physical\ layer loại bỏ frame mới đến khỏi bộ đệm phần cứng và đặt nó vào biến r, nơi mã nhận có thể lấy nó. Cuối cùng, phần dữ liệu được chuyển qua lớp mạng, và lớp liên kết dữ liệu được đặt lại để đợi frame tiếp theo, tạm ngưng chính nó cho đến khi frame đến.

Giao thức không tưởng là không thực tế bởi vì nó không xử lý hoặc kiểm soát dòng chảy hoặc sửa lỗi.Việc xử lý của nó gần giống với một dịch vụ không kết nối không được công nhận, dựa vào các lớp cao hơn để giải quyết những vấn đề này, mặc dù ngay cả một dịch vụ không kết nối không được công nhận cũng sẽ thực hiện một số phát hiện lỗi.

# Thêm Kiểm soát luồng: Dừng và chờ

Bây giờ chúng ta sẽ giải quyết vấn đề ngăn chặn người gửi làm ngập người nhận với khung hình nhanh hơn người nhận có thể xử lý chúng. Tình huống này có thể dễ dàng xảy ra trong thực tế, vì vậy việc ngăn chặn nó là rất quan trọng.

kênh truyền thông vẫn được giả định là không có lỗi, tuy nhiên, và lưu lượng dữ liệu vẫn còn đơn giản.

Một giải pháp là xây dựng bộ nhận đủ mạnh để xử lý một luồng liên tục các frame liên tiếp (hay, tương đương, xác định lớp liên kết đủ chậm để bộ nhận có thể theo kịp ). Nó phải có đủ khả năng đệm và xử lý để chạy ở tốc độ dòng, và phải có khả năng chuyển các frame nhận được đến lớp mạng đủ nhanh. Tuy nhiên, đây là giải pháp trong trường hợp xấu nhất. Nó cần phần cứng chuyên dụng, và có thể lãng phí tài nguyên nếu việc sử dụng liên kết hầu như thấp. Hơn nữa, nó chỉ chuyển vấn đề xử lý một người gửi quá nhanh ở nơi khác, trong trường hợp này, sang lớp mạng.

Một giải pháp tổng quát hơn cho vấn đề này là để cho người nhận cung cấp thông tin phản hồi cho người gửi.Sau khi đã chuyển một gói tin đến lớp mạng của nó, người nhận gửi một frame giả nhỏ trở lại cho người gửi, mà trên thực tế, cho phép người gửi truyền frame tiếp theo.Sau khi gửi một frame, người gửi được giao thức yêu cầu chờ thời gian cho đến khi frame giả nhỏ (tức là sự xác nhận) đến.Sự chậm trễ này là một ví dụ đơn giản của giao thức điều khiển luồng.

Các giao thức trong đó người gửi gửi một khung và sau đó chờ một sự xác nhận trước khi tiếp tục được gọi là stop-and-wait. Hình 3-13 đưa ra một ví dụ về giao thức stop-and-wait đơn giảnx.

Mặc dù lưu lượng dữ liệu trong ví dụ này rất đơn giản, chỉ đi từ người gửi đến người nhận, các khung hình di chuyển theo cả hai hướng. Do đó, kênh truyền thông giữa hai lớp liên kết dữ liệu cần có khả năng truyền thông tin hai chiều. Tuy nhiên, giao thức này đòi hỏi sự luân phiên dòng chảy nghiêm ngặt: đầu tiên người gửi gửi một khung hình, sau đó người nhận gửi một khung hình, sau đó người gửi gửi một khung hình khác, sau đó người nhận gửi một khung hình khác, và cứ thế. Một kênh vật lý nửa phức tạp sẽ đủ ở đây

Như trong giao thức 1, người gửi bắt đầu bằng cách lấy một gói tin từ lớp mạng, sử dụng nó để xây dựng một frame, và gửi nó trên đường đi. Nhưng bây giờ, không giống như trong giao thức 1, người gửi phải đợi cho đến khi một frame acknowledgement đến trước khi vòng ngược lại và lấy gói tin tiếp theo từ lớp mạng. Lớp liên kết dữ liệu gửi thậm chí không cần kiểm tra frame đến vì chỉ có một khả năng. Frame đến luôn luôn là một acknowledgement.

Sự khác biệt duy nhất giữa receiver1 và receiver2 là sau khi gửi một gói tin đến lớp mạng, receiver2 gửi một khung xác nhận lại cho người gửi trước khi vào vòng chờ một lần nữa.Bởi vì chỉ có sự xuất hiện của khung trở lại người gửi là quan trọng, không phải nội dung của nó, receiver không cần phải đặt bất kỳ thông tin cụ thể nào vào đó.

# Thêm sửa lỗi: Số thứ tự và ARQ

Bây giờ chúng ta hãy xem xét tình trạng bình thường của một kênh truyền thông gây ra lỗi. Các khung có thể bị hỏng hoặc bị mất hoàn toàn. Tuy nhiên, chúng ta giả định rằng nếu một khung bị hỏng trong quá trình vận chuyển, phần cứng của bộ nhận sẽ phát hiện điều này.

```c
/* Giao thức 2 (Dừng-và-chờ) cũng cung cấp một luồng dữ liệu một chiều từ người gửi đến người nhận. Kênh liên lạc lại được giả định là không có lỗi, như trong giao thức 1. Tuy nhiên, lần này người nhận chỉ có dung lượng bộ đệm hữu hạn và tốc độ xử lý hữu hạn, vì thế giao thức phải ngăn cản rõ ràng người gửi không làm ngập người nhận dữ liệu nhanh hơn khả năng xử lý. */
typedef enum {frame_arrival} event_type;
#include "giao thức.h"
void sender2(void)
{
khung s;    /* vùng đệm cho khung gửi đi */
bộ đệm gói;    /* vùng đệm cho gói gửi đi */
sự kiện loại sự kiện;    /* frame_arrival là khả năng duy nhất */
while (đúng) {
from_network_layer(&buffer);    /*đi lấy gì đó để gửi*/
s.info = bộ đệm; / * sao chép nó vào s để truyền */
to_physical_layer(&s);    /*tạm biệt khung hình nhỏ*/
đợi sự kiện (& sự kiện); /* đừng tiếp tục cho đến khi được cho phép */
}
}
void thu2(void)
{
khung r, s;    /* bộ đệm cho khung hình */
sự kiện loại sự kiện;    /* frame_arrival là khả năng duy nhất */
while (đúng) {
wait_for_event(&event);    /* khả năng duy nhất là frame_arrival */
from_physical_layer(&r);    /*đi lấy khung gửi đến */
tới lớp mạng (&r.info); /* chuyển dữ liệu tới lớp mạng */
tới lớp vật lý (&s); / * gửi một khung giả để đánh thức người gửi */
}
} 
```  
Hình 3-13. Một giao thức dừng và chờ đơn giản.

Nếu frame bị hỏng theo cách mà tổng kiểm tra vẫn đúng-một sự cố không thể xảy ra-giao thức này (và tất cả các giao thức khác) có thể bị lỗi (nghĩa là gửi một gói tin không chính xác đến lớp mạng).

Thoạt nhìn, có vẻ như một biến thể của giao thức 2 sẽ có hiệu quả: thêm một khung thời gian. Người gửi có thể gửi một khung, nhưng người nhận chỉ gửi một khung xác nhận nếu dữ liệu được nhận đúng. Nếu một khung bị hỏng đến tay người nhận, nó sẽ bị loại bỏ. Sau một thời gian, người gửi sẽ tạm dừng và gửi lại khung. Quá trình này sẽ được lặp lại cho đến khi khung cuối cùng đến nguyên vẹn.

Tuy nhiên, phương pháp này có một lỗ hổng chết người. Hãy nghĩ về vấn đề và cố gắng tìm ra những sai lầm trước khi đọc tiếp.

Để thấy điều gì có thể sai, hãy nhớ rằng mục đích của lớp liên kết dữ liệu là cung cấp thông tin liên lạc trong suốt, không có lỗi giữa các tiến trình của lớp mạng. Lớp mạng trên máy A đưa một chuỗi các gói tin cho lớp liên kết dữ liệu của nó, phải đảm bảo rằng một chuỗi các gói tin giống hệt nhau được gửi đến mạng

lớp trên máy B bởi lớp liên kết dữ liệu của nó.Đặc biệt, lớp mạng trên B không có cách nào biết rằng một gói tin đã bị mất hoặc bị trùng lặp, vì vậy lớp liên kết dữ liệu phải đảm bảo rằng không có sự kết hợp của các lỗi truyền, tuy nhiên không chắc chắn, có thể gây ra một gói tin trùng lặp được gửi đến một lớp mạng.

Xem xét tình huống sau:

1. Lớp mạng trên A đưa gói tin 1 tới lớp liên kết dữ liệu của nó. Gói tin được nhận đúng tại B và được chuyển tới lớp mạng trên B. B gửi một khung ghi nhận lại cho A.
2. Khung nhận thức bị mất hoàn toàn. Nó không bao giờ xuất hiện. Cuộc sống sẽ đơn giản hơn rất nhiều nếu kênh bị rối và chỉ mất các khung dữ liệu chứ không phải các khung điều khiển, nhưng đáng buồn là kênh đó không phân biệt được nhiều.
3. Lớp liên kết dữ liệu trên A cuối cùng cũng lặp lại. Không nhận được sự xác nhận, nó giả định (không đúng) khung dữ liệu của nó bị mất hay bị hỏng, và gửi lại khung chứa gói tin 1.
4. Khung trùng lặp cũng đến nguyên vẹn ở lớp liên kết dữ liệu trên B và vô tình được truyền đến lớp mạng ở đó. Nếu A đang gửi tập tin cho B, một phần tập tin sẽ bị trùng lặp (tức là bản sao tập tin do B tạo ra sẽ không đúng và lỗi sẽ không được phát hiện).

Rõ ràng, điều cần thiết là người nhận phải có cách nào đó để phân biệt được khung hình lần đầu tiên được nhìn thấy với một lần truyền lại. Cách rõ ràng nhất để đạt được điều này là yêu cầu người gửi đặt số thứ tự trong tiêu đề của mỗi khung hình mà họ gửi đi. Sau đó, người nhận có thể kiểm tra số thứ tự của mỗi khung hình đến để xem liệu đó là khung hình mới hay một bản sao sẽ bị loại bỏ.

Vì giao thức phải đúng và trường số thứ tự trong tiêu đề có thể nhỏ để dùng liên kết một cách hiệu quả, câu hỏi đặt ra: số bit tối thiểu cần thiết cho số thứ tự là bao nhiêu? Tiêu đề có thể cung cấp 1 bit, vài bit, 1 byte, hay nhiều byte cho một số thứ tự, tùy thuộc vào giao thức. Điểm quan trọng là nó phải mang số thứ tự đủ lớn để giao thức hoạt động đúng, hoặc nó không phải là giao thức.

Sự mơ hồ duy nhất trong giao thức này là giữa một khung, m, và hệ quả trực tiếp của nó,

/$m + 1$
/
. Nếu khung m bị mất hay bị hỏng, người nhận sẽ không nhận ra nó, vì thế người gửi sẽ tiếp tục gửi nó. Khi nó đã được nhận đúng, người nhận sẽ gửi một lời xác nhận cho người gửi. Ở đây vấn đề tiềm tàng sẽ nảy sinh. Tùy thuộc vào việc khung xác nhận có được trả lại cho người gửi đúng hay không, người gửi có thể gửi m hay

/$m + 1$
/
.

Tại người gửi, sự kiện kích hoạt việc truyền tải của khung

/$m + 1$
/
là sự xuất hiện của một sự thừa nhận cho khung m. Nhưng tình huống này ngụ ý rằng m-1 đã được nhận đúng, và hơn nữa sự thừa nhận của nó cũng đã được

Người gửi đã nhận đúng. Nếu không, người gửi đã không bắt đầu với chữ m, chứ đừng nói đến việc cân nhắc

/$m + 1$
/
Kết quả là, sự mơ hồ duy nhất là giữa một hệ thống và hệ thống trước đó hoặc hệ thống kế thừa trực tiếp của nó, chứ không phải giữa chính hệ thống trước và hệ thống kế thừa.

Do đó một số dãy 1-bit (0 hay 1) là đủ. Mỗi lúc, người nhận mong đợi tiếp theo một số dãy cụ thể. Khi một khung chứa số dãy đúng đến, nó được chấp nhận và truyền đến lớp mạng, rồi được thừa nhận. Sau đó số dãy mong đợi được tăng theo modulo 2 (tức là 0 trở thành 1 và 1 trở thành 0 ). Bất kỳ khung nào đến chứa số dãy sai đều bị từ chối như một bản sao. Tuy nhiên, sự thừa nhận hợp lệ cuối cùng được lặp lại để người gửi cuối cùng có thể khám phá ra rằng

Một ví dụ về loại giao thức này được hiển thị trong Hình 3-14. Các giao thức trong đó người gửi chờ một sự thừa nhận tích cực trước khi tiến tới mục dữ liệu tiếp theo thường được gọi là ARQ (Automatic Repeat reQuest) hoặc PAR (Positive Recognition with Retransmission ). Giống như giao thức 2, cái này cũng truyền dữ liệu chỉ theo một hướng.

Giao thức 3 khác với các giao thức trước ở chỗ cả người gửi và người nhận đều có một biến có giá trị được ghi nhớ trong khi lớp liên kết dữ liệu ở trạng thái chờ. Người gửi nhớ số thứ tự của khung tiếp theo để gửi trong\ khung\ đến\ gửi; người nhận nhớ số thứ tự của khung tiếp theo mong đợi trong \ khung\ mong đợi. Mỗi giao thức có một giai đoạn khởi tạo ngắn trước khi vào vòng lặp vô hạn.

Sau khi truyền một khung, người gửi bắt đầu chạy bộ đếm thời gian. Nếu nó đã chạy, nó sẽ được đặt lại để cho phép một khoảng thời gian đếm thời gian đầy đủ khác. Khoảng thời gian nên được chọn để cho phép khung đến người nhận, để người nhận xử lý nó trong trường hợp xấu nhất, và để khung ghi nhận truyền lại cho người gửi. Chỉ khi khoảng thời gian đó đã hết, thì mới an toàn để giả định khung đã truyền hoặc ghi nhận của nó đã mất, và để gửi một bản sao. Nếu khoảng thời gian chờ quá ngắn, người gửi sẽ truyền các khung không cần thiết. Mặc dù các khung thêm này sẽ không ảnh hưởng đến tính đúng đắn của giao thức, chúng sẽ làm hỏng hiệu suất.

Sau khi truyền một khung và bắt đầu bộ đếm thời gian, người gửi đợi điều gì đó thú vị xảy ra. Chỉ có ba khả năng tồn tại: một khung xác nhận đến mà không bị hư hại, một khung xác nhận bị hỏng hóc vào, hoặc bộ đếm thời gian hết hạn. Nếu một xác nhận hợp lệ xuất hiện, người gửi lấy gói kế tiếp từ lớp mạng của nó và đặt nó vào bộ đệm, ghi đè lên gói trước. Nó cũng nâng cao số thứ tự. Nếu một khung bị hỏng xuất hiện hoặc bộ đếm thời gian hết hạn, cả bộ đệm lẫn số thứ tự đều không thay đổi để gửi một bản sao. Trong mọi trường hợp, nội dung của bộ đệm (gói kế tiếp hoặc bản sao) được gửi sau đó.

Khi một frame hợp lệ đến receiver, chuỗi số của nó sẽ được kiểm tra xem nó có phải là một trùng lặp hay không. Nếu không, nó được chấp nhận, được chuyển qua lớp mạng, và một

tạo ra sự xác nhận. Bản sao và khung bị hỏng không được chuyển qua lớp mạng, nhưng chúng làm cho khung nhận đúng cuối cùng được xác nhận để báo hiệu người gửi tiến tới khung tiếp theo hoặc truyền lại một khung bị hỏng.

# 3.4 NÂNG CAO HIỆU QUẢ

Trong các giao thức trước, các khung dữ liệu chỉ được truyền theo một hướng. Trong hầu hết các tình huống thực tế, cần phải truyền dữ liệu theo cả hai hướng. Ngoài ra, lớp liên kết có thể hiệu quả hơn nếu nó có thể gửi nhiều khung cùng một lúc trước khi nhận được một lời xác nhận. Tiếp theo, chúng tôi khám phá cả hai khái niệm này, và sau đó cung cấp một số giao thức ví dụ đạt được các mục tiêu này.

# 3.4.1 Mục tiêu: Truyền hai chiều, Nhiều khung hình trong chuyến bay

Tiếp theo, chúng tôi sẽ giải thích một khái niệm gọi là piggybacking có thể giúp một giao thức lớp liên kết đạt được truyền hai chiều, và một khái niệm gọi là cửa sổ trượt có thể cải thiện hiệu quả truyền bằng cách cho phép người gửi có nhiều byte trong chuyến bay.

# Truyền hai chiều: Cõng

Một cách để đạt được truyền dữ liệu toàn bộ phức tạp là chạy hai trường hợp của một trong các giao thức trước đó, mỗi trường hợp sử dụng một liên kết riêng cho lưu lượng dữ liệu đơn giản (theo các hướng khác nhau ). Mỗi liên kết sau đó bao gồm một kênh " tiến " (đối với dữ liệu) và một kênh " ngược " (đối với sự ghi nhận).

Một ý tưởng tốt hơn là sử dụng cùng một liên kết cho dữ liệu theo cả hai hướng. Sau cùng, trong giao thức 2 và 3, nó đã được sử dụng để truyền các khung hình theo cả hai hướng, và kênh ngược thường có cùng dung lượng như kênh chuyển tiếp. Trong mô hình này, các khung dữ liệu từ A đến B được trộn lẫn với các khung cảm ơn từ A đến B. Bằng cách nhìn vào trường loại trong tiêu đề của một khung tới, người nhận có thể biết khung đó là dữ liệu hay một sự cảm ơn.

Mặc dù để lại dữ liệu và khung điều khiển trên cùng một liên kết là một cải tiến lớn so với hai liên kết vật lý riêng biệt, nhưng có thể có một cải tiến khác. Khi một khung dữ liệu đến, thay vì gửi ngay một khung điều khiển riêng biệt, người nhận sẽ tự giới hạn và chờ cho đến khi lớp mạng chuyển nó gói tin tiếp theo. Lời cảm ơn được gắn vào khung dữ liệu đi (sử dụng trường ack trong tiêu đề khung ). Thực tế, lời cảm ơn được đi miễn phí trên khung dữ liệu đi tiếp theo. Kỹ thuật tạm thời trì hoãn lời cảm ơn đi để chúng có thể được nối vào khung dữ liệu đi tiếp theo được gọi là " cõng ".

```c
/* Giao thức 3 (PAR) cho phép luồng dữ liệu một chiều qua một kênh không đáng tin cậy. */
# định nghĩa MAX SEQ 1 /* phải là 1 đối với giao thức 3 */
typedef enum {frame_arrival, cksum_err, timeout} event_type;
#include "giao thức.h"

void sender3(void)
{
seq nr khung kế tiếp gửi đi; /* số thứ tự khung gửi đi kế tiếp */
khung s;    /* biến cào */
bộ đệm gói;    /* vùng đệm cho gói gửi đi */

sự kiện loại sự kiện;

next_frame_to_send = 0;    /*khởi tạo số thứ tự gửi đi */
from_network_layer(&buffer);    /*lấy gói tin đầu tiên*/

while (đúng) {
s.info = bộ đệm; /* xây dựng một khung để truyền */
s.seq = kế khung tới gửi; / * chèn số thứ tự dãy trong khung */
to_physical_layer(&s);    /* gửi nó đi */
start time (s.seq); / * nếu trả lời quá lâu, hết thời gian */
wait_for_event(&event);    /* frame_arrival, cksum_err, hết thời gian chờ */

if (sự kiện == frame_arrival) {
from_physical_layer(&s);    /* nhận được sự thừa nhận */
if (s.ack == next_frame_to_send) {
stop_timer(s.ack);    /*tắt bộ hẹn giờ*/
from_network_layer(&buffer);    /* lấy cái tiếp theo để gửi */
inc(next_frame_to_send);    /* đảo ngược next_frame_to_send */

}
}
}

void thu3(void)
{
seq_nr frame_expected;
khung r, s;
sự kiện loại sự kiện;

frame_expected = 0;
while (đúng) {
wait_for_event(&event);    /* khả năng: frame_arrival, cksum_err */
if (event == frame arrival) { /* một frame hợp lệ đã đến */
from_physical_layer(&r);    /*đi lấy frame mới đến */
if (r.seq == khung mong đợi) { / * đây là cái chúng ta đang chờ */
tới lớp mạng (&r.info); /* chuyển dữ liệu tới lớp mạng */
inc (khung mong đợi); / * lần tới mong đợi dãy nr khác */

}
s.ack = 1 - khung dự kiến; / * nói khung nào đang được kích hoạt */
to_physical_layer(&s);    /* gửi xác nhận */

}
} 
```  
Hình 3-14. Một xác nhận tích cực với giao thức truyền lại.

Ưu điểm chính của việc dùng piggybacking so với việc có các khung ghi nhận riêng biệt là sử dụng tốt hơn băng thông kênh sẵn có. Trường ack trong tiêu đề khung chỉ tốn vài bit, trong khi một khung riêng biệt sẽ cần một tiêu đề, ghi nhận, và một tổng kiểm tra. Thêm vào đó, ít khung được gửi đi hơn thường có nghĩa là tải xử lý nhẹ hơn ở đầu thu. Trong giao thức tiếp theo cần kiểm tra, trường piggyback chỉ tốn 1 bit trong tiêu đề khung. Nó hiếm khi tốn hơn vài bit.

Tuy nhiên, việc cõng đưa ra một sự phức tạp không có những lời xác nhận riêng rẽ. Lớp liên kết dữ liệu nên đợi bao lâu để có gói tin để cõng lời xác nhận? Nếu lớp liên kết dữ liệu đợi lâu hơn thời gian chờ của người gửi, khung sẽ được truyền lại, đánh bại toàn bộ mục đích có lời xác nhận. Nếu lớp liên kết dữ liệu là một nhà tiên tri và có thể tiên đoán tương lai, nó sẽ biết khi nào gói tin lớp mạng tiếp theo sẽ đến và có thể quyết định đợi nó hoặc gửi một lời xác nhận riêng rẽ ngay lập tức, tùy thuộc vào thời gian chờ đợi được dự kiến. Tất nhiên, lớp liên kết dữ liệu không thể tiên đoán tương lai, nên nó phải dùng đến một chương trình đặc biệt nào đó, như đợi một số mili giây cố định. Nếu một gói tin mới đến nhanh, lời xác nhận được cõng lên nó. Nếu không, nếu không có gói tin mới nào đến vào cuối khoảng thời gian này, lớp liên kết dữ liệu chỉ gửi một khung xác nhận riêng rẽ.

# Cửa sổ trượt

Ba giao thức tiếp theo là các giao thức hai chiều thuộc về một lớp gọi là giao thức cửa sổ trượt. Ba giao thức này khác nhau về hiệu quả, độ phức tạp, và các yêu cầu về bộ đệm, như sẽ thảo luận sau. Trong đó, như trong tất cả các giao thức cửa sổ trượt, mỗi frame ra ngoài chứa một số dãy, từ 0 đến một số tối đa. Tối đa thường là

/$2^{n} - 1$
/
để số thứ tự khớp chính xác trong một trường n-bit. Giao thức cửa sổ trượt stop-and-wait sử dụng n = 1, giới hạn số thứ tự thành 0 và 1, nhưng các phiên bản phức tạp hơn có thể sử dụng n tùy ý.

Bản chất của mọi giao thức cửa sổ trượt là tại bất cứ thời điểm nào, người gửi duy trì một tập hợp các số thứ tự tương ứng với các frame được phép gửi. Những frame này được cho là nằm trong cửa sổ gửi. Tương tự, người nhận cũng duy trì một cửa sổ nhận tương ứng với tập hợp frame được phép chấp nhận. Cửa sổ của người gửi và cửa sổ của người nhận không cần phải có cùng giới hạn trên và dưới hay thậm chí có cùng kích cỡ. Trong một số giao thức, chúng được cố định kích cỡ, nhưng trong một số khác chúng có thể tăng hoặc giảm trong thời gian khi các frame được gửi và nhận.

Mặc dù các giao thức này cho lớp liên kết dữ liệu tự do hơn về thứ tự trong đó nó có thể gửi và nhận các frame, chúng tôi chắc chắn đã không bỏ yêu cầu rằng giao thức phải cung cấp các gói tin đến lớp mạng đích theo cùng thứ tự chúng được truyền đến lớp liên kết dữ liệu trên máy gửi.

Chúng tôi cũng không thay đổi yêu cầu rằng kênh truyền thông vật lý phải "giống như dây", nghĩa là nó phải truyền tất cả các khung hình theo thứ tự gửi.

Số thứ tự dãy trong cửa sổ của người gửi đại diện cho các khung đã được gửi hay có thể được gửi nhưng chưa được thừa nhận. Mỗi khi một gói tin mới đến từ lớp mạng, nó được cấp số thứ tự cao nhất kế tiếp, và cạnh trên của cửa sổ được nâng cấp một lần. Khi có sự thừa nhận, cạnh dưới được nâng cấp một lần. Bằng cách này, cửa sổ liên tục duy trì danh sách các khung chưa được thừa nhận. Hình 3-15 cho thấy một ví dụ.

Người gửi   
![](images/6817394f51705db15fe849f7aaf553b4debc51dde74fdd1706e7af0f244a5ad9.jpg)

<chi tiết>
<summary>text_image</summary>

7 0
6 1
5 2
4 3
</details>

![](images/22eab3ac62d30cec24bf883b795c08fab42032fa8ad0d38d3436e2c142ccf8c2.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

![](images/5044563c7bfa52f218321598ec2e390d285d7bcf853999dd29c37b8d7e0ff07f.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

![](images/eaf5392bd2437163938958b5b38422cf422d640ebbd50b8cfadbace81e91f354.jpg)

<chi tiết>
<summary>text_image</summary>

7
0
6
1
5
2
4
3
</details>

Bộ thu   
![](images/d0413a0a3b2ddab68c87b95995a14e10d471d39b19ba0e10f09048c8e9087487.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

(a)

![](images/a53030caca7779739fb98e0a5dadd9c9a4657fb71b22e2cff79e88512fba0e99.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

(b)

![](images/568a8fbc77bcd797a7b29c3beccce78b344b759b9e0cf24c36cd1bff9886d7f9.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

(c)

![](images/20e783e7bc56ca886c29e9b56af7dbc770194a20bdb1fe627e12896efaad4b6c.jpg)

<chi tiết>
<tóm tắt>chiếc bánh</tóm tắt>

| Giá trị |
|---|
| 0 |
| 1 |
| 2 |
| 3 |
| 4 |
| 5 |
| 6 |
| 7 |
</details>

(d)   
Hình 3-15. Một cửa sổ trượt kích cỡ 1, với số thứ tự 3-bit. (a) Ban đầu. (b) Sau khi khung đầu tiên được gửi đi. (c) Sau khi khung đầu tiên được nhận. (d) Sau khi nhận được lời cảm ơn đầu tiên.

Vì các frame hiện tại trong cửa sổ của người gửi có thể bị mất hoặc bị hỏng trong quá trình chuyển tiếp, người gửi phải giữ tất cả các frame này trong bộ nhớ của nó để có thể truyền lại. Vì vậy, nếu kích thước cửa sổ tối đa là

/$n$
/
, người gửi cần

/$n$
/
bộ đệm để giữ các khung chưa được nhận diện. Nếu cửa sổ đã từng lớn đến kích cỡ tối đa, lớp liên kết dữ liệu gửi đi phải buộc tắt lớp mạng cho đến khi một bộ đệm khác trở nên tự do.

Cửa sổ của lớp liên kết dữ liệu nhận tương ứng với các khung có thể chấp nhận. Bất kỳ khung nào nằm trong cửa sổ được đặt vào bộ đệm của bộ nhận. Khi nhận một khung có số thứ tự bằng cạnh dưới của cửa sổ, nó được chuyển qua lớp mạng và cửa sổ được xoay bằng một. Bất kỳ khung nào nằm ngoài cửa sổ được bỏ đi. Trong mọi trường hợp này, một sự chấp nhận tiếp theo được tạo ra để người gửi có thể tìm cách tiếp tục. Ghi chú rằng kích cỡ cửa sổ là 1 có nghĩa là lớp liên kết dữ liệu chỉ chấp nhận các khung nằm trong bộ đệm của nó.

thứ tự, nhưng đối với cửa sổ lớn hơn thì không phải như vậy. Lớp mạng, ngược lại, luôn luôn được đưa dữ liệu theo thứ tự thích hợp, bất kể kích thước cửa sổ của lớp liên kết dữ liệu là bao nhiêu.

Hình 3-15 cho thấy một ví dụ với kích cỡ cửa sổ tối đa là 1. Ban đầu, không có khung nào nổi bật, nên cạnh dưới và cạnh trên của cửa sổ người gửi bằng nhau, nhưng theo thời gian, tình hình tiến triển như được chỉ ra. Không giống như cửa sổ người gửi, cửa sổ người nhận luôn luôn ở kích cỡ ban đầu, xoay khi khung tiếp theo được chấp nhận và gửi đến lớp mạng.

# 3.4.2 Ví dụ về giao thức cửa sổ trượt, song công hoàn toàn

Bây giờ chúng tôi đưa ra ví dụ về một giao thức cửa sổ trượt một bit đơn giản, cũng như các giao thức có thể xử lý việc truyền lại các khung hình sai khi nhiều khung hình đang bay.

# Cửa sổ trượt một bit

Trước khi giải quyết trường hợp chung, chúng ta hãy kiểm tra một giao thức cửa sổ trượt với kích thước cửa sổ là 1. Giao thức như vậy sử dụng dừng-và-chờ vì người gửi truyền một khung và chờ đợi sự xác nhận của nó trước khi gửi tiếp theo.

Hình 3-16 mô tả một giao thức như vậy. Giống như những hình khác, nó bắt đầu bằng việc xác định một số biến số. Tiếp theo\ khung\ đến\ gửi cho biết khung nào người gửi đang cố gửi. Tương tự, khung\ mong đợi cho biết khung nào người nhận đang mong đợi. Trong cả hai trường hợp, 0 và 1 là những khả năng duy nhất.

Trong trường hợp bình thường, một trong hai lớp liên kết dữ liệu đi trước và truyền frame đầu tiên. Nói cách khác, chỉ một chương trình lớp liên kết dữ liệu nên chứa lệnh gọi thủ tục to (vật lý) layer và start (bắt đầu) clock bên ngoài vòng lặp chính. Máy khởi động lấy gói tin đầu tiên từ lớp mạng của nó, xây dựng frame từ nó, và gửi nó đi. Khi frame này (hoặc frame nào khác) đến, lớp liên kết dữ liệu nhận kiểm tra xem nó có phải là một bản sao không, như trong giao thức 3. Nếu frame là frame mong đợi, nó được truyền đến lớp mạng và cửa sổ của receiver được trượt lên.

Trường ghi nhận chứa số của khung cuối cùng nhận được mà không có lỗi. Nếu số này đồng ý với số thứ tự của khung mà người gửi đang thử gởi, người gửi biết đã xong với khung được cất giữ trong bộ đệm, và có thể lấy gói tin kế tiếp từ lớp mạng của nó. Nếu số thứ tự không đồng ý, nó phải tiếp tục gửi cùng một khung. Mỗi khi nhận một khung, một khung cũng được gởi lại.

Bây giờ chúng ta hãy kiểm tra giao thức 4 để xem nó có khả năng phục hồi tốt đến mức nào đối với các tình huống bệnh lý. Giả sử máy tính A đang cố gắng gửi khung 0 của nó cho máy tính B và B đang cố gắng gửi khung 0 của nó cho A. Giả sử A gửi một khung cho B, nhưng khoảng thời gian chờ đợi của A hơi ngắn. Do đó, A có thể chờ đợi liên tục, gửi một loạt các khung giống hệt nhau, tất cả đều có seq = 0 và ack = 1.

```c
/* Giao thức 4 (Cửa sổ trượt) là hai chiều. */
# định nghĩa MAX SEQ 1 /* phải là 1 đối với giao thức 4 */
typedef enum {frame_arrival, cksum_err, timeout} event_type;
#include "giao thức.h"
void giao thức4 (void)
{
seq_nr next_frame_to_send;    /* Chỉ 0 hoặc 1 */
seq_nr frame_expected;    /* Chỉ 0 hoặc 1 */
khung r, s;    /* các biến cào */
bộ đệm gói;    /*gói hiện tại đang được gửi */
sự kiện loại sự kiện;
next frame tosend = 0; /* frame kế tiếp trên luồng ra */
frame_expected = 0;    /* khung hình dự kiến tiếp theo */
từ lớp mạng (&bộ đệm); / * lấy một gói tin từ lớp mạng */
s.info = bộ đệm; / * chuẩn bị gửi khung đầu */
s.seq = khung kế đến gửi; / * chèn số thứ tự dãy vào khung */
s.ack = 1 - frame_expected;    /*cõng ACK */
to_physical_layer(&s);    /*truyền khung hình*/
start_timer(s.seq);    /*bắt đầu chạy bộ đếm thời gian */
while (đúng) {
wait_for_event(&event);    /* frame_arrival, cksum_err hoặc hết thời gian chờ */
if (sự kiện == frame_arrival) {
from_physical_layer(&r);    /* một khung hình đã đến nơi không bị hư hại */
if (r.seq == frame_expected) {
to_network_layer(&r.info);    /*đi lấy nó đi*/
inc(frame_expected);    /* xử lý luồng khung gửi đến */
}
if (r.ack == next_frame_to_send) {
stop_timer(r.ack);    /*chuyển gói tin tới lớp mạng */
from_network_layer(&buffer);    /* đảo ngược số thứ tự dự kiến tiếp theo */
inc(next_frame_to_send);    /* xử lý luồng khung gửi đi */
}
}
s.info = bộ đệm;    /*tắt bộ hẹn giờ*/
s.seq = khung kế tới gửi; / * lấy pkt mới từ lớp mạng */
s.ack = 1 - frame expected; / * đảo ngược số thứ tự người gửi */
to_physical_layer(&s);    /*truyền một khung hình*/
start_timer(s.seq);    /*bắt đầu chạy bộ đếm thời gian */
}
} 
```  
Hình 3-16. Giao thức cửa sổ trượt 1 bit.

Khi khung hợp lệ đầu tiên đến máy tính B, nó sẽ được chấp nhận và khung \ mong đợi\ sẽ được đặt thành giá trị 1. Mọi khung tiếp theo nhận được sẽ bị từ chối, vì B đang đợi các khung có số thứ tự là 1, không phải 0. Hơn nữa, vì mọi bản sao sẽ có ack = 1 và B vẫn còn đợi xác nhận 0, B sẽ không lấy gói tin mới từ lớp mạng của nó.

Sau khi có bản sao bị từ chối, B sẽ gửi A một khung chứa seq = 0 và ack = 0. Cuối cùng, một trong số chúng sẽ đến đúng A, khiến A bắt đầu gửi gói tin tiếp theo. Không có sự kết hợp của các khung bị mất hay thời hạn sớm có thể khiến giao thức gửi gói tin trùng lặp đến lớp mạng, bỏ qua gói tin, hay tắt khoá. Giao thức đúng.

Tuy nhiên, để chỉ ra sự tương tác giao thức tinh tế đến mức nào, chúng tôi lưu ý rằng một tình huống đặc biệt nảy sinh nếu cả hai bên gửi cùng một gói tin ban đầu. Khó khăn đồng bộ hóa này được minh họa bằng Hình 3-17. Phần (a) cho thấy hoạt động bình thường của giao thức. Phần (b) cho thấy tính đặc thù. Nếu

/$B$
/
đang đợi

/$A$
/
frame đầu tiên của nó trước khi gửi một frame của riêng nó, chuỗi được thể hiện trong (a), và mọi frame được chấp nhận.

Tuy nhiên, nếu A và B đồng thời bắt đầu trao đổi, các khung đầu tiên của chúng giao nhau, và các lớp liên kết dữ liệu sau đó rơi vào tình huống (b ). Trong (a) mỗi khung đến mang đến một gói tin mới cho lớp mạng; không có trùng lặp. Trong (b) một nửa các khung chứa các trùng lặp, mặc dù không có lỗi truyền tải. Tình huống tương tự có thể xảy ra do thời gian chờ quá sớm, ngay cả khi một bên rõ ràng bắt đầu trước. Trên thực tế, nếu nhiều lần thời gian chờ quá sớm xảy ra, các khung có thể được gửi ba lần trở lên, lãng phí băng thông có giá trị.

![](images/bb8dce58ada0bd41c9001e50bb8945ab1936be9ae16c0f15fc8466cf2873f155.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A1 ["A gửi (0, 1, A 0)"] - - > B1 ["B nhận (0, 1, A 0) *"]
A2 ["A nhận được (0, 0, B 0) *"] - -> B2 ["B nhận được (1, 0, A 1) *"]
A3 ["A nhận được (1, 1, B 1) *"] - -> B3 ["B nhận được (0, 1, A 2) *"]
A4 ["A nhận được (0, 0, B 2) *"] - -> B4 ["B nhận được (1, 0, A 3) *"]
B1 --> C1["A gửi (0, 1, A0)"]
B2 --> C2["A được (0, 1, B0)*"]
B3 --> C3["A được (0, 0, B1)"]
B4 --> C4["A nhận được (1, 0, B1)*"]
C1 --> D1["B gửi (0, 1, B0)"]
C2 --> D2["B gửi (0, 1, A0)*"]
C3 --> D3["B gửi (0, 0, B0)"]
C4 --> D4["B được (0, 0, A0)"]
C5 ["A gửi (1, 0, A 1)"] --> B6 ["B gửi (1, 1, B 1)"]
C6 ["A nhận (1, 1, B 2)"] - -> B7 ["B nhận (0, 1, A 2) *"]
C7 ["A nhận được (0, 0, B 3)"] - -> B8 ["B nhận được (1, 0, A 3) *"]
D1 --> E1["A gửi (0, 1, A0)"]
D2 --> E2["B được (0, 1, A0)*"]
D3 --> E3["B gửi (0, 0, B0)"]
D4 --> E4["B được (0, 0, A0)"]
D5 --> E5["B gửi (1, 0, B1)"]
E1 --> F1["A gửi (0, 0, A0)"]
E2 --> F2["B được (0, 0, A0)"]
E3 --> F3["A được (0, 0, B0)"]
E4 --> F4["B nhận được (1, 0, A1)*"]
E5 --> F5["B gửi (1, 1, B1)"]
F1 --> G1["A nhận được (1, 0, B1)*"]
F2 --> G2["A được (1, 1, A1)"]
F3 --> G3["B được (1, 1, A1)"]
F4 --> G4["B gửi (0, 1, B2)"]
```
</details>

Hình 3-17. Hai kịch bản cho giao thức 4. (a) Trường hợp bình thường. (b) Trường hợp bất thường. Ký hiệu là (seq, ack, số gói tin ). Một dấu sao chỉ ra nơi một lớp mạng chấp nhận gói tin.

# Quay lại-N

Cho đến nay chúng ta đã đưa ra giả định ngầm rằng thời gian truyền cần thiết cho một khung hình đến người nhận cộng với thời gian truyền cho sự ghi nhận quay trở lại là không đáng kể. Đôi khi giả định này rõ ràng là

Trong những tình huống này, thời gian khứ hồi dài có ý nghĩa quan trọng đối với hiệu quả sử dụng băng thông. Ví dụ, hãy xem xét một kênh vệ tinh 50kbps với độ trễ truyền dẫn khứ hồi 500msec. Hãy tưởng tượng bạn đang cố gắng sử dụng giao thức 4 để gửi các khung hình 1000-bit qua vệ tinh. Tại t = 0, người gửi bắt đầu gửi khung hình đầu tiên. Tại t = 20 msec, khung hình đã được gửi hoàn toàn. Chỉ đến khi t = 270 msec khung hình mới đến được người nhận, và chỉ đến khi t = 520 msec sự xác nhận mới đến được người gửi, trong điều kiện tốt nhất (không có sự chờ đợi ở người nhận và một khung xác nhận ngắn ). Điều này có nghĩa là người gửi bị chặn 500/520 hoặc 96% thời gian. Nói cách khác, chỉ có 4% băng thông sẵn có được sử dụng. Rõ ràng, sự kết hợp giữa thời gian quá cảnh dài, băng thông cao và độ dài khung hình ngắn là thảm họa về hiệu quả.

Vấn đề mô tả ở đây có thể xem như hệ quả của quy tắc yêu cầu người gửi chờ một lời xác nhận trước khi gửi một khung khác. Nếu ta nới lỏng giới hạn đó, ta có thể đạt được hiệu quả tốt hơn nhiều. Về cơ bản, giải pháp nằm ở chỗ cho phép người gửi truyền lên đến khung w trước khi chặn, thay vì chỉ 1. Với một lựa chọn đủ lớn về w, người gửi sẽ có thể liên tục truyền các khung vì lời xác nhận sẽ đến với các khung trước đó trước khi cửa sổ đầy, ngăn người gửi chặn.

Để tìm giá trị thích hợp cho w, cần biết có bao nhiêu khung có thể vừa trong kênh khi chúng truyền từ người gửi đến người nhận. Dung lượng này được xác định bởi băng thông tính bằng bit/giây nhân với thời gian đi qua một chiều, hay sản phẩm trễ băng thông của liên kết. Chúng ta có thể chia số lượng này cho số bit trong một khung để biểu thị nó như là một số khung. Gọi số lượng này là BD. Vậy w nên được đặt thành

/$2BD + 1$
/
. Hai lần khoảng-ngược-băng là số khung hình có thể xuất hiện nếu người gửi liên tục gửi các khung hình khi xem xét thời gian khứ hồi để nhận một lời cảm ơn. "+1" là vì một khung cảm ơn sẽ không được gửi cho đến khi nhận được một khung hình hoàn chỉnh.

Đối với liên kết ví dụ với băng thông 50 kb/g và thời gian vận chuyển một chiều 250 msec, sản phẩm hoãn băng thông là 12,5 kbit hoặc 12,5 khung hình 1000 bit mỗi khung.

/$2BD + 1$
/
Giả sử người gửi bắt đầu gửi khung 0 như trước và gửi một khung mới cứ sau 20 msec. Khi nó gửi xong 26 khung, tại

/$t = 520$
/
msec, lời cảm ơn cho khung 0 sẽ vừa đến. Sau đó, lời cảm ơn sẽ đến mỗi 20 msec, vì thế người gửi sẽ luôn luôn được phép tiếp tục ngay khi cần. Từ đó trở đi, 25 hay 26 khung không được nhận diện sẽ luôn luôn xuất sắc. Đặt vào các điều khoản khác, kích cỡ cửa sổ tối đa của người gửi là 26.

Với kích cỡ cửa sổ nhỏ hơn, việc sử dụng liên kết sẽ ít hơn 100% vì người gửi đôi khi sẽ bị chặn.Chúng ta có thể viết việc sử dụng là phần thời gian mà người gửi không bị chặn:

$$\text { link   utilization } \leq \frac {w}{1 + 2 B D}$$

Giá trị trên là một giới hạn trên bởi vì nó không cho phép bất kỳ thời gian xử lý khung nào và xử lý khung ghi nhận là có chiều dài bằng không, vì nó là

Phương trình cho thấy sự cần thiết phải có một cửa sổ lớn w bất cứ khi nào sản phẩm trễ băng thông lớn. Nếu độ trễ cao, người gửi sẽ nhanh chóng làm cạn cửa sổ của nó ngay cả đối với băng thông vừa phải, như trong ví dụ vệ tinh. Nếu băng thông cao, ngay cả với độ trễ vừa phải, người gửi sẽ nhanh chóng làm cạn cửa sổ của nó trừ khi nó có một cửa sổ lớn (ví dụ, một liên kết 1-Gbps với độ trễ 1-msec giữ 1 megabit).

Kỹ thuật giữ cho nhiều khung hình bay được là một ví dụ về kỹ thuật " pipelining ". Việc pipelining các khung hình trên một kênh truyền thông không đáng tin cậy sẽ làm nảy sinh một số vấn đề nghiêm trọng. Đầu tiên, điều gì sẽ xảy ra nếu một khung hình ở giữa một dòng dài bị hỏng hoặc mất? Một lượng lớn các khung hình tiếp theo sẽ đến được đầu nhận trước khi người gửi phát hiện ra có gì đó không ổn. Khi một khung hình hỏng đến được đầu nhận, rõ ràng là nó nên bị loại bỏ, nhưng đầu nhận nên làm gì với tất cả các khung hình đúng theo sau nó? Hãy nhớ rằng lớp liên kết dữ liệu nhận được bắt buộc phải chuyển các gói tin đến lớp mạng theo trình tự.

Hai phương pháp cơ bản có sẵn để xử lý các lỗi khi có sự hiện diện của pipelining, cả hai đều được hiển thị trong Hình 3-18.

![](images/047a0605bf692f6ba9a0c48b92a4795b3c5014ddb13ce29b1d74250be7f8a3bb.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["0"] --> B["1"]
B --> C["2"]
C --> D["3"]
D --> E["4"]
E --> F["5"]
F --> G["6"]
G --> H["7"]
H --> I["8"]
Tôi --> J["2"]
J --> K["3"]
K --> L["4"]
L --> M["5"]
M --> N["6"]
N --> O["7"]
O --> P["8"]
P --> Q["9"]

đồ thị con Thời gian
R["0"] --> S["1"]
S --> T["E"]
T --> U["D"]
U --> V["D"]
V --> W["D"]
W --> X["D"]
X --> Y["2"]
Y --> Z["3"]
Z --> AA["4"]
AA --> AB["5"]
AB --> AC["6"]
AC --> AD["7"]
AD --> AE["8"]
kết thúc

Lỗi đồ thị con
AF["Error"] --> AG["Khung bị loại bỏ bởi lớp liên kết dữ liệu"]
kết thúc

Khoảng thời gian chờ của đồ thị con
AH["Khoảng thời gian chờ"] --> AI
kết thúc

kiểu A điền:#f9f,đột quỵ:#333
tô màu kiểu B:#f9f,đột quỵ:#333
kiểu C điền:#f9f,đột quỵ:#333
tô màu kiểu D:#f9f,đột quỵ:#333
tô màu kiểu E:#f9f,đột quỵ:#333
tô màu kiểu F:#f9f,đột quỵ:#333
kiểu G tô màu:#f9f,đột quỵ:#333
kiểu H tô màu:#f9f,đột quỵ:#333
kiểu tôi điền:#f9f,đột quỵ:#333
kiểu J điền:#f9f,đột quỵ:#333
kiểu K điền:#f9f,đột quỵ:#333
tô màu kiểu L:#f9f,đột quỵ:#333
kiểu M điền:#f9f,đột quỵ:#333
kiểu N tô:#f9f,đột quỵ:#333
kiểu O điền:#f9f,đột quỵ:#333
kiểu P điền:#f9f,đột quỵ:#333
kiểu Q điền:#f9f,đột quỵ:#333
đồ thị con Thời gian
R
S
T
Bạn
V
W
X
Y
Z
AA
AB
AC
QUẢNG CÁO
AE
AF
À
kết thúc

Lỗi đồ thị con
AI
AJ
AK
AL
AM
AN
AO
AP
Q
AR
NHƯ
TẠI
Úc
AV
AW
AX
AY
AZ
BA
BB
TCN
BD
ĐƯỢC
BF
BG
BH
BI
BJ
BK
BL
BM
BN
BÔ
BP
BPB
BPB
BPB
BPB
kết thúc

lưu ý bên phải A: Khoảng thời gian chờ
```
</details>

![](images/e960aaaa3c6738958c131fc54bb45d79d1943e227cc4abbb1ad757f14692e37f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["0"] --> B["1"]
B --> C["2"]
C --> D["3"]
D --> E["4"]
E --> F["5"]
F --> G["6"]
G --> H["7"]
H --> I["8"]
Tôi --> J["9"]
J --> K["10"]
K --> L["11"]
L --> M["12"]
M --> N["13"]
N --> O["14"]

A -->|Ack 0| P["0"]
B -->|Ack 1| Hỏi["1"]
C -->|Nak 2| R["E"]
D -->|Ack 5| S["2"]
E -->|Ack 6| T["3"]
F -->|Ack 7| Bạn["4"]
G -->|Ack 8| V["5"]
H -->|Ack 9| W["6"]
Tôi -->|Ack 10| X["7"]
J -->|Ack 11| Y["8"]
K -->|Ack 12| Z["9"]
L -->|Ack 13| AA["10"]
M -->|Ack 14| AB["11"]
N -->|Ack 15| AC["12"]
O -->|Ack 16| QUẢNG CÁO["13"]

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
tô màu kiểu L:#fff,đột quỵ:#000
kiểu M điền:#fff,đột quỵ:#000
kiểu N điền:#fff,đột quỵ:#000
kiểu O điền:#fff,đột quỵ:#000
kiểu P điền:#fff,đột quỵ:#000
kiểu Q điền:#fff,đột quỵ:#000
kiểu R điền:#fff,đột quỵ:#000
kiểu S điền:#fff,đột quỵ:#000
kiểu T điền:#fff,đột quỵ:#000
kiểu chữ U điền:#fff,đột quỵ:#000
tô màu kiểu V:#fff,đột quỵ:#000
kiểu W điền:#fff,đột quỵ:#000
kiểu X điền:#fff,đột quỵ:#000
kiểu Y điền:#fff,đột quỵ:#000
kiểu Z điền:#fff,đột quỵ:#000
kiểu điền AA:#fff,đột quỵ:#000
kiểu tô màu AB:#fff,đột quỵ:#000
```
</details>

Hình 3-18. Pipelining and error recovery (tạm dịch: Khắc phục lỗi và phục hồi lỗi ). Ảnh hưởng của lỗi khi (a) kích thước cửa sổ của bộ nhận là 1 và (b) kích thước cửa sổ của bộ nhận là lớn.

Một lựa chọn, được gọi là go-back-n, là cho người nhận chỉ cần loại bỏ tất cả các khung tiếp theo, gửi không có sự thừa nhận cho các khung bị loại bỏ. Chiến lược này

tương ứng với cửa sổ nhận kích cỡ 1. Nói cách khác, lớp liên kết dữ liệu từ chối chấp nhận bất kỳ khung nào, ngoại trừ khung kế tiếp mà nó phải đưa cho lớp mạng. Nếu cửa sổ của người gửi đầy trước khi hết thời gian đếm, đường ống sẽ bắt đầu rỗng. Cuối cùng, người gửi sẽ hết thời gian và truyền lại theo thứ tự tất cả các khung không được nhận, bắt đầu với khung bị hỏng hay bị mất. Cách tiếp cận này có thể lãng phí rất nhiều băng thông nếu tỷ lệ lỗi cao.

Trong Hình 3-18 (a) chúng ta thấy trường hợp " go-back-n " (trở lại) trong đó cửa sổ của người nhận là 1. Khung 0 và 1 được nhận và thừa nhận chính xác. Tuy nhiên, khung 2 bị hỏng hoặc mất. Người gửi, không biết vấn đề này, tiếp tục gửi khung cho đến khi hết giờ hẹn cho khung 2. Sau đó nó sao lưu vào khung 2 và bắt đầu lại với nó, gửi 2, 3, 4, v. v. lại lần nữa.

# Lặp lại có chọn lọc

Giao thức go-back-n hoạt động tốt nếu lỗi hiếm gặp, nhưng nếu đường dây kém, nó lãng phí rất nhiều băng thông trên các khung truyền lại. Chúng ta cần làm tốt hơn thế. Và nó có thể. Một chiến lược thay thế, giao thức lặp lại có chọn lọc, là cho phép người nhận chấp nhận và đệm các khung chính xác nhận được sau một khung bị hỏng hoặc mất.

Khi nó được dùng, một khung sai được nhận sẽ bị loại bỏ, còn mọi khung tốt được nhận sau khi nó được chấp nhận và được đệm. Khi người gửi hết thời gian, chỉ khung cũ nhất chưa được thông báo mới được truyền lại. Nếu khung đó đến đúng, người nhận có thể gửi đến lớp mạng, theo thứ tự, mọi khung đã được đệm. Lặp lại chọn lọc tương ứng với cửa sổ người nhận lớn hơn 1. Cách tiếp cận này có thể cần một lượng lớn bộ nhớ lớp liên kết dữ liệu nếu cửa sổ lớn.

Lặp lại chọn lọc thường được kết hợp với việc người nhận gửi một lời xác nhận âm (NAK) khi nó phát hiện lỗi, ví dụ, khi nó nhận được lỗi tổng kiểm tra hoặc khung ngoài trình tự.NAK kích thích truyền lại trước khi thời gian đếm ngược tương ứng hết hạn và do đó cải thiện hiệu suất.

Trong hình 3-18 (b ), khung 0 và 1 lại được nhận và thừa nhận một cách chính xác, còn khung 2 bị mất. Khi khung 3 đến nơi nhận, lớp liên kết dữ liệu ở đó nhận ra nó đã bỏ lỡ một khung, nên nó gửi lại một NAK cho 2, nhưng bộ đệm 3. Khi khung 4 và 5 đến, chúng cũng được đệm bởi lớp liên kết dữ liệu thay vì được chuyển qua lớp mạng. Cuối cùng, NAK 2 trở lại cho người gửi, và ngay lập tức gửi lại khung 2. Khi nó đến, lớp liên kết dữ liệu giờ có 2, 3, 4, và 5, và có thể chuyển tất cả chúng sang lớp mạng theo thứ tự đúng. Nó cũng có thể thừa nhận tất cả các khung lên đến và bao gồm 5, như trong hình. Nếu NAK bị mất, cuối cùng người gửi sẽ tạm dừng khung 2 và tự gửi nó (và chỉ nó) theo ý mình, nhưng có thể là một lúc sau.

Hai cách tiếp cận thay thế này là sự đánh đổi giữa việc sử dụng hiệu quả băng thông và không gian đệm lớp liên kết dữ liệu. Tùy thuộc vào tài nguyên nào khan hiếm hơn, có thể sử dụng một trong hai. Hình 3-19 cho thấy một giao thức go-back-n trong đó

/\ * Giao thức 5 (Go-back-n) cho phép nhiều khung đang chạy. Người gửi có thể truyền lên đến các khung MAX\ SEQ mà không cần đợi một cái nút. Thêm nữa, không giống giao thức trước, lớp mạng không phải lúc nào cũng giả định có gói tin mới. Thay vào đó, lớp mạng gây ra một sự kiện sẵn sàng của lớp mạng khi có gói tin cần gửi. \ */

#define MAX\_SEQ 7

typedef enum {frame\_arrival, cksum\_err, hết thời gian, mạng\_layer\_ready} sự kiện\_type;

#include "giao thức.h"

```lisp
static boolean giữa(seq_nr a, seq_nr b, seq_nr c)
{
/* Trả lại đúng nếu a <= b < c tròn; nếu không thì sai. */
if ((a <= b) & & (b < c)) || ((c < a) & & (a <= b)) || ((b < c) & & (c < a)))
return(true);
khác 
trả lại (sai);
}

static void send_data(seq_nr frame_nr, seq_nr frame_expected, bộ đệm gói[])
{
/* Xây dựng và gửi khung dữ liệu. */
khung s;    /* biến cào */
s.info = buffer[frame_nr];    /* chèn gói tin vào khung */
s.seq = frame nr; /* chèn số thứ tự dãy vào frame */
s.ack = (khung mong đợi + MAX SEQ) % (MAX SEQ + 1); /* cõng ack */
to_physical_layer(&s);    /*truyền khung hình*/
start_timer(frame_nr);    /*bắt đầu chạy bộ đếm thời gian */
} 
```

```c
void giao thức5(void)
{
seq nr khung kế tới gửi; /* MAX SEQ > 1; được dùng cho luồng ra */
seq_nr ack_expected; /* frame cũ nhất chưa được thừa nhận */
khung nr dự kiến; /* khung kế tiếp dự kiến trên luồng nhập */
khung r; /* biến cào */
bộ đệm gói tin [MAX SEQ + 1]; / * bộ đệm cho luồng ra */
seq nr đã hỗ trợ; / * số bộ đệm kết xuất hiện đang được dùng */
seq nr i; / * được dùng để chỉ mục vào mảng đệm */
sự kiện loại sự kiện;
Enable_network_layer(); /* cho phép các sự kiện network_layer_ready */
ack_expected = 0; /* gói tin tiếp theo dự kiến sẽ gửi đến */
next_frame_to_send = 0; /* khung hình tiếp theo sẽ xuất hiện */
khung dự kiến = 0; /* số khung dự kiến đến */
nbuffered = 0; /* ban đầu không có gói tin nào được đệm */
while (đúng) {
wait_for_event(&event); /* bốn khả năng: xem event_type ở trên */ 
```

```c
switch(sự kiện) {
case network layer ready: /* layer network has a packet to send */
/* Chấp nhận, lưu và truyền khung mới. */
from_network_layer(&buffer[next_frame_to_send]); /*lấy gói tin mới*/
nbuffered = nbuffered + 1; / * mở rộng cửa sổ của người gửi */
send_data(next_frame_to_send, frame_expected, buffer); /*truyền khung hình*/
inc(next_frame_to_send);    /* nâng cao cạnh cửa sổ phía trên của người gửi */
nghỉ;
khung case đến: /* một khung dữ liệu hay điều khiển đã đến */
from_physical_layer(&r);    /*lấy frame từ lớp vật lý*/
if (r.seq == frame_expected) {
/* Các khung chỉ được chấp nhận theo thứ tự. */
to_network_layer(&r.info);    /*chuyển gói tin tới lớp mạng */
inc(frame_expected);    /* tiến tới cạnh dưới của cửa sổ bộ thu */
}
/ * Ack n hàm ý n - 1, n - 2, v. v. Kiểm tra cái này. */
while (giữa(ack_expected, r.ack, next_frame_to_send)) {
/* Xử lý ack cõng. */
nbuffered = nbuffered-1; /* ít hơn một khung nên được đệm */
stop_timer(ack_expected);    /* frame đến nơi còn nguyên vẹn; dừng hẹn giờ */
inc(ack_expected);    /*cửa sổ người gửi hợp đồng */
}
phá vỡ;
case cksum_err: break;    /*bỏ qua các khung hình xấu */
hết thời gian chờ trường hợp: /* rắc rối; truyền lại tất cả các khung hình còn sót lại */
next_frame_to_send = ack_expected;    /* bắt đầu truyền lại ở đây */
for (i = 1; i <= nbuffered; i++) {
send_data(next_frame_to_send, frame_expected, buffer); /*gửi lại khung*/
inc(next_frame_to_send);    /*chuẩn bị gửi tin tiếp theo*/
}
}
if (được đệm < MAX_SEQ)
Enable_network_layer();
khác
vô hiệu hóa_network_layer();
} 
```  
Hình 3-19. Giao thức cửa sổ trượt sử dụng go-back-n.

lớp liên kết dữ liệu nhận chỉ chấp nhận các khung theo thứ tự; các khung theo sau một lỗi bị loại bỏ. Trong giao thức này, lần đầu tiên chúng ta đã bỏ giả định rằng lớp mạng luôn luôn có một nguồn cung vô hạn gói tin. Khi lớp mạng có gói tin muốn gửi, nó có thể gây ra một sự kiện sẵn sàng của mạng. Để ép buộc giới hạn điều khiển luồng trên cửa sổ người gửi hoặc số khung không được nhận biết có thể xuất hiện bất cứ lúc nào, lớp liên kết dữ liệu phải có khả năng ngăn cản lớp mạng làm phiền nó với công việc thêm. Thủ tục thư viện bật \ " mạng\ " lớp và tắt \ " mạng\ " lớp thực hiện công việc này.

Số tối đa các khung có thể xuất hiện tại bất kỳ thời điểm nào không phải bằng kích cỡ của không gian số dãy. Đối với go-back-n, các khung MAX\ SEQ có thể xuất hiện tại bất kỳ thời điểm nào, mặc dù có các số dãy MAX\ SEQ + 1 riêng biệt (là 0, 1, . . ., MAX\ SEQ ). Chúng ta sẽ thấy một hạn chế chặt chẽ hơn nữa cho giao thức tiếp theo, lặp lại có chọn lọc. Để xem tại sao cần hạn chế này, xem kịch bản sau với MAX\ SEQ = 7:

1. Người gửi gửi các khung từ 0 đến 7.   
2. Lời cảm ơn được cõng cho số 7 sẽ được gửi lại cho người gửi.
3. Người gửi gửi thêm 8 khung hình nữa, một lần nữa với thứ tự từ 0 đến 7.
4. Một lời cảm ơn khác được cõng trên vai cho khung 7 xuất hiện.

Câu hỏi là: có phải cả tám khung hình thuộc lô thứ hai đến thành công, hay cả tám bị mất (tính là loại bỏ sau khi lỗi là mất)? Trong cả hai trường hợp, người nhận sẽ gửi khung 7 như là sự ghi nhận. Người gửi không có cách nào để nói. Vì lý do này, số tối đa các khung hình đang hiển thị phải được giới hạn trong MAX\ SEQ (và không phải MAX\ SEQ + 1).

Mặc dù giao thức 5 không đệm các frame đến sau một lỗi, nó không thoát khỏi vấn đề đệm hoàn toàn. Vì một người gửi có thể phải truyền lại tất cả các frame không được nhận biết trong một thời gian tương lai, nó phải bám vào tất cả các frame đã truyền cho đến khi nó biết chắc chắn rằng chúng đã được chấp nhận bởi người nhận.

Khi một sự thừa nhận xuất hiện cho khung n, các khung n-1, n-2, v. v. cũng tự động được thừa nhận. Loại thừa nhận này được gọi là một sự thừa nhận tích luỹ. Đặc tính này đặc biệt quan trọng khi một số khung thừa nhận trước đó bị mất hoặc bị cắt xén. Bất cứ khi nào một sự thừa nhận xuất hiện, lớp liên kết dữ liệu kiểm tra xem có bộ đệm nào có thể được giải phóng hay không. Nếu bộ đệm có thể được giải phóng (tức là có một số chỗ trống trong cửa sổ), một lớp mạng đã bị chặn trước đây có thể được phép gây ra nhiều sự kiện sẵn sàng hơn.

Với giao thức này, chúng ta giả định rằng luôn luôn có lưu lượng ngược để nhận. Giao thức 4 không cần giả định này vì nó gửi lại một khung mỗi khi nhận được một khung, ngay cả khi nó đã gửi khung đó. Trong giao thức tiếp theo, chúng ta sẽ giải quyết vấn đề lưu lượng một chiều một cách tao nhã.

Vì giao thức 5 có nhiều khung hình đang chạy, nó cần nhiều bộ đếm thời gian một khung hình đang chạy. Mỗi khung thời gian khác nhau, độc lập với những khung khác. Tuy nhiên, tất cả những bộ đếm thời gian này có thể dễ dàng được mô phỏng trong phần mềm, dùng một đồng hồ phần cứng duy nhất gây ngắt theo định kỳ. Thời gian chờ đợi tạo thành một danh sách liên kết, với mỗi nút của danh sách chứa số dấu tích của đồng hồ cho đến khi hết giờ, khung đang được hẹn giờ, và một con trỏ đến nút kế tiếp.

![](images/16277b4ae78e06d7d81255e81559ddbf5f51657c1a3ecd9089b46c19cb56ff9f.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["10:00:00.000"] --> B["5 1"]
B --> C["8 2"]
C --> D["6 3"]
D --> E["Tick to go"]
F["Con trỏ tới thời gian chờ tiếp theo"] --> B
G["Khung hình đang được tính giờ"] --> C
H["Thời gian thực"] --> A
```
</details>

(a)

![](images/152602aa069e3d4ee4dd957a5aeb614be40009d7e0c3bbdac4e35964c73112bc.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["10:00:00.005"] --> B["8"]
B --> C["2"]
C --> D["6"]
D --> E["3"]
```
</details>

(b)   
Hình 3-20. Mô phỏng nhiều bộ đếm thời gian trong phần mềm. (a) Thời gian chờ đợi đã được xếp hàng. (b) Tình huống sau khi thời gian chờ đợi đầu tiên đã hết hạn.

Để minh họa cách thực hiện bộ đếm thời gian, hãy xem ví dụ của Fig. 3-20 (a ). Giả sử rằng đồng hồ kêu một lần mỗi 1 msec. Ban đầu, thời gian thực là 10:00: 00.000; ba thời gian chờ đợi đang chờ, tại 10:00: 00.005, 10:00: 00.013, và 10:00: 00.019. Mỗi lần đồng hồ phần cứng kêu, thời gian thực được cập nhật và bộ đếm

Trong giao thức này, cả người gửi và người nhận đều duy trì một cửa sổ có số dãy nổi bật và có thể chấp nhận. Kích cỡ cửa sổ của người gửi bắt đầu ở 0 và tăng lên một số tối đa đã xác định trước. Ngược lại, cửa sổ của người nhận luôn luôn cố định về kích cỡ và bằng số tối đa đã xác định trước. Người nhận có một bộ đệm dành riêng cho mỗi số dãy bên trong cửa sổ cố định của nó. Có một bit (đã định sẵn) liên kết với mỗi bộ đệm để cho biết bộ đệm là đầy hay rỗng. Mỗi khi một frame đến, số dãy của frame được hàm giữa kiểm tra xem nó có nằm trong cửa sổ hay không. Nếu có, và nếu nó chưa được nhận, nó được chấp nhận và được cất giữ. Hành động này được thực hiện không phụ thuộc vào việc frame có chứa gói tin kế tiếp mà lớp mạng mong đợi hay không. Tất nhiên, nó phải được giữ trong lớp liên kết dữ liệu và không được chuyển qua lớp mạng cho đến khi mọi frame có số thấp hơn đã được chuyển đến lớp mạng theo thứ tự đúng. Một giao thức dùng thuật toán này được đưa ra trong Hình 3-21.

Nhận không hệ quả đưa ra những ràng buộc thêm nữa đối với các số thứ tự khung so với các giao thức trong đó các khung chỉ được chấp nhận theo thứ tự. Chúng ta có thể minh họa vấn đề dễ dàng nhất bằng một ví dụ. Giả sử chúng ta có một số thứ tự 3-bit, để cho người gửi được phép truyền tới bảy khung trước khi bị yêu cầu chờ một sự xác nhận.

```c
/* Giao thức 6 (Lặp lại chọn lọc) chấp nhận các khung không có thứ tự, nhưng chuyển các gói tin theo thứ tự tới lớp mạng. Có bộ đếm thời gian được liên kết với mỗi khung đang chạy. Khi bộ đếm thời gian hết hạn, chỉ khung đó được truyền lại, không phải tất cả các khung đang chạy, như trong giao thức 5. */
# định nghĩa MAX SEQ 7 /* nên là 2^n - 1 */
#define NR_BUFS ((MAX_SEQ + 1)/2)

typedef enum {frame_arrival, cksum_err, timeout, network_layer_ready, ack_timeout} event_type;
#include "giao thức.h"

boolean no nak = true; / * no nak has been sent yet */
seq nr khung cũ nhất = MAX SEQ + 1; /* giá trị ban đầu chỉ dành cho trình mô phỏng */

static boolean giữa(seq_nr a, seq_nr b, seq_nr c)
{
/ * Giống như trong giao thức 5, nhưng ngắn hơn và ít rõ ràng hơn. */
trả về ((a <= b) & & (b < c)) ll ((c < a) & & (a <= b)) ll ((b < c) & & (c < a));
}

void tĩnh gửi khung (kiểu khung fk, seq khung nr, seq khung nr mong đợi, bộ đệm gói tin [])
{
/ * Xây dựng và gửi dữ liệu, Ack, hoặc nak frame. */
frame s;    /* biến cào */
s.kind = fk; /* kind == data, ack, or nak */
if (fk == data) s.info = buffer(frame_nr % NR_BUFS);
s.seq = frame nr; /* chỉ có nghĩa với các frame dữ liệu */
s.ack = (frame_expected + MAX_SEQ) % (MAX_SEQ + 1);
nếu (fk == nak) không nak = false; / * một nak trên mỗi khung, làm ơn */
to_physical_layer(&s);    /*truyền khung hình*/
if (fk == data) start_timer(frame_nr % NR_BUFS);
stop_ack_timer();    /* không cần khung ack riêng */
}
void giao thức6(void)
{
seq_nr ack_expected;    /*cạnh dưới cửa sổ người gửi */
seq nr khung kế tới gửi; / * cạnh trên của cửa sổ người gửi + 1 */
seq_nr frame_expected;    /*cạnh dưới cửa sổ nhận */
seq nr quá xa; / * cạnh trên của cửa sổ máy thu + 1 */
int i;    /* lập chỉ mục vào vùng đệm */
frame r;    /* biến cào */
packet out_buf[NR_BUFS];    /* vùng đệm cho luồng gửi đi */
gói in_buf[NR_BUFS];    /* vùng đệm cho luồng vào */
boolean đã đến[NR_BUFS];    /* bản đồ bit gửi đến */
seq nr đã đệm; / * hiện tại có bao nhiêu bộ đệm kết xuất */
event_type sự kiện;
enable_network_layer();    /*khởi tạo */
ack dự kiến = 0; /* dự kiến ack tiếp theo trên luồng nhập */
khung kế đến gửi = 0; /* số khung gửi đi kế tiếp */

frame_expected = 0;
too_far = NR_BUFS;
nbuffered = 0; /* ban đầu không có gói tin nào được đệm */
với (i = 0; i < NR BUFS; i++) đến [i] = sai;
while (đúng) {
wait_for_event(&event);    /* năm khả năng: xem event_type ở trên */ 
```

```c
switch(sự kiện) {
case network layer ready: /* chấp nhận, lưu, và truyền một khung mới */
nbuffered = nbuffered + 1; / * mở rộng cửa sổ */
from_network_layer(&out_buf[next_frame_to_send % NR_BUFS]); /*lấy gói tin mới*/
send_frame(data, next_frame_to_send, frame_expected, out_buf); /*truyền khung hình*/
inc(next_frame_to_send);    /* nâng cao cạnh cửa sổ phía trên */
nghỉ;

khung case đến: /* một khung dữ liệu hay điều khiển đã đến */
from_physical_layer(&r);    /* lấy frame đến từ lớp vật lý */
if (r.kind == data) {
/* Một khung không bị hư hại đã đến. */
if ((r.seq != frame_expected) && no_nak)
send_frame(nak, 0, frame_expected, out_buf); khác start_ack_timer();
if (between(frame_expected,r.seq,too_far) && (arrived[r.seq%NR_BUFS]==false)) {
/* Các khung có thể được chấp nhận theo bất kỳ thứ tự nào. */
đã đến [r.seq % NR BUFS] = đúng;/* đánh dấu bộ đệm là đầy đủ */
trong " buf [r.seq % NR BUFS] = r.info;/* chèn dữ liệu vào bộ đệm */
while (đã đến[frame_expected % NR_BUFS]) {
/* Truyền khung và cửa sổ nâng cao. */
to_network_layer(&in_buf[frame_expected % NR_BUFS]);
no_nak = true;
đã đến[frame_expected % NR_BUFS] = false;
inc(frame_expected);    /* tiến tới cạnh dưới của cửa sổ bộ thu */
inc(too_far);    /* nâng cao cạnh trên của cửa sổ người nhận */
khởi chạy "ack time () "; / * để xem có cần ack riêng */
}
}
}
if((r.kind==nak) && between(ack_expected,(r.ack+1)% (MAX_SEQ+1),next_frame_to_send))
send_frame(data, (r.ack+1) % (MAX_SEQ + 1), frame_expected, out_buf);
while (giữa(ack_expected, r.ack, next_frame_to_send)) {
nbuffered = nbuffered-1; / * handle piggybacked ack * /
stop_timer(ack_expected % NR_BUFS);    /* khung đến còn nguyên vẹn */
inc(ack_expected);    /* nâng cao cạnh dưới cửa sổ người gửi */
}
nghỉ;

trường hợp cksum_err:
if (no nak) send frame (nak, 0, frame expected, outbuf); / * frame bị hỏng */
nghỉ;

trường hợp hết thời gian chờ:
send_frame(data,old_frame, frame_expected, out_buf); /*chúng tôi đã hết thời gian chờ*/
nghỉ;

trường hợp ack_timeout:
send_frame(ack,0,frame_expected, out_buf);    /* bộ đếm thời gian xác nhận đã hết hạn; gửi xác nhận */
}

if (nbuffered < NR_BUFS) allow_network_layer(); nếu không thì vô hiệu hóa_network_layer();
} 
```  
Hình 3-21. Một giao thức cửa sổ trượt sử dụng lặp lại có chọn lọc.

Ban đầu, cửa sổ của người gửi và người nhận được hiển thị trong Hình 3-22 (a ). Người gửi hiện truyền các khung từ 0 đến 6. Cửa sổ của người nhận cho phép nó chấp nhận bất kỳ khung nào có số thứ tự từ 0 đến 6. Tất cả bảy khung đến đúng, vì vậy người nhận thừa nhận chúng và mở cửa sổ của nó để cho phép nhận 7, 0, 1, 2, 3, 4 hoặc 5, như trong Hình 3-22 (b ). Tất cả bảy bộ đệm được đánh dấu trống.

![](images/200c4b9e031793b4b829134cf9ca99ddef0cf56ed383e1f32e87837f729b42ca.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Người gửi 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7
Người nhận 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7 0 1 2 3 4 5 6 7
(a) (b) (c) (d)
</details>

Hình 3-22. (a) Tình huống ban đầu với cửa sổ cỡ 7. (b) Sau khi 7 khung hình đã được gửi và nhận nhưng không được thừa nhận. (c) Tình huống ban đầu với cửa sổ cỡ 4. (d) Sau khi 4 khung hình đã được gửi và nhận nhưng không được thừa nhận.

Tại thời điểm này, thảm họa xảy ra dưới dạng một tia sét đánh vào cột điện thoại và xóa sạch tất cả các lời cảm ơn. Giao thức nên hoạt động chính xác bất chấp thảm họa này. Người gửi cuối cùng đã tính toán thời gian và truyền lại khung 0. Khi khung này đến người nhận, một kiểm tra được thực hiện để xem liệu nó có nằm trong cửa sổ của người nhận hay không. Thật không may, trong Hình 3-22 (b) khung 0 nằm trong cửa sổ mới, vì vậy nó được chấp nhận như một khung mới. Người nhận cũng gửi một lời cảm ơn

Người gửi vui mừng khi biết rằng mọi khung đã truyền đến đúng, nên nó mở cửa sổ của nó và gửi ngay các khung 7, 0, 1, 2, 3, 4, và 5. Khung 7 sẽ được người nhận chấp nhận và gói tin của nó sẽ được gửi trực tiếp đến lớp mạng. Ngay sau đó, lớp liên kết dữ liệu nhận kiểm tra xem nó đã có khung 0 hợp lệ chưa, phát hiện ra nó hợp lệ, và gửi gói tin đã đệm cũ đến lớp mạng như thể nó là gói tin mới. Kết quả là, lớp mạng nhận được gói tin không đúng, và giao thức bị lỗi.

Bản chất của vấn đề là sau khi người nhận nâng cấp cửa sổ của nó, phạm vi các số thứ tự hợp lệ mới sẽ chồng lên số thứ tự cũ. Do đó, loạt khung hình tiếp theo có thể là một trong hai bản sao (nếu tất cả các lời cảm ơn đều bị mất) hoặc một bản sao mới (nếu tất cả các lời cảm ơn đều được nhận ). Người nhận kém không có cách nào phân biệt hai trường hợp này.

Cách thoát khỏi tình trạng khó xử này nằm ở việc đảm bảo rằng sau khi máy thu đã nâng cấp cửa sổ của nó, không có sự trùng lặp với cửa sổ gốc. Để đảm bảo không có sự trùng lặp, kích thước cửa sổ tối đa phải bằng nửa phạm vi của dãy số. Tình trạng này được hiển thị trong Hình 3-22 (c) và Hình 3-22 (d ). Với 3 bit, dãy số nằm trong khoảng từ 0 đến 7. Chỉ có bốn bit không được công nhận.

các khung hình nên nổi bật bất cứ lúc nào. Bằng cách đó, nếu bộ nhận vừa chấp nhận các khung hình từ 0 đến 3 và nâng cấp cửa sổ của nó để cho phép chấp nhận các khung hình từ 4 đến 7, nó có thể nói rõ ràng nếu các khung tiếp theo là truyền lại (0 đến 3) hay các khung mới (4 đến 7 ). Nói chung, kích cỡ cửa sổ cho giao thức 6 sẽ là

/$(MAX\_SEQ + 1)/2$
/
.

Một câu hỏi thú vị là: bộ nhận phải có bao nhiêu bộ đệm? Trong bất kỳ điều kiện nào nó sẽ không bao giờ chấp nhận các khung có số thứ tự nằm dưới cạnh dưới của cửa sổ, hay các khung có số thứ tự nằm trên cạnh trên của cửa sổ. Do đó, số bộ đệm cần thiết bằng kích cỡ cửa sổ, chứ không phải bằng phạm vi số thứ tự. Trong ví dụ trước về số thứ tự 3-bit, cần có bốn bộ đệm, đánh số từ 0 đến 3. Khi khung i đến, nó được đặt vào bộ đệm i mod 4. Chú ý rằng mặc dù i và i là những bộ đệm khác nhau, nhưng chúng có thể được đặt vào bộ đệm i mod 4.

/$(i + 4) \mod 4$
/
là "cạnh tranh" cho cùng một bộ đệm, chúng không bao giờ trong cửa sổ cùng một lúc, bởi vì điều đó sẽ ngụ ý kích thước cửa sổ ít nhất là 5.

Vì lý do tương tự, số lượng bộ đếm thời gian cần thiết bằng số lượng bộ đệm, chứ không phải kích thước của không gian chuỗi.Thực tế, một bộ đếm thời gian được liên kết với mỗi bộ đệm.Khi bộ đếm thời gian hết, nội dung của bộ đệm được truyền lại.

Giao thức 6 cũng nới lỏng giả định ngầm rằng kênh được tải nặng. Chúng tôi đã đưa ra giả định này trong giao thức 5 khi chúng tôi dựa vào các khung được gửi theo hướng ngược lại để nhận. Nếu lưu lượng ngược là ánh sáng, các nhận có thể bị giữ lại trong một thời gian dài, điều này có thể gây ra vấn đề. Ở mức cực đoan, nếu có rất nhiều lưu lượng theo một hướng và không có lưu lượng theo hướng khác, giao thức sẽ chặn khi cửa sổ người gửi đạt đến tối đa.

Để làm giảm giả định này, một bộ đếm thời gian phụ trợ được bắt đầu bằng

/$start\_ack\_timer$
/
sau khi một khung dữ liệu trong dãy đến. Nếu không có lưu lượng ngược tự xuất hiện trước khi bộ đếm thời gian này hết hạn, một khung ghi nhận riêng được gửi đi. Một ngắt do bộ đếm phụ trợ được gọi là sự kiện ack\ timeout (tạm dừng ). Với cách sắp xếp này, lưu lượng chỉ có thể chảy theo một hướng, vì thiếu các khung dữ liệu ngược mà trên đó có thể gán các ghi nhận không còn là trở ngại nữa. Chỉ tồn tại một bộ đếm phụ, và nếu không có bộ đếm phụ, thì không còn có một bộ đếm phụ nào.

/$start\_ack\_timer$
/
được gọi trong khi bộ đếm thời gian đang chạy, nó không có tác dụng. Bộ đếm thời gian không được đặt lại hay mở rộng vì mục đích của nó là cung cấp một số tỷ lệ tối thiểu của các lời cảm ơn.

Điều cần thiết là thời gian chờ liên quan đến bộ đếm thời gian phụ trợ ngắn hơn đáng kể so với thời gian chờ dùng để định thời các khung dữ liệu. Điều kiện này cần thiết để đảm bảo rằng một khung nhận đúng được thừa nhận đủ sớm để bộ đếm thời gian truyền lại của khung không hết hạn và truyền lại khung.

Giao thức 6 dùng chiến lược hiệu quả hơn giao thức 5 để xử lý lỗi. Khi nào người nhận có lý do để nghi ngờ lỗi đã xảy ra, nó gửi một khung ghi nhận âm (NAK) trở lại cho người gửi. Một khung như thế là yêu cầu truyền lại khung đã ghi rõ trong NAK. Trong hai trường hợp, người nhận nên nghi ngờ: khi một khung bị hỏng đến hoặc một khung khác ngoài NAK, nó sẽ gửi một khung ghi nhận âm.

khung đã mong đợi đến (tiềm năng khung bị mất ). Để tránh gửi nhiều yêu cầu truyền lại cùng một khung bị mất, bộ nhận nên theo dõi xem một NAK đã được gửi cho một khung đã cho hay chưa. Biến no\ nak trong giao thức 6 đúng nếu chưa có NAK được gửi cho khung đã mong đợi. Nếu NAK bị hỏng hay mất, không có thiệt hại thực sự nào, vì cuối cùng người gửi sẽ hết thời gian và truyền lại khung bị thiếu. Nếu khung sai đến sau khi một NAK đã được gửi và mất, null sẽ đúng và bộ đếm thời gian phụ trợ sẽ được khởi chạy. Khi nó hết hạn, một ACK sẽ được gửi để đồng bộ hóa người gửi về tình trạng hiện thời của bộ nhận.

Trong một số trường hợp, thời gian cần thiết để một frame truyền đến đích, được xử lý ở đó, và nhận lại lời xác nhận là (gần như) không đổi. Trong những trường hợp này, người gửi có thể điều chỉnh bộ đếm thời gian của nó là "cắt", chỉ lớn hơn một chút so với khoảng thời gian bình thường dự kiến giữa việc gửi một frame và nhận lời xác nhận của nó. NAK không hữu ích trong trường hợp này.

Tuy nhiên, trong những tình huống khác, thời gian khứ hồi có thể rất khác nhau. Ví dụ, nếu lưu lượng ngược không thường xuyên, thời gian trước khi nhận sẽ ngắn hơn khi có lưu lượng ngược và dài hơn khi không có. Người gửi phải đối mặt với lựa chọn hoặc là đặt khoảng thời gian thành một giá trị nhỏ (và có nguy cơ truyền lại không cần thiết) hoặc là đặt nó thành một giá trị lớn (và sẽ không hoạt động trong một thời gian dài sau khi gặp lỗi).

Liên quan chặt chẽ đến vấn đề thời gian chờ và NAK là vấn đề xác định khung nào gây ra thời gian chờ. Trong giao thức 5, nó luôn luôn được mong đợi, vì nó luôn là khung cũ nhất. Trong giao thức 6, không có cách nào dễ dàng để xác định ai đã bị quá giờ. Giả sử các khung từ 0 đến 4 đã được truyền đi, nghĩa là danh sách các khung xuất hiện là 01234, theo thứ tự từ già nhất đến trẻ nhất. Giờ hãy tưởng tượng 0 lần ra, 5 (một khung mới) được truyền đi, 1 lần ra, 2 lần ra, và 6 (một khung mới khác) được truyền đi. Tại thời điểm này, danh sách các khung xuất hiện là 3405126, theo thứ tự từ già nhất đến trẻ nhất. Nếu tất cả lưu lượng truy cập vào (tức là các khung mang ghi nhận) bị mất một lúc, bảy khung xuất hiện sẽ bị quá giờ theo thứ tự đó.

Để ví dụ không trở nên phức tạp hơn, chúng ta đã không chỉ ra cách quản lý bộ đếm thời gian. Thay vào đó, chúng ta chỉ giả định rằng biến \ khung cũ nhất được đặt khi hết thời gian chờ để chỉ ra khung nào đã quá giờ.

# 3.5 GIAO THỨC LIÊN KẾT DỮ LIỆU TRONG THỰC HÀNH

Trong một tòa nhà, mạng LAN được sử dụng rộng rãi để kết nối, nhưng hầu hết cơ sở hạ tầng mạng diện rộng được xây dựng từ các đường điểm đến điểm. Trong Chương 4, chúng ta sẽ xem xét các mạng LAN. Ở đây chúng ta sẽ kiểm tra các giao thức liên kết dữ liệu được tìm thấy trên các mạng LAN.

Trong Internet, có ba tình huống phổ biến. Tình huống thứ nhất là khi gói tin được gửi qua các liên kết cáp quang SONET trong mạng diện rộng. Các liên kết này được sử dụng rộng rãi, ví dụ, để kết nối các bộ định tuyến ở các vị trí khác nhau trong mạng của nhà mạng ISP. Tình huống thứ hai là các liên kết ADSL chạy trên vòng lặp cục bộ của mạng điện thoại ở rìa Internet. Tình huống thứ ba là các liên kết DOCSIS trong vòng lặp cục bộ của mạng cáp. Cả ADSL và DOCSIS đều kết nối hàng triệu cá nhân và doanh nghiệp với Internet.

Internet cần các liên kết điểm-điểm cho các mục đích này, cũng như modem quay số, đường dây thuê bao, modem cáp, v.v. Một giao thức tiêu chuẩn được gọi là PPP (Point-to-Point Protocol) được sử dụng để gửi gói tin qua các liên kết này. PPP được định nghĩa trong RFC 1661 và được xây dựng thêm trong RFC 1662 và các RFC khác (Simpson, 1994a, 1994b ). Các liên kết SONET, ADSL và DOCSIS đều áp dụng PPP, nhưng theo những cách khác nhau.

# 3.5.1 Gói qua SONET

SONET, mà chúng ta đã đề cập ở Mục 2.5.3, là giao thức lớp vật lý được sử dụng phổ biến nhất trên các liên kết cáp quang diện rộng, là xương sống của mạng truyền thông, bao gồm cả hệ thống điện thoại. Nó cung cấp một luồng bit chạy ở tốc độ xác định, ví dụ 2,4 Gbps cho liên kết OC-48. Luồng bit này được tổ chức dưới dạng các trọng tải byte có kích thước cố định, tái diễn mỗi 125 giây.

/$\mu$
/
sec, có hay không có dữ liệu người dùng cần gửi.

Để mang các gói tin qua các liên kết này, một số cơ chế framing là cần thiết để phân biệt các gói tin không thường xuyên với dòng bit liên tục mà chúng được vận chuyển. PPP chạy trên các bộ định tuyến IP để cung cấp cơ chế này, như được trình bày trong Hình 3-23.

![](images/587e7fc759fb0600f59de0746f3bf7907453db8d0667cf4dac5617f09427a25a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Bộ định tuyến"] --> B["IP"]
B --> C["PPP"]
C --> D["SONET"]
D --> E["Sợi quang"]
E --> F["IP"]
F --> G["PPP"]
G --> H["SONET"]
```
</details>

(a)

![](images/5b6c51f1a3e77c15cae2f9d7a9a4547eeeba4db0fae43950b9619cb2ace06772.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["Gói IP"] --> B["Khung PPP"]
B --> C["tải trọng SONET"]
B --> D["tải trọng SONET"]
```
</details>

(b)   
Hình 3-23. Gói tin trên SONET. (a) Một ngăn xếp giao thức. (b) Các mối quan hệ khung.

PPP cải tiến một giao thức trước đó, đơn giản hơn được gọi là SLIP (Giao thức Internet Đường nối tiếp) và được sử dụng để xử lý cấu hình liên kết phát hiện lỗi, hỗ trợ nhiều giao thức, cho phép xác thực, và nhiều hơn nữa.Với một bộ tuỳ chọn rộng, PPP cung cấp ba tính năng chính:

1. Phương pháp dựng khung, trong đó xác định rõ điểm kết thúc của khung này và điểm bắt đầu của khung tiếp theo. Định dạng khung cũng xử lý việc phát hiện lỗi.

2. Giao thức điều khiển liên kết để đưa các dòng lên, thử chúng, đàm phán các phương án và đưa chúng xuống một cách lịch sự khi chúng không còn cần thiết. Giao thức này được gọi là LCP (Link Control Protocol-Giao thức điều khiển liên kết).
3. Một cách thương lượng các tùy chọn lớp mạng theo cách độc lập với giao thức lớp mạng sẽ được sử dụng. Phương pháp được chọn là có một NCP (Giao thức điều khiển mạng) khác nhau cho mỗi lớp mạng được hỗ trợ.

Định dạng khung PPP được chọn để gần giống với định dạng khung của HDLC (High-level Data Link Control), một ví dụ được sử dụng rộng rãi của một họ giao thức trước đó, vì không cần phải phát minh lại bánh xe.

Sự khác biệt chính giữa PPP và HDLC là PPP định hướng byte hơn là định hướng bit.Đặc biệt, PPP sử dụng nhồi byte và tất cả các khung là một số nguyên byte.HDLC sử dụng nhồi bit và cho phép các khung, ví dụ, 30,25 byte.

Tuy nhiên, có một khác biệt lớn thứ hai trong thực tế. HDLC cung cấp khả năng truyền tải đáng tin cậy với cửa sổ trượt, ghi nhận và tạm dừng theo cách chúng tôi đã nghiên cứu. PPP cũng có thể cung cấp khả năng truyền tải đáng tin cậy trong môi trường ồn ào, chẳng hạn như mạng không dây; chi tiết chính xác được xác định trong RFC 1663. Tuy nhiên, điều này hiếm khi được thực hiện trong thực tế. Thay vào đó, " chế độ không có số " gần như luôn được sử dụng trong Internet để cung cấp

Định dạng khung PPP được hiển thị trong Hình 3-24. Mọi khung PPP bắt đầu với byte cờ HDLC chuẩn 0x7E (01111110 ). Byte cờ bị nhồi nếu nó xảy ra trong trường Tải về, dùng byte thoát 0x7D. Byte tiếp theo là byte thoát XORed với 0x20, lật bit thứ năm. Lấy thí dụ, 0x7D 0x5E là dãy thoát cho byte cờ 0x7E. Có nghĩa là có thể tìm kiếm đầu và cuối khung đơn giản bằng cách quét tìm byte 0x7E vì nó sẽ không xảy ra ở nơi khác. Quy tắc hủy khi nhận khung là tìm 0x7D, gỡ bỏ nó, và XOR byte tiếp theo với 0x20. Cũng cần thiết chỉ một byte cờ giữa các khung. Có thể dùng nhiều byte cờ để điền vào liên kết khi không có khung nào được gửi đi.

Sau byte cờ bắt đầu khung, đến trường Địa chỉ. Trường này luôn luôn được đặt thành giá trị nhị phân 11111111 để ngụ ý rằng mọi trạm sẽ chấp nhận khung. Dùng giá trị này để tránh vấn đề phải gán địa chỉ liên kết dữ liệu.

![](images/cb13536e75453b86812e9872e27c9bea568708c20f18c1ede077660b7af0388a.jpg)

<chi tiết>
<tóm tắt>văn bản_hình ảnh</tóm tắt>

Byte 1 1 1 1 hoặc 2 Biến 2 hoặc 4 1
Flag Cờ kiểm tra tải trọng giao thức kiểm soát địa chỉ
01111110 11111111 00000011
01111110
</details>

Hình 3-24. Định dạng khung toàn phần PPP cho thao tác chế độ không đánh số.

Trường Địa chỉ được theo bởi trường Điều khiển, giá trị mặc định là 00000011. Giá trị này ngụ ý một khung không có số.

Vì các trường Địa chỉ và Điều khiển luôn luôn là hằng số trong cấu hình mặc định, LCP cung cấp cơ chế cần thiết cho hai bên đàm phán một tùy chọn để bỏ qua chúng hoàn toàn và lưu 2 byte mỗi frame.

Trường PPP thứ tư là trường Giao thức. Công việc của nó là xác định loại gói tin nào trong trường Payload. Mã bắt đầu với 0 bit được xác định cho IP phiên bản 4, IP phiên bản 6, và các giao thức lớp mạng khác có thể được dùng, như IPX và AppleTalk. Mã bắt đầu với 1 bit được dùng cho các giao thức cấu hình PPP, bao gồm LCP và một NCP khác nhau cho mỗi giao thức lớp mạng được hỗ trợ. Kích cỡ mặc định của trường Giao thức là 2 byte, nhưng nó có thể được thỏa thuận xuống 1 byte bằng LCP. Các nhà thiết kế có lẽ đã quá thận trọng khi nghĩ rằng một ngày nào đó có thể có hơn 256 giao thức được dùng.

Trường Tải có độ dài thay đổi, lên đến một số chiều dài tối đa đã thỏa thuận. Nếu độ dài không được thỏa thuận bằng LCP trong khi thiết lập dòng, thì độ dài mặc định là 1500 byte. Có thể đặt độ đệm theo tải nếu cần thiết.

Sau trường Payload là trường Checksum, thường là 2 byte, nhưng có thể thỏa thuận tổng kiểm 4 byte. Tổng kiểm 4 byte trên thực tế là cùng một CRC 32-bit có đa thức sinh được đưa ra ở cuối Mục 3.2.2. Tổng kiểm 2 byte cũng là một CRC tiêu chuẩn công nghiệp.

PPP là một cơ chế khung có thể mang các gói tin của nhiều giao thức qua nhiều loại lớp vật lý. Để sử dụng PPP qua SONET, các lựa chọn phải thực hiện được nêu rõ trong RFC 2615 (Malis và Simpson, 1999 ). Một tổng kiểm 4 byte được sử dụng, vì đây là phương tiện chính để phát hiện lỗi truyền qua các lớp vật lý, liên kết và mạng. Nên lưu ý rằng các trường Địa chỉ, Kiểm soát và Giao thức không được nén, vì các liên kết SONE

Cũng có một tính năng khác thường. Tải trọng PPP bị xáo trộn (như mô tả trong Mục 2.4.3) trước khi nó được chèn vào tải trọng SONET. xáo trộn XOR tải trọng với một chuỗi giả ngẫu nhiên dài trước khi nó được truyền đi. Vấn đề là luồng bit SONET cần chuyển tiếp bit thường xuyên để đồng bộ hóa. Những chuyển tiếp này đến tự nhiên với sự thay đổi trong tín hiệu thoại, nhưng trong truyền thông dữ liệu người dùng chọn thông tin được gửi và có thể gửi gói tin với thời gian dài 0s. Với xáo trộn, khả năng người dùng có thể gây ra vấn đề bằng cách gửi một thời gian dài 0s được thực hiện cực kỳ thấp.

Trước khi các khung PPP có thể được truyền qua các dòng SONET, liên kết PPP phải được thiết lập và cấu hình. Các giai đoạn mà liên kết đi qua khi nó được đưa lên, sử dụng và đưa xuống một lần nữa được hiển thị trong Hình 3-25.

Liên kết bắt đầu ở trạng thái DEAD, có nghĩa là không có kết nối ở lớp vật lý. Khi một kết nối lớp vật lý được thiết lập, liên kết di chuyển đến THÀNH LẬP. Tại điểm này, các đồng đẳng PPP trao đổi một loạt gói LCP, mỗi gói mang trong trường Payload của khung PPP, để chọn tùy chọn PPP cho liên kết từ các khả năng đã đề cập ở trên. Đồng đẳng khởi tạo đề xuất các tùy chọn, và có thể dùng để tạo liên kết.

![](images/11f150b966c91fb1fc54cb614eed7912cdc3f1c142b3ec96f1c77c36ced845da.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["THÀNH LẬP"] -->|Thất bại| B["XÁC THỰC"]
B --> C["MẠNG"]
C --> D["OPEN"]
D --> E["TERMINATE"]
E --> F["CHẾT"]
F --> G["Nhà cung cấp dịch vụ bị rơi"]
G --> A
H["Hai bên đồng ý phương án"] --> B
I["Xác thực thành công"] --> B
J["Cấu hình NCP"] --> D
K["Xong"] --> E
L["Đã phát hiện sóng mang"] --> A
```
</details>

Hình 3-25. Sơ đồ hiện trạng đưa liên kết PPP lên xuống

Người phản hồi cũng có thể đưa ra những đề xuất thay thế.

Nếu việc đàm phán tùy chọn LCP thành công, liên kết đạt đến trạng thái CHỨNG THỰC. Bây giờ hai bên có thể kiểm tra danh tính của nhau, nếu muốn. Nếu việc xác thực thành công, nhập vào trạng thái Mạng và gởi một loạt gói tin NCP để cấu hình lớp mạng. Rất khó để khái quát hóa giao thức NCP, vì mỗi cái là đặc trưng cho một giao thức lớp mạng nào đó, và cho phép thực hiện yêu cầu cấu hình đặc trưng cho giao thức đó. Lấy thí dụ, đối với IP, việc gán địa chỉ IP cho cả hai đầu của liên kết là khả năng quan trọng nhất.

Khi đạt tới MỞ, việc vận chuyển dữ liệu có thể xảy ra. Chính trong trạng thái này mà gói tin IP được mang theo trong khung PPP qua đường SONET. Khi việc vận chuyển dữ liệu hoàn tất, liên kết di chuyển vào trạng thái CHẤM DỨT, và từ đó nó di chuyển trở lại trạng thái ĐỊNH CƯ khi kết nối lớp vật lý bị bỏ.

# 3.5.2 ADSL (Vòng thuê bao kỹ thuật số không đối xứng)

ADSL kết nối hàng triệu thuê bao tại nhà với Internet với tốc độ megabit/giây thông qua cùng một vòng lặp cục bộ điện thoại được sử dụng cho dịch vụ điện thoại cũ. Ở Mục 2.5.2, chúng ta đã mô tả cách một thiết bị gọi là modem DSL được thêm vào phía nhà. Nó gửi các bit qua vòng lặp cục bộ đến một thiết bị gọi là DSLAM (DSL Access Multiplexer), được phát âm là "dee-slam" trong văn phòng cục bộ của công ty điện thoại. Bây giờ

Hình 3-26 cho thấy hình ảnh tổng thể của các giao thức và thiết bị được sử dụng với ADSL. Các giao thức khác nhau được triển khai trong các mạng khác nhau, vì vậy chúng ta có

Chọn để hiển thị kịch bản phổ biến nhất. Trong nhà, một máy tính như PC gửi các gói tin IP đến modem DSL bằng cách sử dụng một lớp liên kết như Ethernet. Modem DSL sau đó gửi các gói tin IP qua vòng lặp cục bộ đến DSLAM bằng các giao thức mà chúng ta sắp nghiên cứu. Tại DSLAM (hoặc bộ định tuyến được kết nối với nó tùy thuộc vào việc thực hiện) các gói tin IP được trích xuất và nhập vào mạng ISP để chúng có thể đến bất kỳ đích nào trên Internet.

![](images/4d815e661da83634c1c67a843b5010408dbfa31fe7b92367c861b0fd1295607a.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị LR
PC["PC"] -->|Ethernet| Khách hàng["'Nhà của khách hàng'"]
Khách hàng --> IP1["IP"]
IP1 -->|modem DSL| IP2["IP"]
IP2 -->|Liên kết| DSLAM["DSLAM (có bộ định tuyến)"]
IP1 --> Ethernet["Ethernet"]
IP2 --> AAL5["AAL5"]
IP2 --> ATM["ATM"]
IP2 --> ADSL["ADSL"]
IP1 --> Trang phục["PPP"]
IP2 --> Trang phục2["PPP"]
IP1 --> Trang phục3["Vòng lặp cục bộ"]
IP2 --> Trang phục4["Vòng lặp cục bộ"]
IP1 --> Trang phục5["Vòng lặp cục bộ"]
style Khách hàng điền:#f9f,đột quỵ:#333
kiểu ISP điền:#bbf,đột quỵ:#333
```
</details>

Hình 3-26. Ngăn xếp giao thức ADSL.

Các giao thức hiển thị trên liên kết ADSL trong Hình 3-26 bắt đầu ở dưới cùng với lớp vật lý ADSL. Chúng dựa trên sơ đồ điều chế số gọi là ghép kênh phân chia tần số trực giao (còn gọi là đa giai đoạn rời rạc) như chúng ta đã thấy trong Mục 2.5.2. Gần đầu của chồng, ngay dưới lớp mạng IP, là PPP. Giao thức này giống với PPP mà chúng ta vừa nghiên cứu cho các gói tin qua SONET. Nó hoạt động theo cùng cách để thiết lập

Giữa ADSL và PPP là ATM và AAL5. Đây là những giao thức mới chưa từng thấy trước đây. ATM (Asynchronous Transfer Mode-Chế độ truyền tải đồng bộ) được thiết kế đầu thập niên 1990 và được tung ra với sự quảng cáo rầm rộ. Nó hứa hẹn một công nghệ mạng có thể giải quyết các vấn đề viễn thông trên thế giới bằng cách hợp nhất giọng nói, dữ liệu, truyền hình cáp, điện báo, bồ câu viễn thông, lon thiếc được kết nối bằng dây và mọi thứ khác thành một hệ thống tích hợp có thể làm mọi thứ cho mọi người. Nhưng điều này đã không xảy ra. Phần lớn vấn đề của ATM tương tự như các giao thức OSI, nghĩa là thời gian, công nghệ, cách thực hiện và chính trị tồi tệ. Tuy nhiên, ATM ít nhất đã thành công hơn nhiều so với OSI. Mặc dù chưa thống lĩnh thế giới, nhưng nó vẫn được sử dụng rộng rãi trong các lĩnh vực như một số đường truyền băng thông rộng như DSL, và đặc biệt là trên các đường WAN trong mạng điện thoại.

ATM là lớp liên kết dựa trên việc truyền các ô thông tin có độ dài cố định. "Đồng bộ hoá" trong tên của nó có nghĩa là các ô không phải lúc nào cũng cần được gửi theo cách các bit được gửi liên tục qua các dòng đồng bộ, như trong SONET. Các ô chỉ cần được gửi khi có thông tin để mang. ATM là công nghệ hướng đến kết nối. Mỗi ô mang một định danh mạch ảo trong SONET.

phần đầu và thiết bị của nó sử dụng định danh này để chuyển tiếp các ô dọc theo các đường dẫn của các kết nối đã thiết lập.

Mỗi ô dài 53 byte, bao gồm một tải trọng 48 byte cộng với một tiêu đề 5 byte. Bằng cách sử dụng các ô nhỏ, ATM có thể linh hoạt chia băng thông của liên kết lớp vật lý giữa những người dùng khác nhau theo lát mỏng. Khả năng này rất hữu ích khi, ví dụ, gửi cả giọng nói và dữ liệu qua một liên kết mà không có gói dữ liệu dài có thể gây ra sự thay đổi lớn về độ trễ của mẫu giọng nói. Lựa chọn khác thường về độ dài ô (ví dụ, so với lựa chọn tự nhiên hơn là

Để gửi dữ liệu qua mạng ATM, nó cần được ánh xạ thành một chuỗi các ô. Việc ánh xạ này được thực hiện với một lớp thích ứng ATM trong một quá trình gọi là phân đoạn và lắp ráp lại. Một số lớp thích ứng đã được xác định cho các dịch vụ khác nhau, từ mẫu thoại định kỳ đến dữ liệu gói tin. Lớp chính được sử dụng cho dữ liệu gói tin là AAL5 (Lớp thích ứng ATM 5).

Khung AAL5 được hiển thị trong Hình 3-27. Thay vì phần đầu, nó có đoạn giới thiệu cho chiều dài và có CRC 4 byte để phát hiện lỗi. Đương nhiên, CRC cũng là một CRC được dùng cho mạng LAN PPP và IEEE 802 như Ethernet. Wang và Crowcroft (1992) đã chỉ ra rằng nó đủ mạnh để phát hiện các lỗi phi truyền thống như sắp xếp lại tế bào. Cũng như trọng tải, khung AAL5 có đệm. Điều này làm tròn chiều

![](images/1e6865371f5ab70b026ddce4224be90a6e9bd0af6b3e74115d8b457493a784e1.jpg)

<chi tiết>
<summary>text_image</summary>

Byte 1 hoặc 2 Biến 0 đến 47 2 2 4
Giao thức PPP Tải trọng PPP Pad Độ dài không sử dụng CRC
AAL5 tải trọng AAL5 trailer
</details>

Hình 3-27. Khung AAL5 mang dữ liệu PPP.

Bây giờ chúng ta đã mô tả ATM, chúng ta chỉ cần mô tả cách PPP sử dụng ATM trong trường hợp ADSL. Nó được thực hiện với một tiêu chuẩn khác gọi là PPPoA (PPP trên ATM ). Tiêu chuẩn này không thực sự là một giao thức (vì vậy nó không xuất hiện trong Hình 3-26) mà là một đặc điểm kỹ thuật về cách làm việc với cả hai khung PPP và AAL5. Nó được mô tả trong RFC 2364 (Gross và cộng sự, 1

Chỉ các trường giao thức PPP và tải trọng được đặt trong tải trọng AAL5, như được hiển thị trong Hình 3-27. Trường giao thức chỉ ra cho DSLAM ở đầu xa xem tải trọng là gói IP hay gói từ một giao thức khác như LCP. Đầu xa biết rằng các ô chứa thông tin PPP vì mạch ảo ATM được thiết lập cho mục đích này.

Trong khung AAL5, không cần thiết phải tạo khung PPP vì nó sẽ không phục vụ mục đích nào; ATM và AAL5 đã cung cấp việc tạo khung. Việc tạo khung nhiều hơn sẽ vô ích. CRC PPP cũng không cần thiết vì AAL5 đã bao gồm cùng một CRC. Cơ chế phát hiện lỗi này bổ sung lớp vật lý ADSL mã hóa mã Reed-Solomon để sửa lỗi và một CRC 1 byte để phát hiện bất kỳ lỗi nào còn lại mà không bị bắt. Sơ đồ này có

# 3.5.3 Đặc tả giao diện dịch vụ dữ liệu qua cáp (DOCSIS)

Giao thức DOCSIS (Data Over Cable Service Interface Specification) thường được mô tả là có hai thành phần: lớp vật lý (PHY ), như mô tả trong chương trước (đôi khi được gọi là lớp con phụ thuộc vào phương tiện vật lý PMD hoặc phương tiện vật lý) và lớp Kiểm soát truy cập phương tiện (MAC ), mà chúng ta sẽ đề cập chi tiết hơn trong Chương 4. Trên lớp vật lý, DOCSIS phải xử lý nhiều tác vụ cho lớp mạng, bao gồm phân bổ băng thông theo hướng ngược dòng

Một khung DOCSIS chứa nhiều thông tin bao gồm chất lượng của các chỉ báo dịch vụ và hỗ trợ phân mảnh hoặc ghép các khung hình. Mỗi chuỗi các khung hình một chiều được gọi là một dòng dịch vụ. Các dòng dịch vụ chính cho phép CMTS (Hệ thống chấm dứt modem cáp trong văn phòng của công ty cáp) truyền thông điệp quản lý đến mỗi modem cáp. Mỗi dòng dịch vụ có một định danh duy nhất và thường được kết hợp với một lớp dịch vụ, có thể là nỗ lực tốt nhất, thăm dò (theo đó modem cáp đưa ra yêu cầu rõ ràng về băng thông), và cung cấp dịch vụ (theo đó modem cáp truyền dữ liệu burst tại một ngày dữ liệu được đảm bảo).

Khi modem cáp được bật, nó thiết lập kết nối với CMTS, thường cho phép nó kết nối với phần còn lại của mạng.Khi đăng ký với CMTS, nó có được các kênh truyền thông ngược dòng và xuôi dòng để sử dụng, cũng như các khoá mã hoá từ CMTS.

Các nhà mạng hạ nguồn cung cấp hai kênh chia sẻ cho tất cả các modem cáp. Theo hướng hạ nguồn, tất cả các modem cáp kết nối với CMTS nhận mọi gói tin được truyền đi. Theo hướng thượng nguồn, nhiều modem cáp truyền đi, và CMTS là bộ nhận đơn. Có thể có nhiều đường dẫn vật lý giữa CMTS và mỗi modem cáp.

Trước DOCSIS 3.1, các gói tin theo hướng hạ lưu được chia thành các khung MPEG 188 byte, mỗi khung có phần đầu 4 byte và tải trọng 184 byte (cái gọi là lớp hội tụ truyền MPEG ). Ngoài bản thân dữ liệu, CMTS định kỳ gửi thông tin quản lý đến modem cáp, bao gồm thông tin về phạm vi, phân bổ kênh và các tác vụ khác liên quan đến phân bổ kênh được thực hiện bởi lớp MAC (mà chúng ta sẽ đề cập chi tiết hơn

Lớp liên kết DOCSIS tổ chức truyền theo hồ sơ điều chế. Hồ sơ điều chế là danh sách các thứ tự điều chế (tức là tải bit) tương ứng với các sóng mang OFDM. Theo hướng hạ lưu, CMTS có thể dùng các hồ sơ khác nhau cho các modem cáp khác nhau, nhưng thông thường, một nhóm các modem cáp có cùng hiệu suất hoặc tương tự sẽ được nhóm lại trong cùng một hồ sơ. Dựa vào nhận dạng dòng chảy dịch vụ và tham số QoS, lớp liên kết (trong DOCSIS 3.1), bây giờ gọi là lớp hội tụ, nhóm các gói tin có cùng hồ sơ vào cùng bộ đệm gửi; thông thường, mỗi hồ sơ có một bộ đệm gửi, mỗi bộ đệm nông để tránh độ trễ đáng kể. Người xây dựng hồ sơ mã hóa ánh xạ mỗi khung DOCSIS đến các hồ sơ FEC tương ứng, chỉ kéo các gói tin từ các bộ đệm hồ sơ khác nhau tại mỗi biên giới hồ sơ mã hóa. Bộ mã hóa FEC xem khung DOCSIS như một luồng bit, không phải là một dãy byte. DOCSIS dựa vào một hồ sơ mã LDPC. Theo hướng hạ lưu, một hồ sơ mã đầy đủ có tới 2027 byte, trong đó có tới 1799 byte là dữ liệu và 225 byte là chẵn lẻ. Trong mỗi byte của một khung DOCSIS, bit ít quan trọng nhất được truyền trước; khi một giá trị nhiều hơn một byte được truyền, các byte được sắp xếp theo thứ tự từ quan trọng nhất đến ít quan trọng nhất, đôi khi được gọi là thứ tự mạng. CMTS cũng có thể nhồi byte: nếu không có khung DOCSIS theo hướng hạ lưu, CMTS chèn các sóng mang phụ chứa đầy bit vào các ký hiệu OFDM, hoặc đơn giản chèn các chuỗi 1 vào hồ sơ mã hóa, như được hiển thị trong Hình 3-28.

Kể từ phiên bản 3.0, DOCSIS đã hỗ trợ một công nghệ gọi là liên kết kênh, cho phép một thuê bao sử dụng đồng thời nhiều kênh ngược dòng và xuôi dòng.Công nghệ này là một hình thức kết hợp liên kết, có thể kết hợp nhiều liên kết vật lý hoặc cổng để tạo ra một kết nối logic duy nhất.DOCSIS 3.0 cho phép tối đa 32 kênh xuôi dòng và 8 kênh ngược dòng được liên kết, trong đó mỗi kênh có thể rộng 6-8 MHz. Liên kết kênh trong DOCSIS 3.1 giống như trong DOCSIS 3.0, mặc dù DOCSIS 3.1 hỗ trợ các kênh ngược dòng và xuôi dòng rộng hơn: sự khác biệt là các kênh ngược dòng và xuôi dòng có thể rộng hơn nhiều (lên đến 192 MHz ở hạ lưu, 96 MHz ở thượng nguồn, so với 6 hoặc 8 MHz ở hạ lưu và lên đến 6,4 MHz ở thượng nguồn).

![](images/6f3653ab7017158b3120c2f0bcb488e14a392d621514423ae480ae09f9a66aee.jpg)

<chi tiết>
<summary>text_image</summary>

V Resv PDU
Ptr
Kết thúc
PDU 0xFF trước đó Bắt đầu
PDU tiếp theo
CW tiêu đề Tải trọng BCH chẵn lẻ LDPC chẵn lẻ S
Byte 2 1-1777 21 21 0-2
</details>

Hình 3-28. DOCSIS Khung ánh xạ từ mã.

DOCSIS 3.0). mặt khác, một modem DOCSIS 3.1 có thể liên kết trên các kênh của nhiều loại (ví dụ: modem DOCSIS 3.1 có thể liên kết một kênh OFDM 192 MHz và bốn kênh SC-QAM 6 MHZ).

# 3.6 TÓM TẮT

Nhiệm vụ của lớp liên kết dữ liệu là chuyển đổi luồng bit thô được cung cấp bởi lớp vật lý thành luồng khung để lớp mạng sử dụng. Lớp liên kết có thể trình bày luồng này với các mức độ tin cậy khác nhau, từ dịch vụ không kết nối, không được công nhận đến dịch vụ đáng tin cậy, hướng kết nối.

Nhiều phương pháp đóng khung khác nhau được dùng, bao gồm số byte, chèn byte, và chèn bit. Giao thức liên kết dữ liệu có thể cung cấp điều khiển sai số để phát hiện hay sửa chữa các khung bị hỏng và truyền lại các khung bị mất. Để ngăn chặn một người gửi nhanh chạy quá một người nhận chậm, giao thức liên kết dữ liệu cũng có thể cung cấp điều khiển luồng. Cơ chế cửa sổ trượt được dùng rộng rãi để tích hợp điều khiển sai số và điều khiển luồng một cách đơn giản. Khi kích cỡ cửa sổ là 1 gói, giao thức dừng-và-

Mã để sửa lỗi và phát hiện lỗi thêm thông tin dư thừa vào thông điệp bằng cách sử dụng nhiều kỹ thuật toán học. Mã tích chập và mã Reed-Solomon được triển khai rộng rãi để sửa lỗi, với mã kiểm tra chẵn lẻ mật độ thấp ngày càng phổ biến. Các mã phát hiện lỗi được sử dụng trong thực tế bao gồm kiểm tra dự phòng theo chu kỳ và tổng kiểm tra. Tất cả các mã này có thể được áp dụng ở lớp liên kết, cũng như ở lớp vật lý và các lớp cao hơn.

Chúng tôi đã kiểm tra một loạt các giao thức cung cấp một lớp liên kết đáng tin cậy bằng cách sử dụng các lời cảm ơn và truyền lại, hay ARQ (Automatic Repeat reQuest ), dưới các giả định thực tế hơn. Bắt đầu từ một môi trường không có lỗi, trong đó người nhận có thể xử lý bất kỳ khung nào được gửi đến nó, chúng tôi giới thiệu kiểm soát dòng chảy, tiếp theo là kiểm soát lỗi với các số thứ tự và thuật toán dừng-và-chờ. Sau đó, chúng tôi sử dụng thuật toán cửa sổ trượt để cho

trễ lan truyền. Bộ nhận có thể hoặc loại bỏ tất cả các khung khác với khung kế tiếp theo thứ tự, hoặc đệm các khung ngoài thứ tự và gửi các lời xác nhận âm để tăng hiệu quả băng thông. Chiến lược thứ nhất là giao thức go-back-n, còn chiến lược thứ hai là giao thức lặp lại có chọn lọc.

Internet sử dụng PPP làm giao thức liên kết dữ liệu chính qua các đường điểm-điểm. Nó cung cấp một dịch vụ không được công nhận không kết nối, sử dụng các byte cờ để phân định các khung và một CRC để phát hiện lỗi. Nó được sử dụng để mang các gói tin qua một loạt các liên kết, bao gồm các liên kết SONET trong các mạng diện rộng và các liên kết ADSL cho gia đình. DOCSIS được sử dụng khi dịch vụ Internet được cung cấp qua mạng truyền hình cáp hiện có.

# VẤN ĐỀ

1. Ethernet dùng một tiền đề kết hợp với một số byte để tách các frame. Điều gì xảy ra nếu một người dùng cố gửi dữ liệu chứa tiền đề này?

2. Mã ký tự được sử dụng trong giao thức liên kết dữ liệu bao gồm các mã sau:

A: 01000111

B: 11100011

CỜ: 01111110

ESC: 11100000

Hiển thị chuỗi bit được truyền (theo nhị phân) cho khung bốn ký tự A B ESC FLAG khi sử dụng mỗi phương pháp framing sau:

(a) Số byte.   
(b) Gắn cờ byte bằng cách nhồi byte.   
(c) Bắt đầu và kết thúc các byte cờ bằng cách nhồi bit.

3. Đoạn dữ liệu sau đây xuất hiện ở giữa luồng dữ liệu dùng thuật toán nhồi byte mô tả trong văn bản: A B ESC C ESC FLAG FLAG D. Kết quả đầu ra sau khi nhồi là gì?

4. Chi phí tối đa trong thuật toán nhồi byte là bao nhiêu?

5. Bạn nhận được đoạn dữ liệu sau: A ESC FLAG A B A FLAG FLAG C B ESC FLAG ESC ESC ESC FLAG FLAG. Bạn biết giao thức dùng nhồi byte. Hiển thị nội dung của mỗi khung sau khi hủy.

6. Bạn nhận được đoạn dữ liệu sau: 0110 0111 1100 1111 0111 1101. Bạn biết giao thức dùng việc nhồi bit. Hiển thị dữ liệu sau khi hủy.

Một người bạn cùng lớp của bạn, Scrooge, đã chỉ ra rằng sẽ thật lãng phí nếu kết thúc mỗi khung bằng một byte cờ và bắt đầu khung tiếp theo bằng một byte cờ thứ hai. Một byte cờ cũng có thể làm được việc này, và một byte được lưu lại sẽ là một byte kiếm được. Bạn có đồng ý không?

8. Một chuỗi bit, 011110111110111111110, cần được truyền ở lớp liên kết dữ liệu. Chuỗi thực sự được truyền sau khi nhồi bit là gì?

9. Một gói tin lớp trên được chia thành 10 khung hình, mỗi khung hình có 80% cơ hội đến nơi mà không bị hư hỏng. Nếu không có giao thức liên kết dữ liệu nào kiểm soát lỗi, thì trung bình phải gửi tin nhắn bao nhiêu lần để toàn bộ dữ liệu được truyền qua?

10. Bạn có thể nghĩ ra trường hợp nào mà một giao thức vòng hở (ví dụ, một mã Hamming) có thể thích hợp hơn các giao thức kiểu phản hồi được thảo luận trong chương này?

Để cung cấp độ tin cậy cao hơn một bit chẵn lẻ có thể cho, một lược đồ mã hóa phát hiện lỗi sử dụng một bit chẵn lẻ để kiểm tra tất cả các bit số lẻ và một bit chẵn lẻ thứ hai cho tất cả các bit số chẵn. Khoảng cách Hamming của mã này là bao nhiêu?

12. Các thông điệp 16-bit được truyền đi bằng mã Hamming. Cần bao nhiêu bit kiểm tra để đảm bảo rằng bộ nhận có thể phát hiện và sửa chữa các lỗi đơn bit? Hiển thị mẫu bit được truyền cho thông điệp 1101001100110101. Giả sử tính chẵn lẻ được dùng trong mã Hamming.

13. Một byte 8-bit có giá trị nhị phân 10101111 sẽ được mã hóa bằng mã Hamming chẵn-chẵn. Giá trị nhị phân sau khi mã hóa là gì?

14. Một mã Hamming 12-bit có giá trị thập lục phân là 0xE4F đến một bộ nhận. Giá trị gốc thập lục phân là gì? Giả sử không có nhiều hơn 1 bit là sai số.

15. Một cách phát hiện lỗi là truyền dữ liệu như một khối

/$n$
/
hàng của

/$k$
/
bit trên mỗi hàng và thêm bit chẵn lẻ vào mỗi hàng và mỗi cột. Bit ở góc dưới bên phải là bit chẵn lẻ kiểm tra hàng và cột của nó. Lược đồ này có phát hiện mọi lỗi đơn không? Lỗi kép? Lỗi ba? Cho thấy lược đồ này không thể phát hiện một số lỗi bốn bit.

16. Giả sử dữ liệu được truyền đi theo khối 1000 bit. Tỷ lệ sai số tối đa mà theo đó cơ chế phát hiện sai số và truyền lại (1 bit chẵn lẻ trên một khối) tốt hơn sử dụng mã Hamming là bao nhiêu? Giả sử các lỗi bit độc lập với nhau và không có lỗi bit nào xảy ra trong quá trình truyền lại.

17. Một khối bit với n hàng và k cột sử dụng các bit chẵn lẻ ngang và dọc để phát hiện lỗi. Giả sử chính xác 4 bit bị đảo ngược do lỗi truyền dẫn. Lấy một biểu thức cho xác suất lỗi sẽ không bị phát hiện.

18. Sử dụng bộ mã hóa tích chập của Hình 3-7, dãy đầu ra là gì khi dãy đầu vào là 10101010 (từ trái sang phải) và trạng thái bên trong ban đầu là 0?

19. Giả sử một tin nhắn 1001 1100 1010 0011 được truyền đi bằng cách sử dụng Internet Checksum (từ 4-bit ). Giá trị của checksum là gì?

20. Số dư thu được khi chia

/$x^7 + x^5 + 1$
/
bởi đa thức sinh

/$x^3 + 1$
/
?

21. Một luồng bit 10011101 được truyền đi bằng phương pháp CRC tiêu chuẩn được mô tả trong văn bản. Đa thức sinh là

/$x^3 + 1$
/
. Hiển thị chuỗi bit thực được truyền đi. Giả sử bit thứ ba từ bên trái bị đảo ngược trong khi truyền đi. Hiển thị rằng lỗi này được phát hiện ở đầu của bộ nhận. Đưa ra một ví dụ về lỗi bit trong chuỗi bit được truyền đi mà bộ nhận sẽ không phát hiện được.

22. Một thông điệp 1024-bit được gửi đi, chứa 992 bit dữ liệu và 32 bit CRC. CRC được tính toán bằng đa thức CRC 32 độ chuẩn IEEE 802. Đối với mỗi trường hợp sau, giải thích xem liệu người nhận có phát hiện ra lỗi trong quá trình truyền thông điệp:

(a) Đã xảy ra lỗi một bit.

(b) Có hai lỗi bit riêng biệt.   
(c) Có 18 lỗi bit bị cô lập.   
(d) Có 47 lỗi bit bị cô lập.   
(e) Đã xảy ra lỗi nổ dài 24 bit.   
(f) Đã xảy ra lỗi nổ dài 35 bit.

23. Trong phần thảo luận về giao thức ARQ ở mục 3.3.3, một kịch bản đã được đưa ra dẫn đến việc người nhận chấp nhận hai bản sao của cùng một khung hình do mất khung cảm ơn. Liệu người nhận có thể chấp nhận nhiều bản sao của cùng một khung hình khi không có khung hình nào (thông điệp hoặc cảm ơn) bị mất?
24. Một kênh có tốc độ bit 4 kb/g và độ trễ lan truyền là 20 msec. Khoảng dung lượng khung hình nào mà việc dừng-và-chờ mang lại hiệu quả ít nhất

/$50\%$
/
?   
25. Trong giao thức 3, người gửi có thể khởi động bộ đếm thời gian khi nó đang chạy không? Nếu có, làm thế nào điều này có thể xảy ra? Nếu không, tại sao nó không thể xảy ra?
26. Một thân máy T1 dài 3000km được sử dụng để truyền các khung hình 64 byte theo giao thức 5. Nếu tốc độ truyền là

/$6\mu \mathrm{sec / km}$
/
, số thứ tự phải là bao nhiêu bit?   
Hãy tưởng tượng một giao thức cửa sổ trượt sử dụng quá nhiều bit cho các số thứ tự mà vòng quanh không bao giờ xảy ra. Những mối quan hệ nào phải giữ giữa bốn cạnh cửa sổ và kích thước cửa sổ, mà là không đổi và giống nhau cho cả người gửi và người nhận?
28. Nếu quy trình giữa quy trình 5 được kiểm tra tình trạng

/$a \leq b \leq c$
/
thay vì điều kiện

/$a \leq b < c$
/
Liệu điều đó có ảnh hưởng đến tính đúng đắn hay hiệu quả của giao thức? Hãy giải thích câu trả lời của bạn.
29. Trong giao thức 6, khi một khung dữ liệu đến, một kiểm tra được thực hiện để xem số thứ tự có khác với số được mong đợi hay không, và không có số nào đúng. Nếu cả hai điều kiện đều đúng, một số NAK được gửi đi. Nếu không, bộ đếm thời gian phụ trợ được khởi động. Giả sử mệnh đề khác bị bỏ qua. Liệu thay đổi này có ảnh hưởng đến tính đúng đắn của giao thức hay không?
Giả sử rằng câu ba trong khi vòng lặp gần cuối giao thức 6 đã bị xóa khỏi mã. Liệu điều này có ảnh hưởng đến tính đúng đắn của giao thức hay chỉ ảnh hưởng đến hiệu suất? Hãy giải thích câu trả lời của bạn.
31. Khoảng cách từ trái đất đến một hành tinh xa xôi xấp xỉ

/$9 \times 10^{10} \mathrm{~m}$
/
. Việc sử dụng kênh là gì nếu giao thức stop-and-wait được sử dụng cho truyền frame trên 64 Mbps điểm-đến-điểm liên kết? Giả sử rằng kích thước khung là

/$32 \mathrm{~KB}$
/
và tốc độ ánh sáng là

/$3 \times 10^{8} \mathrm{~m/s}$
/
.   
32. Trong vấn đề trước, giả sử một giao thức cửa sổ trượt được dùng để thay thế. Việc sử dụng liên kết sẽ là kích cỡ cửa sổ gửi nào?

/$100\%$
/
? Bạn có thể bỏ qua thời gian xử lý giao thức ở người gửi và người nhận.
33. Trong giao thức 6, mã cho frame\ arrival có một phần được dùng cho NAK. Phần này được gọi nếu frame tới là NAK và một điều kiện khác được thỏa. Đưa ra một kịch bản trong đó sự có mặt của điều kiện khác này là cần thiết.
34. Hãy xem xét thao tác của giao thức 6 trên một đường dây không có lỗi 1Mbps. Kích cỡ khung tối đa là 1000 bit. Các gói tin mới được tạo ra cách nhau 1 giây. Khoảng thời gian chờ là 10 msec. Nếu loại bỏ bộ đếm thời gian ghi nhận đặc biệt, sẽ có thời gian chờ không cần thiết. Thông điệp trung bình sẽ được truyền đi bao nhiêu lần?

35. Trong giao thức 6, MAX\_SEQ =

/$2^{n} - 1$
/
. Trong khi điều kiện này rõ ràng là mong muốn sử dụng hiệu quả các bit tiêu đề, chúng tôi chưa chứng minh rằng nó là cần thiết. Giao thức có hoạt động đúng cho MAX\ SEQ = 4, chẳng hạn?
36. Các khung 1000 bit được gửi qua một kênh 1-Mbps dùng một vệ tinh địa tĩnh có thời gian lan truyền từ trái đất là 270 msec. Các ghi chú luôn được gắn vào các khung dữ liệu. Các tiêu đề rất ngắn. Các số thứ tự 3 bit được dùng. Việc sử dụng kênh tối đa có thể đạt được là gì?

(a) Dừng và chờ?   
(b) Giao thức 5?   
(c) Giao thức 6?

37. Hãy xem xét một giao thức sử dụng các khung hình 4 và 400 bit để gửi dữ liệu qua kênh 200 kb/g với độ trễ truyền một chiều 4 msec. Thật không may, người nhận không có dữ liệu để gửi lại. Họ cần gửi các thông điệp nhận được trong các khung hình riêng biệt. Thời gian tối đa mà người nhận có thể chờ đợi trước khi gửi là bao lâu, sao cho hiệu suất băng thông không giảm xuống dưới 50%?
38. Tính phần băng thông bị lãng phí trên không (đầu và truyền lại) cho giao thức 6 trên kênh vệ tinh 50kbps tải nặng với các khung dữ liệu gồm 40 header và 3960 bit dữ liệu. Giả sử thời gian truyền tín hiệu từ trái đất đến vệ tinh là 270 msec. Các frame ACK không bao giờ xuất hiện. Frame NAK là 40 bit. Tỷ lệ sai số cho các frame dữ liệu là 10%.

/$1\%$
/
, và tỷ lệ lỗi cho khung NAK là không đáng kể. Số thứ tự của dãy là 8 bit.
39. Hãy xem xét một kênh vệ tinh 64kbps không có lỗi được dùng để gửi các khung dữ liệu 512 byte theo một hướng, với các tín hiệu nhận rất ngắn quay trở lại theo hướng ngược lại. Thông lượng tối đa cho các kích cỡ cửa sổ là bao nhiêu cho các kích cỡ 1,7,15 và 127? Thời gian lan truyền vệ tinh trái đất là 270 msec.
40. Cáp truyền dẫn với tốc độ truyền dữ liệu T1 dài 100km. Tốc độ truyền trong cáp là 100km/s.

/$2/3$
/
Có bao nhiêu bit vừa với sợi cáp?
41. Có ít nhất một lý do tại sao PPP sử dụng chèn byte thay cho chèn bit để ngăn chặn tình trạng nhầm lẫn các byte cờ ngẫu nhiên trong trọng tải.
42. Chi phí tối thiểu để gửi một gói IP bằng PPP là bao nhiêu? Chỉ tính chi phí do chính PPP gây ra chứ không tính chi phí tiêu đề IP. Chi phí tối đa là bao nhiêu?
43. Một gói tin IP 100 byte được truyền qua một vòng lặp cục bộ sử dụng ngăn xếp giao thức ADSL. Sẽ truyền được bao nhiêu ô ATM? Mô tả ngắn gọn nội dung của chúng.
44. Mục đích của bài tập này là thực hiện cơ chế phát hiện lỗi sử dụng thuật toán CRC tiêu chuẩn mô tả trong văn bản. Viết hai chương trình, chương trình khởi tạo và chương trình kiểm tra. Chương trình khởi tạo đọc từ đầu vào tiêu chuẩn một dòng văn bản ASCII chứa một thông điệp n-bit bao gồm một chuỗi 0 và 1. Dòng thứ hai là đa thức k-bit, cũng trong ASCII. Nó xuất một dòng văn bản ASCII tiêu chuẩn với các giá trị 0 và 1.

/$n + k$
/
0 và 1 đại diện cho thông điệp được truyền đi. Sau đó nó xuất ra đa thức, giống như nó đọc nó trong. Chương trình kiểm tra đọc trong đầu ra của máy phát

chương trình và kết xuất một thông điệp cho biết nó đúng hay sai. Cuối cùng, viết một chương trình, thay đổi, mà đảo ngược 1 bit trên dòng đầu tiên tùy thuộc vào đối số của nó (số bit đếm bit ngoài cùng bên trái là 1) nhưng sao chép các phần còn lại của hai dòng một cách chính xác. Bằng cách gõ

generator <file | người xác minh

bạn sẽ thấy rằng thông điệp là đúng, nhưng bằng cách gõ

generator <file | thay đổi arg | người xác minh

bạn sẽ nhận được thông báo lỗi.

# 4

# LỚP PHỤ KIỂM SOÁT TRUY CẬP TRUNG BÌNH

Nhiều giao thức liên lạc lớp liên kết mà chúng ta đã nghiên cứu trong chương 3 dựa vào phương tiện liên lạc phát sóng để truyền dữ liệu. Bất kỳ giao thức nào như vậy đều đòi hỏi các cơ chế bổ sung cho phép nhiều người gửi chia sẻ phương tiện phát sóng một cách hiệu quả và công bằng. Chương này giới thiệu các giao thức này.

Trong bất kỳ mạng truyền thông nào, vấn đề chính là xác định ai sẽ được sử dụng kênh khi có sự cạnh tranh. Ví dụ, hãy xem xét một cuộc gọi hội nghị, trong đó sáu người, trên sáu điện thoại khác nhau, được kết nối với nhau để mỗi người có thể nghe và nói chuyện với những người khác. Rất có thể khi một trong số họ ngừng nói, hai hoặc nhiều người sẽ bắt đầu nói cùng một lúc, dẫn đến hỗn loạn. Trong một cuộc họp mặt trực tiếp, sự hỗn loạn thường được tránh bởi một kênh bên ngoài thứ hai. Ví dụ, trong một cuộc họp, mọi người giơ tay xin phép được nói. Khi chỉ có một kênh duy nhất, việc xác định ai sẽ là người tiếp theo sẽ khó khăn hơn nhiều. Nhiều giao thức giải quyết vấn đề đã được biết đến. Chúng tạo nên nội dung của chương này. Trong các tài liệu, các kênh truyền thông đôi khi được gọi là kênh đa truy cập hoặc kênh truy cập ngẫu nhiên.

Các giao thức dùng để xác định ai tiếp theo trên kênh đa truy cập thuộc về lớp con của lớp liên kết dữ liệu gọi là lớp con MAC (Medium Access Control ). Lớp con MAC đặc biệt quan trọng trong mạng LAN, đặc biệt là mạng không dây, vì mạng không dây là kênh phát sóng tự nhiên.Một số khía cạnh của mạng WAN (ví dụ, kết nối trực tiếp) là điểm-đến-điểm; những khía cạnh khác (ví dụ, mạng truy cập dùng chung trong ISP cáp) được chia sẻ và cũng dựa vào lớp MAC để tạo thuận lợi cho việc chia sẻ.Bởi vì kênh đa truy cập và mạng LAN có liên quan chặt chẽ với nhau, trong trường hợp này, lớp con MAC có thể được dùng để xác định kênh tiếp theo.

Chương này sẽ thảo luận về mạng LAN nói chung, bao gồm một vài vấn đề không hoàn toàn là một phần của lớp con MAC. Chủ đề chính ở đây sẽ là điều khiển kênh.

Về mặt kỹ thuật, lớp con MAC là phần dưới cùng của lớp liên kết dữ liệu, vì vậy về mặt logic chúng ta nên nghiên cứu nó trước khi kiểm tra tất cả các giao thức điểm-điểm trong Chương 3. Tuy nhiên, đối với hầu hết mọi người, sẽ dễ hiểu hơn các giao thức liên quan đến nhiều bên sau khi các giao thức hai bên được hiểu rõ. Vì lý do đó, chúng tôi đã hơi lệch khỏi thứ tự trình bày từ dưới lên nghiêm ngặt.

# 4.1 VẤN ĐỀ PHÂN PHỐI KÊNH

Chủ đề trung tâm của chương này là làm thế nào để phân bổ một kênh phát sóng duy nhất cho những người dùng cạnh tranh. Kênh này có thể là một phần của phổ không dây trong một khu vực địa lý, hoặc một dây hoặc sợi quang duy nhất mà nhiều nút được kết nối. Điều đó không quan trọng. Trong cả hai trường hợp, kênh kết nối mỗi người dùng với tất cả những người dùng khác và bất kỳ người dùng nào tận dụng tối đa kênh sẽ gây trở ngại cho những người dùng khác cũng muốn sử dụng kênh.

Trước hết, chúng ta sẽ xem xét những thiếu sót của phương pháp phân bổ tĩnh cho lưu lượng bùng nổ. Sau đó, chúng ta sẽ trình bày các giả định chính được sử dụng để mô hình hóa các phương pháp động lực mà chúng ta sẽ xem xét trong các phần sau.

# 4.1.1 Phân bổ kênh tĩnh

Cách truyền thống để phân bổ một kênh đơn lẻ, như đường dây trung kế điện thoại, cho nhiều đối tượng sử dụng khác nhau là tăng dung lượng bằng cách sử dụng một trong các phương pháp ghép kênh như FDM (Frequency Division Multiplexing ). Nếu có N người dùng, băng thông được chia thành N phần bằng nhau, mỗi người dùng được phân bổ một phần. Vì mỗi người dùng có một băng tần riêng nên không có sự can thiệp giữa những người dùng. Khi chỉ có một số lượng nhỏ người dùng không đổi, mỗi người dùng có một luồng ổn định hoặc lưu lượng truy cập lớn, cách phân chia này là một cơ chế phân bổ đơn giản và hiệu quả. Một ví dụ không dây là các đài phát thanh FM. Mỗi đài được phân bổ một phần băng tần FM và sử dụng nó hầu hết thời gian để phát tín hiệu.

Tuy nhiên, khi số lượng người gửi lớn và thay đổi hoặc lưu lượng truy cập bị gián đoạn, FDM có một số vấn đề. Nếu phổ được cắt thành N vùng và ít hơn N người dùng hiện đang quan tâm đến giao tiếp, một phần lớn phổ có giá trị sẽ bị lãng phí. Và nếu nhiều hơn N người dùng muốn giao tiếp, một số người trong số họ sẽ bị từ chối cho phép vì thiếu băng thông, ngay cả khi một số người dùng được chỉ định băng tần hầu như không bao giờ truyền hoặc nhận bất cứ điều gì.

Ngay cả khi giả định rằng số lượng người dùng bằng cách nào đó có thể được giữ không đổi tại N, chia kênh có sẵn thành một số kênh con tĩnh vốn đã không hiệu quả.

Băng thông của họ đơn giản là bị mất. Họ không sử dụng nó, và không ai khác được phép sử dụng nó. Phân bổ tĩnh là không phù hợp với hầu hết các hệ thống máy tính, trong đó lưu lượng dữ liệu cực kỳ bùng nổ, thường có lưu lượng cao nhất là tỷ lệ lưu lượng 1000: 1. Do đó, hầu hết các kênh sẽ bị bỏ trống hầu hết thời gian.

Có thể dễ dàng thấy hiệu suất kém của FDM tĩnh bằng một tính toán lý thuyết xếp hàng đơn giản. Hãy bắt đầu bằng cách tìm độ trễ thời gian trung bình, T, để gửi một khung lên một kênh có dung lượng C bps. Giả định rằng các khung đến ngẫu nhiên với tốc độ đến trung bình là 1000 Bps.

/$\lambda$
/
khung/giây, và rằng các khung thay đổi độ dài với độ dài trung bình là

/$1/\mu$
/
bit. Với các tham số này, giá cước dịch vụ của kênh là

/$\mu$
/
C khung hình/giây. Một kết quả lý thuyết xếp hàng tiêu chuẩn là

$$\mathrm{T} = \frac {1}{\mu \mathrm{C} - \lambda}$$

(Đối với những người tò mò, kết quả này là cho một hàng đợi "M/M/1".Nó yêu cầu rằng sự ngẫu nhiên của thời gian giữa các điểm đến khung và độ dài khung tuân theo một phân phối mũ, hoặc tương đương là kết quả của một quá trình Poisson.)

Trong ví dụ của chúng ta, nếu C là 100 Mbps, độ dài khung hình trung bình,

/$1/\mu$
/
, là 10.000 bit và tốc độ đến khung hình,

/$\lambda$
/
, là 5000 khung hình/giây thì T = 200

/$\mu$
/
lưu ý rằng nếu chúng ta bỏ qua sự trễ hàng đợi và chỉ hỏi mất bao lâu để gửi một khung 10.000-bit trên mạng 100-Mbps, chúng ta sẽ nhận được câu trả lời (không đúng) là 100

/$\mu$
/
Kết quả đó chỉ giữ khi không có tranh chấp cho kênh.

Bây giờ chúng ta chia kênh đơn thành N kênh con độc lập, mỗi kênh có dung lượng C/N bps. Tốc độ đầu vào trung bình trên mỗi kênh con sẽ là

/$\lambda/N$
/
. Tính lại T, ta được

$$\mathrm{T} _ {\mathrm{N}} = \frac {1}{\mu (\mathrm{C} / \mathrm{N}) - (\lambda / \mathrm{N})} = \frac {\mathrm{N}}{\mu \mathrm{C} - \lambda} = \mathrm{NT}$$

Độ trễ trung bình cho kênh phân chia là N lần tồi tệ hơn so với nếu tất cả các khung bằng cách nào đó được sắp xếp có trật tự trong một hàng đợi trung tâm lớn.Kết quả tương tự nói rằng một sảnh ngân hàng đầy máy ATM tốt hơn là có một hàng đợi duy nhất cung cấp cho tất cả các máy hơn là một hàng đợi được phân chia riêng biệt trước mỗi máy vì với hàng đợi riêng biệt, có thể có các máy ATM nhàn rỗi trong khi có những hàng dài ở các máy khác.

Chính xác là những lập luận tương tự áp dụng cho FDM cũng áp dụng cho những cách khác để phân chia tĩnh kênh. Nếu chúng ta sử dụng phương pháp phân chia thời gian (TDM) và phân bổ mỗi người dùng mỗi khoảng thời gian thứ N, nếu một người dùng không sử dụng khoảng thời gian đã được phân bổ, nó sẽ bị bỏ hoang. Điều tương tự cũng sẽ đúng nếu chúng ta chia nhỏ các mạng vật lý. Sử dụng ví dụ trước của chúng ta một lần nữa, nếu chúng ta thay thế mạng 100-Mbps bằng 10 mạng có 10 Mbps mỗi mạng và phân bổ tĩnh từng người dùng vào một trong số đó, độ trễ trung bình sẽ nhảy từ 200 Mbps xuống còn 10 Mbps thì nó sẽ là 10 Mbps.

/$\mu$
/
giây đến 2 mili giây.

Vì không có phương pháp phân bổ kênh tĩnh truyền thống nào hoạt động tốt với lưu lượng bùng nổ, chúng ta sẽ khám phá các phương pháp động.

# 4.1.2 Giả định về phân bổ kênh động

Trước khi chúng ta đến với phương pháp phân bổ kênh đầu tiên trong chương này, chúng ta cần cẩn thận xây dựng vấn đề phân bổ. Đằng sau tất cả những công việc được thực hiện trong lĩnh vực này là năm giả định chính sau đây: '

1. Lưu lượng độc lập. Mô hình này bao gồm N trạm độc lập (ví dụ: máy tính, điện thoại), mỗi trạm có một chương trình hoặc người sử dụng tạo ra các khung hình để truyền tải. Số khung hình dự kiến tạo ra trong một khoảng thời gian dài

/$\Delta t$
/
là

/$\lambda\Delta t$
/
, ở đâu

/$\lambda$
/
là một hằng số (tốc độ đến của các khung mới). một khi một khung đã được tạo ra, trạm bị chặn và không làm gì cho đến khi khung đã được truyền thành công.
2. Kênh đơn. Một kênh đơn có sẵn cho tất cả các kênh liên lạc. Tất cả các trạm đều có thể truyền tin trên kênh đó và tất cả đều có thể nhận tin từ kênh đó. Các trạm được giả định là có khả năng như nhau, mặc dù các giao thức có thể giao cho chúng các vai trò khác nhau (ví dụ như ưu tiên).
3. Va chạm quan sát được. Nếu hai khung hình được truyền đi cùng lúc, chúng trùng nhau về thời gian và tín hiệu thu được bị cắt xén. Sự kiện này được gọi là va chạm. Tất cả các trạm đều có thể phát hiện ra rằng một vụ va chạm đã xảy ra. Một khung hình va chạm phải được truyền đi lại sau đó. Không có sai sót nào khác ngoài những sai sót do va chạm gây ra.
4. Thời gian liên tục hay bị đóng rãnh. Thời gian có thể được giả định là liên tục, trong trường hợp đó truyền frame có thể bắt đầu bất cứ lúc nào. Một cách khác là thời gian có thể được đóng rãnh hay chia thành các khoảng rời rạc (gọi là khe ). Truyền frame sau đó phải bắt đầu từ đầu một khe. Một khe có thể chứa 0,1 hay nhiều khung, tương ứng với một khe nghỉ, một truyền thành công hay một va chạm.
5. Cảm nhận sóng mang hay không cảm nhận sóng mang. Với giả định cảm nhận sóng mang, các đài có thể biết kênh đang được sử dụng hay không trước khi cố gắng sử dụng nó. Không đài nào sẽ cố gắng sử dụng kênh trong khi nó được cảm nhận là bận. Nếu không có cảm nhận sóng mang, các đài không thể cảm nhận kênh trước khi cố gắng sử dụng nó. Họ chỉ cần tiến hành truyền tải. Chỉ sau đó họ mới có thể xác định xem việc truyền tải có thành công hay không.

Một số thảo luận về các giả định này đã được sắp xếp theo thứ tự. Giả định đầu tiên nói rằng những điểm đến của khung hình là độc lập, cả giữa các trạm và tại một trạm cụ thể, và rằng các khung hình được tạo ra một cách không thể dự đoán trước nhưng với tốc độ không đổi. Trên thực tế, giả định này không phải là một mô hình lưu lượng mạng đặc biệt tốt, vì từ lâu người ta đã biết rằng các gói tin xuất hiện thành từng đợt trong một phạm vi thang thời gian (Paxson và Floyd, 1995 ). Nghiên cứu

Chúng giúp chúng ta phân tích các giao thức để hiểu đại khái cách hiệu suất thay đổi trong một phạm vi hoạt động và cách nó so sánh với các thiết kế khác.

Giả định một kênh là cốt lõi của mô hình. Không có cách thức giao tiếp bên ngoài nào tồn tại. Các trạm không thể giơ tay yêu cầu giáo viên gọi họ, vì vậy chúng ta phải tìm ra giải pháp tốt hơn.

Ba giả định còn lại phụ thuộc vào kỹ thuật của hệ thống, và chúng tôi sẽ nói giả định nào giữ khi chúng tôi kiểm tra một giao thức cụ thể.

Giả định va chạm là điều cơ bản. Các đài phát cần một số cách để phát hiện va chạm nếu chúng nhằm truyền lại các khung hình thay vì để chúng bị mất. Đối với các kênh có dây, phần cứng nút có thể được thiết kế để phát hiện va chạm khi chúng xảy ra. Các đài sau đó có thể chấm dứt việc truyền sớm để tránh lãng phí công suất. Việc phát hiện này khó khăn hơn nhiều đối với các kênh không dây, vì vậy các va chạm thường được suy ra sau thực tế do thiếu một khung nhận được mong đợi. Một số khung hình liên quan đến va chạm cũng có thể được nhận thành công, tùy thuộc vào chi tiết của tín hiệu và phần cứng nhận. Tuy nhiên, tình huống này không phải là trường hợp phổ biến, vì vậy chúng ta sẽ giả định rằng tất cả các khung hình liên quan đến va chạm đều bị mất. Chúng ta cũng sẽ thấy các giao thức được thiết kế để ngăn chặn va chạm xảy ra ngay từ đầu.

Lý do của hai giả định thay thế về thời gian là thời gian được sắp xếp theo thứ tự có thể được sử dụng để cải thiện hiệu suất. Tuy nhiên, nó đòi hỏi các trạm phải theo dõi một đồng hồ chủ hoặc đồng bộ hóa các hành động của chúng với nhau để phân chia thời gian thành các khoảng thời gian rời rạc. Do đó, không phải lúc nào cũng có sẵn. Chúng ta sẽ thảo luận và phân tích các hệ thống có cả hai loại thời gian này. Đối với một hệ thống nhất định, chỉ có một trong hai hệ thống này là đúng.

Tương tự, mạng lưới có thể có cảm biến sóng mang hay không. Mạng lưới có dây thường có cảm biến sóng mang. Mạng lưới không dây không thể sử dụng nó một cách hiệu quả vì không phải trạm nào cũng có thể nằm trong phạm vi sóng vô tuyến của trạm nào khác. Tương tự, cảm biến sóng mang sẽ không có sẵn trong các cài đặt khác, trong đó một trạm không thể giao tiếp trực tiếp với các trạm khác, ví dụ như modem cáp trong đó các trạm phải giao tiếp qua đầu cáp. Lưu ý rằng từ "carrier" theo nghĩa này chỉ tín hiệu trên kênh và không liên quan gì đến các nhà mạng phổ biến (ví dụ, các công ty điện thoại) có từ thời Pony Express.

Để tránh hiểu lầm, cần chú ý là không có giao thức đa truy cập đảm bảo phân phối đáng tin cậy. Ngay cả khi không có va chạm, bộ nhận có thể đã sao chép một số khung không đúng vì nhiều lý do. Phần khác của lớp liên kết hoặc lớp cao hơn cung cấp độ tin cậy.

# 4.2 GIAO THỨC TRUY CẬP NHIỀU

Nhiều thuật toán để phân bổ một kênh truy cập đa điểm đã được biết đến. Trong các phần sau, chúng ta sẽ nghiên cứu một mẫu nhỏ của những mẫu thú vị hơn và đưa ra một số ví dụ về cách chúng thường được sử dụng trong thực tế.

# 4.2.1 ALOHA

Câu chuyện về giao thức MAC đầu tiên của chúng tôi bắt đầu từ Hawaii nguyên sơ vào đầu những năm 1970. Trong trường hợp này, "cơ sở vật chất" có thể được hiểu là "không có hệ thống điện thoại hoạt động." Điều này không khiến cuộc sống của nhà nghiên cứu Norman Abramson và các đồng nghiệp tại Đại học Hawaii trở nên dễ chịu hơn khi họ cố gắng kết nối người dùng trên các hòn đảo xa xôi với máy tính chính ở Honolulu. Việc tự buộc cáp dưới Thái Bình Dương trong khoảng cách xa không có trong kế hoạch của họ, vì vậy họ đã tìm kiếm một giải pháp khác.

Họ tìm thấy một hệ thống sử dụng sóng vô tuyến tầm ngắn, với mỗi thiết bị đầu cuối người dùng chia sẻ cùng tần số ngược dòng để gửi khung hình đến máy tính trung tâm. Nó bao gồm một phương pháp đơn giản và thanh lịch để giải quyết vấn đề phân bổ kênh. Công việc của họ đã được nhiều nhà nghiên cứu mở rộng kể từ đó (Schwartz và Abramson, 2009 ). Mặc dù công trình của Abramson, được gọi là hệ thống ALOHA, sử dụng phát thanh trên mặt đất, ý tưởng cơ bản có thể áp dụng cho bất

Ở đây chúng ta sẽ thảo luận về hai phiên bản của ALOHA: thuần túy và có rãnh. Chúng khác nhau về việc thời gian có liên tục hay không, như trong phiên bản thuần túy; hoặc được chia thành các rãnh rời rạc mà tất cả các khung phải vừa, như trong phiên bản có rãnh.

# ALOHA thuần khiết

Ý tưởng cơ bản của hệ thống ALOHA rất đơn giản: cho phép người dùng truyền tải bất cứ khi nào họ có dữ liệu cần gửi đi. Tất nhiên sẽ có va chạm và các khung bị va chạm sẽ bị hỏng. Người gửi cần một số cách để xác định xem điều này có đúng hay không. Trong hệ thống ALOHA, sau khi mỗi trạm đã gửi khung của nó đến máy tính trung tâm, máy tính này sẽ phát lại khung cho tất cả các trạm. Do đó, một trạm gửi có thể nghe thấy bản phát từ trung tâm để xem khung của nó đã đi qua chưa. Trong các hệ thống khác, chẳng hạn như mạng LAN có dây, người gửi có thể nghe thấy các va chạm trong khi truyền tải.

Nếu khung bị phá huỷ, người gửi chỉ cần chờ một khoảng thời gian ngẫu nhiên và gửi lại.Thời gian chờ phải là ngẫu nhiên hoặc cùng một khung sẽ va chạm, lặp đi lặp lại, theo từng bước.Hệ thống trong đó nhiều người dùng chia sẻ một kênh chung theo cách có thể dẫn đến xung đột được gọi là hệ thống tranh chấp.

Một bản phác thảo về việc tạo khung trong hệ thống ALOHA được đưa ra trong Hình 4-1. Chúng tôi đã làm cho các khung có cùng độ dài vì thông lượng của hệ thống ALOHA được tối đa hóa bằng cách có kích thước khung đồng nhất thay vì cho phép các khung có độ dài thay đổi.

Bất cứ khi nào hai khung cố gắng chiếm kênh cùng một lúc, sẽ có một vụ va chạm (như đã thấy trong Hình 4-1) và cả hai sẽ bị cắt xén. Nếu bit đầu tiên của một khung mới trùng với bit cuối cùng của một khung gần như hoàn thành, cả hai khung sẽ bị phá huỷ hoàn toàn (nghĩa là có tổng kiểm sai) và cả hai sẽ có

![](images/8d667c9620def9e4a5bddd440b70b7320155559133fa81d44862a97b151e1345.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A["A"] -->|Va chạm| B["B"]
B -->|Thời gian → Va chạm| C["C"]
C --> D["D"]
D --> E["E"]
E --> F["End"]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#ccc,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
kiểu E điền:#fff,đột quỵ:#000
kiểu F điền:#fff,đột quỵ:#000
```
</details>

Hình 4-1. Trong ALOHA thuần túy, các frame được truyền đi vào những thời điểm hoàn toàn tùy ý.

sẽ được truyền lại sau. Tổng kiểm tra không (và không nên) phân biệt giữa mất toàn bộ và trượt gần. Sai là sai.

Một câu hỏi thú vị là: hiệu suất của kênh ALOHA là gì? Nói cách khác, phần nào trong số tất cả các khung được truyền đi thoát khỏi va chạm trong những tình huống hỗn độn này? Trước hết, hãy xem xét một tập hợp vô hạn người dùng gõ ở trạm cuối của họ. Một người dùng luôn ở một trong hai trạng thái: gõ hoặc chờ đợi. Ban đầu, tất cả người dùng đều ở trạng thái gõ. Khi một dòng kết thúc, người dùng dừng gõ và chờ đợi phản hồi. Trạm sau đó truyền một khung chứa dòng qua kênh chia sẻ đến máy tính trung tâm và kiểm tra kênh xem nó có thành công không. Nếu có, người dùng thấy phản hồi và quay lại gõ. Nếu không, người dùng tiếp tục chờ đợi trong khi trạm truyền đi lại khung cho đến khi nó được gửi thành công.

Đặt " thời gian khung " biểu thị lượng thời gian cần thiết để truyền frame chuẩn có độ dài cố định (tức là độ dài frame chia cho tốc độ bit ). Ở điểm này, chúng ta giả định rằng các frame mới được tạo ra bởi các trạm được mô hình hóa tốt bằng phân phối Poisson với trung bình N frame trên mỗi frame thời gian. (Giả định dân số vô hạn là cần thiết để đảm bảo rằng N không giảm khi người dùng bị chặn.) Nếu N > 1, cộng đồng người dùng đang tạo ra các frame với tốc độ cao hơn kênh có thể xử lí

Ngoài các hệ quy chiếu mới, các trạm cũng tạo ra sự truyền lại các hệ quy chiếu trước đây đã bị va chạm. Chúng ta giả định thêm rằng các hệ quy chiếu cũ và mới kết hợp lại được mô hình hóa tốt bằng phân phối Poisson, với trung bình G hệ quy chiếu trên mỗi thời gian khung hình. Rõ ràng, các hệ quy chiếu mới có thể được mô hình hóa bằng cách sử dụng các hệ quy chiếu mới.

/$G \geq N$
/
. Ở mức tải thấp (tức là,

/$N \approx 0$
/
), sẽ có ít va chạm, do đó ít truyền lại, vì vậy

/$G \approx N$
/
. Ở tải trọng lớn, sẽ có nhiều va chạm, vì vậy G > N. Dưới tất cả các tải, thông lượng, S, chỉ là tải được cung cấp, G, nhân với xác suất,

/$P_{0}$
/
, của quá trình truyền tải thành công—tức là,

/$S = GP_{0}$
/
, ở đâu

/$P_{0}$
/
là xác suất mà một khung không bị va chạm.

Một khung sẽ không bị va chạm nếu không có khung nào khác được gửi trong một khung thời gian bắt đầu, như trong Hình 4-2. Trong những điều kiện nào khung bị che mờ sẽ đến mà không bị hư hại? Đặt t là thời gian cần thiết để gửi một khung. Nếu bất kỳ người dùng nào khác đã tạo ra một khung giữa thời gian

/$t_{0}$
/
và

/$t_{0} + t$
/
Trong thực tế, số phận của khung bị che khuất đã được niêm phong thậm chí trước khi bit đầu tiên được gửi, nhưng vì trong ALOHA thuần túy một trạm không lắng nghe kênh trước khi truyền, nó không có cách nào để biết rằng một khung khác đã được tiến hành. Tương tự, bất kỳ khung nào khác bắt đầu giữa

/$t_{0} + t$
/
và

/$t_{0} + 2t$
/
sẽ chạm vào phần cuối của khung được tô bóng.

![](images/bd2a51d308320f394a4748722c2791b7f35dfd2dc527efe5ce768fb09947eb5c.jpg)

<chi tiết>
<tóm tắt>sơ đồ</tóm tắt>

```nàng tiên cá
đồ thị TD
A ["Collides with the start of the shaded frame"] - - > B ["t0 + t"]
B --> C["t0+ 2t"]
C --> D["t0+ 3t"]
kiểu A điền:#fff,đột quỵ:#000
kiểu B điền:#ccc,đột quỵ:#000
kiểu C điền:#fff,đột quỵ:#000
kiểu D điền:#fff,đột quỵ:#000
note1["Dễ bị tổn thương"] --> A
note2 ["Collides with the end of the shaded frame"] --> C
```
</details>

Hình 4-2. Thời kỳ dễ bị tổn thương đối với khung bóng mờ.

Xác suất k khung được tạo ra trong một thời gian khung nhất định, trong đó G khung được mong đợi, được cho bởi phân phối Poisson

$$\operatorname * {P r} [ k ] = \frac {G ^ {k} e ^ {- G}}{k !} \tag {4-1}$$

vì vậy xác suất không có khung hình nào chỉ là

/$e^{-G}$
/
. Trong một khoảng thời gian dài hai khung hình, số khung hình trung bình được tạo ra là 2G. Xác suất không có khung hình nào được khởi tạo trong toàn bộ thời gian dễ bị tổn thương được cho bởi

/$P_{0} = e^{-2G}$
/
. sử dụng

/$S = GP_{0}$
/
, chúng tôi nhận được

$$\mathbf {S} = \mathbf {G e} ^ {- 2 G}$$

Mối quan hệ giữa lưu lượng được cung cấp và thông lượng được thể hiện trong Hình 4-3. Thông lượng tối đa xảy ra ở G = 0,5, với S = 1/2e, khoảng 0,184. Nói cách khác, điều tốt nhất chúng ta có thể hy vọng là sử dụng kênh 18 %. Kết quả này không đáng khích lệ, nhưng với tất cả mọi người đều truyền theo ý muốn, chúng ta khó có thể mong đợi tỷ lệ thành công 100%.

![](images/128a4b801599a2701e75e82685b85a1b840eed37a99c4ba92768e0d46da7c15a.jpg)

<chi tiết>
<tóm tắt>dòng</tóm tắt>

| G (lợi nhuận trên mỗi thời gian gói) | ALOHA được đẩy nhanh: S = GeG | ALOHA thuần tuý: S = Ge2G |
| ---------------------------- | ------------------------ | ---------------------- |
| 0,0 | 0,0 | 0,0 |
| 0,5 | 0,35 | 0,18 |
| 1.0 | 0,37 | 0,15 |
| 1,5 | 0,34 | 0,10 |
| 2.0 | 0,28 | 0,05 |
| 2,5 | 0,22 | 0,02 |
| 3.0 | 0,15 | 0,01 |
</details>

Hình 4-3. Thông lượng so với lưu lượng truy cập được cung cấp cho hệ thống ALOHA.

# ALOHA có rãnh

Ngay sau khi ALOHA ra đời, Roberts (1972) đã xuất bản một phương pháp để tăng gấp đôi dung lượng của hệ thống ALOHA. Đề xuất của ông là chia thời gian thành các khoảng thời gian rời rạc gọi là các khe cắm, mỗi khoảng tương ứng với một khung. Cách tiếp cận này đòi hỏi người dùng phải đồng ý về ranh giới các khe cắm. Một cách để đạt được đồng bộ hóa là có một trạm đặc biệt phát ra một pip ở đầu mỗi khoảng, giống như một chiếc đồng hồ.

Theo phương pháp của Roberts, được gọi là ALOHA được sắp xếp theo thứ tự-trái ngược với ALOHA thuần túy của Abramson-trạm ALOHA không được phép gửi bất cứ khi nào người dùng nhập một dòng. Thay vào đó, họ phải đợi đến khi bắt đầu của thứ tự tiếp theo. Do đó, ALOHA thời gian liên tục được chuyển thành thời gian rời rạc. Điều này làm giảm một nửa thời gian dễ bị tổn thương. Để thấy điều này, hãy nhìn vào Hình 4-2 và tưởng tượng những va chạm có thể xảy ra. Xác suất không có lưu lượng giao thông nào khác trong cùng một thứ tự của khung kiểm tra của chúng ta sau đó sẽ là: 1/1000.000-1/1000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.000.0

/$\mathrm{e}^{-\mathrm{G}}$
/
, dẫn đến

$$\mathbf {S} = \mathbf {G e} ^ {- \mathrm{G}}$$

Như bạn có thể thấy từ Hình 4-3, các đỉnh ALOHA có rãnh ở G = 1, với thông lượng S = 1/e hay khoảng 0,368, gấp đôi thông lượng ALOHA thuần túy. Nếu hệ thống hoạt động ở G = 1, xác suất có một rãnh rỗng là 0,368 (từ phương trình 4-1 ). Điều tốt nhất chúng ta có thể hy vọng khi sử dụng ALOHA có rãnh là 37% các rãnh rỗng, 37% thành công, và 26% va chạm. Hoạt động ở các giá trị cao hơn của G làm giảm số lượng các rãnh rỗng nhưng tăng số lượng va chạm theo hàm mũ. Để xem sự tăng trưởng nhanh chóng này của các va chạm với G xảy ra như thế nào, hãy xem xét sự truyền của một khung thử nghiệm. Xác suất để nó tránh được một va chạm là 1/100.

/$e^{-G}$
/
Xác suất của một vụ va chạm là chỉ cần một trong những nhà ga khác là im lặng trong khe đó.

/$1 - e^{-G}$
/
Xác suất của một truyền dẫn đòi hỏi chính xác k nỗ lực (nghĩa là các va chạm k-1 theo sau là một thành công) là

$$\mathrm{P} _ {\mathrm{k}} = \mathrm{e} ^ {- \mathrm{G}} (1 - \mathrm{e} ^ {- \mathrm{G}}) ^ {\mathrm{k} - 1}$$

Số lượng truyền dự kiến, E, trên mỗi dòng được gõ tại một thiết bị cuối là sau đó

$$\mathrm{E} = \sum_ {\mathrm{k} = 1} ^ {\infty} \mathrm{kP} _ {\mathrm{k}} = \sum_ {\mathrm{k} = 1} ^ {\infty} \mathrm{ke} ^ {- \mathrm{G}} (1 - \mathrm{e} ^ {- \mathrm{G}}) ^ {\mathrm{k} - 1} = \mathrm{e} ^ {\mathrm{G}}$$

Do sự phụ thuộc theo cấp số nhân của E vào G, sự gia tăng nhỏ trong tải kênh có thể làm giảm đáng kể hiệu suất của nó.

ALOHA được tạo ra theo kiểu "ăn theo giờ" là một lý do đáng chú ý. Nó được phát minh vào những năm 1970, được sử dụng trong một số hệ thống thử nghiệm ban đầu, sau đó gần như bị lãng quên (ngoại trừ các tác giả sách giáo khoa kỳ quặc thích nó ). Khi truy cập Internet qua cáp được phát minh, đột nhiên xuất hiện vấn đề phân bổ kênh chia sẻ giữa nhiều người dùng cạnh tranh. ALOHA được tạo ra theo kiểu "ăn theo giờ" được lôi ra khỏi thùng rác, trộn lẫn với một số ý tưởng mới, và đột nhiên có một giải pháp. Thường xảy ra tình trạng các giao thức có giá trị hoàn hảo bị bỏ quên vì lý do chính trị (ví dụ, một số công ty lớn muốn mọi người làm theo cách của họ) hoặc do xu hướng công nghệ luôn thay đổi. Nhiều năm sau, một người thông minh nào đó nhận ra rằng một giao thức bị bỏ quên lâu ngày có thể giải quyết được vấn đề hiện tại. Vì lý do này, trong chương này, chúng ta sẽ nghiên cứu một số giao thức tinh tế hiện không được sử dụng rộng rãi nhưng có thể dễ dàng được sử dụng trong các ứng dụng trong tương lai, miễn là các nhà thiết kế mạng nhận thức được chúng. Tất nhiên, chúng ta cũng sẽ nghiên cứu nhiều giao thức đang được sử dụng hiện tại.

# 4.2.2 Giao thức đa truy cập của Carrier Sense

Với ALOHA có rãnh, việc sử dụng kênh tốt nhất có thể đạt được là 1/e. Kết quả thấp này không có gì đáng ngạc nhiên, vì với các trạm truyền theo ý muốn, nếu không biết các trạm khác đang làm gì, chắc chắn sẽ có nhiều va chạm. Tuy nhiên, trong mạng LAN, các trạm thường có thể phát hiện các trạm khác đang làm gì, và do đó điều chỉnh hành vi của chúng cho phù hợp. Các mạng này có thể đạt được việc sử dụng tốt hơn nhiều so với 1/e. Trong phần này, chúng ta sẽ thảo

Các giao thức trong đó các trạm lắng nghe một sóng mang (tức là một sóng truyền) và hành động theo đó được gọi là các giao thức cảm giác sóng mang. Một số trong số chúng đã được đề xuất, và chúng đã được phân tích chi tiết từ lâu. Ví dụ, xem Kleinrock và Tobagi (1975 ). Dưới đây chúng ta sẽ xem xét một số phiên bản của các giao thức cảm giác sóng mang.

# CSMA liên tục và không liên tục

Giao thức cảm nhận sóng mang đầu tiên mà chúng ta sẽ nghiên cứu ở đây được gọi là CSMA 1-persistent (Carrier Sense Multi Access ). Đó là một chút của một miệng cho các chương trình CSMA đơn giản nhất. Khi một trạm có dữ liệu để gửi, đầu tiên nó lắng nghe kênh để xem nếu bất cứ ai khác đang truyền tại thời điểm đó. Nếu kênh không hoạt động, các trạm gửi dữ liệu của nó. Nếu không, nếu kênh bận rộn, các trạm chỉ chờ đợi cho đến khi nó trở nên nhàn rỗi. Sau đó, các trạm truyền một khung. Nếu một va chạm xảy ra, các trạm sẽ không có dữ liệu.
