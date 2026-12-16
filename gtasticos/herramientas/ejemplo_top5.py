import json,subprocess,os,sys
K="/home/claude/escenariocero-videos/gtasticos/herramientas/make_clip2.py"
SP=[28,372,484,268]
J={
"26_roier_hola":("roier",[(0.8,25.62)],None,[240,0,1440,1080],"¿HOLA?","(ROIER NO ENTIENDE QUE SE MURIÓ)","Clip: Roier · twitch.tv/roier",[
 ("¿QUÉ?",5.0,5.8),("¿HOLA?",6.4,7.2),("¿HOLA?",7.9,8.7),("¿HOLA?",9.4,10.1),("¿BUG?",11.3,12.1),("¿SE BUGUEÓ?",12.4,13.5),("¿SE BUGUEÓ?",14.2,14.9),
 ("¿HOLA?",15.0,15.6),("¿HOLA?",15.9,16.6),("¿HOLA?",17.8,18.6),("¿HOLA?",19.4,20.0),("OYE, NI SIQUIERA…",21.7,22.7),("¿CÓMO ES QUE CAÍ?",22.8,23.7),("¿CÓMO ES QUE ME CAÍ?",24.5,25.6)]),
"27_carola_teletubbies":("carola",[(0.0,7.0),(10.2,12.95),(14.4,18.6),(33.7,42.1),(47.9,59.85)],[0,290,418,270],[440,60,1400,1000],"ENTRARON A SU CASA…","(LOS TELETUBBIES VS CAROLA)","Clip: Carola · twitch.tv/carola",[
 ("¿QUÉ QUERÉIS?",0.0,0.9),("¿PERO QUÉ ES ESTO?",11.4,12.9),("¡DIOS, QUÉ TURBIO!",17.6,18.6),
 ("¡LEVANTADME",33.8,34.25),("SI NO QUERÉIS",34.3,34.85),("QUE OS MATE!",34.9,35.55),("¡LEVANTADME!",40.5,41.3),
 ("¿PERO ESTO QUÉ ES?",48.8,49.9),("¡NO, NO!",50.2,51.0),("NI SE OS OCURRA",51.2,52.1),("OS JURO QUE REVIENTO",52.2,53.45),("AL PROFETA",53.5,54.1),("¡MATO A TODO EL MUNDO!",54.2,55.3),("¡NO ACTIVÉIS ESO!",55.8,56.95),("¡NO!",57.0,57.6)]),
"28_spreen_nutria":("tnt",[(3.6,25.95)],SP,[520,0,1400,1000],"LO MATÓ UNA NUTRIA…","(Y EL FINAL ES PEOR)","Clip: Spreen · twitch.tv/elspreen",[
 ("¡BANEEN",19.9,20.45),("A LA NUTRIA!",20.5,21.2),("¡BANEEN",21.4,21.95),("A LA NUTRIA!",22.0,22.8),("¡BANEEN",23.3,23.85),("A LA NUTRIA!",23.9,24.8)]),
"29_luzu_illojuan":("luzu",[(0.0,14.95)],[36,36,470,262],[510,60,1300,960],"LE QUEDABAN 4 SEGUNDOS","(E ILLOJUAN APARECIÓ)","Clip: Luzu · twitch.tv/luzu",[
 ("¡JUAN! ¡JUAN!",0.0,0.9),("¡SIETE!",3.75,4.6),("¡SEIS!",4.75,5.6),("¡CINCO!",5.8,6.7),("¡CUATRO!",6.9,7.7),("¡JUAN, A MÍ!",8.0,8.95),("¡GRANDE, JUAN!",11.3,12.4)]),
"30_spreen_dedsafio":("muerte",[(6.5,25.8)],SP,[520,0,1400,1000],"MURIÓ EN DEDSAFÍO…","(Y NO SABE NI QUÉ PASÓ)","Clip: Spreen · twitch.tv/elspreen",[
 ("NO ME DA TIEMPO",7.1,8.2),("¡LA REINA!",9.5,9.95),("¡LA REINA!",10.0,10.9),("YA, PERO ES QUE",13.0,14.0),("NO LA MATAN",14.05,14.55),("¡ME MORÍ, BOLUDO!",14.6,15.6),("ME MORÍ",17.0,17.25),("NO SÉ QUÉ PASÓ",17.3,18.15),("NO LAS MATAN",18.2,19.2),("NO, NO, NO, NO",21.1,22.4),("A LA M*****",22.6,23.9),("A LA M*****, BOLUDO",24.2,25.8)]),
"31_auron_gallina":("velada",[(8.6,25.95)],[1448,28,450,246],[260,60,1180,900],"SALIÓ EN UNA GALLINA","(LA VELADA EN TORTILLALAND)","Clip: Auron · twitch.tv/auronplay",[
 ("NO SÉ CÓMO VA",17.2,18.3),("ESPERO QUE ME ENSEÑEN",18.5,19.7),("¡QUÉ GUAPA LA INTRO!",23.4,24.6),("NO LA HABÍA VISTO",24.7,25.3)]),
"32_spreen_logro":("logro",[(19.3,39.0),(50.6,52.5)],[14,262,572,316],[600,60,1300,960],"SALTÓ DESDE EL CIELO…","(Y NO LE CONTÓ EL LOGRO)","Clip: Spreen · twitch.tv/elspreen",[
 ("SUERTE, SPREEN",19.8,21.1),("3…",21.6,22.5),("2…",23.0,23.8),("1…",24.2,25.0),("¡SÍ!",31.7,32.3),("¡NO ME LO CUENTA!",32.9,33.8),("¡NO ME LO CUENTA",34.0,34.8),("EL LOGRO!",34.9,35.6),("NO ME LO CONTÓ",35.9,36.75),("EL LOGRO, BOLUDO",36.8,37.9),("ME TROLEARON",51.2,52.5)]),
}

