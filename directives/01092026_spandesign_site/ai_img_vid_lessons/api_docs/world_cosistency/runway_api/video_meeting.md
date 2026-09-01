# How to Invite a Runway Character to a Meeting

Invite a Runway Character to any Zoom, Google Meet, or Microsoft Teams meeting. The Character joins as a regular participant — it can see and hear other attendees and responds in real time with lip-synced video and natural audio.

The whole setup takes about 60 seconds.

**Helpful links:**

- [Runway Characters Meet Web App](https://runway-characters-meet-production.up.railway.app/)
- [Developer Portal](https://dev.runwayml.com)
- [Source Code](https://github.com/runwayml/runway-characters-meet)

### Step 1 — Get your API key

Go to [dev.runwayml.com](https://dev.runwayml.com) and sign up. Every new account includes 600 free credits — roughly 30 minutes of Character video.

Once you’re logged in:

1. Click the **Manage** tab in the top bar. ![Manage tab with New API key button](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/3.png)
2. Click **New API Key** in the top-right corner.
3. Copy the key. ![API key name input](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/4.png) ![API key copy dialog](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/5.png)

Back in the [Runway Characters Meet web app](https://runway-characters-meet-production.up.railway.app/), paste your API key. It’s saved in your browser and only used to communicate with the Runway API.

![API key copy paste](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/1.png) ### Step 2 — Add a meeting link

Open Zoom, Google Meet, or Microsoft Teams and start or join a call. Copy the meeting invite URL and paste it into the Runway Characters Meet web app.

Any standard meeting link works — the app supports all three platforms.

![Meeting URL](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/2.png) ### Step 3 — Pick a Character

Choose a Character from the preset dropdown. There are several to try — for example, the cat Character.

You can also use a custom Character:

1. Go to the [Developer Portal](https://dev.runwayml.com) and click **Characters**.
2. Create a Character by uploading an image, choosing a voice, and writing a personality prompt.
3. Copy the **Character ID**.
4. Back in the Runway Characters Meet web app, switch to **Custom** and paste the Character ID. ![custom avatar](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/5.png) Personality for meetings

Tailor the personality prompt to the meeting context. Here’s a sample system prompt you can use as a starting point:

### Step 4 — Send the Character

Click **Send Character to Meeting**. The session panel shows the connection progress:

1. Creating Runway session…
2. Waiting for Character to be ready…
3. Bot joining meeting…
4. **Character is live!**

This typically takes about 5 seconds.

![send meeting](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/3.png) ### Step 5 — Interact with the Character

Switch to your meeting window. The Character appears as a regular participant — it can:

- **See** the video feed and read on-screen names
- **Hear** everything said in the meeting
- **Respond** in real time with lip-synced video, natural speech, gestures, and expressions

![zoom meeting with cat character](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/4.jpg) From the Runway Characters Meet control panel you can **mute** the Character or **end the session** at any time. Ending the session removes the Character from the meeting.

### What it looks like

In the demo, the custom Character “Lydia” joins a Zoom meeting and introduces herself — sharing her background, mentioning previous work experience, and answering follow-up questions from other participants, all in real time.

The Character can also read participant names from the meeting UI and address people directly.

![zoom meeting with lydia character](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/6.jpg) ![google meeting](https://runway-static-assets.s3.us-east-1.amazonaws.com/calliope-demo/meet-tutorial/7.jpg) ### Supported platforms

| Platform | Status |
| --- | --- |
| Zoom | Supported |
| Google Meet | Supported |
| Microsoft Teams | Supported |

### Try it yourself

| Resource | Link |
| --- | --- |
| Runway Characters Meet web app | [runway-characters-meet-production.up.railway.app](https://runway-characters-meet-production.up.railway.app/) |
| API key signup | [dev.runwayml.com](https://dev.runwayml.com) |
| Custom Characters | [Create your own](/characters/create-your-own) |
| Source code | [github.com/runwayml/runway-characters-meet](https://github.com/runwayml/runway-characters-meet) |

If you’d like to build your own app to invite Characters to meetings, check out the README in the [runway-characters-meet](https://github.com/runwayml/runway-characters-meet) repository.

---

### Next steps

[Create your own Character](/characters/create-your-own) Upload an image, pick a voice, and write a personality to build a custom Character for your meetings. [Tool calling](/characters/tools/) [Camera and Screen Sharing](/characters/screens/)