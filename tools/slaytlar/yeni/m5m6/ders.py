# -*- coding: utf-8 -*-
"""M5/M6 kaynak JSON üreticisi için yardımcılar (M3/M4 kaynak biçimiyle aynı)."""
import json, os, re

REPO = "/home/claude/lam-basinda"
NEV = "Neville ve ark., *Oral and Maxillofacial Pathology*, 5. baskı (Elsevier, 2024)"
LAS = "Laskaris, *Color Atlas of Oral Diseases*, 4. baskı (Thieme, 2017)"
FAK = "Fakülte ders notları"


def sure_of(metin):
    n = len(re.findall(r"\w+", metin or ""))
    return max(6, min(16, round(n / 2.3)))


def F(yol, yazi=None, **kw):
    d = {"foto": yol}
    if yazi: d["yazi"] = yazi
    d.update(kw)
    return d


def M(metin, not_, ust=None, g=None, sure=None):
    d = {"metin": metin, "sure": sure or sure_of(not_), "not": not_}
    if ust: d["ust"] = ust
    if g is not None: d["gorsel"] = g if isinstance(g, list) else [g]
    return d


def _kaynak(s):
    tur = set()
    def walk(o):
        if isinstance(o, dict):
            if "foto" in o:
                b = os.path.basename(o["foto"])
                tur.add("n" if b.startswith("n") else "l" if b.startswith("l") else "r")
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(s)
    parts = []
    if "n" in tur: parts.append(NEV)
    if "l" in tur: parts.append(LAS)
    if "r" in tur: parts.append(FAK)
    return " · ".join(parts) if parts else None


MEDYA = ("foto", "rakam", "cubuklar", "soruIsareti", "cizim")


def _kok(w):
    w = re.sub(r"[()]", "", w).replace("İ", "i").replace("I", "ı").lower()
    return w[:5]


def _duzelt(maddeler):
    son = None
    for m in maddeler:
        u = m.get("ust")
        if u and u != "Akılda kalsın" and ":" in m["metin"][:45]:
            on, arka = m["metin"].split(":", 1)
            if len(on.split()) <= 4 and {_kok(x) for x in on.split()} & {_kok(x) for x in u.split()}:
                m["metin"] = arka.strip()
        g = m.get("gorsel")
        if g:
            medya = [p for p in g if any(k in p for k in MEDYA)]
            if medya: son = medya
            elif son: m["gorsel"] = son[:1] + g
    return maddeler


def ADIM(baslik, maddeler, **kw):
    maddeler = _duzelt(maddeler)
    s = {"tip": "adim", "baslik": baslik, "maddeler": maddeler}
    s.update(kw)
    k = _kaynak(s)
    if k and "kaynak" not in s: s["kaynak"] = k
    return s


def SORU(baslik, qid, not_, sure=30, **kw):
    s = {"tip": "soru", "baslik": baslik, "soru": qid, "sure": sure, "not": not_}
    s.update(kw)
    if "gorsel" in s:
        k = _kaynak(s)
        if k: s["kaynak"] = k
    return s


def MCQ(id, label, q, opts, a, exp, t=30, **kw):
    d = {"id": id, "type": "MCQ", "label": label, "q": q, "scored": True, "opts": opts, "a": a, "exp": exp, "t": t}
    d.update(kw); return d


def ana(slaytlar, sorular, no, baslik, soru_baslik, maddeler, q):
    """Ana madde: adım adım slayt + telefondan soru."""
    slaytlar.append(ADIM(baslik, maddeler, yazi=40, ilerleme=[no, 8]))
    sorular.append(q)
    harf = "ABCDE"[q["a"]]
    o = q["opts"][q["a"]]
    if len(o) > 1 and o[1].islower() and not o.split()[0] in ("Candida", "Hutchinson", "Burkitt", "Hodgkin"): o = {"İ": "i", "I": "ı"}.get(o[0], o[0].lower()) + o[1:]
    slaytlar.append(SORU("Soru · " + soru_baslik, q["id"], "(Sonuç.) Doğru %s: %s." % (harf, o.rstrip(".")), ilerleme=[no, 8]))


def yaz(ders):
    p = os.path.join(REPO, "canli", "dersler", "kaynak", ders["id"] + ".json")
    json.dump(ders, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # varlık denetimi
    eksik = []
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("foto", "img") and isinstance(v, str) and not os.path.exists(os.path.join(REPO, "canli", v)):
                    eksik.append(v)
                walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(ders)
    ids = {q["id"] for q in ders["sorular"]}
    for s in ders["slaytlar"]:
        for k in ("soru", "soruAc"):
            if s.get(k) and s[k] not in ids: eksik.append("soru " + s[k])
    print(ders["id"], len(ders["slaytlar"]), "slayt", len(ders["sorular"]), "soru", "EKSİK:" if eksik else "", eksik)
