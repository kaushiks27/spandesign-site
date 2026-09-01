# Building your integration

This guide walks through building a complete Avatar integration using Next.js App Router. The same patterns apply to other React frameworks.

Keep your API key secure

Your `RUNWAYML_API_SECRET` must never be exposed to the client. Always create Sessions server-side. If your key is compromised, rotate it immediately in the [Developer Portal](https://dev.runwayml.com/settings/api-keys).

## Architecture overview

Avatar Sessions require a server component to keep your API key secure. The client never sees your Runway API secret.

## Installation

Install both the server SDK and React components:

## Server setup

Create an API route that handles Session creation. This endpoint receives an Avatar ID from the client, creates a Session with Runway, polls until it’s ready, consumes the credentials, and returns them to the client.

The client can also pass optional `personality` and `startScript` fields to [override the Avatar’s defaults](/characters/concepts#per-call-overrides) for this session — useful for injecting user-specific context like the caller’s name.

Save the session ID

The `sessionId` returned from `client.realtimeSessions.create()` is also the `conversationId` for that call. Persist it with your own call record if you want to later fetch `transcript` or `recordingUrl` from `GET /v1/avatars/{id}/conversations/{conversationId}`.

Set your API key as an environment variable:

## Client integration

### Simple: AvatarCall

The simplest way to add an Avatar is with the `AvatarCall` component. It handles WebRTC connection and renders a default UI.

To use a custom Avatar created in the Developer Portal, replace `"customer-service"` with your Avatar ID.

### Webcam and screen sharing

During a call, the Avatar can use **your webcam** and/or **your screen** as visual context—for example walkthroughs, slides, or showing something in frame. Enable that with [`@runwayml/avatars-react`](https://github.com/runwayml/avatars-sdk-react/blob/main/README.md); webcam and screen share are part of the **same realtime Session** as audio (the usual WebRTC call).

Custom voice

Custom Avatars that use a **custom voice** do not support webcam or screen sharing.

Minimal example with the default control bar and screen sharing enabled:

### Fully custom: hooks

For complete control over the UI, use `AvatarSession` with hooks. This example shows how to build a custom interface with `useAvatarSession` for Session state and `useLocalMedia` for mic and webcam controls:

For more components, hooks, and examples—including the full **Webcam & Screen Sharing** section—see the [React SDK README](https://github.com/runwayml/avatars-sdk-react/blob/main/README.md). For **client events** (UI tool calls) and **backend RPC** (server-side tools with return values), see [Tool calling](/characters/tools).

## Browser support

The Avatars SDK uses WebRTC for real-time communication:

| Browser | Minimum Version |
| --- | --- |
| Chrome | 74+ |
| Firefox | 78+ |
| Safari | 14.1+ |
| Edge | 79+ |

Users must grant microphone permissions when prompted. Webcam access is required if the user’s video is enabled.

[Core Concepts](/characters/concepts/) [Embedded Widget](/characters/widget/)