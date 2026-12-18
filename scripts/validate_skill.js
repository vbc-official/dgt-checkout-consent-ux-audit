#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "082",
  "slug": "dgt-checkout-consent-ux-audit",
  "title": "Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12",
  "description": "Kiểm tra toàn diện giao diện trang thanh toán (Checkout UX) trên website/app TMĐT nhằm đảm bảo tuân thủ cơ chế giao kết hợp đồng trực tuyến, bước rà soát đơn hàng và checkbox đồng ý Điều kiện giao dịch chung không tích sẵn.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Ảnh chụp hoặc URL trang Checkout",
      "detail": "Toàn bộ các bước từ Giỏ hàng -> Nhập địa chỉ -> Chọn thanh toán -> Rà soát đơn -> Xác nhận đặt hàng."
    },
    {
      "field": "Cấu trúc giá & phí hiển thị",
      "detail": "Cách hiển thị giá gốc, giảm giá, thuế VAT, phí vận chuyển, phụ phí đóng gói hoặc bảo hiểm đơn hàng."
    },
    {
      "field": "Các checkbox hiện có",
      "detail": "Nội dung văn bản cạnh checkbox, trạng thái mặc định (checked hay unchecked) và liên kết mở popup chính sách."
    },
    {
      "field": "Email/Màn hình xác nhận đơn",
      "detail": "Nội dung thông báo gửi cho khách ngay sau khi bấm nút Đặt hàng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra bước rà soát và chỉnh sửa đơn hàng trước khi chốt",
      "actions": [
        "Xác minh người mua được xem lại toàn bộ thông tin: tên hàng, số lượng, đơn giá, tổng tiền thanh toán, địa chỉ nhận, phương thức giao và trả tiền.",
        "Kiểm tra sự tồn tại của nút Quay lại / Chỉnh sửa thông tin trước bước xác nhận cuối cùng."
      ]
    },
    {
      "stepTitle": "Kiểm chuẩn checkbox đồng ý Điều kiện giao dịch chung",
      "actions": [
        "Đảm bảo có checkbox rõ ràng với nội dung: Tôi đã đọc và đồng ý với Điều kiện giao dịch chung và Chính sách bảo mật.",
        "Kiểm tra trạng thái mặc định PHẢI để trống (unchecked), người dùng phải chủ động tích mới kích hoạt nút Đặt hàng."
      ]
    },
    {
      "stepTitle": "Rà soát loại bỏ Dark Patterns và phí ẩn",
      "actions": [
        "Loại bỏ mọi checkbox tích sẵn cho dịch vụ cộng thêm (bảo hiểm hàng hóa, gói quà, đăng ký nhận bản tin quảng cáo).",
        "Đảm bảo tổng số tiền cuối cùng (bao gồm VAT và phí ship) hiển thị rõ ràng trước khi khách bấm Đặt hàng."
      ]
    },
    {
      "stepTitle": "Kiểm tra cơ chế gửi xác nhận giao kết hợp đồng",
      "actions": [
        "Xác minh hệ thống tự động hiển thị trang Đặt hàng thành công kèm mã đơn hàng và gửi email/SMS xác nhận có thể lưu trữ được.",
        "Đảm bảo khách hàng có nút Hủy đơn hàng hoặc hướng dẫn hủy đơn ngay trên trang chi tiết đơn hàng."
      ]
    },
    {
      "stepTitle": "Lập báo cáo lỗi UX và đề xuất sửa code giao diện",
      "actions": [
        "Ghi nhận các điểm không đạt kèm ảnh chụp minh họa và câu chữ chuẩn pháp lý cần thay thế.",
        "Kiểm thử lại trên cả phiên bản Desktop, Mobile Web và App sau khi đội kỹ thuật cập nhật."
      ]
    }
  ],
  "rules": [
    "Quy tắc 0-1 cho Checkbox: Trạng thái mặc định luôn = 0 (Unchecked); Nút Đặt hàng chỉ hoạt động khi Checkbox = 1 (User Checked).",
    "Quy tắc minh bạch giá: Tổng tiền hiển thị ở bước cuối = Giá hàng hóa + Thuế + Phí vận chuyển + Phí dịch vụ (không phát sinh phụ phí sau khi bấm Đặt hàng).",
    "Quy tắc tách bạch đồng ý: Đồng ý Điều kiện giao dịch chung (bắt buộc để mua hàng) phải tách rời với đồng ý nhận tin quảng cáo/tiếp thị (tùy chọn)."
  ],
  "pitfalls": [
    "Để dòng chữ mờ: Bằng việc bấm Đặt hàng, bạn mặc nhiên đồng ý... mà không có checkbox chủ động tích chọn.",
    "Checkbox bị tích sẵn (pre-checked) hoặc gộp chung đồng ý mua hàng với đồng ý nhận email marketing.",
    "Phí vận chuyển hoặc phụ phí cổng thanh toán chỉ hiện ra sau khi khách đã bấm xác nhận đặt hàng."
  ],
  "checklist": [
    "Bảng kiểm chuẩn Checkout UX (Pass/Fail) theo tiêu chí Bộ Công Thương và Luật Bảo vệ NTD 2023.",
    "Bộ câu chữ chuẩn cho Checkbox đồng ý điều khoản và màn hình rà soát đơn hàng.",
    "Danh sách lỗi Dark Patterns cần loại bỏ trên Desktop và Mobile App.",
    "Bằng chứng ảnh chụp luồng Checkout đã sửa đạt chuẩn phục vụ nộp hồ sơ online.gov.vn."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
