from __future__ import print_function
import json,os
try:
 from BaseHTTPServer import BaseHTTPRequestHandler,HTTPServer
 from urllib2 import Request,urlopen
except ImportError:
 from http.server import BaseHTTPRequestHandler,HTTPServer
 from urllib.request import Request,urlopen
URL=os.environ.get('BACKEND2_URL','http://127.0.0.1:5002')+'/api/telematics/analyze'
def fleet_snapshot(data):
 response=urlopen(Request(URL,json.dumps(data).encode('utf-8'),{'Content-Type':'application/json'}),timeout=5)
 try: analysis=json.loads(response.read().decode('utf-8'))
 finally: response.close()
 return {'shipment_id':data.get('shipment_id'),'vehicle_id':data.get('vehicle_id'),'delivery_status':'IN_TRANSIT','location':data.get('location'),'telematics':analysis}
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,value):
  body=json.dumps(value).encode('utf-8');self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
 def do_GET(self): self.reply(200,{'status':'ok','service':'backend1'}) if self.path=='/health' else self.reply(404,{'error':'not found'})
 def do_POST(self):
  if self.path.rstrip('/')!='/api/fleet/snapshot':return self.reply(404,{'error':'backend1 route not found','path':self.path})
  try:self.reply(200,fleet_snapshot(json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))).decode('utf-8'))))
  except Exception as error:self.reply(502,{'error':str(error)})
if __name__=='__main__':HTTPServer(('0.0.0.0',int(os.environ.get('PORT','5001'))),Handler).serve_forever()
