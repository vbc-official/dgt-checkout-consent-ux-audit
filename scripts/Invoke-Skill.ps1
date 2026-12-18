<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-checkout-consent-ux-audit.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-checkout-consent-ux-audit'
)

$ErrorActionPreference = 'Stop'
$SkillId = '082'
$SkillSlug = 'dgt-checkout-consent-ux-audit'
$RepoUrl = 'https://github.com/vbc-official/dgt-checkout-consent-ux-audit.git'

$RequiredInputs = @(
    @{ Field = 'Ảnh chụp hoặc URL trang Checkout'; Detail = 'Toàn bộ các bước từ Giỏ hàng -> Nhập địa chỉ -> Chọn thanh toán -> Rà soát đơn -> Xác nhận đặt hàng.' },
    @{ Field = 'Cấu trúc giá & phí hiển thị'; Detail = 'Cách hiển thị giá gốc, giảm giá, thuế VAT, phí vận chuyển, phụ phí đóng gói hoặc bảo hiểm đơn hàng.' },
    @{ Field = 'Các checkbox hiện có'; Detail = 'Nội dung văn bản cạnh checkbox, trạng thái mặc định (checked hay unchecked) và liên kết mở popup chính sách.' },
    @{ Field = 'Email/Màn hình xác nhận đơn'; Detail = 'Nội dung thông báo gửi cho khách ngay sau khi bấm nút Đặt hàng.' }
)
$Checklist = @(
    'Bảng kiểm chuẩn Checkout UX (Pass/Fail) theo tiêu chí Bộ Công Thương và Luật Bảo vệ NTD 2023.',
    'Bộ câu chữ chuẩn cho Checkbox đồng ý điều khoản và màn hình rà soát đơn hàng.',
    'Danh sách lỗi Dark Patterns cần loại bỏ trên Desktop và Mobile App.',
    'Bằng chứng ảnh chụp luồng Checkout đã sửa đạt chuẩn phục vụ nộp hồ sơ online.gov.vn.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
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
