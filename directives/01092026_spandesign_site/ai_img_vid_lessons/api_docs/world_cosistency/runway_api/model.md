# Available AI Models

The API exposes the following models. See [pricing](/guides/pricing) for per-model costs. [Create an account](https://dev.runwayml.com/) to use the Runway API.

## Generate Video

| Model Name | Input | Output | Learn More |
| --- | --- | --- | --- |
| `gen4.5` | Text or Image | Video | [Guide](https://runwayml.com/research/introducing-runway-gen-4.5) [Reference](/api#tag/Start-generating/paths/~1v1~1image_to_video/post) |
| `gen4_turbo` | Image | Video | [Guide](https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4) [Reference](/api#tag/Start-generating/paths/~1v1~1image_to_video/post) |
| `gen4_aleph` | Video + Text/Image | Video | [Guide](https://help.runwayml.com/hc/en-us/articles/43277392678803-Aleph-Prompting-Guide) [Reference](/api#tag/Start-generating/paths/~1v1~1video_to_video/post) |
| `act_two` | Image or Video | Video | [Reference](/api/#tag/Start-generating/paths/~1v1~1character_performance/post) |
| `veo3` | Text or Image | Video | [Reference](/api/#tag/Start-generating/paths/~1v1~1image_to_video/post) |
| `veo3.1` | Text or Image | Video | [Reference](/api/#tag/Start-generating/paths/~1v1~1image_to_video/post) |
| `veo3.1_fast` | Text or Image | Video | [Reference](/api/#tag/Start-generating/paths/~1v1~1image_to_video/post) |

## Generate Images

| Model Name | Input | Output | Learn More |
| --- | --- | --- | --- |
| `gen4_image` | Text/Image (References) | Image | [Guide](https://help.runwayml.com/hc/en-us/articles/40042718905875-Gen-4-Image-References-Guide) [Reference](/api#tag/Start-generating/paths/~1v1~1text_to_image/post) |
| `gen4_image_turbo` | Text+Image (References) | Image | [Guide](https://help.runwayml.com/hc/en-us/articles/40042718905875-Gen-4-Image-References-Guide) [Reference](/api#tag/Start-generating/paths/~1v1~1text_to_image/post) |
| `gemini_2.5_flash` | Text/Image (References) | Image | [Reference](/api#tag/Start-generating/paths/~1v1~1text_to_image/post) |

## Generate Audio

| Model Name | Input | Output | Learn More |
| --- | --- | --- | --- |
| `eleven_multilingual_v2` | Text | Audio | [Reference](/api#tag/Start-generating/paths/~1v1~1text_to_speech/post) |
| `eleven_text_to_sound_v2` | Text | Audio | [Reference](/api#tag/Start-generating/paths/~1v1~1sound_effect/post) |
| `eleven_voice_isolation` | Audio | Audio | [Reference](/api#tag/Start-generating/paths/~1v1~1voice_isolation/post) |
| `eleven_voice_dubbing` | Audio | Audio | [Reference](/api#tag/Start-generating/paths/~1v1~1voice_dubbing/post) |
| `eleven_multilingual_sts_v2` | Audio | Audio | [Reference](/api#tag/Start-generating/paths/~1v1~1speech_to_speech/post) |

## Real-time

| Model Name | Input | Output | Learn More |
| --- | --- | --- | --- |
| `gwm1_avatars` | Text (conversation) | Video + Audio | [Guide](/characters) [Reference](/api#tag/Characters) |

[Using the API](/guides/using-the-api/) [Pricing](/guides/pricing/)