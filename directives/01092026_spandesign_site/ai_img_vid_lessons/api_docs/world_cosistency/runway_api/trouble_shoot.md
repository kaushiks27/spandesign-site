# Troubleshooting

## Debugging tips

### Enable verbose logging

Add error handlers to capture detailed information:

### Check Session state

Use the `useAvatarSession` hook to monitor connection state:

### Test with minimal setup

Isolate issues by testing with the simplest possible configuration:

If the example works but your integration doesn’t, compare the implementations to find differences.

### Webcam, screen share, and permissions

Webcam and screen capture need a [secure context](https://developer.mozilla.org/en-US/docs/Web/Security/Secure_Contexts) (HTTPS or `localhost`). On plain HTTP (except `localhost`), the browser may not offer camera or display capture at all.

For component options and examples, see the [Webcam & Screen Sharing](https://github.com/runwayml/avatars-sdk-react/blob/main/README.md#webcam--screen-sharing) section of the React SDK README and the [integration guide](/characters/integration#webcam-and-screen-sharing).

## Getting help

| Resource | Description |
| --- | --- |
| [Developer Portal](https://dev.runwayml.com/) | Manage Avatars, view logs, access dashboard |
| [SDK Repository](https://github.com/runwayml/avatar-sdk-react) | Report bugs, view examples, check releases |
| Account Support | Contact your Runway account manager for support |

When reporting issues, include:

- Browser and version
- SDK version (`npm list @runwayml/avatars-react`)
- Error messages from browser console
- Session ID (if available)
- Steps to reproduce

[Camera and Screen Sharing](/characters/screens/) [React SDK ↗](https://github.com/runwayml/avatars-sdk-react)