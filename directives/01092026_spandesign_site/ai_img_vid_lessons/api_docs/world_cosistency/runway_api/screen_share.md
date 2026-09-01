# Screen Sharing and Camera Feed

Runway Characters can take a live **webcam** or **screen share** from your app. The Character sees that feed over the Session, understands what is visible, and responds in real time through the Runway API — useful for demos, tutoring, games, and design feedback.

The overview below shows how Runway Characters work in real time, including seeing the user’s webcam and shared screen.

If you build with the React SDK (`@runwayml/avatars-react`), webcam and screen sharing are built into `AvatarCall`, `ControlBar`, and related components. For the full list of props, hooks (such as `useLocalMedia`), and edge cases, see [**Webcam & screen sharing** in the React SDK README](https://github.com/runwayml/avatars-sdk-react#webcam--screen-sharing).

### Webcam and screen sharing

Sharing video opens up visual workflows: identify objects on a desk, run trivia with physical cards ([example](https://x.com/technofantasyy/status/2031124673552097412)), get guidance while you play ([example](https://x.com/iamneubert/status/2031160102452081046)), walk through slides, or ask for reactions to a layout in your design tool.

Compatibility

Webcam and screen sharing work for **preset** Characters and **custom** Characters that use a **preset voice**. Custom Characters with a **custom voice** do not support webcam or screen sharing.

### Webcam

The webcam is on by default when you use the default UI. The `video` prop controls whether the camera starts when the Session connects; `<UserVideo>` renders the local preview.

To join without sending camera video, set `video={false}`:

### Screen sharing

Pass `showScreenShare` to `ControlBar` so users can start sharing from the built-in controls, and add `<ScreenShareVideo>` to show the shared content in your layout.

While sharing, the default `ControlBar` shows a banner with a quick **Stop** action.

#### Start sharing before the Session connects

If you want the browser’s screen-share permission prompt **before** the call connects, capture a `MediaStream` first and pass it as `initialScreenStream`:

For programmatic toggles (camera, mic, screen share) inside a Session, use the `useLocalMedia` hook — documented in the [same README section](https://github.com/runwayml/avatars-sdk-react#webcam--screen-sharing).

---

### Next steps

[Building your integration](/characters/integration) Session creation, server routes, and wiring AvatarCall in a real app. [React SDK on GitHub](https://github.com/runwayml/avatars-sdk-react) Examples, hooks reference, and changelog for @runwayml/avatars-react. [Video Meeting](/characters/video-meeting/) [Troubleshooting](/characters/troubleshooting/)