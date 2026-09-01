# Embedded Widget

The embedded widget is the simplest way to put a Runway Character on your website. Drop a single script tag into your HTML and your visitors can start a video conversation — no backend, no React, no API key management on the client.

**Helpful links:**

- [Developer Portal](https://dev.runwayml.com)

## When to use the widget

| | Widget | [React SDK](/characters/integration) |
| --- | --- | --- |
| **Setup** | One script tag | Server route + React |
| **Server required** | No | Yes |
| **Customization** | Portal config | Full programmatic control |
| **Best for** | Marketing & support pages | Custom apps, integrations |

Use the widget when you want the lowest-effort integration. Use the [React SDK](/characters/integration) when you need full control over the UI and session lifecycle.

Public-facing

The widget runs entirely in the browser — there is no server-side API key involved. The **domain allowlist** is the primary security boundary. Only enable the widget for Characters you intend to be publicly accessible.

## Setup

### 1. Open your Character

Go to the [Developer Portal](https://dev.runwayml.com/) and click into the Character you want to embed.

![Character detail page in the Developer Portal](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/widget/1-character-detail.webp)

### 2. Configure the Embed tab

Navigate to the **Embed** tab. Add at least one allowed origin (e.g. `http://localhost:3000` for local development), then adjust limits and styling to suit your site. See [Configuration](#configuration) below for details on each setting.

![Embed tab showing the embed code snippet, allowed origins, and interface settings](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/widget/2-embed-tab-top.webp)

### 3. Preview and copy the embed code

Use the **Preview** to check your changes, then copy the script tag shown at the top of the page.

![Widget preview with the launcher visible in the bottom-right corner](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/widget/5-preview.webp)

### 4. Add the script tag to your site

Paste the snippet into your site’s HTML, before the closing `</body>` tag:

That’s it — reload the page and the widget launcher appears in the corner. Your visitors can click it to start a conversation with your Character.

## Configuration

All configuration is managed through the **Embed** tab in the Developer Portal.

### Allowed origins

The widget only loads on origins you explicitly allow. Add your production domain (and any staging/preview domains) in the **Allowed origins** section.

Requests from unlisted origins are rejected.

### Limits

| Setting | Description |
| --- | --- |
| **Max Duration** | Maximum session length in seconds (default: 120) |
| **Max Daily** | Maximum number of calls per day |

### Interface

Customize the widget’s look and feel to match your brand:

- **Icon** — use the default icon or upload a custom image
- **Label** — toggle a text label next to the icon (e.g. “Need help?”)
- **Colors** — set icon/label color, background color, CTA colors
- **CTA copy** — customize the call-to-action text (e.g. “Ask anything”)
- **Layout** — choose between compact and full expanded views, and whether the widget starts expanded
- **Video call** — choose between circle and full video call shapes
- **Placement** — position the widget (e.g. bottom right)

### Options

- **Share screen automatically** — when enabled, the visitor’s screen is shared with the Character automatically when a call starts

## Troubleshooting

- **Widget not loading:** Make sure the page’s origin is in the **Allowed origins** list. The origin must match exactly, including protocol and port.
- **Script tag placement:** The `<script>` tag should appear before the closing `</body>` tag so the page content loads first.
- **No credits:** Make sure the developer account has credits before visitors can start a call.

---

### Next steps

[Building your integration](/characters/integration) For full control over the UI and session lifecycle, build a custom integration with the React SDK. [Building Your Integration](/characters/integration/) [Knowledge Base](/characters/documents/)