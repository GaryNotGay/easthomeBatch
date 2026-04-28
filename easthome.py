import json
import base64
import hashlib
import requests
import urllib.parse
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def getCourseDetail():
    u = "https://service.easthome.com/myRuiTong/mobileCenter/tCourseDetail"
    d = {"classId":"","courseCode":"","qno":"","recordDistribute":"1"}
    h = {"authorization": AUTH}
    r = requests.post(url=u, headers=h, json=d)
    rj = json.loads(r.content.decode("utf-8"))
    videoInfo = []
    for chapter in rj["data"]["recordVideoList"]:
        chapterName = chapter["title"]
        for catalog in chapter["children"]:
            catalogName = catalog["title"]
            for video in catalog["children"]:
                vid = video["param1"]
                polyvIdEnc = video["polyvIdEnc"]
                videoName = video["title"]
                if not polyvIdEnc == "":
                    videoInfo.append({"videoName": f"{chapterName}-{catalogName}-{videoName}", "vid": vid, "polyvIdEnc": polyvIdEnc})
    #print(videoInfo)
    return videoInfo

def getPolyvTokenEnc(vid, polyvIdEnc):
    u = "https://service.easthome.com/myRuiTong/learn/getPolyvTokenEnc"
    h = {"authorization": AUTH, "content-type": "application/x-www-form-urlencoded"}
    d = f"vid={vid}&polyvIdEnc={urllib.parse.quote(polyvIdEnc, safe='')}"
    r = requests.post(url=u, headers=h, data=d)
    rj = json.loads(r.content.decode("utf-8"))
    sign = rj["data"]["sign"]
    token = rj["data"]["token"]
    return sign, token

def getPolyvJson(vid):
    u = f"https://player.polyv.net/secure/{vid}.json"
    r = requests.get(url=u)
    rj = json.loads(r.content.decode("utf-8"))
    jsonbody = rj["body"]

    vidmd5 = MD5(vid)
    key = bytes(string_to_bytes(vidmd5[:16]))
    iv = bytes(string_to_bytes(vidmd5[16:32]))
    encrypted_bytes = bytes(hex_string_to_bytes(jsonbody))
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(encrypted_bytes)
    try:
        decrypted_bytes = unpad(decrypted_padded, AES.block_size)
    except ValueError:
        decrypted_bytes = decrypted_padded
    decrypted_str = decrypted_bytes.decode('utf-8')
    decoded_data = base64.b64decode(decrypted_str)
    json_data = json.loads(decoded_data)
    return json_data

def MD5(str):
    return hashlib.md5(str.encode("utf-8")).hexdigest()

def string_to_bytes(s):
    result = []
    for char in s.encode('utf-8'):
        result.append(char)
    return result

def hex_string_to_bytes(hex_str):
    result = []
    for i in range(0, len(hex_str), 2):
        byte = int(hex_str[i:i+2], 16)
        result.append(byte)
    return result

def getPolyvKey(vid,token):
    u = f"https://hls.videocc.net/{vid[0:10]}/c/{vid[:-1]}3.key?pid=PID&token={token}&audit=&appId="
    r = requests.get(url=u)
    key = r.content
    keyb64 = base64.b64encode(bytes.fromhex(key.hex())).decode()
    return keyb64



AUTH = "Bearer "
videoInfo = getCourseDetail()
for v in videoInfo:
    videoName = v["videoName"]
    tokenEnc = getPolyvTokenEnc(v["vid"], v["polyvIdEnc"])
    sign = tokenEnc[0]
    token = tokenEnc[1]
    polyvJson = getPolyvJson(v["vid"])
    videolink = polyvJson["videolink"]
    key = getPolyvKey(v["vid"],token)
    downCMD = f'.\\N_m3u8DL-CLI_v3.0.2.exe "{videolink}" --workDir "E:\\" --saveName "{videoName}" --minThreads "8" --useKeyBase64 "{key}" --enableDelAfterDone --noProxy'
    print(downCMD)


