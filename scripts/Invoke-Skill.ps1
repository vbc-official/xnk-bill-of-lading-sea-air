<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-bill-of-lading-sea-air.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-bill-of-lading-sea-air'
)

$ErrorActionPreference = 'Stop'
$SkillId = '256'
$SkillSlug = 'xnk-bill-of-lading-sea-air'
$RepoUrl = 'https://github.com/vbc-official/xnk-bill-of-lading-sea-air.git'

$RequiredInputs = @(
    @{ Field = 'Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)'; Detail = 'Toàn bộ mặt trước của vận đơn.' },
    @{ Field = 'Invoice & Packing List chuẩn'; Detail = 'Để đối chiếu số kiện, trọng lượng, thể tích, mô tả hàng hóa.' },
    @{ Field = 'Phương thức thanh toán đang dùng'; Detail = 'T/T trả trước, T/T trả sau, D/P, D/A hay L/C để chọn loại B/L phù hợp.' },
    @{ Field = 'Yêu cầu từ hợp đồng/L/C (nếu có)'; Detail = 'Cách ghi Shipper, Consignee, Notify Party, Freight Prepaid/Collect.' }
)
$Checklist = @(
    'Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa).',
    'Khuyến nghị hình thức phát hành vận đơn an toàn theo phương thức thanh toán.',
    'Checklist đối chiếu khớp số liệu B/L với Packing List và Manifest.',
    'Hướng dẫn thủ tục ký hậu vận đơn (Endorsement) nếu là To Order B/L.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
