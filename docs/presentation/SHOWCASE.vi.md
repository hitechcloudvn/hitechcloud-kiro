<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Kiro và Amazon Q"></p>

# Showcase: HiTechCloud cho Kiro và Amazon Q

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Power cho Kiro để agent đọc tài khoản HiTechCloud, mặc định quyền đọc.

Tải về: [PowerPoint](hitechcloud-kiro-vi.pptx) · [PDF](hitechcloud-kiro-vi.pdf)

## Vì sao dùng power

| Trước đây | Với dự án này |
| --- | --- |
| Phiên nào cũng nạp mọi công cụ | Từ khoá chỉ bật power khi có liên quan |
| Kiro xin những quyền mà máy chủ không cấp | oauthScopes đã đặt sẵn các quyền đọc |
| Agent rà soát có thể lỡ tay thay đổi | Agent rà soát chỉ có công cụ đọc |

## Có sẵn những gì

<img src="images/features-vi.png" alt="Power hitechcloud; Agent rà soát; Cấu hình MCP; Cấu hình Amazon Q">

## Hoạt động trong Kiro thế nào

<img src="images/flow-vi.png" alt="Cài power → Đăng nhập → Nêu việc cần làm → Xem và duyệt">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| power/ | plugin.json, mcp.json, dev.kiro/ và skills/ |
| kiro-cli/agents/ | Agent rà soát chỉ đọc |
| kiro-cli/*.json | Mẫu MCP dùng OAuth hoặc token |
| amazon-q/ | mcp.json cho plugin IDE Amazon Q Developer |
| scripts/install.sh | Cài power và chép agent |

## Bắt đầu

1. Nhập power/ từ GitHub, hoặc chạy install.sh
2. Xác thực hitechcloud bằng HiTechCloud ID
3. Nhờ agent rà soát xem tổng quan tài khoản
4. Chỉ thêm quyền quản lý khi công việc cần

```bash
git clone https://github.com/hitechcloudvn/hitechcloud-kiro
sh hitechcloud-kiro/scripts/install.sh

# read-only account reviewer
kiro-cli chat --agent hitechcloud-reviewer

# only the MCP server
kiro-cli mcp add --name hitechcloud \
  --url https://mcp.hitechcloud.vn/mcp
```

## Điều cần biết

- **Mặc định quyền đọc.** Tự thêm services:manage, dns:manage hoặc billing:pay khi cần
- **Amazon Q sắp dừng.** AWS ngừng hỗ trợ plugin IDE ngày 30/04/2027; nên chuyển sang Kiro
- **Tệp agent kiểm theo trường.** kiro-cli agent validate cần phiên đăng nhập nên CI không chạy lệnh này

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-kiro-vi.pdf)
