# Ảnh sinh bằng AI

- Model / công cụ:
  - `stabilityai/sdxl-turbo`: diffusers trên Google Colab GPU T4, 4 bước, guidance 0, 1024×576. Script: [scripts/gen_ai_colab.py](../scripts/gen_ai_colab.py). Giữ 17 ảnh (G2, G3, G4, G5).
  - `black-forest-labs/FLUX.1-schnell`: Hugging Face Space (ZeroGPU), 4 bước, 1024×576. Giữ 8 ảnh (toàn bộ G1, 2 ảnh G5).
  - Sana (NVIDIA) qua API pollinations.ai, 768×432. Đã yêu cầu `model=flux` nhưng gói miễn phí tự trả về Sana, metadata EXIF của ảnh ghi `"model":"sana"`. Giữ 2 ảnh G2 (g2_04, g2_05). Đã cắt 24 px dưới để bỏ watermark.
  - Model, prompt, seed và file gốc của từng ảnh được ghi trong [ai_images/provenance.json](../ai_images/provenance.json).
- Prompt (ghi các prompt đã dùng):
  - Đợt 1 dùng đúng prompt gợi ý trong SCENARIO.md (chỉ trên Sana). Kết quả: ảnh phần lớn là đường trống, model bỏ qua chủ thể.
  - Đợt 2 thêm chủ thể, số lượng và câu "view from a car dashcam, realistic":
    - G1 (FLUX): `a small child running into the road from behind a parked yellow city bus, the bus is parked at the right curb, Vietnamese residential street with shophouses, view from a car dashcam, realistic photo, daytime`
    - G1 (bản sửa cho SDXL-Turbo): `dashcam photo from a car, a yellow city bus parked at the right side of a Vietnamese residential street, a small child stepping out into the road from in front of the parked bus, shophouses, motorbikes parked on sidewalk, overcast daytime, realistic`
    - G2: `dashcam photo from a car, Hanoi street at night, heavy rain, two pedestrians with umbrellas crossing the road in front of the car, cars and a bus ahead with red taillights, wet road reflections, street lights, realistic`
    - G3: `dashcam photo from a car, narrow Vietnamese alley in daytime, several people walking, two cars parked along the wall, motorbikes, shophouses, overhead electric wires, realistic`
    - G4: `dashcam photo from a car, Vietnamese road in dense fog, a city bus and two cars ahead, a person standing on the roadside, low visibility, early morning, realistic`
    - G5: `dashcam photo from a car, crowded Vietnamese city street at rush hour, many pedestrians crossing, a city bus and several cars in traffic, motorbikes, evening, realistic`
- Số ảnh sinh ra: 71 (SDXL-Turbo 40, Sana 18, FLUX 13).           Số ảnh giữ lại: 27 (G1 6, G2 5, G3 5, G4 5, G5 6).
  - Loại 30 ảnh vì hỏng hoặc sai kịch bản:
    - 8 ảnh G1 của SDXL-Turbo: xe buýt đang chạy, không có trẻ em.
    - 11 ảnh Sana: đường trống, hoặc có trẻ em nhưng không có xe buýt.
    - 5 ảnh G2: người chỉ đi trên vỉa hè, không băng qua đường.
    - 3 ảnh G3: chỉ có xe máy, không có ô tô đỗ.
    - 3 ảnh G4: thiếu xe buýt hoặc thiếu xe.
  - Bỏ thêm 14 ảnh đạt nhưng dư, để không vượt 30 ảnh và để cân đối các nhóm.
- Gán nhãn: 291 box (person 140, car 121, bus 30), 79 box có `occluded`. Quy trình:
  1. YOLO11x gán trước với ngưỡng conf 0,3 và đổi lớp COCO: truck → car; motorcycle và bicycle bỏ.
  2. Lọc box nhỏ hơn 20×20 px.
  3. Gắn `occluded` khi box bị box gần camera hơn che quá 15%; gắn `truncated` khi box chạm mép ảnh.
  4. Duyệt từng ảnh và sửa tay:
     - Xóa 2 hành khách nhìn qua cửa kính xe buýt (g1_01, g1_05).
     - Xóa 1 xe phản chiếu trên kính xe buýt (g1_04).
     - Xóa 3 box nhận nhầm nội thất xe camera là `car` (g1_03, g2_01, g4_02).
     - Thêm 2 người đứng bên lề trong sương mà model bỏ sót (g4_01).
  5. Xuất `ai_images/boxes.xml` theo định dạng CVAT 1.1 và kiểm tra lại bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`.
- Lỗi thường gặp ở ảnh AI:
  - **Không hiểu quan hệ không gian:** "trẻ em bước ra từ sau xe buýt" là khó nhất. SDXL-Turbo cho 0/8 ảnh đúng, Sana chỉ khoảng 1/13. Model thường vẽ xe buýt và trẻ em tách rời nhau, hoặc chỉ vẽ một trong hai. Chỉ FLUX vẽ đúng.
  - **Bỏ qua chủ thể:** với prompt ngắn, Sana vẽ phố trống không người (7/7 ảnh G1 đợt 1). Phải đưa chủ thể lên đầu prompt.
  - **Chữ trên biển hiệu là chữ vô nghĩa:** ví dụ "Tauth Houl You g Mjut", "STANIANG", và không có chữ tiếng Việt có dấu.
  - **Bối cảnh "Việt Nam" lệch:** phố "Ho Chi Minh City" giống Ấn Độ hoặc Bangkok, có xe tuk-tuk, biển chữ Ấn hoặc Hoa. Xe buýt thường bị vẽ màu vàng như xe đưa đón học sinh.
  - **Lẫn phần xe của camera vào ảnh:** cần gạt nước, gương chiếu hậu, táp-lô, viền kính chắn gió. Các phần này làm detector nhận nhầm thành `car`.
  - **Người ở xa bị nhòe, không có mặt hoặc dính vào nhau:** khó đặt box riêng cho từng người (g2_04). Sương mù làm người bên lề gần như vô hình (g4_01).
  - **Khó lặp lại:** cùng một prompt nhưng mỗi model cho bố cục khác hẳn. Pollinations còn tự đổi model mà không báo.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:**
    - Ảnh chân thật hơn nhiều: ánh sáng, mưa và phản chiếu mặt đường thấy rõ (G2), sương mù dày (G4), điều mà lô CARLA không đạt.
    - Bối cảnh đông đúc và đa dạng: xe máy, nhiều người, nhiều loại xe (G5 có 26–31 vật mỗi ảnh, so với 1–2 vật nhìn thấy ở CARLA).
    - Người đi bộ đa dạng: trẻ em, người cầm ô, người lái xe máy. Không bị lặp nền.
    - Sinh nhanh và rẻ: SDXL-Turbo khoảng 2 giây mỗi ảnh trên T4.
  - **Kém:**
    - Không có nhãn sẵn: phải dùng detector rồi sửa tay. Không có mask, visibility hay depth chính xác như CARLA.
    - Không điều khiển được tham số: không đặt được khoảng cách xe buýt 10–12 m, góc, vị trí người hay mức mưa. Quan hệ không gian của kịch bản dễ sai.
    - Lỗi hình học nhỏ (bánh xe, chữ, tay chân) và lệch văn hóa như đã nêu.
    - Kết quả phụ thuộc model, khó tái lập.
  - **Kết luận:** dùng CARLA cho các ca cần nhãn chính xác và kiểm soát hình học (che khuất, khoảng cách), dùng ảnh AI để bổ sung độ đa dạng về thời tiết và bối cảnh Việt Nam, kèm bước duyệt nhãn bằng tay.
