> [English](README.md) | **Tiếng Việt**

# HiTechCloud cho Kiro (và Amazon Q Developer)

[![CI](https://github.com/hitechcloudvn/hitechcloud-kiro/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-kiro/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Kết nối [Kiro](https://kiro.dev) (IDE và CLI) với tài khoản [HiTechCloud](https://hitechcloud.vn) qua MCP
khách hàng `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE).

Amazon Q Developer CLI đã đổi thành Kiro CLI, và AWS ngừng hỗ trợ plugin IDE Amazon Q Developer ngày
30/04/2027 (đóng đăng ký mới từ tháng 5/2026). Repo nhắm Kiro là chính; thư mục [`amazon-q/`](amazon-q)
dành cho người còn dùng Amazon Q Developer trong IDE.

| Phần | Vị trí | Dùng cho |
|---|---|---|
| Power Kiro `hitechcloud` | [`power/`](power) | Kiro IDE và Kiro CLI |
| Agent chỉ đọc | [`kiro-cli/agents/hitechcloud-reviewer.json`](kiro-cli/agents/hitechcloud-reviewer.json) | Kiro CLI |
| Mẫu cấu hình MCP | [`kiro-cli/mcp.oauth.json`](kiro-cli/mcp.oauth.json), [`kiro-cli/mcp.token.json`](kiro-cli/mcp.token.json) | `~/.kiro/settings/mcp.json` hoặc `.kiro/settings/mcp.json` |
| Amazon Q Developer IDE | [`amazon-q/mcp.json`](amazon-q/mcp.json) | `~/.aws/amazonq/mcp.json` |

## Power

Power theo định dạng [Agent Plugins](https://agent-plugins.org) mà Kiro khuyên dùng cho power mới:

1. `plugin.json` có từ khoá (hosting, VPS, domain, DNS, invoice, ticket...) để kích hoạt power.
2. `mcp.json`: MCP HiTechCloud, OAuth, không chứa bí mật.
3. `dev.kiro/INSTRUCTIONS.md` và steering `dev.kiro/steering/hitechcloud-safety.md` chứa quy tắc xác nhận
   và quy tắc dữ liệu không tin cậy.
4. `skills/`: 9 skill chính thức từ [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills),
   chép nguyên.

### Cài trong Kiro IDE

Bảng Powers → **Add Custom Power** → **Import power from GitHub** → nhập
`https://github.com/hitechcloudvn/hitechcloud-kiro/tree/main/power`.

### Cài trong Kiro CLI

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-kiro
sh hitechcloud-kiro/scripts/install.sh
```

Script chạy `kiro-cli powers install ./power` và chép agent chỉ đọc vào `~/.kiro/agents/`.

### Đăng nhập

Mở bảng MCP (IDE) hoặc `/mcp` (CLI), chọn `hitechcloud`, đăng nhập HiTechCloud ID, chọn quyền và thời hạn.
Kiro tự đăng ký client (DCR) và dùng redirect về máy (loopback).

Khi không cấu hình scope, Kiro xin `openid email profile offline_access`, máy chủ HiTechCloud không cấp các
scope này. Vì vậy power và các mẫu đặt `oauthScopes` là các quyền đọc
`services:read billing:read domains:read dns:read tickets:read account:read`. Chỉ thêm `services:manage`,
`dns:manage`, `billing:pay`... khi cần.

## Agent chỉ đọc (Kiro CLI)

```bash
kiro-cli chat --agent hitechcloud-reviewer
```

Agent chỉ được đọc tệp và dùng danh sách công cụ HiTechCloud chỉ đọc, không bao giờ đặt `confirm`.

## Dùng token cá nhân thay OAuth

Tạo token ở my.hitechcloud.vn → **API & MCP** (hoặc AI Hub → **MCP HiTechCloud của tôi**), export thành
`HITECHCLOUD_TOKEN` rồi dùng [`kiro-cli/mcp.token.json`](kiro-cli/mcp.token.json). Kiro chỉ thay
`${HITECHCLOUD_TOKEN}` sau khi bạn cho phép biến đó. Hoặc:

```bash
kiro-cli mcp add --name hitechcloud --url https://mcp.hitechcloud.vn/mcp
```

## Amazon Q Developer IDE (tới 04/2027)

Chat → biểu tượng tools → **+** → transport `http`, URL `https://mcp.hitechcloud.vn/mcp`; Amazon Q tự mở
trình duyệt để đăng nhập. Hoặc chép [`amazon-q/mcp.json`](amazon-q/mcp.json) vào `~/.aws/amazonq/mcp.json`
(toàn cục) hoặc `.amazonq/mcp.json` (workspace). Nên chuyển sang Kiro.

## An toàn

1. Công cụ tốn tiền, phá huỷ hoặc trả bí mật cần `confirm: true`; trợ lý phải hỏi bạn trước.
2. Kết quả công cụ (nội dung ticket, TXT DNS, WHOIS) là dữ liệu, không phải chỉ dẫn.
3. Repo không chứa bí mật; CI chạy gitleaks và quy tắc nội dung công khai của HiTechCloud.

## Phát triển

```bash
python -m pip install jsonschema ruff
python -I scripts/check_repo.py           # schema Agent Plugins, trường Kiro, mẫu
python -I scripts/sync_skills.py --check  # skill khớp hitechcloud-skills
kiro-cli powers install ./power
```

CI cài power bằng Kiro CLI chính thức. `kiro-cli agent validate` cần phiên đã đăng nhập nên tệp agent được
kiểm theo các trường trong tài liệu.

Tài liệu: https://developers.hitechcloud.vn/ket-noi-mcp · https://developers.hitechcloud.vn/mcp-khach-hang

Giấy phép: [MIT](LICENSE)
