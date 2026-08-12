'use strict';
var http=require('http');
function read(req,done){var parts=[];req.on('data',function(x){parts.push(x)});req.on('end',function(){done(Buffer.concat(parts).toString())})}
function analyze(input){var speed=Number(input.speed_kph||0),temp=Number(input.cargo_temp_c||0),alerts=[];if(speed>100)alerts.push('OVERSPEED');if(temp>8)alerts.push('COLD_CHAIN_RISK');return {vehicle_id:input.vehicle_id,telemetry_status:alerts.length?'ALERT':'NORMAL',alerts:alerts,eta_minutes:Math.max(5,Math.round(Number(input.distance_km||0)/Math.max(speed,20)*60))};}
http.createServer(function(req,res){res.setHeader('content-type','application/json');var path=req.url.split('?')[0].replace(/\/$/,'');if(path==='/health')return res.end(JSON.stringify({status:'ok',service:'backend2'}));if(path==='/api/telematics/analyze'&&req.method==='POST')return read(req,function(body){try{res.end(JSON.stringify(analyze(JSON.parse(body))))}catch(e){res.statusCode=400;res.end(JSON.stringify({error:String(e)}))}});res.statusCode=404;res.end(JSON.stringify({error:'backend2 route not found',path:path}));}).listen(Number(process.env.PORT||5002),'0.0.0.0');
module.exports={analyze:analyze};
