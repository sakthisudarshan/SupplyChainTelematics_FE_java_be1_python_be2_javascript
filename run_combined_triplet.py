from __future__ import print_function
import json,sys
try:from urllib.request import Request,urlopen
except ImportError:from urllib2 import Request,urlopen
data={'shipment_id':'SHP-100','vehicle_id':'TRK-42','location':{'lat':12.97,'lon':77.59},'speed_kph':72,'cargo_temp_c':4,'distance_km':120}
try:
 result=json.loads(urlopen(Request('http://127.0.0.1:3000/api/fleet/snapshot',json.dumps(data).encode('utf-8'),{'Content-Type':'application/json'}),timeout=10).read().decode('utf-8'))
 if result.get('delivery_status')!='IN_TRANSIT' or result.get('telematics',{}).get('telemetry_status')!='NORMAL':raise RuntimeError(str(result))
 print('VERIFIED: Java frontend -> fleet orchestration -> Node telematics workflow')
except Exception as error:print('FAILED: integration workflow: %s'%error);sys.exit(1)
