***

title: ElevenLabs Documentation
headline: Documentation
subtitle: Explore our docs and guides to integrate ElevenLabs
hide-nav-links: true
--------------------

<div id="overview-wave">
  <ElevenLabsWaveform color="blue" />
</div>

<div id="overview-wave">
  <ElevenLabsWaveform color="gray" />
</div>

## How ElevenLabs works

ElevenLabs provides AI voice infrastructure: text-to-speech, speech-to-text, voice cloning, conversational agents, and generative audio. All capabilities are accessible through a REST API with official Python and TypeScript SDKs, and through a web application for no-code use.

**Voices** are the speech persona used in audio generation. Each voice has a unique ID — for example, `JBFqnCBsd6RMkjVDRZzb` — that you pass in every API request. ElevenLabs maintains a [library of 10,000+ voices](https://elevenlabs.io/app/voice-library). You can also clone a voice from an audio recording or generate one from a text description.

**Models** control the quality, latency, and language coverage of generated audio. [`eleven_v3`](/docs/overview/models) produces the most expressive output across 70+ languages. [`eleven_flash_v2_5`](/docs/overview/models) targets real-time use at \~75ms latency. Each capability — speech-to-text, music, sound effects — has its own dedicated model.

**Credits** are the unit of API consumption. Text-to-speech costs one credit per character of input text. Other operations are charged per second of audio processed. Credits reset monthly and unused credits roll over for up to two months. See [pricing](https://elevenlabs.io/pricing/api) for a full breakdown.

## Choose your path

<div id="agents-cards">
  <a href="/docs/eleven-creative/overview">
    <div>
      <img src="file:1382a29f-402f-442f-a17d-c5435599f652" alt="" />
    </div>

    <div>
      <h3>
        ElevenCreative
      </h3>

      <p>
        Learn how to use the ElevenCreative platform with step-by-step guides
      </p>
    </div>
  </a>

  <a href="/docs/eleven-agents/overview">
    <div>
      <img src="file:f3513704-fce9-4c7f-aeb0-666f54d7a9f3" alt="" />
    </div>

    <div>
      <h3>
        ElevenAgents
      </h3>

      <p>
        Learn how to build, launch, and scale agents with ElevenLabs
      </p>
    </div>
  </a>

  <a href="/docs/eleven-api/quickstart">
    <div>
      <img src="file:9613a96e-3369-4d15-9d3c-15b2a3820a06" alt="" />
    </div>

    <div>
      <h3>
        ElevenAPI
      </h3>

      <p>
        Learn how to integrate with the ElevenLabs API with examples and tutorials
      </p>
    </div>
  </a>
</div>

## Meet the models

<CardGroup cols={2} rows={2}>
  <Card title="Eleven v3" href="/docs/overview/models#eleven-v3">
    Our most emotionally rich, expressive speech synthesis model

    <div>
      <div>
        Dramatic delivery and performance
      </div>

      <div>
        70+ languages supported
      </div>

      <div>
        5,000 character limit
      </div>

      <div>
        Support for natural multi-speaker dialogue
      </div>
    </div>
  </Card>

  <Card title="Eleven Multilingual v2" href="/docs/overview/models#multilingual-v2">
    Lifelike, consistent quality speech synthesis model

    <div>
      <div>
        Natural-sounding output
      </div>

      <div>
        29 languages supported
      </div>

      <div>
        10,000 character limit
      </div>

      <div>
        Most stable on long-form generations
      </div>
    </div>
  </Card>

  <Card title="Eleven Flash v2.5" href="/docs/overview/models#flash-v25">
    Our fast, affordable speech synthesis model

    <div>
      <div>
        Ultra-low latency (~75ms†)
      </div>

      <div>
        32 languages supported
      </div>

      <div>
        40,000 character limit
      </div>

      <div>
        Faster model, 50% lower price per character
      </div>
    </div>
  </Card>
</CardGroup>

<CardGroup cols={2} rows={1}>
  <Card title="Scribe v2" href="/docs/overview/models#scribe-v2">
    State-of-the-art speech recognition model

    <div>
      <div>
        Accurate transcription in 90+ languages
      </div>

      <div>
        Keyterm prompting, up to 1000 terms
      </div>

      <div>
        Entity detection, up to 56
      </div>

      <div>
        Precise word-level timestamps
      </div>

      <div>
        Speaker diarization, up to 32 speakers
      </div>

      <div>
        Dynamic audio tagging
      </div>

      <div>
        Smart language detection
      </div>
    </div>
  </Card>

  <Card title="Scribe v2 Realtime" href="/docs/overview/models#scribe-v2-realtime">
    Real-time speech recognition model

    <div>
      <div>
        Accurate transcription in 90+ languages
      </div>

      <div>
        Real-time transcription
      </div>

      <div>
        Low latency (~150ms†)
      </div>

      <div>
        Precise word-level timestamps
      </div>
    </div>
  </Card>
</CardGroup>

<div>
  <div>
    <a href="/docs/overview/models">
      Explore all
    </a>
  </div>
</div>

<small>
  † Excluding application & network latency
</small>

## Browse by capability

<CardGroup cols={3}>
  <Card href="/docs/overview/capabilities/text-to-speech" icon="file:1d9f4cc6-a143-49a2-add2-6b71fe273e70">
    <div>
      <div>
        <div>
          Text to Speech
        </div>

        <p>
          Convert text into lifelike speech
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/speech-to-text" icon="file:e04ea9a9-81dc-40a4-ba32-4f30c89930d6">
    <div>
      <div>
        <div>
          Speech to Text
        </div>

        <p>
          Transcribe spoken audio into text
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/music" icon="file:33883e53-5673-49f6-8c56-b0496e3e1d16">
    <div>
      <div>
        <div>
          Music
        </div>

        <p>
          Generate music from text
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/text-to-dialogue" icon="file:053abce2-d95f-4412-8f11-4daaf6070e6f">
    <div>
      <div>
        <div>
          Text to Dialogue
        </div>

        <p>
          Create natural-sounding dialogue from text
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/image-video" icon="file:ad594ad6-827d-480d-919d-ea6721b819b8">
    <div>
      <div>
        <div>
          Image & Video
        </div>

        <p>
          Generate images and videos from text
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/voice-changer" icon="file:e0f0bf3b-5042-493e-be02-56694acff142">
    <div>
      <div>
        <div>
          Voice changer
        </div>

        <p>
          Modify and transform voices
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/voice-isolator" icon="file:02ded11e-571d-4252-a846-119fc82ba4c1">
    <div>
      <div>
        <div>
          Voice isolator
        </div>

        <p>
          Isolate voices from background noise
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/dubbing" icon="file:884237d6-44d3-42c9-a076-9fc5460c03e4">
    <div>
      <div>
        <div>
          Dubbing
        </div>

        <p>
          Dub audio and videos seamlessly
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/sound-effects" icon="file:baa8e576-5fc4-4b0f-ad0e-18651ebfe0cb">
    <div>
      <div>
        <div>
          Sound effects
        </div>

        <p>
          Create cinematic sound effects
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/voices" icon="file:e1e38bbb-8b75-4917-adc5-8eec5a7fd300">
    <div>
      <div>
        <div>
          Voices
        </div>

        <p>
          Clone and design custom voices
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/voice-remixing" icon="file:86e917e5-2d2a-44f5-b8fb-559ac21eb688">
    <div>
      <div>
        <div>
          Voice Remixing
        </div>

        <p>
          Transform and enhance existing voices
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/overview/capabilities/forced-alignment" icon="file:6b02ef23-805a-41ab-8ed7-42ffded043ed">
    <div>
      <div>
        <div>
          Forced Alignment
        </div>

        <p>
          Align text to audio
        </p>
      </div>
    </div>
  </Card>

  <Card href="/docs/eleven-agents/overview" icon="file:68b3c944-14e9-401c-8928-75e30e247777">
    <div>
      <div>
        <div>
          ElevenAgents
        </div>

        <p>
          Deploy intelligent voice agents
        </p>
      </div>
    </div>
  </Card>
</CardGroup>
