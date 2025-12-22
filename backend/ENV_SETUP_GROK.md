# Environment Variables Setup for Grok

Create a `.env` file in the `backend` directory with the following content:

```env
# Grok/xAI Configuration (for chat)
GROK_API_KEY=your_grok_api_key_here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1

# OpenAI Configuration (for embeddings - required!)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Use Grok for chat
USE_GROK=true

# Neon Postgres Database
DATABASE_URL=postgresql://username:password@host.neon.tech/dbname?sslmode=require

# Qdrant Configuration
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your_qdrant_api_key_here
QDRANT_COLLECTION_NAME=physical_ai_textbook

# FastAPI Configuration
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io

# Environment
ENVIRONMENT=development
```

## How to Get Grok API Key

### Option 1: xAI Console (Official)
1. Go to: https://console.x.ai
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key

### Option 2: X (Twitter) Integration
1. You need an X (Twitter) account
2. Go to: https://x.ai
3. Sign up for Grok access
4. Get API access from the developer portal

**Note**: Grok API access may require:
- X Premium+ subscription
- Developer access approval
- Or access through xAI's console

## Important Notes

### Embeddings Still Need OpenAI
⚠️ **Important**: Grok doesn't currently support embeddings, so you still need:
- **Grok API Key**: For chat/completions
- **OpenAI API Key**: For embeddings (vector search)

The system will:
- Use **Grok** for answering questions (chat)
- Use **OpenAI** for generating embeddings (search)

### Alternative: Use OpenAI for Everything
If you want to use only OpenAI:
```env
USE_GROK=false
OPENAI_API_KEY=your_openai_key
```

Then it will use OpenAI for both chat and embeddings.

## Quick Setup

1. Get Grok API key from https://console.x.ai
2. Get OpenAI API key from https://platform.openai.com/api-keys
3. Copy the template above
4. Fill in your keys
5. Save as `.env` in the `backend` folder

---

**Ready to use Grok! 🚀**

