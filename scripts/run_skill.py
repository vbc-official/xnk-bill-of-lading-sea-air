#!/usr/bin/env python3
"""Python runner and input validator for xnk-bill-of-lading-sea-air."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
