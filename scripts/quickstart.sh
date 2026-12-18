#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="256"
SKILL_SLUG="xnk-bill-of-lading-sea-air"
REPO_URL="https://github.com/vbc-official/xnk-bill-of-lading-sea-air.git"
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
  printf '  - %s: %s\n' "Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)" "Toàn bộ mặt trước của vận đơn."
  printf '  - %s: %s\n' "Invoice & Packing List chuẩn" "Để đối chiếu số kiện, trọng lượng, thể tích, mô tả hàng hóa."
  printf '  - %s: %s\n' "Phương thức thanh toán đang dùng" "T/T trả trước, T/T trả sau, D/P, D/A hay L/C để chọn loại B/L phù hợp."
  printf '  - %s: %s\n' "Yêu cầu từ hợp đồng/L/C (nếu có)" "Cách ghi Shipper, Consignee, Notify Party, Freight Prepaid/Collect."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa)."
  printf '%s\n' "2. [ ] Khuyến nghị hình thức phát hành vận đơn an toàn theo phương thức thanh toán."
  printf '%s\n' "3. [ ] Checklist đối chiếu khớp số liệu B/L với Packing List và Manifest."
  printf '%s\n' "4. [ ] Hướng dẫn thủ tục ký hậu vận đơn (Endorsement) nếu là To Order B/L."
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
