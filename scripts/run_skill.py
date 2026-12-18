#!/usr/bin/env python3
"""Python runner and input validator for dgt-checkout-consent-ux-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
