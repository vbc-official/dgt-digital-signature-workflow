#!/usr/bin/env python3
"""Python runner and input validator for dgt-digital-signature-workflow."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "096",
  "slug": "dgt-digital-signature-workflow",
  "title": "Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý",
  "description": "Hướng dẫn thiết lập quy trình ký số bằng USB Token, HSM hoặc Remote Signing trên văn bản PDF (chuẩn PAdES), cấu hình hiển thị chữ ký và đóng dấu thời gian đúng quy định văn thư lưu trữ điện tử.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại chứng thư số sử dụng",
      "detail": "USB Token cá nhân/tổ chức, HSM server hoặc Remote Signing từ nhà cung cấp CA công cộng được cấp phép."
    },
    {
      "field": "Loại văn bản cần ký",
      "detail": "Công văn hành chính gửi cơ quan nhà nước, hợp đồng kinh tế hai bên hay hồ sơ nộp Dịch vụ công."
    },
    {
      "field": "Mẫu hình ảnh chữ ký & con dấu",
      "detail": "Ảnh chữ ký tay nền trong suốt (PNG) của người có thẩm quyền và ảnh con dấu đỏ tổ chức (nếu áp dụng mẫu văn thư)."
    },
    {
      "field": "Phần mềm ký số",
      "detail": "Công cụ ký (VD: VNPT-CA, Viettel-CA, BKAV, MISA, Adobe Acrobat hoặc module ký số tích hợp web)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa file PDF trước khi ký số",
      "actions": [
        "Xuất văn bản sang chuẩn PDF/A hoặc PDF thông thường không đặt mật khẩu khóa chỉnh sửa (nếu đặt password khóa sẽ không ký số được).",
        "Kiểm tra lề, vị trí trống tại mục Người đại diện ký để đặt khung hiển thị chữ ký số không che mất nội dung văn bản."
      ]
    },
    {
      "stepTitle": "Cấu hình khung hiển thị chữ ký số theo chuẩn NĐ 30/2020/NĐ-CP",
      "actions": [
        "Đối với văn bản hành chính/công văn: Ký số người có thẩm quyền (hiển thị chữ ký tay) tại vị trí ký và ký số của tổ chức (hiển thị hình ảnh con dấu đỏ, tên tổ chức, thời gian ký) trùm lên 1/3 chữ ký về phía bên trái.",
        "Đối với hợp đồng kinh tế: Đảm bảo hiển thị rõ tên đơn vị/người ký, ngày giờ ký chính xác theo định dạng chuẩn."
      ]
    },
    {
      "stepTitle": "Thực hiện ký số đa bên tuần tự đúng kỹ thuật",
      "actions": [
        "Bên A thực hiện ký số với chế độ cho phép bên khác ký tiếp (không chọn Lock document after signing khi còn bên B chưa ký).",
        "Bên B mở file đã có chữ ký của Bên A và ký bổ sung vào trường chữ ký thứ 2; tuyệt đối không in ra scan lại hoặc dùng công cụ ghép/nén PDF làm vỡ chữ ký cũ."
      ]
    },
    {
      "stepTitle": "Tích hợp Dấu thời gian (Timestamp) và LTV",
      "actions": [
        "Cấu hình URL máy chủ Timestamp (TSA) của nhà cung cấp CA trong phần mềm ký số.",
        "Bật nhúng thông tin kiểm tra thu hồi chứng thư số (CRL/OCSP) vào file PDF để đảm bảo hiệu lực xác minh lâu dài."
      ]
    },
    {
      "stepTitle": "Kiểm tra xác thực chữ ký số sau khi ký",
      "actions": [
        "Mở file PDF thành phẩm bằng phần mềm đọc PDF chuẩn hoặc công cụ kiểm tra chữ ký số của Trung tâm Chứng thực điện tử quốc gia (NEAC).",
        "Xác nhận trạng thái Valid (dấu tích xanh), không có cảnh báo Document has been altered since signature was applied."
      ]
    }
  ],
  "rules": [
    "Quy tắc bất khả xâm phạm: Sau khi đã ký số, MỌI thao tác chỉnh sửa nội dung, nén file PDF, đổi kích thước trang hay xóa trang đều làm chữ ký số bị vô hiệu hóa ngay lập tức.",
    "Quy tắc vị trí dấu tổ chức (NĐ 30/2020): Hình ảnh dấu của cơ quan/tổ chức đặt trùm lên khoảng 1/3 hình ảnh chữ ký của người có thẩm quyền về phía bên trái.",
    "Quy tắc ký nhiều bên: Bên ký trước KHÔNG được khóa tài liệu (Lock document) để giữ quyền thêm chữ ký hợp lệ cho bên ký sau."
  ],
  "pitfalls": [
    "Bên A ký số xong, Bên B lại mở file bằng trình duyệt rồi bấm Print to PDF để in lại, làm mất hoàn toàn chữ ký số mật mã của Bên A.",
    "Cắm USB Token ký nhưng máy tính sai múi giờ hoặc chưa cài chứng thư số gốc (Root CA) của Bộ TT&TT nên hiển thị dấu chấm hỏi vàng.",
    "Gửi file hợp đồng đã ký số nhưng lại nén/giảm dung lượng PDF bằng công cụ online miễn phí làm hỏng cấu trúc chữ ký."
  ],
  "checklist": [
    "Tài liệu hướng dẫn cấu hình phần mềm ký số (Adobe/Plugin) chuẩn vị trí và hiển thị theo NĐ 30/2020/NĐ-CP.",
    "Quy trình ký số đa bên (Bên A -> Bên B) không làm hỏng chữ ký cũ.",
    "Hướng dẫn cấu hình Timestamp (TSA) và kiểm tra tính hợp lệ trên công cụ NEAC / Adobe Reader.",
    "Checklist xử lý các lỗi thường gặp khi nộp hồ sơ PDF ký số lên Cổng Dịch vụ công."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
