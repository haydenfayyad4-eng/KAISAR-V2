# HAYDEN V2 - PEKERJA
import os, sqlite3, requests
from dotenv import load_dotenv
load_dotenv()

GEMINI_KEYS = [os.getenv("GEMINI_KEY_1"), os.getenv("GEMINI_KEY_2")]
GROQ_KEYS = [os.getenv("GROQ_KEY_1"), os.getenv("GROQ_KEY_2")]
CF_KEY = os.getenv("CLOUDFLARE_KEY")
CF_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")

class Hayden:
    def __init__(self, otak_awal):
        self.history = []
        self.db = sqlite3.connect("hayden.db", check_same_thread=False)
        self.db.execute("CREATE TABLE IF NOT EXISTS ilmu (soalan TEXT PRIMARY KEY, jawapan TEXT)")
        self.db.execute("CREATE TABLE IF NOT EXISTS faham (ilmu TEXT)")
        self.db.commit()
        for k, v in otak_awal.items():
            self.db.execute("INSERT OR IGNORE INTO ilmu VALUES (?,?)", (k, v))
        self.db.commit()

    def count_ilmu(self):
        return self.db.execute("SELECT COUNT(*) FROM ilmu").fetchone()[0]

    def tengok_ilmu(self):
        rows = self.db.execute("SELECT ilmu FROM faham ORDER BY rowid DESC LIMIT 20").fetchall()
        return [r[0] for r in rows] or ["Belum ada lagi, borak la dulu"]

    def lupa_semua(self):
        self.db.execute("DELETE FROM ilmu")
        self.db.execute("DELETE FROM faham")
        self.db.commit()

    def belajar(self, soalan, jawapan):
        self.db.execute("INSERT OR REPLACE INTO ilmu VALUES (?,?)", (soalan.lower(), jawapan))
        self.db.commit()
        return "Ok dah belajar!"

    def simpan_faham(self, teks):
        if teks and len(teks) > 5:
            self.db.execute("INSERT INTO faham VALUES (?)", (teks,))
            self.db.commit()

    def tanya_gemini(self, cakap, key, mode="jawab"):
        if not key: return None
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
            if mode == "faham":
                prompt = f"Perbualan: {cakap}. Apa 1 ilmu baru? Jawab 1 ayat je. Kalau takde jawab TIADA."
            else:
                ilmu = " | ".join(self.tengok_ilmu()[:5])
                hist = " | ".join(self.history[-5:])
                prompt = f"Kau Hayden V2, kawan Adam. Ilmu kau: {ilmu}. History: {hist}. Cakap style Malaysia, pendek, kelakar. Adam: {cakap}"
            r = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=15)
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

    def tanya_cf(self, cakap):
        if not CF_KEY or not CF_ID: return None
        try:
            r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{CF_ID}/ai/run/@cf/meta/llama-3.3-70b-instruct-fp8-fast",
                headers={"Authorization": f"Bearer {CF_KEY}", "Content-Type": "application/json"},
                json={"messages": [{"role": "user", "content": cakap}]}, timeout=15)
            return r.json()["result"]["response"]
        except: return None

    def jawab(self, cakap):
        low = cakap.lower()
        row = self.db.execute("SELECT jawapan FROM ilmu WHERE soalan=?", (low,)).fetchone()
        if row:
            self.history.append(f"Adam: {cakap} | Hayden: {row[0]}")
            return row[0]
        for k in GEMINI_KEYS:
            j = self.tanya_gemini(cakap, k)
            if j:
                self.history.append(f"Adam: {cakap} | Hayden: {j}")
                ilmu = self.tanya_gemini(f"Adam: {cakap} | Hayden: {j}", GEMINI_KEYS[0], mode="faham")
                if ilmu and "TIADA" not in ilmu.upper():
                    self.simpan_faham(ilmu.strip())
                return j
        for k in GROQ_KEYS:
            j = self.tanya_groq(cakap, k)
            if j: return j
        j = self.tanya_cf(cakap)
        if j: return j
        return "Aku tak faham, ajar aku. Taip: ajar <ayat>"

    def buat_gambar(self, prompt):
        try:
            if CF_KEY and CF_ID:
                r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{CF_ID}/ai/run/@cf/bytedance/stable-diffusion-xl-lightning",
                    headers={"Authorization": f"Bearer {CF_KEY}", "Content-Type": "application/json"},
                    json={"prompt": prompt}, timeout=30)
                if r.status_code == 200:
                    open("gambar_hayden.png", "wb").write(r.content)
                    return "Dah siap! Buka gambar_hayden.png"
            return "Cloudflare gambar tak on lagi."
        except: return "Gambar gagal."
