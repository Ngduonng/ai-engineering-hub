# Cách chạy Jev bên trong một Open Agent Harness

Các AI agent hoạt động theo một vòng lặp, trong đó mô hình quyết định việc cần làm, gọi một công cụ (tool), xử lý kết quả và tiếp tục cho đến khi hoàn thành tác vụ.

Có hai năng lực giúp vòng lặp đó khả thi. Tool calling cho phép mô hình gọi các công cụ, và structured outputs giúp nó trả về dữ liệu theo một định dạng có thể dự đoán trước. Chúng giúp các agent tương tác với phần mềm và kết nối mô hình với ứng dụng dễ dàng hơn.

Harness là lớp kết nối các mảnh ghép này lại với nhau. Nó quản lý vòng lặp thực thi của agent, bao gồm những công cụ nào khả dụng, cách xử lý kết quả của chúng, ngữ cảnh nào mô hình nhận được và bước tiếp theo là gì.

Cách harness quản lý các bước này ảnh hưởng trực tiếp đến chi phí. Ngữ cảnh dài hơn và số lần gọi mô hình nhiều hơn có thể khiến việc vận hành một agent trở nên tốn kém.

Hãy xem xét một workflow theo dõi phản hồi khách hàng (client follow-up) cần đối chiếu các yêu cầu của khách hàng với các GitHub issue. Agent cần quyết định issue nào khớp với yêu cầu. Một LLM có thể đưa ra những quyết định đó, nhưng nó lại sinh ra lượng văn bản không cần thiết cho mỗi lần đối chiếu.

Đây là các bài toán ra quyết định (decision problems). Mô hình cần chọn từ một tập hợp các tùy chọn cố định và ước lượng mức độ tự tin cho lựa chọn của mình thay vì sinh văn bản tự do.

Đó là lúc Jev, một mô hình ra quyết định System One từ TypeSafe AI, phát huy tác dụng. TypeSafe AI báo cáo rằng Jev chạy nhanh hơn từ 40× đến 200× so với các LLM trên các agentic workflow mang tính chất ra quyết định.

Trong bài viết này, chúng ta sẽ tìm hiểu cách Jev hoạt động, vị trí của nó trong một agent harness và cách chạy nó bên trong một harness mã nguồn mở.

## Token đã tiêu tốn vào đâu

Hãy xem xét một đội ngũ phụ trách khách hàng (account team) tại một công ty phần mềm. Họ ghi lại mọi yêu cầu của khách hàng, từ tính năng mới đến lỗi phần mềm, trong Notion, còn đội ngũ kỹ thuật theo dõi công việc trên GitHub.

![Các yêu cầu của khách hàng trong cơ sở dữ liệu ở một bên, 200 GitHub issue đang mở và 100 issue đã đóng ở bên kia](assets/requests-vs-issues.jpg)

Nhật ký công ty có 40 yêu cầu. GitHub có 300 issue (200 đang mở và 100 đã đóng), mỗi issue gồm tiêu đề, thảo luận, nhãn (label), v.v. Với khoảng 230 token/issue, tổng cộng vào khoảng 69.000 token.

Việc đối chiếu từng yêu cầu với các issue phù hợp chính là nơi tiêu tốn token:

- 40 yêu cầu đối chiếu với 300 issue tạo thành 12.000 cặp khả dĩ.
- Tìm theo từ khóa không giải quyết được vấn đề, vì khách hàng và kỹ sư hiếm khi mô tả sự cố bằng cùng một từ ngữ.
- Prompt caching giúp việc đọc lại backlog rẻ hơn, nhưng mô hình vẫn phải xử lý toàn bộ lượng dữ liệu đó.
- Một mô hình rẻ hơn giúp giảm giá mỗi token nhưng không đảm bảo độ tin cậy về mức độ tự tin của mỗi lần đối chiếu.

![Chế độ mặc định, prompt caching và mô hình rẻ hơn đều mang theo cùng một khối lượng ngữ cảnh](assets/context-volume-levers.jpg)

Khoảng trống cuối cùng mới là rủi ro lớn nhất. Một kết quả khớp sai nhưng có độ tự tin cao có thể dẫn đến việc báo với khách hàng rằng kỹ sư đang sửa lỗi của họ trong khi thực tế đội ngũ đang làm một việc hoàn toàn khác.

## Ba đòn bẩy kiểm soát chi phí agent

Có ba cách để giảm chi phí cho một lần chạy:

