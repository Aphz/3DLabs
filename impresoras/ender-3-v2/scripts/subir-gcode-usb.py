# Sube un archivo a la SD de la Ender. No borra, no sobrescribe, no inicia impresión (no usa M23/M24/M30).
import sys,time,os,re,serial
SRC,DEST,SCR,PORT=sys.argv[1:5]; sys.path.insert(0,SCR)
def lista():
    s=serial.Serial(); s.port=PORT; s.baudrate=250000; s.timeout=1; s.dtr=False; s.rts=False; s.open(); time.sleep(2); s.reset_input_buffer()
    o=""
    for c in ("M27","M21","M20 L"):
        s.write((c+"\n").encode()); t=time.time(); b=""
        while time.time()-t<20 and not re.search(r"^ok",b,re.M): b+=s.read_all().decode(errors="replace"); time.sleep(.1)
        o+=b
    s.close(); return o
import MarlinBinaryProtocol as M, traceback
f=None
def cae(*a):
    traceback.print_exception(*a)
    if f:                                             # cerrar antes de 10 s: el abortado del firmware borra OTRO archivo
        for i in range(3):
            try:
                p.responses.clear(); p.syncronized=False; p.send(0,1); f.responses.clear(); f.close(); p.disconnect(); break
            except BaseException as e: print("cierre",i,repr(e),flush=True)
    print("INCOMPLETO",flush=True); os._exit(1)      # el hilo lector no debe dejar colgado el proceso
sys.excepthook=cae
class P(M.Protocol):
    rep=0; raras=[]
    def response_ok(self,data):                       # solo vale la confirmación exacta; otra = perdida o repetida, y se reenvía
        if self.syncronized and data.strip()!=str(self.sync): self.rep+=1; self.raras.append((self.sync,data)); return
        super().response_ok(data)
    def response_resend(self,data):
        self.errors+=1; self.reenviar=True
    def await_response(self):
        t=M.TimeOut(self.response_timeout)
        self.reenviar=False
        while self.packet_status==0:
            if self.reenviar: raise M.ReadTimeout()
            if self.responses: super().await_response()
            elif t.timedout(): raise M.ReadTimeout()
            else: time.sleep(0.0001)
def abrir():
    p=P(PORT,250000,512,0.0,1500); p.connect(); return p
if "ok" not in lista().lower():                       # quedó en modo binario: cerrarlo
    p=abrir(); p.disconnect(); time.sleep(1); p.shutdown(); time.sleep(12)
a=lista(); print(a,flush=True)
if "Begin file list" not in a or "End file list" not in a: sys.exit("NO HAY SD LEGIBLE")
if "Not SD printing" not in a: sys.exit("LA IMPRESORA ESTÁ IMPRIMIENDO")
if any(l.endswith(" "+DEST) and int(l.split()[1])>=os.path.getsize(SRC) for l in a.splitlines()): sys.exit("YA EXISTE "+DEST)
d=open(SRC,"rb").read(); p=abrir(); f=M.FileTransferProtocol(p); f.connect(); f.open(DEST,False,False); B=p.block_size; n=-(-len(d)//B); t0=time.time()
for k in range(n):
    f.write(d[k*B:(k+1)*B])
    if f.responses: print("respuesta inesperada",list(f.responses)); raise RuntimeError("FALLÓ")
    if k%(n//20)==0: print(time.strftime("%H:%M:%S"),f"{100*k//n}%",f"{k*B/1024/(time.time()-t0+.01):.1f} KiB/s","reenvíos",p.errors,"repetidas",p.rep,p.raras[-3:],flush=True)
ok=f.close(); f=None
p.disconnect(); time.sleep(1); p.send_ascii("M21"); p.shutdown(); print("\ntransferencia",ok,flush=True); time.sleep(2)
b=lista(); print(b)
n=os.path.getsize(SRC); nuevas=[l for l in b.splitlines() if l not in a.splitlines()]
print("nuevas",nuevas,"bytes Mac",n)
faltan=[l for l in a.splitlines() if re.search(r"\.GCO \d+",l) and l not in b.splitlines() and not l.endswith(" "+DEST)]
print("desaparecidas",faltan)
print("COMPLETO" if ok and any(str(n) in l.split() for l in nuevas) and not faltan else "INCOMPLETO")
