#!/usr/bin/env python3
import argparse,csv,json,os,subprocess,tempfile
from pathlib import Path
JAVA=[8,11,17,21,25];PY=['2.6','2.7','3.4','3.5','3.6','3.7','3.8','3.9','3.10','3.11','3.12','3.13','3.14','3.15','3.16'];NODE=[12,14,16,18,20,21,22,24,26]
ROOT=Path(__file__).resolve().parents[1];GOLDEN='FE_java21_BE1_python312_BE2_nodejs22'
def name(j,p,n):return 'FE_java%s_BE1_python%s_BE2_nodejs%s'%(j,p.replace('.',''),n)
def rows():
 out=[]
 for j in JAVA:
  for p in PY:
   for n in NODE:
    js='VERIFIED' if n==24 else 'NOT RUNTIME VERIFIED';ps='VERIFIED' if p=='3.11' else 'NOT RUNTIME VERIFIED';java='VERIFIED' if j==21 else 'NOT RUNTIME VERIFIED';integ='VERIFIED' if (j,p,n)==(21,'3.11',24) else 'NOT RUNTIME VERIFIED';overall='VERIFIED' if integ=='VERIFIED' else ('PARTIALLY VERIFIED' if 'VERIFIED' in (java,ps,js) else 'NOT RUNTIME VERIFIED')
    out.append({'branch':name(j,p,n),'java_version':str(j),'python_version':p,'node_version':str(n),'javascript_runtime':'Node.js %s'%n,'frontend_status':java,'python_status':ps,'javascript_status':js,'integration_status':integ,'docker_status':'NOT RUNTIME VERIFIED','overall_status':overall,'notes':'Only JDK 21, CPython 3.11 and Node 24 were available; Docker unavailable.'})
 assert len(out)==675 and len({x['branch'] for x in out})==675;return out
