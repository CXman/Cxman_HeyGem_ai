import json, time, requests

def api(method, path, data=None):
    url = "http://127.0.0.1:8188" + path
    if method == "GET":
        return requests.get(url, timeout=60).json()
    return requests.post(url, json=data, timeout=60).json()

prompt = {
    "1": {"class_type": "AnomalousTTS_CharacterSpeech", "inputs": {"character": "口播女声", "text": "你好，我是你的数字人分身。"}},
    "2": {"class_type": "SaveAudio", "inputs": {"audio": ["1", 0], "filename_prefix": "tts_test/clone"}}
}
r = api("POST", "/prompt", {"prompt": prompt})
pid = r["prompt_id"]
print("prompt_id:", pid)

result = {}
for i in range(96):  # 最多 8 分钟
    time.sleep(5)
    try:
        h = api("GET", f"/history/{pid}")
    except Exception as e:
        continue
    if pid in h:
        result = h[pid]
        break

out = json.dumps(result.get("status", {}), ensure_ascii=False, indent=1)
with open(r"C:/MyDocuments/Projects/Cxman_HeyGem_ai/tts_test_result.txt", "w", encoding="utf-8") as f:
    f.write(out)
print("DONE")
