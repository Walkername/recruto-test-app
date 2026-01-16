from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os

app = FastAPI(title="Recruto Test Service", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
async def read_root(name: str = "", message: str = ""):
    safe_name = name.replace("<", "&lt;").replace(">", "&gt;")
    safe_message = message.replace("<", "&lt;").replace(">", "&gt;")
    
    return f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Recruto Test Service</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }}
            .container {{
                background: rgba(255, 255, 255, 0.95);
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                max-width: 800px;
                width: 100%;
                text-align: center;
            }}
            h1 {{
                color: #333;
                font-size: 2.8rem;
                margin-bottom: 30px;
                line-height: 1.3;
            }}
            .highlight {{
                color: #6a11cb;
                background: linear-gradient(90deg, #6a11cb, #2575fc);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                font-weight: 800;
            }}
            h2 {{
                color: #333;
                margin-bottom: 15px;
                font-size: 1.5rem;
            }}
            code {{
                background: #2d3748;
                color: #e2e8f0;
                padding: 12px 20px;
                border-radius: 8px;
                display: block;
                margin: 10px 0;
                font-family: 'Courier New', monospace;
                font-size: 1rem;
                overflow-x: auto;
            }}
            .example {{
                margin: 20px 0;
                padding: 15px;
                background: #e8f4fd;
                border-radius: 8px;
                border: 2px dashed #2575fc;
            }}
            @media (max-width: 768px) {{
                h1 {{ font-size: 2rem; }}
                .container {{ padding: 25px; }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello <span class="highlight">{safe_name}</span>! <span class="highlight">{safe_message}</span></h1>
            
            <div class="example">
                <p><strong>Текущий запрос:</strong></p>
                <code>/?name={safe_name}&message={safe_message}</code>
            </div>
            
            <div style="margin-top: 30px; color: #666; font-size: 0.9rem;">
                <p>Сервис для тестового задания</p>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Recruto Test Service",
        "version": "1.0"
    }

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)