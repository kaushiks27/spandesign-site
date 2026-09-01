# Knowledge base

The Documents API lets you give Avatars access to domain-specific knowledge. Upload content that your Avatar can reference during conversations to provide accurate, contextual responses.

Token limit

Each Avatar supports up to 50,000 tokens of knowledge. We plan to increase this limit in the future.

## Why use a knowledge base

A knowledge base helps your Avatar stay on topic and provide accurate information. Common use cases:

- **Customer support**: FAQs, product information, company policies
- **Quizzes and games**: Question banks, correct answers, scoring rules
- **Education**: Course material, reference content, learning objectives
- **Brand experiences**: Brand guidelines, messaging, product details

## Supported content

| Format | Description |
| --- | --- |
| Plain text | Unformatted text content |
| Markdown | Structured content with headings and formatting |

More formats are planned for future releases.

## Adding knowledge to an Avatar

The flow is: create a Document, then link it to your Avatar.

### 1. Create a Document

### 2. Update a Document

You can update a Document’s name, content, or both using the `update` method.

Both fields are optional — provide only the fields you want to change.

### 3. Link the Document to your Avatar

Update your Avatar to attach the Document. This replaces any existing Document attachments.

### 4. Start a Session

The Avatar now has access to the knowledge during conversations. Start a Session as usual:

You can also manage Documents through the [Developer Portal](https://dev.runwayml.com/). See the [API reference](/api) for all available endpoints.

[Embedded Widget](/characters/widget/) [Custom Voices](/characters/custom-voice/)