from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from app.agent import create_agent
import uvicorn

app = FastAPI(title="Temple AI Assistant")
agent = create_agent()

class Query(BaseModel):
    question: str

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Temple AI Assistant</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #4285f4;
                text-align: center;
            }
            textarea {
                width: 100%;
                padding: 15px;
                border: 2px solid #ddd;
                border-radius: 5px;
                font-size: 16px;
                margin: 10px 0;
                resize: vertical;
            }
            button {
                background-color: #4285f4;
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 5px;
                font-size: 16px;
                cursor: pointer;
                width: 100%;
            }
            button:hover {
                background-color: #357ae8;
            }
            #response {
                margin-top: 20px;
                padding: 15px;
                background-color: #f8f9fa;
                border-left: 4px solid #4285f4;
                border-radius: 5px;
                white-space: pre-wrap;
                display: none;
            }
            .loading {
                text-align: center;
                color: #666;
                display: none;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🕉️ Temple AI Assistant</h1>
            <textarea id="question" rows="4" placeholder="Ask me anything about temple management..."></textarea>
            <button onclick="askQuestion()">Ask Question</button>
            <div class="loading" id="loading">Processing your question...</div>
            <div id="response"></div>
        </div>
        
        <script>
            async function askQuestion() {
                const question = document.getElementById('question').value;
                const loading = document.getElementById('loading');
                const responseDiv = document.getElementById('response');
                
                if (!question.trim()) {
                    alert('Please enter a question');
                    return;
                }
                
                loading.style.display = 'block';
                responseDiv.style.display = 'none';
                
                try {
                    const response = await fetch('/ask', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ question: question })
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        responseDiv.textContent = data.answer;
                        responseDiv.style.display = 'block';
                    } else {
                        responseDiv.textContent = 'Error: ' + (data.detail || 'Unknown error');
                        responseDiv.style.display = 'block';
                    }
                } catch (error) {
                    responseDiv.textContent = 'Error: ' + error.message;
                    responseDiv.style.display = 'block';
                } finally {
                    loading.style.display = 'none';
                }
            }
            
            // Allow Enter key to submit
            document.getElementById('question').addEventListener('keypress', function(e) {
                if (e.key === 'Enter' && e.ctrlKey) {
                    askQuestion();
                }
            });
        </script>
    </body>
    </html>
    """

@app.post("/ask")
async def ask_question(query: Query):
    try:
        response = agent.run(query.question)
        return {"answer": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("🚀 Starting Temple AI Assistant on http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
