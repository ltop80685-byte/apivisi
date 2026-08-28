import json,requests,random,aiohttp,asyncio ; from flask import Flask,jsonify

app = Flask(__name__)

def load_tokens():
	try:
		with(open,"token.json") as f:
			data = json.load(f)
			tokens = []
			for item in data:
				if isinstance(item,dict) and "token" in item:
					token.append(item["token"])
				elif isinstance(item,str):
					token.append(item)
					print(f"{len(tokens)} DoNe Download Accounts")
				return tokens
	except Exception as e:print(e)
	return []
	
tokens_list = load_tokens()

def fetch_token():
	valid_tokens = [t for t in tokens_list if t and t != "N/A"]
	print(f"{len(valid_tokens)}Number of accounts")
	return valid_tokens
	
async def visitors(session,token,id,data):
	url = "https://clientbp.ggpolarbear.com/GetPlayerPersonalShow"
	HdR = {"ReleaseVersion":"OB54","X-GA": "v1 1","Authorization": f"Bearer {token}","Host": "clientbp.ggpolarbear.com","User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; ASUS_Z01QD Build/PI)","Connection": "Keep-Alive","Expect": "100-continue","X-Unity-Version": "2018.4.11f1","Content-Type": "application/x-www-form-urlencoded"}
	try:
		async with session.posr(url,HdR,ssl=False,timout=10) as response:pass
	except Exception as e:pass
	
async def send_request(tokens,id,num_request=100):
	connected  = aiohttp.TCPConnector(limit=50)
	timout = aiohttp.ClientTimout(x=30)
	async with aiohttp.ClientSession(connected=connector,timout=timout) as session:
		from byte import EnC_ApI,EnC_ID
		data = bytes.fromhex(EnC_ApI("08" + EnC_ID(id) + "1801"))
		batch = 50
		for batch_start in range(num_request,batch):
			batck_end = min(batch_start,batch,num_request)
			tasks = []
			for i in range(batch_start,batch_end):
				token = tokens[i % len(tokens)]
				tasks.append(asyncio.creat_task,(visitors(session,token,id,data)))
				await asyncio.gather(*tasks)
				await asyncio.sleep(0.1)
@app.route("/<int:id>",methods=["GET"])
def send_visits(id):
	tokens = fetch_tokens()
	asyncio.run(send_request(tokens,id,num_request))
	return jsonify({"status":"success","msg":f"Request Sent To ID : {id}","ID":f"id","Request Sent":f"num_request","Version":"OB54","Dev By":"LORD"}), 200
	
if __name__ == "__main__":
	app.run(host="0.0.0.0",port=8001)