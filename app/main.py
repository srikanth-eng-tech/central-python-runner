from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>Central Python Runner</title>
        </head>
        <body>
            <h1>Central Python Runner</h1>
            <button onclick="runCode()">Run Python Code</button>
            <pre id="output"></pre>

            <script>
                async function runCode() {
                    document.getElementById("output").innerText = "Running...";
                    const res = await fetch("/run");
                    const data = await res.json();
                    document.getElementById("output").innerText = data.result;
                }
            </script>
        </body>
    </html>
    """


@app.get("/run")
def run_python():
    # CENTRAL PYTHON EXECUTION
    return {"result": "Hello! Python ran successfully on the server."}
