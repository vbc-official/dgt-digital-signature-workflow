#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="096"
SKILL_SLUG="dgt-digital-signature-workflow"
REPO_URL="https://github.com/vbc-official/dgt-digital-signature-workflow.git"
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
  printf '  - %s: %s\n' "Loại chứng thư số sử dụng" "USB Token cá nhân/tổ chức, HSM server hoặc Remote Signing từ nhà cung cấp CA công cộng được cấp phép."
  printf '  - %s: %s\n' "Loại văn bản cần ký" "Công văn hành chính gửi cơ quan nhà nước, hợp đồng kinh tế hai bên hay hồ sơ nộp Dịch vụ công."
  printf '  - %s: %s\n' "Mẫu hình ảnh chữ ký & con dấu" "Ảnh chữ ký tay nền trong suốt (PNG) của người có thẩm quyền và ảnh con dấu đỏ tổ chức (nếu áp dụng mẫu văn thư)."
  printf '  - %s: %s\n' "Phần mềm ký số" "Công cụ ký (VD: VNPT-CA, Viettel-CA, BKAV, MISA, Adobe Acrobat hoặc module ký số tích hợp web)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu hướng dẫn cấu hình phần mềm ký số (Adobe/Plugin) chuẩn vị trí và hiển thị theo NĐ 30/2020/NĐ-CP."
  printf '%s\n' "2. [ ] Quy trình ký số đa bên (Bên A -> Bên B) không làm hỏng chữ ký cũ."
  printf '%s\n' "3. [ ] Hướng dẫn cấu hình Timestamp (TSA) và kiểm tra tính hợp lệ trên công cụ NEAC / Adobe Reader."
  printf '%s\n' "4. [ ] Checklist xử lý các lỗi thường gặp khi nộp hồ sơ PDF ký số lên Cổng Dịch vụ công."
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
