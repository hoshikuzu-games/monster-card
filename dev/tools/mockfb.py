import json,time,threading,queue,http.server,urllib.parse
DB={};LOCK=threading.RLock();SUBS=[]
def get(p):
    o=DB
    for k in p:
        if not isinstance(o,dict) or k not in o: return None
        o=o[k]
    return o
def sv(v):
    if isinstance(v,dict):
        if v.get('.sv')=='timestamp': return int(time.time()*1000)
        return {k:sv(x) for k,x in v.items() if x is not None}
    return v
def setv(p,v):
    with LOCK:
        o=DB
        for k in p[:-1]:
            if not isinstance(o.get(k),dict): o[k]={}
            o=o[k]
        if v is None: o.pop(p[-1],None)
        else: o[p[-1]]=sv(v)
        for sp,q in SUBS:
            n=min(len(sp),len(p))
            if sp[:n]==p[:n]: q.put(json.dumps({'path':'/','data':get(sp)}))
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def path_(self): u=urllib.parse.urlparse(self.path).path; return [x for x in u[:-5].split('/') if x]
    def head(self,t):
        self.send_response(200);self.send_header('Content-Type',t);self.send_header('Access-Control-Allow-Origin','*');self.send_header('Access-Control-Allow-Methods','GET,PUT,DELETE,PATCH,POST');self.send_header('Access-Control-Allow-Headers','*');self.end_headers()
    def do_OPTIONS(self): self.head('text/plain')
    def do_GET(self):
        p=self.path_()
        if 'text/event-stream' in self.headers.get('Accept',''):
            self.head('text/event-stream');q=queue.Queue()
            with LOCK: SUBS.append((p,q)); q.put(json.dumps({'path':'/','data':get(p)}))
            try:
                while True:
                    try: m=q.get(timeout=5); self.wfile.write(f'event: put\ndata: {m}\n\n'.encode())
                    except queue.Empty: self.wfile.write(b': k\n\n')
                    self.wfile.flush()
            except Exception: pass
            finally:
                with LOCK: SUBS.remove((p,q))
            return
        self.head('application/json')
        with LOCK: self.wfile.write(json.dumps(get(p)).encode())
    def do_PUT(self):
        v=json.loads(self.rfile.read(int(self.headers['Content-Length'])));setv(self.path_(),v);self.head('application/json');self.wfile.write(json.dumps(sv(v)).encode())
    def do_DELETE(self): setv(self.path_(),None);self.head('application/json');self.wfile.write(b'null')
def start():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);s.daemon_threads=True;threading.Thread(target=s.serve_forever,daemon=True).start();return s
