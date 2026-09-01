# Quickstart

In this tutorial, we will build a React web app that video calls a Runway character — in under 5 minutes.

**Helpful links:**

- [Runway developer account](https://dev.runwayml.com)
- [Runway avatar SDK template](https://github.com/runwayml/avatars-sdk-react/tree/main/examples/nextjs-simple)

### 1. Create a developer account

Create an account at [dev.runwayml.com](https://dev.runwayml.com).

![Dev portal login page](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/1.png)

Once you log in, you will see an “Characters” tab at the top bar, and there are a few preset characters. We are going to video call the character called “Tooth”.

![Characters tab showing Mina character](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/2.png)

### 2. Create a new API key

Go to the **Manage** tab in the top bar, then click the **New API key** button in the top-right corner.

![Manage tab with New API key button](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/3.png)

Give your key a name and copy it to a safe location. Once you close the pop-up, the key value is not available again. You can always create a new key if needed.

![API key name input](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/4.png)

![API key copy dialog](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/5.png)

### 3. Add credits

Click on **Billing** in the left sidebar under the **Manage** tab, and add some credits to the account.

![Billing page](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/6.png)

![Adding credits](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/7.png)

### 4. Download the React app template

In your terminal, run this command to copy the [template](https://github.com/runwayml/avatars-sdk-react/tree/main/examples/nextjs-simple) into your local directory:

### 5. Install packages

Make sure you are using **Node.js 18+**, then install dependencies:

### 6. Set your API key

Copy the `.env.example` file as `.env`, and paste your API key:

### 7. Run the app

The server starts at [http://localhost:3000](http://localhost:3000/). Click on the Mina character to start a conversation.

![Character selection screen](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/8.png)

![Active video call](https://runway-static-assets.s3.us-east-1.amazonaws.com/devportal/avatars/quickstart/9.png)

### Troubleshooting

- **API key errors:** - Make sure you copy the entire API key correctly. The key begins with `key_` followed by 128 hex characters.
- Make sure the key is currently active. Deactivated keys will be rejected.
- **No credits:** Make sure the developer account has credits before starting a call.

---

### Next steps

[Create Your Own Characters](/characters/create-your-own) Create your own character from a single image — no training required. [Overview](/characters/) [Custom Avatars](/characters/create-your-own/)