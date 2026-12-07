from flask import Flask, request, jsonify
app = Flask(__name__)

def jawab(cakap):
    c = cakap.lower()
    if "hai" in c or "hello" in c or "hi" in c:
        return "Hai Adam! Hayden V2 dah masuk!"
    if "kau siapa" in c:
        return "Aku Hayden V2, kawan Adam."
    if "bos siapa" in c:
        return "Bos aku Adam la"
    if "lapar" in c:
        return "Pergi makan la Adam, jangan tahan lapar."
    return "Aku faham sikit je lagi Adam, tapi aku tengah belajar!"

HTML = """
<html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Hayden V2</title></head>
<body style="font-family:sans-serif;max-width:600px;margin:auto;padding:15px;">
<h2>Hayden V2</h2>
<div id="chat" style="border:1px solid #ccc;height:350px;overflow:auto;padding:10px;"></div><br>
<input id="msg" style="width:75%;padding:12px;" placeholder="Cakap dengan Hayden...">
<button onclick="hantar()" style="padding:12px;">Hantar</button>
<script>
async function hantar(){
 let m=document.getElementById('msg').value; if(!m) return;
 document.getElementById('chat').innerHTML+='<p><b>Adam:</b> '+m+'</p>';
 let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({msg:m})});
 let d=await r.json();
 document.getElementById('chat').innerHTML+='<p><b>Hayden:</b> '+d.reply+'</p>';
 document.getElementById('msg').value='';
}
</script></body></html>
"""

@app.route("/")
def home():
    return HTML
@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("msg", "")
    return jsonify({"reply": jawab(msg)})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
