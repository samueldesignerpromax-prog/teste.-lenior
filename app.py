from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

# 🔧 Substitua pelos dados corretos da API Lenior
LENIOR_API_URL = "https://lenior-api-1-hvvj.onrender.com/chat"  # <-- ajuste o endpoint
LENIOR_API_KEY = "SUA_CHAVE_AQUI"  # se precisar de autenticação
LENIOR_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {LENIOR_API_KEY}"  # se usar Bearer token
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        if not user_message:
            return jsonify({"error": "Mensagem vazia"}), 400

        # 🔧 Ajuste o payload conforme a documentação da API Lenior
        payload = {
            "prompt": user_message,
            # "model": "lenior-v1",
            # "temperature": 0.7,
            # "max_tokens": 500
        }

        # Faz a requisição para a API Lenior
        response = requests.post(
            LENIOR_API_URL,
            headers=LENIOR_HEADERS,
            json=payload,
            timeout=30
        )

        if response.status_code == 200:
            # 🔧 Ajuste o parsing da resposta conforme o formato devolvido
            result = response.json()
            # Exemplo: se a resposta vier em result["response"] ou result["text"]
            ai_message = result.get("response") or result.get("text") or result.get("message") or "Resposta não encontrada."
            return jsonify({"response": ai_message})
        else:
            return jsonify({"error": f"Erro na API Lenior: {response.status_code}"}), 500

    except requests.exceptions.Timeout:
        return jsonify({"error": "Tempo limite excedido"}), 504
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
