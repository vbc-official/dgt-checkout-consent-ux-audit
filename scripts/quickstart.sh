#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="082"
SKILL_SLUG="dgt-checkout-consent-ux-audit"
REPO_URL="https://github.com/vbc-official/dgt-checkout-consent-ux-audit.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Ảnh chụp hoặc URL trang Checkout" "Toàn bộ các bước từ Giỏ hàng -> Nhập địa chỉ -> Chọn thanh toán -> Rà soát đơn -> Xác nhận đặt hàng."
  printf '  - %s: %s\n' "Cấu trúc giá & phí hiển thị" "Cách hiển thị giá gốc, giảm giá, thuế VAT, phí vận chuyển, phụ phí đóng gói hoặc bảo hiểm đơn hàng."
  printf '  - %s: %s\n' "Các checkbox hiện có" "Nội dung văn bản cạnh checkbox, trạng thái mặc định (checked hay unchecked) và liên kết mở popup chính sách."
  printf '  - %s: %s\n' "Email/Màn hình xác nhận đơn" "Nội dung thông báo gửi cho khách ngay sau khi bấm nút Đặt hàng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng kiểm chuẩn Checkout UX (Pass/Fail) theo tiêu chí Bộ Công Thương và Luật Bảo vệ NTD 2023."
  printf '%s\n' "2. [ ] Bộ câu chữ chuẩn cho Checkbox đồng ý điều khoản và màn hình rà soát đơn hàng."
  printf '%s\n' "3. [ ] Danh sách lỗi Dark Patterns cần loại bỏ trên Desktop và Mobile App."
  printf '%s\n' "4. [ ] Bằng chứng ảnh chụp luồng Checkout đã sửa đạt chuẩn phục vụ nộp hồ sơ online.gov.vn."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