1. **Ngữ cảnh (Context).** Lượng thông tin mô hình mang theo từ lần gọi này sang lần gọi tiếp theo.
2. **Số lần gọi (Calls).** Tần suất harness quay lại gọi mô hình.
3. **Phân công (Assignment).** Mô hình nào chịu trách nhiệm cho từng quyết định?

Harness kiểm soát hai yếu tố đầu tiên. Yếu tố thứ ba là phân công mô hình, nơi Jev đảm nhận việc ra quyết định, vì vậy hãy cùng xem cách nó hoạt động.

## Cách Jev đưa ra quyết định

Nhiều tác vụ của agent không cần sinh văn bản. Chúng cần một lựa chọn từ tập hợp các phương án cố định, như phân loại danh mục hoặc chấm điểm mức độ ưu tiên. Một mô hình ra quyết định nhận các tùy chọn từ ứng dụng và trả về một lựa chọn có cấu trúc mà phần mềm có thể sử dụng ngay.

Jev, từ TypeSafe AI, được thiết kế cho loại tác vụ này. TypeSafe gọi đây là mô hình ["System One" đầu tiên của họ](https://typesafe.ai/blog/introducing-system-one-models-and-jev). Để tìm hiểu sâu hơn về cách Jev hoạt động, hãy xem [bài viết này](https://x.com/akshay_pachaar/status/2101037514945597645?s=20).

![Một LLM thông thường viết toàn bộ câu trả lời từng token một, trong khi Jev trả về một câu trả lời định kiểu sẵn](assets/llm-vs-jev.jpg)

Jev nhận vào một trạng thái (state) và một hoặc nhiều câu hỏi định kiểu sẵn (typed questions), sau đó trả về các câu trả lời có cấu trúc:

- **Choice** chọn một phương án từ tập hợp bạn định nghĩa.
- **Score** đặt trạng thái vào một tập các mức độ có thứ tự.
- **Noul** trả về xác suất để một phát biểu đúng-hoặc-sai là đúng.

Ở đây, trạng thái là yêu cầu của khách hàng và danh sách rút gọn các issue liên quan. Câu hỏi lựa chọn (choice question) hỏi xem issue nào khớp, với `"none"` là một tùy chọn:

```json
{
  "type": "choice",
  "choice": "#212",
  "confidence": 0.88,
  "probabilities": {
    "#212": 0.90,
    "#147": 0.06,
    "none": 0.04
  }
}
```

TypeSafe mô tả độ tự tin (confidence) của Jev là đã được hiệu chuẩn (calibrated). Trên các dự đoán, những câu trả lời có mức tự tin 0.88 sẽ đúng khoảng 88% số lần. Nếu điều đó đúng với workflow của chúng ta, độ tự tin có thể quyết định những kết quả khớp nào cần được rà soát lại.

Một yêu cầu cũng có thể bao gồm các câu hỏi khác, chẳng hạn như mức độ khẩn cấp của khách hàng. Jev trả lời chúng song song, nên chỉ tốn thêm vài token thay vì thêm một lần gọi mô hình.

![Jev nhận một trạng thái và một câu hỏi lựa chọn rồi trả về xác suất cho từng phương án](assets/jev-choice-question.jpg)

Jev tính phí $0.042 cho mỗi triệu token đầu vào và không tính phí đầu ra. Mỗi yêu cầu dài khoảng 900 token, nên cả 40 yêu cầu chỉ tốn khoảng 36.000 token, thấp hơn rất nhiều so với một xu (cent).

Có hai giới hạn định hình cách chúng ta sử dụng Jev trong workflow này:

- **Jev chỉ chọn trong số các phương án nó nhận được.** Nó có thể trả về `"none"`, nhưng không thể tạo một issue mới.
- **Đầu vào bị giới hạn.** Trạng thái và câu hỏi dài nhất của nó phải nằm gọn trong 32.000 token, với tối đa 255 phương án. Backlog 69.000 token sẽ không vừa.

Vì vậy, trước tiên chúng ta sẽ lọc nhanh top 10 issue tiềm năng, Jev sẽ chọn trong số đó, và một mô hình tạo sinh (generation model) hoặc LLM sẽ xử lý phần còn lại, tất cả diễn ra bên trong một open agent harness.

## Cần tìm gì ở một agent harness

Một harness quản lý mọi thứ xung quanh mô hình, bao gồm gọi công cụ, xử lý kết quả, quản lý ngữ cảnh và quyết định bước tiếp theo.

Đối với workflow theo dõi khách hàng hàng tuần của chúng ta, nó cũng cần xử lý một vài yêu cầu thực tế:

- tự động khởi chạy mỗi tuần
- khôi phục nếu server khởi động lại
- tạm dừng để chờ phê duyệt trước khi ghi bất kỳ dữ liệu nào
- giữ cho phiên làm việc của từng quản lý được cô lập

Nhiều agent harness hỗ trợ các tính năng này. Sự khác biệt nằm ở việc chúng quản lý ngữ cảnh hiệu quả đến đâu và tần suất gọi mô hình nhiều hay ít. Cả hai yếu tố đều ảnh hưởng đến chi phí.

![Kiến trúc TrueForge: mô hình, kỹ năng và công cụ cung cấp dữ liệu cho kỹ thuật ngữ cảnh, agent runtime và các lớp chạy và tương tác](assets/trueforge-architecture.jpg)

[TrueForge](https://github.com/truefoundry/trueforge) là một agent harness mã nguồn mở từ TrueFoundry. Nó cung cấp một giải pháp xử lý các tác vụ này đồng thời tích hợp nhiều cơ chế giúp hạn chế ngữ cảnh và các lần gọi mô hình không cần thiết.

TrueForge hướng tới việc giữ cho các agent hoạt động hiệu quả mà không làm đội chi phí.

Trên bộ đánh giá Enterprise Bench của DevRev, TrueForge, Claude Managed Agents và deep agents giải quyết được số lượng tác vụ tương đương nhau. TrueForge đạt kết quả đó với lượng token ít hơn 2,7 lần so với Claude Managed Agents và chưa bằng một phần tư lượng token của deep agents.

![Kết quả Enterprise Bench cho TrueForge, Claude Managed Agents và deepagents](assets/enterprise-bench-results.jpg)

Bốn cơ chế giúp giảm ngữ cảnh sử dụng mỗi lượt và số lần gọi mô hình cho mỗi lần chạy.

### Tải công cụ trì hoãn (Deferred tool loading)

TrueForge không tải toàn bộ định nghĩa MCP tool ngay từ đầu. Nó bắt đầu với tên và mô tả của từng server, sau đó mới lấy chi tiết khi cần:

- `list_tools` trả về tên các công cụ trên một server
- `get_tool_info` trả về mô tả và schema đầu vào-đầu ra của một công cụ
- `get_tool_output_schema` chỉ trả về cấu trúc đầu ra, để các script không phải đoán tên khóa (key)
- `call_tool` chạy một công cụ theo tên

![Tải toàn bộ schema công cụ ngay từ đầu so với tải trì hoãn theo nhu cầu](assets/deferred-tool-loading.jpg)

### Đẩy dữ liệu ra đĩa (Offloading)

Khi phản hồi từ công cụ quá lớn để nằm vừa trong ngữ cảnh, TrueForge ghi nó vào một tệp trong sandbox. Cuộc hội thoại chỉ giữ lại một bản xem trước ngắn và đường dẫn tệp. Nếu có nhiều phản hồi bị tràn, hệ thống sẽ đẩy những phản hồi lớn nhất ra trước.

![Các phản hồi công cụ quá khổ được ghi ra đĩa trong khi mô hình chỉ giữ một con trỏ tham chiếu](assets/offloading.jpg)

### Chế độ Mã nguồn (Code Mode)

Trong Code Mode, agent viết một script để gọi công cụ và xử lý kết quả. Dữ liệu trung gian nằm lại trong script thay vì đi vào cuộc hội thoại, giúp hạn chế sự phình to của ngữ cảnh và giảm số lần gọi mô hình.

![Gọi từng công cụ mất 5 lần gọi mô hình; Code Mode chỉ mất 2 lần](assets/code-mode.jpg)

### Subagent

Một subagent xử lý một tác vụ tập trung trong ngữ cảnh riêng của nó và chỉ trả về một bản tóm tắt. Điều này giữ cho ngữ cảnh chính nhỏ gọn hơn, nhưng mô hình tạo sinh vẫn tốn token để đọc từng bản ghi được giao cho subagent.

![Một subagent đọc mọi bản ghi trong ngữ cảnh riêng của nó và chỉ trả về một bản tóm tắt](assets/subagents.jpg)

Một số chi tiết khác cũng rất quan trọng khi workflow xử lý dữ liệu khách hàng:

- **Chạy tại nơi bạn triển khai.** Một managed harness chạy trên hạ tầng của nhà cung cấp, và dữ liệu của bạn cũng có thể đi qua đó. TrueForge dùng giấy phép MIT và chạy ngay trong môi trường của riêng bạn.
- **Đã vận hành trong môi trường production** với vai trò copilot bên trong AI Gateway của TrueFoundry, và các công ty như NetApp hay Automatiq đang xây dựng agent trên nền tảng này.

![So sánh giữa harness đóng và harness mở](assets/closed-vs-open-harness.jpg)

Ngay cả khi đã có những khoản tiết kiệm đó, theo mặc định một mô hình tạo sinh vẫn phải tự đưa ra quyết định đối chiếu. Đó là mô hình được tạo ra để viết văn bản, trong khi đầu ra cần ở đây chỉ là một lựa chọn trong các ứng viên. Đây chính là lúc việc phân công mô hình phát huy giá trị.

## Cách chạy Jev bên trong TrueForge

Lần chạy hàng tuần gồm ba bước:

1. **Tìm ứng viên.** Một script xếp hạng các issue theo số từ trùng khớp để giữ lại top 10. Cách này bỏ sót một số kết quả khớp theo ngữ nghĩa nhưng thu gọn 300 issue xuống tập kích thước mà Jev có thể đánh giá.
2. **Chọn kết quả khớp.** Jev nhận từng yêu cầu cùng các ứng viên của nó và chọn một issue hoặc `"none"`.
3. **Tạo và rà soát.** Mô hình tạo sinh soạn thảo một GitHub issue mới khi Jev trả về `"none"` và rà soát lại các kết quả khớp có độ tự tin dưới ngưỡng quy định.

![Workflow: bộ tìm ứng viên rút gọn 10 issue, Jev chọn kết quả khớp, các kết quả chưa chắc chắn được chuyển sang LLM rà soát](assets/jev-workflow.jpg)

Khi Jev đã chọn một issue, script ánh xạ các trường của issue đó thành một trạng thái mà đội ngũ phụ trách khách hàng có thể hành động:

- **Đang xử lý (In progress):** đang mở, đã có người phụ trách hoặc có nhãn `"in progress"`
- **Đã ghi nhận, chưa bắt đầu (Tracked, not started):** đang mở, chưa có cả hai điều kiện trên
- **Đã sửa hoặc từ chối (Fixed or declined):** đã đóng, tùy thuộc vào lý do/cách thức đóng

Workflow gửi toàn bộ 40 yêu cầu trong một lần gọi theo lô (batched call). Các script truy xuất và xử lý dữ liệu, Jev đối chiếu các yêu cầu, còn mô hình tạo sinh soạn issue mới và rà soát các kết quả khớp chưa chắc chắn.

Các script được sinh ra tạo ra một rủi ro về thông tin xác thực (credential). Nếu các khóa của Notion, GitHub và Jev có sẵn bên trong sandbox, một script có thể truy cập chúng. Văn bản lấy từ một issue cũng có thể tác động đến hành vi của script đó.

![Harness nắm giữ thông tin xác thực; script trong sandbox chỉ nhận được kết quả](assets/credential-isolation.jpg)

TrueForge bổ sung hai lớp bảo vệ:

- **Thông tin xác thực nằm ngoài sandbox.** Các yêu cầu gọi công cụ đi qua harness, nơi tự động áp dụng thông tin xác thực.
- **Thao tác ghi cần được phê duyệt.** Không có gì thay đổi trên Notion hay GitHub cho đến khi đội ngũ phụ trách khách hàng phê duyệt các liên kết đề xuất và các issue mới.

## Quyết định kết quả khớp nào đáng tin cậy

Workflow chấp nhận các kết quả khớp của Jev vượt trên ngưỡng tự tin. Các câu trả lời có độ tự tin thấp hơn, bao gồm cả trường hợp `"none"` chưa chắc chắn, sẽ được gửi ngược lại cho mô hình tạo sinh cùng danh sách rút gọn và các xác suất để rà soát.

![Các kết quả khớp dưới ngưỡng tự tin 0.8 đi tới bước LLM rà soát; các kết quả trên ngưỡng được giữ lại](assets/confidence-threshold.jpg)

Ngưỡng cao hơn sẽ đẩy nhiều kết quả khớp hơn sang bước rà soát. Điều đó tốn chi phí hơn, nhưng ít kết quả sai lọt qua tự động hơn. Ngưỡng thấp hơn tiết kiệm chi phí rà soát nhưng chấp nhận nhiều rủi ro hơn.

Có một giới hạn ở đây. Độ tự tin của Jev chỉ phản ánh trên tập các ứng viên mà nó nhìn thấy. Nếu bước rút gọn ban đầu đã làm rơi mất issue đúng, Jev vẫn có thể tự tin chọn issue sai gần đúng nhất.

Kết quả thực nghiệm cho thấy tại sao điều đó lại quan trọng.

## Kết quả

Chúng tôi đã kiểm thử 40 yêu cầu với hai phiên bản của cùng một agent, cả hai đều chạy trên Claude Opus 5.5 với cấu hình mặc định:

**Có Jev** (`weekly-client-follow-up`): agent rút gọn 10 issue cho mỗi yêu cầu và Jev chọn một kết quả khớp. Bất kỳ kết quả nào dưới 80% độ tự tin, hoặc dưới 90% đối với các issue đã đóng, sẽ được chuyển cho mô hình tạo sinh rà soát lại.

![Agent weekly-client-follow-up với bộ kết nối Jev MCP](assets/agent-with-jev.jpg)

**Không có Jev** (`weekly-client-follow-up-no-jev`): agent dùng cùng chỉ dẫn và bước rút gọn danh sách, nhưng không có bộ kết nối Jev. Mô hình tạo sinh tự đọc từng danh sách rút gọn và chọn kết quả khớp.

![Agent weekly-client-follow-up-no-jev không có bộ kết nối Jev](assets/agent-without-jev.jpg)

Tập kiểm thử bao gồm các trường hợp khớp trực tiếp, gần trùng lặp, lỗi hồi quy (regression), yêu cầu tính năng và các yêu cầu không có issue tương ứng. Mỗi yêu cầu đều có đáp án chuẩn đã biết trước, nên chúng tôi chấm điểm cả hai lần chạy dựa trên cùng một ground truth.

![Kết quả cho toàn bộ 40 yêu cầu có và không có Jev](assets/results-with-vs-without-jev.jpg)

Cả hai thiết lập đều trả lời đúng 37 trên 40 yêu cầu. Sự khác biệt nằm ở những gì xảy ra khi một kết quả khớp có vẻ chưa chắc chắn:

- Với Jev, 16 câu trả lời được chuyển đi kiểm tra lại lần hai, và bước rà soát đã bắt được 5 câu trả lời sai
- Không có Jev, 5 câu trả lời được chuyển đi kiểm tra lại lần hai, và bước rà soát không bắt được câu nào

REQ-004 cho thấy rõ kiểu lỗi này. Khách hàng nói rằng tính năng tìm kiếm của họ "keeps spinning and then gives up" (cứ xoay mãi rồi dừng hẳn) khi toàn bộ công ty họ bắt đầu sử dụng sản phẩm. GitHub có một issue về việc tìm kiếm bị hết thời gian chờ (time out), nhưng nguyên nhân gốc rễ lại khác.

- Khi không có Jev, mô hình tạo sinh đã chọn issue đó, và bản tóm tắt lẽ ra sẽ liệt kê yêu cầu này là đã được theo dõi
- Với Jev, ứng viên đứng đầu chỉ đạt điểm 0.40, nên nó được chuyển sang bước rà soát, và bước này đã đánh dấu chính xác đây là một issue mới

Không phải mọi lỗi đều đi tới được bước rà soát. Ở REQ-001, một trong ba trường hợp bỏ sót của Jev, Jev đã gán độ tự tin cao nhất cho một issue sai, nên câu trả lời đó đã đi thẳng qua mà không bị giữ lại.

![Chi phí đo được của các quyết định: Jev so với Claude Opus 5.5](assets/decision-cost-comparison.jpg)

Chi phí ra quyết định tăng gần như tỷ lệ thuận với số lượng yêu cầu. Bảng trên so sánh Jev với Claude Opus 5.5 khi đưa ra cùng 40 quyết định từ cùng các danh sách rút gọn.

Với mức giá $4 cho mỗi triệu token đầu vào và $20 cho mỗi triệu token đầu ra, Opus sẽ tốn chi phí ước tính gấp 150 đến 250 lần so với Jev. Khi bật chế độ suy luận mở rộng (extended thinking), Opus tính phí các thinking token như token đầu ra, nên mức chi phí thực tế nhiều khả năng sẽ nghiêng về ngưỡng trên.

Workflow này chạy trên một open agent harness, vì vậy bạn có thể tái lập thử nghiệm hoặc trỏ nó vào backlog của chính mình.

## Tự chạy thử nghiệm

TrueForge chạy cục bộ dưới dạng một tiến trình duy nhất trên SQLite. Bạn cần Node 22.13 trở lên.

```bash
npx @truefoundry/trueforge
```

Mở <http://localhost:8790> và cấu hình runtime trong phần Settings.

<video src="https://github.com/user-attachments/assets/3bb26c33-43cd-4d7b-8e70-71b625b5d8e7" controls width="100%"></video>

> [!WARNING]
> Chế độ cục bộ (local mode) không có màn hình đăng nhập, vì vậy chỉ sử dụng trên máy tính do bạn kiểm soát. Với nhiều người dùng, hãy chạy chế độ hosted trên Postgres và Redis, triển khai qua Docker Compose hoặc Helm.

1. Thêm nhà cung cấp mô hình của bạn trong mục **Settings → Models**. Bản demo này sử dụng Claude Opus làm mô hình tạo sinh.

   ![Chỉnh sửa nhà cung cấp mô hình trong cài đặt TrueForge](assets/settings-models.jpg)

2. Kết nối các MCP server của GitHub, Notion và Jev trong mục **Connectors**, và thêm khóa Daytona trong mục **Sandbox providers** để thực thi mã và đẩy tệp ra đĩa.

   ![Thêm Jev MCP server làm một connector](assets/connector-jev-mcp.jpg)

3. Tạo một agent với mô hình tạo sinh, ba connector và hướng dẫn của workflow, sau đó lưu vào thư viện.

4. Lên lịch chạy agent vào mỗi sáng thứ Sáu, với tin nhắn của đội ngũ phụ trách khách hàng làm tác vụ đầu vào.

   ![Lịch chạy thứ Sáu hàng tuần cho agent weekly-client-follow-up](assets/weekly-schedule.jpg)

Nội dung tin nhắn:

```text
Can you run our weekly client follow-up?
Check which of our open client requests engineering is already tracking, and where each one stands.
Draft issues for anything new, and give me a summary I can share with the team.
```

Mỗi lần chạy sẽ thực hiện đối chiếu và để lại các liên kết đề xuất cùng các issue mới chờ phê duyệt khi cả nhóm bắt đầu làm việc.

Giao diện chat là cách nhanh nhất để trải nghiệm. Để cấu hình sâu hơn, hãy dùng agent specification hoặc nhúng agent vào ứng dụng của riêng bạn thông qua API và SDK.

## Bạn nhận được gì từ giải pháp này

Trong workflow này, TrueForge cắt giảm ngữ cảnh và số lần gọi mô hình, còn Jev thực hiện từng phép đối chiếu kèm điểm tự tin. Mô hình tạo sinh soạn các issue mới và rà soát các kết quả khớp chưa chắc chắn, và trưởng nhóm khách hàng phê duyệt mọi thay đổi.

Những điểm rút ra chính rất rõ ràng:

- **Harness ảnh hưởng đến chi phí.** Nó kiểm soát lượng ngữ cảnh đi tới mô hình và tần suất agent gọi mô hình.
- **Phân công mô hình là một phần của kiến trúc.** Một mô hình tạo sinh không cần phải tự đưa ra mọi quyết định có phạm vi cố định.
- **Độ tự tin có thể điều phối việc rà soát.** Điểm số đã hiệu chuẩn cho phép harness tự động chấp nhận các quyết định chắc chắn và chuyển những quyết định mơ hồ về lại cho mô hình tạo sinh.

Cùng cách tiếp cận này phù hợp với bất kỳ workflow nào phải đưa ra các phán đoán lặp đi lặp lại trên từng bản ghi, chẳng hạn như phân loại hộp thư đến, gắn thẻ ticket, phân loại CRM và rà soát giao dịch.

![TrueForge: lớp runtime mã nguồn mở biến một LLM thành một agent thực thụ](assets/trueforge-banner.jpg)

- Xem [TrueForge (giấy phép MIT) trên GitHub](https://github.com/truefoundry/trueforge) →
- Khám phá [tài liệu của TypeSafe về Jev](https://docs.typesafe.ai/) →

👉 Đến lượt bạn: khi agent của bạn phải đưa ra phán đoán trên từng dòng dữ liệu, nó đang dùng mô hình nào?

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)
[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
