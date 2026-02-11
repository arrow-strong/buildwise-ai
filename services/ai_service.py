import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def get_ai_analysis(area, floors, workers, materials, cost):
    prompt = f"""
You are a professional construction planning assistant.

Analyze the following construction project:

Built-up Area per Floor: {area} sq yards
Number of Floors: {floors}

Worker Breakdown:
{workers}

Material Estimation:
{materials}

Cost Breakdown:
{cost}

Provide:
1. Project feasibility analysis
2. Risk considerations
3. Timeline insights
4. Cost optimization suggestions
5. Professional recommendation summary
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        response.raise_for_status()
        return response.json().get("response", "No response from AI.")

    except requests.exceptions.RequestException as e:
        return f"AI service error: {str(e)}"
