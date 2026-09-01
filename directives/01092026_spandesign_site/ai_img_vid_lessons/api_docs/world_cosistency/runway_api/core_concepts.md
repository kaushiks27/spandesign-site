# Core Concepts

## Avatars and Sessions

Understanding the distinction between Avatars and Sessions is fundamental to building with the Characters API.

**Avatars** are persistent personas with a defined appearance, voice, and personality. Define your Avatar with a single reference image—any visual style works, from photorealistic humans to animated mascots to stylized brand characters. Configure voice, personality, knowledge base, and conversational actions.

**Sessions** are live WebRTC connections for real-time conversation. Each Session connects a user to an Avatar for a single interaction. Sessions have a maximum duration of 5 minutes.

## Session lifecycle

Sessions progress through a defined set of states:

| Status | Description |
| --- | --- |
| `NOT_READY` | Session is being provisioned. Poll until ready. |
| `READY` | Session is ready to connect. The `sessionKey` is available. |
| `RUNNING` | WebRTC connection is active. The conversation is in progress. |
| `COMPLETED` | Session ended normally after the conversation finished. |
| `FAILED` | Session encountered an error. Check the `failure` field for details. |
| `CANCELLED` | Session was explicitly cancelled before completion. |

One-time consume

Session credentials can only be retrieved once. If the WebRTC connection fails after credentials are consumed, you must create a new Session.

## Creating a Character

### Developer Portal

The [Developer Portal](https://dev.runwayml.com/) provides a visual interface for managing Characters:

1. Go to the **Characters** tab
2. Click **Create a Character**
3. Define your Character with a single reference image
4. Configure voice, personality, knowledge base, and conversational actions
5. Preview and test before deploying

The portal also lets you preview available voices and access session recordings.

Portal = API

Everything you see in the Developer Portal can be done via the API. The portal is built on the same public API available to you.

### API

Create and manage Avatars programmatically for automated workflows or dynamic Avatar generation:

See the [API reference](/api) for the complete list of Avatar management endpoints.

## Per-call overrides

The `personality` and `startScript` you set on an Avatar are **defaults**. When creating a Session, you can override either field to tailor the conversation for a specific caller — without modifying the Avatar itself.

If you omit these fields, the Avatar’s values are used as before. This is fully backward-compatible with existing integrations.

This is useful when you want to pass dynamic, user-specific context into each call. For example, a single support agent Avatar can greet every caller by name and adapt to their account details:

| Field | Type | Description |
| --- | --- | --- |
| `personality` | string (optional) | Overrides the Avatar’s system prompt for this session. Max 2000 characters. |
| `startScript` | string (optional) | Overrides the Avatar’s opening message for this session. Max 2000 characters. |

Provisioning time

Sessions created with `personality` or `startScript` overrides may take slightly longer to reach the `READY` state compared to sessions that use the Avatar’s defaults. Account for this in your polling logic.

## Reference image guidelines

Generate expressive Avatars from a single image with zero fine-tuning required. For best results:

- **Any visual style works**: photorealistic humans, animated mascots, stylized brand characters
- Use high-quality images with good lighting
- Ensure the face is clearly visible and centered
- Avoid images with multiple people or obstructions
- Recommended aspect ratio: 1088×704

## Voice configuration

Configure your Avatar’s voice using voice presets. Avatars support full conversational expressiveness including natural speech patterns and lip-syncing. Here are some examples:

| Preset ID | Name | Style |
| --- | --- | --- |
| `clara` | Clara | Soft, approachable |
| `victoria` | Victoria | Firm, professional |
| `vincent` | Vincent | Knowledgeable, authoritative |

Preview all available voices in the [Developer Portal](https://dev.runwayml.com/). You can also [design a custom voice from a text prompt or clone one from an audio sample](/characters/custom-voice).

## Conversation transcripts and recordings

After a conversation ends, you can review the **transcript** in the [Developer Portal](https://dev.runwayml.com/) by opening your Character and browsing past conversations.

If you created the call with `POST /v1/realtime_sessions`, the returned session ID is also the conversation ID you use with the conversations API later. In other words, the `sessionId` from session creation becomes the `conversationId` for transcript and recording retrieval.

To retrieve or export transcripts programmatically, call the conversations endpoints on the public API (response shapes and SDK examples are in the [API reference](/api)):

Use the list endpoint to browse past sessions for a character. Use the conversation detail endpoint to fetch the full `transcript` and, when available, a `recordingUrl` for downloading the conversation recording.

The `recordingUrl` is temporary. If it has expired, fetch the conversation again to get a fresh download URL.

[Custom Avatars](/characters/create-your-own/) [Building Your Integration](/characters/integration/)