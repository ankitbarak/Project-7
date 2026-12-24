import json,sys,urllib.request
text=open(sys.argv[1],encoding="utf-8").read()
prompt="Review purpose, requirements, install, quick start, configuration, examples, testing, license. Give strengths, gaps, prioritized checklist; don't invent absent details.\n\n"+text
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.loads(x.read())["response"])