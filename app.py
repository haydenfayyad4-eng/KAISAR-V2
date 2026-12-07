# HAYDEN V2 - WEBSITE
from flask import Flask, request, jsonify, render_template_string
from pengetahuan import otak_awal
from pekerja import Hayden
app = Flask(__name__)
hayden = Hayden(otak_awal)

HTML = """
<html><head><title>Hayden V2</title><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="font-family:sans-serif;max-width:600px;margin:auto;padding:15px;">
<h2>Hayden V2</h2>
<div id="chat" style="border:1px solid #ccc;height:350px;overflow:auto;padding:10px;border-radius:10px;"></div><br>
<input id="msg" style="width:75%;padding:12px;" placeholder="Cakap dengan Hayden V2...">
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
def home(): return render_template_string(HTML)
@app.route("/chat", methods=["POST"])
def chat():
    msg=request.json.get("msg","")
    return jsonify({"reply": hayden.jawab(msg)})
if __name__=="__main__": app.run(debug=True)