B=J; T={
"t5":("29_luzu_illojuan",[(3.5,14.95)],"#5 · LLEGA ILLOJUAN"),
"t4":("26_roier_hola",[(3.8,10.25),(21.6,25.62)],"#4 · ROIER: ¿HOLA?"),
"t3":("28_spreen_nutria",[(11.5,25.95)],"#3 · BANEEN A LA NUTRIA"),
"t2":("31_auron_gallina",[(10.5,20.0),(23.2,25.95)],"#2 · LA GALLINA DE LA VELADA"),
"t1":("27_carola_teletubbies",[(0.0,7.0),(10.2,12.95),(33.7,37.0),(47.9,59.85)],"#1 · LOS TELETUBBIES VS CAROLA")}
J={}
for k,(b,sg,h) in T.items():
    o=B[b]; J[k]=(o[0],sg,o[2],o[3],"{\\fs90}TOP 5 MOMENTOS DE MINECRAFT",h,o[6],[w for w in o[7] if any(a-.05<=w[1]<=z-.2 for a,z in sg)])
sel=sys.argv[1:]
for o,(s,segs,cam,crop,h1,h2,cr,ws) in J.items():
    if sel and o not in sel: continue
    d=f"/home/claude/m/{o}"; os.makedirs(d,exist_ok=True)
    for i,(x,y) in enumerate(segs):
        subprocess.check_call(["ffmpeg","-v","error","-y","-ss",str(x),"-i",s+".mp4","-t",f"{y-x:.3f}","-vf","fps=30","-af",f"afade=t=in:d=0.02,afade=t=out:st={y-x-.02:.3f}:d=0.02","-c:v","libx264","-preset","ultrafast","-crf","13","-c:a","pcm_s16le",f"{d}/c{i}.mov"])
    open(d+"/l.txt","w").write("".join(f"file 'c{i}.mov'\n" for i in range(len(segs))))
    subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",d+"/l.txt","-c:v","copy","-c:a","aac","-b:a","256k",d+"/cut.mp4"])
    def mp(t):
        off=0
        for a,b in segs:
            if a-.05<=t<=b+.05: return off+min(max(t,a),b)-a
            off+=b-a
        raise SystemExit(f"{o}: {t} fuera de corte")
    W=[]
    for i,(t,x,y) in enumerate(ws):
        x2=mp(x); y2=x2+(y-x)
        if i+1<len(ws): y2=min(y2,mp(ws[i+1][1])-.26)
        W.append({"text":t,"start":round(x2,2),"end":round(max(y2,x2+.05),2)})
    out=f"{d}/GTAsticos_{o}.mp4"
    json.dump(dict(src=d+"/cut.mp4",out=out,facecam=cam,gp_crop=crop,gp_y=470,direct=True,words=W,hook1=h1,hook2=h2,credit=cr),open(d+"/cfg.json","w"),ensure_ascii=False)
    subprocess.check_call(["python3",K,d+"/cfg.json"])
    L=sum(b-a for a,b in segs)
    subprocess.check_call(["ffmpeg","-v","error","-y","-i",out,"-vf",f"fps=7/{L},scale=270:-1,tile=7x1","-frames:v","1",f"p_{o}.jpg"])
    print(o,round(L,2),os.path.getsize(out)//1024//1024,"MB",flush=True)
