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
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hayden V2</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{
  background: linear-gradient(180deg, #0a0a2e 0%, #1a0a4a 40%, #4b1a8a 100%);
  color:#FFD700;
  font-family:sans-serif;
  height:100vh;
  display:flex;flex-direction:column;
}
.header{
  background: linear-gradient(90deg, #2a0a5e, #1a0a4a);
  padding:15px;
  display:flex;align-items:center;gap:12px;
  border-bottom:2px solid #FFD700;
  box-shadow:0 4px 20px rgba(0,0,0,0.5);
}
.avatar{
  width:45px;height:45px;border-radius:50%;
  background: linear-gradient(135deg, #a855f7, #1e3a8a);
  display:flex;align-items:center;justify-content:center;
  font-size:24px;border:2px solid #FFD700;
}
.header h3{color:#FFD700;font-size:18px}
.header p{color:#c4b5fd;font-size:12px}
.dot{color:#22ff88}
#chat{flex:1;overflow-y:auto;padding:15px;display:flex;flex-direction:column;gap:10px}
.msg{
  max-width:80%;padding:12px 14px;border-radius:18px;
  background: rgba(255,255,255,0.12);
  border:1px solid rgba(255,215,0,0.3);
  color:#FFE97A;line-height:1.5;font-size:15px;
  backdrop-filter:blur(10px);
}
.me{
  align-self:flex-end;
  background: linear-gradient(135deg, #7b2ff7, #1e3a8a);
  color:#FFD700;
  border:1px solid #FFD700;
  text-align:left;
}
.hayden{color:#FFD700;font-weight:bold}
.input-area{
  display:flex;gap:8px;padding:12px;
  background: rgba(10,10,46,0.9);
  border-top:2px solid #FFD700;
}
input{
  flex:1;padding:13px 16px;border-radius:25px;border:2px solid #a855f7;
  background:#0f0f2e;color:#FFD700;outline:none;font-size:15px;
}
input::placeholder{color:#a78bfa}
button{
  width:50px;height:50px;border-radius:50%;
  background: linear-gradient(135deg, #FFD700, #ffaa00);
  color:#1a0a4a;border:none;font-size:20px;font-weight:bold;
}
</style>
</head>
<body>
<div class="header">
  <div class="avatar">🤖</div>
  <div>
    <h3>Hayden V2 ✨</h3>
    <p><span class="dot">●</span> Online - Purple Edition</p>
  </div>
</div>
<div id="chat">
  <div class="msg"><span class="hayden">Hayden:</span> Yo Adam! Aku dah upgrade, purple + emas ni. Lawa tak? 🔥</div>
</div>
<div class="input-area">
  <input id="inp" placeholder="Cakap dengan Hayden...">
  <button onclick="hantar()">➤</button>
</div>
<script>
async function hantar(){
  let teks = document.getElementById('inp').value;
  if(!teks) return;
  document.getElementById('chat').innerHTML += '<div class="msg me">'+teks+'</div>';
  document.getElementById('inp').value='';
  let res = await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:teks})});
  let data = await res.json();
  document.getElementById('chat').innerHTML += '<div class="msg"><span class="hayden">Hayden:</span> '+data.reply+'</div>';
  document.getElementById('chat').scrollTop = document.getElementById('chat').scrollHeight;
}
document.getElementById('inp').addEventListener('keypress', function(e){ if(e.key==='Enter') hantar(); });
</script>
</body>
</html>
"""