def reports():
 data=rows();(ROOT/'GIT_BRANCHES.json').write_text(json.dumps({'repository_name':ROOT.name,'expected':675,'entries':data},indent=2)+'\n',encoding='utf-8');(ROOT/'GIT_BRANCHES.txt').write_text('\n'.join(x['branch'] for x in data)+'\n',encoding='utf-8');fields=list(data[0])
 with (ROOT/'VERSION_MATRIX.csv').open('w',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
 lines=['# Version Matrix','','Exactly 675 evidence-based rows.','', '| Branch | Java Frontend | Python Backend 1 | Node.js Backend 2 | Java Build | Python Build | JavaScript Build | Integration | Docker | Overall | Notes |','|---|---:|---:|---:|---|---|---|---|---|---|---|']
 for x in data:lines.append('| {branch} | {java_version} | {python_version} | {node_version} | {frontend_status} | {python_status} | {javascript_status} | {integration_status} | {docker_status} | {overall_status} | {notes} |'.format(**x))
 (ROOT/'VERSION_MATRIX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
def variant(x):
 j=int(x['java_version']);p=x['python_version'];n=int(x['node_version']);branch=x['branch'];nextp='3.0' if p.startswith('2.') else p.rsplit('.',1)[0]+'.'+str(int(p.rsplit('.',1)[1])+1);props='<maven.compiler.source>8</maven.compiler.source><maven.compiler.target>8</maven.compiler.target>' if j==8 else '<maven.compiler.release>%s</maven.compiler.release>'%j;javac='javac -source 8 -target 8' if j==8 else 'javac --release ${JAVA_VERSION}'
 readme='# Enterprise Supply Chain Telematics & Fleet Management System\n\n## Version Matrix\n\n- Java frontend: %s — %s\n- Python Backend 1: %s — %s\n- JavaScript Backend 2: Node.js %s — %s\n- Integration: %s\n- Branch: `%s`\n\nConnected workflow: fleet dashboard -> shipment orchestration -> vehicle telematics analytics. The golden placeholder APIs were corrected without changing the declared product.\n'%(j,x['frontend_status'],p,x['python_status'],n,x['javascript_status'],x['integration_status'],branch)
 compose='services:\n  backend2_javascript:\n    build: {context: ./backend2_javascript, args: {NODE_VERSION: "%s"}}\n    ports: ["5002:5002"]\n  backend1_python:\n    build: {context: ./backend1_python, args: {PYTHON_VERSION: "%s"}}\n    environment: ["BACKEND2_URL=http://backend2_javascript:5002"]\n    ports: ["5001:5001"]\n    depends_on: [backend2_javascript]\n  frontend_java:\n    build: {context: ./frontend_java, args: {JAVA_VERSION: "%s"}}\n    environment: ["BACKEND1_URL=http://backend1_python:5001"]\n    ports: ["3000:3000"]\n    depends_on: [backend1_python]\n'%(n,p,j)
 return {'README.md':readme,'ARCHITECTURE.txt':'Fleet flow: frontend_java (%s) -> backend1_python (%s) -> backend2_javascript (Node %s).\n'%(j,p,n),'frontend_java/pom.xml':'<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.example.supplychaintelematics</groupId><artifactId>fleet-frontend</artifactId><version>1.0.0</version><properties>%s</properties></project>\n'%props,'frontend_java/Dockerfile':'ARG JAVA_VERSION=%s\nFROM eclipse-temurin:${JAVA_VERSION}-jdk AS build\nWORKDIR /src\nCOPY src ./src\nRUN %s -d out src/main/java/com/example/supplychaintelematics/resource/DomainResource.java\nFROM eclipse-temurin:${JAVA_VERSION}-jre\nWORKDIR /app\nCOPY --from=build /src/out ./out\nEXPOSE 3000\nCMD ["java","-cp","out","com.example.supplychaintelematics.resource.DomainResource"]\n'%(j,javac),'backend1_python/pyproject.toml':'[project]\nname="supplychaintelematics-backend1"\nversion="1.0.0"\nrequires-python=">=%s,<%s"\n'%(p,nextp),'backend1_python/Dockerfile':'ARG PYTHON_VERSION=%s\nFROM python:${PYTHON_VERSION}-slim\nWORKDIR /app\nCOPY . .\nEXPOSE 5001\nCMD ["python","celery_app.py"]\n'%p,'backend2_javascript/package.json':json.dumps({'name':'supply-chain-telematics','version':'1.0.0','private':True,'main':'server.js','scripts':{'start':'node server.js','test':'node test/app.test.js'},'engines':{'node':'>=%s <%s'%(n,n+1)}},indent=2)+'\n','backend2_javascript/Dockerfile':'ARG NODE_VERSION=%s\nFROM node:${NODE_VERSION}-alpine\nWORKDIR /app\nCOPY . .\nEXPOSE 5002\nCMD ["node","server.js"]\n'%n,'docker-compose.yml':compose,'BRANCH_METADATA.json':json.dumps(x,indent=2)+'\n'}
def git(*a,env=None,input=None):return subprocess.check_output(['git']+list(a),cwd=ROOT,env=env,input=input,text=True).strip()
def create():
 base=git('rev-parse','HEAD');existing=set(git('for-each-ref','--format=%(refname:short)','refs/heads').splitlines())
 for x in rows():
  b=x['branch']
  if b==GOLDEN or b in existing:continue
  with tempfile.NamedTemporaryFile(delete=False) as f:idx=f.name
  os.unlink(idx);env=os.environ.copy();env['GIT_INDEX_FILE']=idx
  try:
   git('read-tree',base,env=env)
   for path,content in variant(x).items():blob=git('hash-object','-w','--stdin',input=content);git('update-index','--add','--cacheinfo','100644,%s,%s'%(blob,path),env=env)
   tree=git('write-tree',env=env);commit=git('commit-tree',tree,'-p',base,'-m','feat: add runtime matrix variant %s'%b);git('branch',b,commit)
  finally:
   if os.path.exists(idx):os.unlink(idx)
 if GOLDEN not in existing:git('branch',GOLDEN,'origin/'+GOLDEN)
 actual=set(git('for-each-ref','--format=%(refname:short)','refs/heads/FE_java*').splitlines());expected={x['branch'] for x in rows()};assert actual==expected
 print('Expected combinations: 675\nGenerated combinations: 675\nMissing combinations: 0\nDuplicate combinations: 0')
def main():
 p=argparse.ArgumentParser();p.add_argument('--create-branches',action='store_true');a=p.parse_args();reports();
 if a.create_branches:create()
if __name__=='__main__':main()
