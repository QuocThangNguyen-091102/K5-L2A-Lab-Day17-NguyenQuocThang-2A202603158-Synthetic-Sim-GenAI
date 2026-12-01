# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Phố rộng 4 làn, hai bên là nhà gạch, trời chập tối có đèn đường. Xe buýt trắng sọc xanh nằm ngang đường, người mặc đồ kaki đi ngang trước khoảng giữa thân xe. Mặt đường khô, chỉ hơi bóng, không thấy hạt mưa hay vũng nước nên không đạt "mưa 42" của S-01. Ngoài xe buýt và người chính, không thấy xe hay người nào khác, nên không giống mật độ 40 xe / 20 người.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,00) sát vật; box bus tính cả gương chiếu hậu bên phải, chấp nhận được. 14 đối tượng còn lại (car #2, #4–#13, person #14–#16) có bbox null, đúng vì không thấy trong ảnh. Không thấy vật nào thiếu nhãn. Giữ ảnh.
- Cần cải thiện kịch bản: Bật mưa thật sự: precipitation 42 → 60–70, thêm precipitation_deposits ≥ 50 và wetness ≥ 60 để có vũng nước và phản chiếu đèn. Spawn xe con trong phạm vi 30 m trước camera để thấy được xe khác như mô tả "một xe con phía trước".

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đường cạnh tường đá ốp, đêm có đèn cao áp. Tán cây xuyên qua nóc và cửa sổ xe buýt, bánh trước bên trái chồm lên vỉa hè: lỗi spawn va chạm, không thật. Người đi ngay sát bánh trước, chồng lên mép xe. Mặt đường có phản chiếu đèn nhẹ nhưng không thấy hạt mưa. Đầu xe gần như chạm tường bên phải.
- Nhận xét nhãn: Box bus #1 vis 0,94; mask chừa đúng phần lá cây che, box vẫn bao cả vùng bị lá che, không sai. Box person #3 sát. Có 41 đối tượng nhưng chỉ 2 cái thấy được. Nên giữ, nhưng gắn cờ lỗi vật lý (xe xuyên cây) để có thể lọc khỏi tập huấn luyện.
- Cần cải thiện kịch bản: Thêm bước kiểm tra va chạm khi đặt xe buýt: dịch xe 2–3 m khỏi cây và vỉa hè, hoặc lấy spawn point trên mặt đường lái (lane type Driving) thay vì đặt theo tọa độ cố định. Tăng mưa như ảnh 01.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư rộng, có cột đèn tín hiệu và đèn đường, nhà cao tầng phía xa. Xe buýt ngang đường, người đi ngang gần bánh sau. Có sương mỏng (khớp fog 12) nhưng mặt đường khô, không mưa. Không có xe nào khác ở ngã tư, quá vắng so với kịch bản.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (40×120, vis 1,00) sát. Chỉ có 7 đối tượng, 5 cái null. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Ngã tư là bối cảnh tốt cho ca nguy hiểm, nên thêm 3–5 xe chờ đèn ở làn đối diện và 2–3 người chờ sang đường. Đổi vị trí người chính sang phía đầu xe để đa dạng vị trí.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Phố có cây xanh và tường rào, đèn đường. Xe buýt đậu một phần trên vỉa hè, thân cây che phần đuôi xe. Người đứng cạnh bánh sau trên vỉa hè chứ không băng qua đường. Có một xe con màu đỏ đậu ở bên phải phía xa. Đường hơi ướt, không thấy mưa rơi.
- Nhận xét nhãn: Box bus #1 vis 0,93 (bị thân cây che đuôi), box car #16 (129×39, vis 1,00) sát xe đỏ, person #3 sát. Nhãn đầy đủ, giữ ảnh. Đây là một trong số ít ảnh có xe con thật sự nhìn thấy.
- Cần cải thiện kịch bản: Người chính nên đi trên lòng đường, cách xe buýt 1–2 m, thay vì đứng trên vỉa hè. Đặt xe buýt hoàn toàn trên lòng đường, không chồm vỉa hè.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Phố khu chung cư, xe buýt rất gần (box rộng 713 px), bánh sau bên trái lơ lửng trên mặt đường, đầu xe đè lên bồn hoa và vỉa hè. Người đứng trước giữa thân xe. Mặt đường ướt nhẹ, không mưa. Phía sau đầu xe có một vật màu đỏ, có vẻ là một xe khác ở xa.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 sát. car #4 vis 0,01 với box 77×5 px chỉ là một vệt dưới gầm xe buýt: nên lọc. Vật màu đỏ phía sau đầu xe không có nhãn (có thể quá xa hoặc không phải actor), cần kiểm tra lại.
- Cần cải thiện kịch bản: Xe buýt quá gần (khoảng 7–8 m) so với yêu cầu 10–12 m: lùi điểm đặt ra 11 m. Bật physics hoặc thả xe xuống mặt đường (snap to ground) để bánh chạm đất.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu nhà ở ngoại ô, đường rộng, đèn đường. Xe buýt ngang đường, người đi trước gần đầu xe. Mặt đường khô hoàn toàn, chỉ có sương nhẹ. Không có xe hay người nào khác. Ảnh gần như trùng bố cục với 01 và 03.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (44×138) sát. 10 đối tượng null. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Cảnh này trùng lặp bố cục: thay đổi góc đặt xe buýt (ví dụ xoay 60–75° thay vì đúng 90°) và khoảng cách 8–14 m để có biến thể. Bổ sung mưa.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Phố có nhà gạch đỏ nhiều tầng, cây và đèn tín hiệu. Bên trái có một xe con màu xanh đậu, dưới gầm xe buýt thấy đèn hậu đỏ của một xe phía sau phản chiếu trên mặt đường ướt. Người đi ngang trước bánh trước. Mưa không rõ nhưng mặt đường có phản chiếu, gần với S-01 nhất trong nhóm đầu.
- Nhận xét nhãn: car #12 (207×71, vis 0,94) sát. car #7 vis 0,18, box 82×18 là phần xe nhìn qua gầm xe buýt: cao dưới 20 px, nên lọc hoặc đánh dấu ignore. Bus #1 và person #3 sát. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ cấu hình xe đỗ hai bên như ảnh này. Nên có thêm frame xe phía sau xe buýt ló ra một nửa (vis 0,4–0,6) để có ca che khuất xe có ích, thay vì chỉ thấy qua gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh trong hầm hoặc bãi đỗ xe ngầm (tường gạch men trắng, trụ bê tông, đèn tuýp), không phải đường phố đêm mưa. Có vũng nước phản chiếu trên sàn nhưng do bối cảnh trong nhà nên không hợp lý về mưa. Người đi ngang cạnh bánh sau, đầu xe sát tường.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 sát. car #2 vis 0,03, box 38×9 px: vệt nhỏ, nên lọc. Đủ nhãn.
- Cần cải thiện kịch bản: Loại các spawn point nằm trong hầm hoặc bãi đỗ khi kịch bản yêu cầu mưa ngoài trời. Giới hạn vùng đặt cảnh trong các đoạn đường mở của Town03.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Phố có nhà trắng nhiều tầng, đường cong ở khúc cua. Xe buýt nằm chéo khúc cua, đầu xe gần sát góc nhà. Người đi ngang phía đầu xe. Mặt đường xám khô, chỉ có sương. Không có xe hay người khác.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (43×133) sát. Chỉ 8 đối tượng, 6 null. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Bổ sung mưa và xe cộ. Khúc cua có thể dùng cho ca xe buýt che tầm nhìn khi rẽ, nhưng phải đặt xe trên làn đường chứ không sát nhà.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Khu dân cư có cỏ và cây, xe buýt ngang đoạn đường cong, phía trước là đảo giao thông. Người mặc áo nâu đi trước bánh sau. Đường khô, đêm, có đèn đường. Không có xe khác, người hơi tối so với nền.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (45×129) sát. Chỉ 5 đối tượng. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Thêm đèn chiếu từ xe ego (bật đèn pha) để người đi bộ được chiếu sáng thật như khi lái đêm. Tăng mưa và mật độ.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường có hàng cây lá vàng, tường gạch, đèn đường. Xe buýt hơi nghiêng, bánh trước nhô lên không chạm đường và đầu xe đè lên lề cỏ. Người đi ngang giữa thân xe. Mặt đường có sương mù nhẹ, không mưa. Không có xe khác.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (38×115) sát. Chỉ 3 đối tượng. Đủ nhãn. Có thể giữ nhưng bánh lơ lửng là lỗi nhìn thấy rõ.
- Cần cải thiện kịch bản: Snap xe buýt xuống mặt đường và kiểm tra cả 4 bánh chạm đất trước khi chụp. Đặt xe hoàn toàn trên lòng đường.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Phố chung cư cao tầng, xe buýt rất gần và chiếm gần hết khung (box 680×302). Người đi ngang trước bánh sau, chồng lên bánh xe. Sương mù làm mặt đường mờ, không thấy mưa. Không có xe nào thấy được dù nhãn có 36 đối tượng.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (52×146) sát. 34 đối tượng null. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Xe buýt quá gần: lùi về 11–12 m. Khi khoảng cách hợp lý, có thể thấy thêm phần đường hai bên để có xe khác trong khung.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đường cạnh tường đá, đèn đường. Đầu xe buýt cắm vào tường đá, đèn pha chiếu chói lên tường. Bên trái phía sau đuôi xe có xe con ló đèn. Người đi ngang trước bánh trước. Mặt đường ướt có phản chiếu, gần S-01 về mặt đường.
- Nhận xét nhãn: car #17 (23×29, vis 0,27): xe bị đuôi buýt che, nhỏ nhưng vẫn trên 20 px, có thể giữ với cờ occluded. car #2 vis 0,03, box 80×6 px là vệt dưới gầm: lọc. Bus #1 box tính cả gương, sát.
- Cần cải thiện kịch bản: Xe buýt cắm vào tường lặp lại ở nhiều ảnh (13, 15, 30): cần kiểm tra khoảng trống ≥ 1 m giữa xe buýt và tường khi chọn vị trí. Nên đặt ở vị trí khác hẳn để tránh lặp nền.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đường cạnh tường bê tông, cột đèn đứng trước đuôi xe. Bên phải có xe thể thao màu đỏ đậu, bị cắt ở mép ảnh. Người đi ngang trước bánh sau. Mặt đường tối, khô, không mưa.
- Nhận xét nhãn: car #14 (181×59, vis 0,97) sát nhưng bị cắt bởi mép ảnh: nên thêm thuộc tính truncated. Bus #1 (vis 0,99) và person #3 sát. Cột đèn không cần nhãn. Đủ nhãn.
- Cần cải thiện kịch bản: Ghi truncated cho vật chạm mép khung trong pipeline xuất nhãn. Tăng mưa. Xe đỏ là một trong ít xe thấy được: nên có nhiều xe hơn.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đường cạnh tường đá ốp, đầu xe buýt ép sát tường gần như xuyên vào. Người đứng sát đầu xe chồng lên bánh trước. Mặt đường khô có vệt ướt, không mưa. 43 đối tượng nhưng không thấy xe nào khác.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (38×122) sát. Mask người tách đúng khỏi bánh xe. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Như ảnh 13: tránh đặt xe buýt sát tường. Cảnh này bị lặp với 02, 13, 30 (cùng tường đá), cần đổi vị trí spawn.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Phố có nhà cổ, cây, ghế đá và thùng rác. Ngoài người chính đi trước bánh trước còn một phụ nữ áo ba lỗ xanh đứng trên vỉa hè. Áo ba lỗ không hợp với đêm mưa. Đầu xe buýt đè lên vỉa hè. Mặt đường khô có đèn chiếu dưới đất.
- Nhận xét nhãn: person #3 (48×145) và person #7 (53×187, vis 1,00) đều có box sát. Bus #1 vis 0,98. Đủ nhãn. Ảnh hiếm có 2 người, nên giữ.
- Cần cải thiện kịch bản: Chọn blueprint người đi bộ có áo mưa hoặc ô cho đêm mưa. Thêm người như #7 ở nhiều frame hơn để tăng mật độ người.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường cạnh tường gạch, có mái nhà kiểu Á. Xe buýt hơi chéo (khoảng 15°), rất gần. Người đi cạnh bánh sau. Mặt đường có vệt ướt, không thấy mưa. Chỉ 3 đối tượng.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (53×148) sát. Chữ nhãn lớp đè lên chữ "CARLA" trên overlay nhưng nhãn đúng. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Lùi xe buýt về 11 m. Góc chéo 15° là biến thể tốt, nên giữ một tỷ lệ ảnh có góc 60–80°.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Phố có hàng rào gỗ và cây, mũi tên rẽ trái trên mặt đường. Xe buýt ngang đường, người đi ngang giữa đường. Mặt đường có phản chiếu đèn khá rõ, không thấy hạt mưa. Không có xe khác.
- Nhận xét nhãn: Box bus #1 (726×292, vis 0,99) và person #3 (52×163) sát. 26 đối tượng null. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Xe buýt hơi gần (box rộng 726 px, khoảng 8 m): lùi ra 11 m. Bổ sung xe ở làn đối diện.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có nhà gạch đỏ, đèn tín hiệu đang đỏ, đèn đường. Mặt đường có vũng nước và phản chiếu rõ, hợp với đêm mưa. Người đi ngang trước giữa thân xe, nghiêng gần như quay ngang. Không có xe nào dừng chờ đèn.
- Nhận xét nhãn: person #3 box hẹp 27×126 do người nhìn nghiêng, box vẫn sát. Bus #1 vis 0,99, sát. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Ngã tư có đèn đỏ mà không có xe chờ là không thật: spawn 3–5 xe dừng ở vạch. Đây là ảnh gần S-01 nhất về mặt đường.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Cảnh dưới cầu cạn (gầm cầu bê tông), có trụ cầu. Đầu xe buýt cắm vào trụ, bánh trước lơ lửng. Người đi sát đầu xe. Có mái che nên mưa không hợp lý. Mặt đường hơi ướt.
- Nhận xét nhãn: Box bus #1 vis 0,99 (gần như không bị trụ che dù đầu xe cắm vào trụ) và person #3 sát. Đủ nhãn, nhưng nên lọc ảnh vì lỗi xuyên vật.
- Cần cải thiện kịch bản: Không đặt cảnh dưới cầu khi muốn có mưa. Kiểm tra va chạm giữa xe buýt và trụ cầu.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Phố rộng, nhà kho phía xa, cột đèn. Xe Tesla đen bị đuôi xe buýt che một phần bên trái. Người đi ngang trước bánh sau. Mặt đường khô có vệt ướt, không mưa.
- Nhận xét nhãn: car #4 (129×77, vis 0,58) sát phần thấy được: giữ, bật occluded. car #2 vis 0,00, box 6×2 px: lọc. Bus #1 và person #3 sát.
- Cần cải thiện kịch bản: Ảnh này cho ca che khuất xe tốt, nên có thêm frame người khuất một phần sau xe buýt tương tự (vis 0,3–0,7).

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Hầm/đường chui có trụ bê tông và tường gạch men, đèn tuýp. Trụ bê tông che phần đuôi xe buýt. Người mặc đồ tối đi ngang gần đầu xe. Không có mưa vì là trong hầm. Không đúng bối cảnh đường phố đêm mưa.
- Nhận xét nhãn: Bus #1 vis 0,86 (bị trụ che), box sát phần thấy được. person #3 (44×137) sát. Đủ nhãn.
- Cần cải thiện kịch bản: Loại spawn trong hầm như ảnh 08 và 24.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Quảng trường dưới khung thép công nghiệp, có ghế, bụi cây. Bánh trước xe buýt đè lên mép vỉa hè, đầu xe gần tòa nhà. Người đi ngang giữa thân xe. Mặt đường có phản chiếu, bóng.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 sát. Có vật tối ở góc phải dưới (có vẻ thùng rác), không thuộc 3 lớp nên không cần nhãn. Đủ nhãn.
- Cần cải thiện kịch bản: Đặt xe trên lòng đường, cách vỉa hè ít nhất 0,5 m. Khung thép phía trên che mưa: chọn vị trí không có mái.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ xe ngầm. Xe buýt xuyên qua trụ bê tông (nửa xe ở mỗi bên trụ) và bánh trước lơ lửng. Người đứng trước trụ trong bóng tối, gần như không phân biệt được với nền. Không phải đường phố, không mưa.
- Nhận xét nhãn: Bus #1 vis 0,66 do trụ che. person #3 vis 1,00 vì không bị vật che, nhưng tương phản rất thấp, gần như vô hình: nếu giữ thì đánh dấu "khó", nhưng lỗi xuyên trụ làm ảnh không dùng được. Nên lọc.
- Cần cải thiện kịch bản: Kiểm tra va chạm trước khi chụp, loại spawn trong hầm. Thêm chỉ số độ sáng trung bình vùng người để phát hiện người "vô hình".

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ngã tư có vạch qua đường và đảo cỏ, trời tối và mù hơn hẳn các ảnh khác. Người mặc đồ tối đi trên vạch qua đường. Phía sau đầu xe buýt có xe đỏ bật đèn, phản chiếu trên đường ướt. Đây là ảnh gần với đêm mưa nhất.
- Nhận xét nhãn: car #6 (57×36, vis 0,46) giữ với occluded. car #2 vis 0,00, box 3×3 px: lọc. Bus #1 và person #3 (33×117) sát. Đủ nhãn.
- Cần cải thiện kịch bản: Lấy cấu hình ánh sáng và thời tiết của ảnh này làm mẫu cho cả lô. Thêm mưa rơi thấy được.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường ray trên cao (khung thép), nhà và bồn hoa gạch. Đầu xe buýt đè lên bồn hoa. Người đi ngang trước giữa thân xe. Mặt đường có phản chiếu. Phía xa bên trái có xe rất nhỏ.
- Nhận xét nhãn: car #4 vis 1,00 nhưng box 9×4 px: quá nhỏ, lọc. Bus #1 và person #3 (48×146) sát. Đủ nhãn.
- Cần cải thiện kịch bản: Đặt ngưỡng lọc tự động 20×20 px trong pipeline xuất nhãn. Tránh vị trí có mái che.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Đường hẹp giữa tường tối bên trái và tường chắn bên phải. Tường trái che đuôi xe buýt. Người đứng sát bánh sau, rất tối, chỉ thấy nhờ đèn hắt dưới đất. Mặt đường ướt phản chiếu rõ.
- Nhận xét nhãn: Bus #1 vis 0,80, box sát phần thấy được. person #3 vis 1,00 nhưng tương phản rất thấp; box 29×131 sát. Giữ làm ca khó.
- Cần cải thiện kịch bản: Ca "người tối, khó thấy" có giá trị, nhưng cần có thêm vài frame người bước ra khỏi bóng tối (được đèn chiếu một nửa).

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố chung cư, đèn đường. Người chính đứng sát đầu xe, người thứ hai mặc áo kẻ ca rô đứng trên vỉa hè phải. Bánh sau xe buýt lơ lửng, có ánh sáng lọt dưới bánh. Mặt đường khô.
- Nhận xét nhãn: person #3 (53×152) và person #29 (40×92, vis 1,00) có box sát. Bus #1 sát. Đủ nhãn, giữ (ảnh có 2 người).
- Cần cải thiện kịch bản: Snap xe buýt xuống mặt đường. Tăng tỷ lệ frame có ≥ 2 người.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có cột đèn tín hiệu, cây và nhà kho xa. Xe buýt ngang đường, người đi ngang giữa thân xe. Mặt đường khô, đêm, sương nhẹ. Không có xe nào khác.
- Nhận xét nhãn: Box bus #1 (vis 0,98) và person #3 (40×131) sát. Đủ nhãn, giữ.
- Cần cải thiện kịch bản: Bố cục giống hệt 01, 03, 06: thay đổi vị trí ngang của người (lệch trái, lệch phải, sát đầu xe, ló ra từ đuôi xe) để mô hình không học thuộc vị trí.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đường cạnh tường đá, đầu xe buýt sát tường và đèn pha chói lên tường. Người đi gần đầu xe. Mặt đường ướt nhẹ. Cùng nền với 13 và 15.
- Nhận xét nhãn: car #2 vis 0,09, box 81×11 px là vệt dưới gầm xe buýt: lọc. Bus #1 và person #3 sát. Đủ nhãn.
- Cần cải thiện kịch bản: Đổi vị trí spawn để không lặp tường đá. Đặt xe buýt cách tường ≥ 1 m.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) Mưa không thấy được: ảnh nào cũng khô hoặc chỉ hơi ướt, không có hạt mưa, trong khi S-01 yêu cầu mưa 42. Chỉ khoảng 7/30 ảnh (3c3a5540, 659549ba, 9aa52ae6, 96ed17c4, cac46a37, dc597ecd, d5f2d73a) có mặt đường phản chiếu rõ. (2) Lỗi đặt xe buýt: xuyên tường hoặc trụ (097fbf54, 659549ba, 72f550e0, a126bc19, ba18d40f, f49a4e3a), bánh lơ lửng (2b359456, 5b7d2bfe, e04b23dc), chồm vỉa hè. Một số cảnh nằm trong hầm hoặc dưới mái che (40394169, aa16401a, ba18d40f, a126bc19), không hợp với mưa. (3) Cảnh lặp và quá vắng: cả 30 ảnh dùng cùng một mẫu xe buýt và cùng một người mặc đồ kaki làm người chính, luôn đi trước xe buýt và luôn thấy rõ (vis 1,00). Trong 322 xe được ghi nhãn chỉ 14 xe thấy được, và chỉ 2 người phụ (8a6f0943, e04b23dc). Có 8 box nhỏ hơn 20 px (vệt dưới gầm xe) cần lọc.
- Tình huống còn thiếu: Người khuất một phần sau xe buýt hoặc ló ra từ đuôi/đầu xe: không có frame nào, dù S-01 yêu cầu. Người đi bộ đa dạng (trẻ em, người già, áo mưa, cầm ô, đi xe máy). Xe con phía trước như kịch bản mô tả. Xe chờ ở ngã tư có đèn đỏ. Mưa rơi thấy được, vũng nước, đèn pha của xe ego. Xe buýt ở khoảng cách và góc khác nhau.
- Đề xuất kịch bản cho lần chạy sau: Giữ Town03 seed 1729 nhưng chỉ lấy spawn point trên lane Driving, ngoài trời, cách tường hoặc trụ ≥ 1 m, kiểm tra va chạm và snap xe buýt xuống đất. Thời tiết: precipitation 60–70, deposits 50, wetness 70, fog 12–20, sun −8°. Bật đèn pha xe ego. Xe buýt: khoảng cách 10–12 m, góc 60–90°, xen 2–3 mẫu xe buýt khác nhau. Người: chọn ngẫu nhiên trong ≥ 10 blueprint (có trẻ em), vị trí ngẫu nhiên dọc thân xe, 30% frame người khuất một phần (vis 0,3–0,7) sau xe buýt. Mật độ: spawn 5–10 xe và 5–10 người trong bán kính 40 m của camera. Xuất nhãn: tự lọc box < 20×20 px hoặc vis < 0,1, ghi thuộc tính truncated và occluded.
