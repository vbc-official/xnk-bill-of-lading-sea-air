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
  "id": "256",
  "slug": "xnk-bill-of-lading-sea-air",
  "title": "Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)",
  "description": "Rà soát nội dung Vận đơn đường biển (Master B/L, House B/L, Surrendered B/L, Seaway Bill) và Vận đơn hàng không (MAWB, HAWB) để đảm bảo đúng pháp lý sở hữu hàng hóa, nhận hàng nhanh và hợp lệ thanh toán.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)",
      "detail": "Toàn bộ mặt trước của vận đơn."
    },
    {
      "field": "Invoice & Packing List chuẩn",
      "detail": "Để đối chiếu số kiện, trọng lượng, thể tích, mô tả hàng hóa."
    },
    {
      "field": "Phương thức thanh toán đang dùng",
      "detail": "T/T trả trước, T/T trả sau, D/P, D/A hay L/C để chọn loại B/L phù hợp."
    },
    {
      "field": "Yêu cầu từ hợp đồng/L/C (nếu có)",
      "detail": "Cách ghi Shipper, Consignee, Notify Party, Freight Prepaid/Collect."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra các bên liên quan (Shipper, Consignee, Notify Party)",
      "actions": [
        "Xác định loại vận đơn: Vận đơn đích danh (Straight B/L ghi tên người nhận cụ thể) hay Vận đơn theo lệnh (To Order B/L dùng cho L/C hoặc D/P).",
        "Đảm bảo tên, địa chỉ, mã số thuế (nếu nước nhập yêu cầu) của Consignee và Notify Party chính xác tuyệt đối."
      ]
    },
    {
      "stepTitle": "Đối chiếu thông tin cảng, tàu, container và hàng hóa",
      "actions": [
        "Kiểm tra Tên tàu/Số chuyến (Vessel/Voyage), Cảng xếp (POL), Cảng dỡ (POD), Số Container/Số Seal (đối với FCL).",
        "Đối chiếu Số kiện, Gross Weight, CBM với Packing List và Invoice."
      ]
    },
    {
      "stepTitle": "Kiểm tra tình trạng bốc hàng và ghi chú sạch (Clean On-Board)",
      "actions": [
        "Đảm bảo vận đơn có ghi chú 'Clean' hoặc không có ghi chú xấu về bao bì/hàng hóa hư hỏng.",
        "Kiểm tra ngày 'Shipped on board' (ngày hàng thực tế lên tàu) khớp tiến độ hợp đồng và L/C."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều khoản cước phí và loại phát hành vận đơn",
      "actions": [
        "Xác nhận mục Freight ghi 'Freight Prepaid' (nếu bán CIF/CFR/CPT/CIP/DDP) hoặc 'Freight Collect' (nếu bán FOB/EXW/FCA).",
        "Chọn đúng hình thức phát hành: Original B/L (3 bản gốc, dùng giữ quyền sở hữu khi chưa thu đủ tiền), Surrendered B/L (đã thu tiền, lấy hàng nhanh không cần gửi B/L gốc), hoặc Seaway Bill."
      ]
    },
    {
      "stepTitle": "Xác nhận phát hành hoặc yêu cầu sửa đổi kịp thời",
      "actions": [
        "Gửi xác nhận Draft B/L trước giờ cắt máng (SI Cut-off) để tránh phí chỉnh sửa Manifest (thường 40-100 USD/lần).",
        "Lưu giữ bản scan B/L chính thức và theo dõi lộ trình tàu (Tracking) để kịp thời gửi chứng từ cho bên mua."
      ]
    }
  ],
  "rules": [
    "Master B/L do Hãng tàu phát hành (nhận hàng trực tiếp tại hãng tàu); House B/L do Forwarder phát hành (lấy D/O tại Forwarder, dễ phát sinh thêm phí local).",
    "AWB KHÔNG phải là chứng từ sở hữu hàng hóa (Non-negotiable); hàng đến sân bay người nhận có tên trên AWB có thể nhận hàng ngay mà không cần xuất trình AWB gốc.",
    "Với D/P hoặc L/C, Shipper tuyệt đối không phát hành Surrendered B/L hay Seaway Bill trước khi ngân hàng xác nhận thanh toán/chấp nhận."
  ],
  "pitfalls": [
    "Chủ quan không kiểm tra Draft B/L trước giờ Cut-off, đến khi tàu chạy mới phát hiện sai tên Consignee hoặc sai số Seal phải tốn phí sửa Manifest và chậm thông quan.",
    "Xuất hàng thanh toán T/T trả sau nhưng lại đồng ý phát hành Seaway Bill hoặc ghi đích danh người mua trên AWB mà không có bảo đảm, dẫn đến mất hàng mất tiền.",
    "Khai báo nhầm số lượng container/kiện hoặc quên kiểm tra điều khoản 'Shipper's Load, Count and Seal' khi tự đóng hàng."
  ],
  "checklist": [
    "Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa).",
    "Khuyến nghị hình thức phát hành vận đơn an toàn theo phương thức thanh toán.",
    "Checklist đối chiếu khớp số liệu B/L với Packing List và Manifest.",
    "Hướng dẫn thủ tục ký hậu vận đơn (Endorsement) nếu là To Order B/L."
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
