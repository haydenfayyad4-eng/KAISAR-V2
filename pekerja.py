import os, json, requests
from dotenv import load_dotenv
load_dotenv()

GEMINI_KEYS = [os.getenv("GEMINI_KEY_1"), os.getenv("GEMINI_KEY_2")]
GROQ_KEYS = [os.getenv("GROQ_KEY_1"), os.getenv("GROQ_KEY_2")]
CLOUDFLARE_KEY = os.getenv("CLOUDFLARE_KEY")
CLOUDFLARE_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")

class Hayden:
    def __init__(self, otak_awal):
        self.otak = otak_awal.copy()
        self.ilmu = {}
        if os.path.exists("memori.json"):
            self.otak.update(json.load(open("memori.json", encoding="utf-8")))
        if os.path.exists("ilmu.json"):
            self.ilmu.update(json.load(open("ilmu.json", encoding="utf-8")))

    def simpan(self):
        json.dump(self.otak, open("memori.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        json.dump(self.ilmu, open("ilmu.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    def belajar(self, soalan, jawapan):
        self.otak[soalan.lower()] = jawapan
        self.simpan()
        return "Ok dah belajar!"

    def faham_maksud(self, cakap):
        cakap = cakap.lower()
        if any(k in cakap for k in ["lapar", "nak makan", "perut bunyi"]): return "lapar"
        if any(k in cakap for k in ["penat", "letih", "ngantuk"]): return "penat"
        if any(k in cakap for k in ["sedih", "stress", "down"]): return "sedih"
        return None

    def belajar_sendiri(self, soalan, jawapan):
        try:
            ilmu = self.tanya_gemini(f"Dari ni - User: '{soalan}', AI: '{jawapan}'. Apa 1 ilmu pendek nak ingat? Kalau takde, jawab TIADA.", GEMINI_KEYS[0])
            if ilmu and "TIADA" not in ilmu.upper():
                self.ilmu[soalan[:30]] = ilmu.strip()
                self.simpan()
        except: pass

    def tanya_gemini(self, cakap, key):
        if not key: return None
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
            data = {"contents": [{"parts": [{"text": f"Kau Hayden AI, kawan Adam. Cakap style Malaysia, pendek. Adam: {cakap}"}]}]}
            r = requests.post(url, json=data, timeout=15)
            return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        except: return None

    def tanya_groq(self, cakap, key):
        if not key: return None
        try:
            r = requests.post("https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={"model": "llama-3.3-70b-versatile", "messages": [{"role": "user", "content": cakap}]}, timeout=15)
            return r.json()["choices"][0]["message"]["content"]
        except: return None

    def tanya_cloudflare(self, cakap):
        if not CLOUDFLARE_KEY or not CLOUDFLARE_ACCOUNT_ID: return None
        try:
            r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{CLOUDFLARE_ACCOUNT_ID}/ai/run/@cf/meta/llama-3.3-70b-instruct-fp8-fast",
                headers={"Authorization": f"Bearer {CLOUDFLARE_KEY}", "Content-Type": "application/json"},
                json={"messages": [{"role": "user", "content": cakap}]}, timeout=15)
            return r.json()["result"]["response"]
        except: return None

    def jawab(self, cakap):
        cakap = cakap.lower()
        if cakap in self.otak: return self.otak[cakap]
        maksud = self.faham_maksud(cakap)
        if maksud == "lapar": return "Pergi makan la Adam."
        if maksud == "penat": return "Rehat la dulu Adam."
        if maksud == "sedih": return "Kenapa Adam? Cerita la."
        for key in GEMINI_KEYS:
            j = self.tanya_gemini(cakap, key)
            if j: return j
        for key in GROQ_KEYS:
            j = self.tanya_groq(cakap, key)
            if j: return j
        j = self.tanya_cloudflare(cakap)
        if j: return j
        return "Aku tak faham, ajar aku. Taip: ajar <ayat>"
