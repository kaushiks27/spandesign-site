# Custom voices

The Voices API lets you create custom voices for your Characters. Design an entirely new voice from a text prompt, or clone a voice from an audio sample. Once created, assign the voice to any Avatar.

## Voice design

Create a voice by describing the characteristics you want. The prompt should include details like tone, accent, pacing, and personality.

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | string | A name for the voice (max 100 characters). |
| `from.type` | `"text"` | Indicates voice design from a text prompt. |
| `from.prompt` | string | A description of the desired voice characteristics. Must be at least 20 characters. |
| `from.model` | string | The voice design model. Use `eleven_ttv_v3` (latest) or `eleven_multilingual_ttv_v2`. |

## Voice cloning

Clone a voice from an audio sample. Provide a clear recording with minimal background noise and varied tone for best results.

The audio sample must be between 10 seconds and 5 minutes long, and at most 10 MB. You can pass a public HTTPS URL, a `runway://` upload URI, or a `data:audio/...` data URI.

## Voice status

Voice creation is asynchronous. After calling `create`, poll the voice until its status is `READY`.

| Status | Description |
| --- | --- |
| `PROCESSING` | Voice is being generated. Poll until ready. |
| `READY` | Voice is ready. A `previewUrl` is available. |
| `FAILED` | Generation failed. Check `failureReason`. |

## Assigning a custom voice to an Avatar

Once the voice is ready, assign it to an Avatar by setting the voice type to `custom` and providing the voice ID.

You can also create a new Avatar with a custom voice directly:

## Listing voices

Retrieve all custom voices for your organization.

You can also manage custom voices through the [Developer Portal](https://dev.runwayml.com/). See the [API reference](/api) for all available endpoints.

[Knowledge Base](/characters/documents/) [Tool calling](/characters/tools/)