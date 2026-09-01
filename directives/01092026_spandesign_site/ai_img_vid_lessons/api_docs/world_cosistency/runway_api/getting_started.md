# API Getting Started Guide

Before starting, you will need to create a [Runway Developer account](/guides/setup).

### Talking to the API

You can use the [Playground](https://dev.runwayml.com/playground) to test your code, or follow the examples below to get started.

In this example, we’ll use the `gen4.5` model to generate a video from an image using the text prompt “A timelapse on a sunny day with clouds flying by”. When building this into your app, you’ll want to replace the `promptImage` with a URL of an image and a `promptText` with your own text prompt.

First, you’ll want to install the Runway SDK. You can do this with npm:

In your code, you can now import the SDK and start making requests:

#### Uploading base64 encoded images as data URIs

You can also upload base64 encoded images (as a data URI) instead of pointing to an external URL. This can be useful if you’re working with a local image file and want to avoid an extra network round trip to upload the image.

To do this, simply pass the base64 encoded image string as a data URI in the `promptImage` field instead of a URL. For more information about file types and size limits, see the [Inputs](/assets/inputs) page.

#### Text-to-video (without an input image)

Gen-4.5 also supports generating videos from text alone, without requiring an input image. Simply omit the `promptImage` parameter to use text-to-video mode.

### Additional Resources

- **[Runway Skills Repository](https://github.com/runwayml/skills)** - tools, code examples, and agent skills for the Runway API

[Create your account](/guides/setup/) [Models](/guides/models/)