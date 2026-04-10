# Organizational Memory & Reasoning Engine

A comprehensive multi-agent AI system that passively collects information from company tools (emails, chats, documents, meetings), understands and stores the reasoning behind decisions — not just what was decided — and lets anyone ask plain English questions with answers that show exactly where the information came from.

## Features

- 🤖 **Multi-Agent Architecture** - Intelligent agents that work across different data sources
- 📚 **Passive Information Collection** - Automatically index data from Slack, Gmail, and other tools
- 🧠 **Reasoning Storage** - Store the "why" behind decisions, not just the "what"
- ❓ **Natural Language Queries** - Ask questions in plain English
- 🔗 **Source Attribution** - Every answer shows exactly where information came from
- 🗂️ **Knowledge Graph** - Understand relationships and dependencies using Neo4j
- 📊 **Vector Search** - Semantic search using ChromaDB embeddings

## Tech Stack

### Frontend
- React 18 with TypeScript
- Vite for bundling
- Tailwind CSS for styling
- Lucide React icons
- Zustand for state management

### Backend
- Python 3.8+
- FastAPI framework
- LangChain for AI orchestration
- Neo4j for knowledge graph
- ChromaDB for vector embeddings
- OpenAI for LLM

### Integrations
- **Slack** - Monitor messages and conversations
- **Gmail** - Index emails and correspondence
- **LangChain** - Advanced reasoning and chain-of-thought
- **Neo4j** - Relationship storage and querying
- **ChromaDB** - Vector database for semantic search

## Quick Start

### Prerequisites
- Node.js 16+ for frontend
- Python 3.8+ for backend
- Docker (optional, for Neo4j)

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend will run at `http://localhost:3000`

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# Optional: Start Neo4j with Docker
docker run --rm -p 7687:7687 -e NEO4J_AUTH=neo4j/password neo4j:latest
```

Then run the server:
```bash
python -m uvicorn app.main:app --reload --port 8000
```

Backend API will be at `http://localhost:8000`
Swagger docs: `http://localhost:8000/docs`

## Project Structure

```
org-memory&reasoning-engine/
├── frontend/                 # React TypeScript frontend
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API services
│   │   ├── hooks/           # Custom hooks
│   │   └── store/           # Zustand stores
│   ├── package.json
│   └── vite.config.ts
├── backend/                  # Python FastAPI backend
│   ├── app/
│   │   ├── routers/         # API route handlers
│   │   ├── services/        # Business logic
│   │   ├── models/          # Data models
│   │   ├── integrations/    # External service integrations
│   │   ├── agents/          # AI agents
│   │   └── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
└── docs/                     # Documentation
```

## API Documentation

### Query Endpoint
```
POST /api/query
Content-Type: application/json

{
  "question": "Why did we choose AWS over GCP?"
}

Response:
{
  "question": "Why did we choose AWS over GCP?",
  "answer": "AWS was selected primarily for cost effectiveness and team expertise.",
  "sources": [
    {
      "document": "Email: team discussion",
      "relevance": 0.95,
      "snippet": "AWS was chosen due to...",
      "source_type": "email"
    }
  ],
  "reasoning": "We found 3 relevant sources...",
  "confidence": 0.92
}
```

### Get Memories
```
GET /api/memories?category=Infrastructure&limit=20

Response:
{
  "memories": [
    {
      "id": "123",
      "title": "Decision: Switch to Kubernetes",
      "content": "...",
      "source": "Slack #engineering",
      "date": "2024-03-15",
      "category": "Infrastructure",
      "tags": ["kubernetes", "deployment"]
    }
  ]
}
```

### Integration Status
```
GET /api/integrations/status

Response:
{
  "slack": {"connected": false, "configured": false},
  "gmail": {"connected": true, "configured": true},
  "neo4j": {"connected": true, "configured": true},
  "chromadb": {"connected": true, "configured": true}
}
```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# OpenAI Settings
OPENAI_API_KEY=your-key-here
OPENAI_MODEL=gpt-4

# Neo4j
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password

# Slack
SLACK_BOT_TOKEN=xoxb-...

# API
API_PORT=8000
DEBUG=False
```

## Development

### Frontend Development
```bash
cd frontend
npm run dev      # Start dev server
npm run build    # Build for production
npm run preview  # Preview production build
```

### Backend Development
```bash
cd backend
python -m uvicorn app.main:app --reload
```

## Integration Setup

### Slack Integration
1. Go to https://api.slack.com/apps
2. Create a new app
3. Add bot scopes: `channels:read`, `messages:read`
4. Get your Bot Token and set `SLACK_BOT_TOKEN`

### Gmail Integration
1. Go to https://console.cloud.google.com
2. Create OAuth 2.0 credentials (Desktop app)
3. Download credentials.json
4. Set `GMAIL_CREDENTIALS_FILE=credentials.json`

## Future Enhancements

- [ ] Real-time sync from multiple data sources
- [ ] Advanced reasoning with multi-step chains
- [ ] Custom agent templates
- [ ] Document parsing and OCR
- [ ] Meeting transcript analysis
- [ ] Automated decision documentation
- [ ] Team collaboration features
- [ ] Audit trails and versioning

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an GitHub issue or contact the development team.
