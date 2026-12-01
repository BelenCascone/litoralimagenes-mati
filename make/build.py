"""Genera make/hoy/<fecha>.json desde calendario/*.json para el escenario de Make
«Litoral · Publicar post del día (calendario GitHub)».
Solo entran las piezas con estado "aprobado" (OK del Dr. Matías Carrero) y cuyos
archivos ya estén en instagram/<id>/. Las que siguen en "validar" no se publican."""
import json, glob, os, shutil

BASE = "https://raw.githubusercontent.com/BelenCascone/litoralimagenes-mati/main/"
OUT = "make/hoy"
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
n = 0
for cal in sorted(glob.glob("calendario/*.json")):
    for it in json.load(open(cal)).get("feed", []):
        if it.get("estado") != "aprobado":
            continue
        media = it["media"]
        if not all(os.path.exists(m) for m in media):
            print("FALTAN ARCHIVOS, no se publica:", it["id"])
            continue
        urls = [BASE + m for m in media]
        files = [{"media_type": "VIDEO", "video_url": u} if u.endswith(".mp4")
                 else {"media_type": "IMAGE", "image_url": u} for u in urls]
        caption = it["caption"] + "\n\n" + it["hashtags"]
        out = {"fecha": it["fecha"], "id": it["id"], "tipo": it["tipo"], "caption": caption,
               "image_url": urls[0], "video_url": urls[0] if it["tipo"] == "reel" else "",
               "files": files}
        json.dump(out, open(f"{OUT}/{it['fecha']}.json", "w"), ensure_ascii=False, indent=1)
        n += 1
print(n, "archivos")
