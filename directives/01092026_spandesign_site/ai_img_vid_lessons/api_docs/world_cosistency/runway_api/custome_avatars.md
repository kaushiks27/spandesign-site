# Create Your Own Characters

In this tutorial, we will create our own character and do a video call with it in a React app.

We only need one image of the character, and we can start calling the character immediately, no training required.

**Helpful links:**

- [Runway developer account](https://dev.runwayml.com)
- [Runway avatar SDK template](https://github.com/runwayml/avatars-sdk-react/tree/main/examples/nextjs-simple)

### 1. Create a developer account

Create an account at [dev.runwayml.com](https://dev.runwayml.com).

![Dev portal login page](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/1.png)

Once you log in, you will see an “Characters” tab at the top bar.

### 2. Create your own character

Click on the “Create a Character” button.

![Characters tab with Create a Character button](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/2.png)

![Avatar creation form](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/10.png)

#### 2-1. Upload a character image

Here are some tips for choosing a good character image:

- Use high-quality, front-facing photos with good lighting
- Ensure the face is clearly visible and centered
- Avoid images with multiple people or obstructions
- Recommended: 16:9 aspect ratio

![Upload character image](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/11.png)

#### 2-2. Choose a voice

You can click the “play” button to hear each voice option, then select the one you like. There are also options to customize the voice.

#### 2-3. Input instructions

Input “Instructions” for your character. For example: “Your name is xxx, you are a customer service support for a company called xxx. You help users with their questions.”

![Instructions input](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/12.png)

#### 2-4. Input a starting script (optional)

If you’d like to tell your character to say something at the beginning of every conversation, input a “Starting script”. For example: “Hello, my name is xxx, how can I help you?”

Per-call overrides

The instructions and starting script you set here become the defaults for every session. You can override them per call to inject user-specific context — for example, the caller’s name or account details. See [Per-call overrides](/characters/concepts#per-call-overrides) for details.

#### 2-5. Upload knowledge (optional)

If you have longer text files that your character should know about, feel free to upload a `.txt` file there. For example, a `.txt` file of the product information that your character should know about.

#### 2-6. Create the character

Click on “Create Character”.

You will see a character page like this — copy the “Avatar ID”. It is a UUID that has 32 hex digits (e.g., `8be4df61-93ca-11d2-aa0d-00e098032b8c`).

![Character page showing Avatar ID](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/13.png)

### 3. Use the custom character in your React app

If you haven’t already, check out the [previous Quickstart tutorial](/characters/quickstart) or [React app template](https://github.com/runwayml/avatars-sdk-react/tree/main/examples/nextjs-simple) and follow the instructions in the README to run the app.

Once you get the app running, update the code in two places:

**1.** Go to `my-avatar-app/app/page.tsx` and update `MY_AVATAR`’s `id` to the ID of the avatar you just created. Optionally, you can also update the `name` or `imageUrl`.

**2.** Go to `my-avatar-app/app/api/avatar/connect/route.ts` and update the avatar type to `"custom"`.

Now if you run the app again, you should see your own character on the page and you can start a conversation with it.

![Custom character in the app](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/14.png)

![Active video call with custom character](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/15.png)

---

That’s it! There are so many applications for custom characters — we’re excited for you to create your own. Please reach out to us if you have any questions via [Runway support](https://help.runwayml.com/hc/en-us/requests/new).

### Next steps

[Add Knowledge to Your Character](/characters/documents) Upload documents to give your character domain-specific expertise. [Quickstart](/characters/quickstart/) [Core Concepts](/characters/concepts/)