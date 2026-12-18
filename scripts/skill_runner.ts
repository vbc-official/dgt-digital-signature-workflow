import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
