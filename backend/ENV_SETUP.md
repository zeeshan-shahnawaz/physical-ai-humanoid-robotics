# Environment Variables Setup

Create a `.env` file in the `backend` directory with the following content:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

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

## How to Get Each Value

### OPENAI_API_KEY
1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (starts with `sk-`)

### DATABASE_URL
1. Go to https://neon.tech
2. Create a project
3. Copy the connection string from the dashboard
4. Format: `postgresql://user:password@host.neon.tech/dbname?sslmode=require`

### QDRANT_URL and QDRANT_API_KEY
1. Go to https://cloud.qdrant.io
2. Sign up and create a cluster
3. Get the cluster URL and API key from the dashboard

### CORS_ORIGINS
Add your frontend URLs separated by commas:
- Local: `http://localhost:3000`
- Production: `https://zeeshan-shahnawaz.github.io`

## Security Note

⚠️ **Never commit the `.env` file to Git!** It's already in `.gitignore`.

