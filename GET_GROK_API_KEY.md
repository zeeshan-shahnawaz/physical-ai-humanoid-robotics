# How to Get Grok API Key

## Method 1: xAI Console (Recommended)

1. **Go to xAI Console**
   - Visit: https://console.x.ai
   - Or search "xAI console" in your browser

2. **Sign Up / Log In**
   - Create an account or log in with your existing account
   - You may need to verify your email

3. **Navigate to API Keys**
   - Look for "API Keys" or "Developer" section
   - Click on it

4. **Create API Key**
   - Click "Create New API Key" or similar button
   - Give it a name (e.g., "Textbook Chatbot")
   - Copy the key immediately (you won't see it again!)

5. **Save the Key**
   - The key will look something like: `xai-...` or `grok-...`
   - Save it securely

## Method 2: X (Twitter) Integration

1. **Have X Premium+**
   - You need an active X (Twitter) Premium+ subscription
   - Grok is part of X Premium+ features

2. **Access Grok**
   - Go to: https://x.ai
   - Log in with your X account
   - Access Grok features

3. **Get API Access**
   - Navigate to developer settings
   - Request API access
   - Get your API key

## Method 3: Waitlist / Early Access

If Grok API is not publicly available yet:

1. **Join Waitlist**
   - Visit: https://x.ai
   - Sign up for early access
   - Wait for approval

2. **Check Status**
   - Check your email regularly
   - xAI will notify you when access is granted

## Current Status (as of 2024)

- **xAI Console**: May be in beta/early access
- **X Integration**: Requires Premium+ subscription
- **Public API**: May have limited availability

## Alternative: Use OpenAI Instead

If you can't get Grok API access yet, you can use OpenAI:

1. Set `USE_GROK=false` in your `.env`
2. Use only `OPENAI_API_KEY`
3. The chatbot will work with OpenAI's GPT models

## What You'll Need

- **Grok API Key**: For chat/completions
- **OpenAI API Key**: For embeddings (still required)
- **Base URL**: `https://api.x.ai/v1` (already configured)

## Troubleshooting

### "API key not found"
- Make sure you copied the full key
- Check for extra spaces
- Verify the key is active in xAI console

### "Access denied"
- Verify your account has API access
- Check if you need to enable API access in settings
- Contact xAI support if needed

### "Rate limit exceeded"
- Check your API usage limits
- Wait a bit and try again
- Consider upgrading your plan

---

**Once you have your Grok API key, add it to your `.env` file!**

