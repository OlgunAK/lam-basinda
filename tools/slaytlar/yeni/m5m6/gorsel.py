# -*- coding: utf-8 -*-
"""Kitap ve ders notu görsellerini canli/img/<ID>/ altına alır."""
import os, sys, shutil
sys.path.insert(0, "/home/claude/lam-basinda/tools/slaytlar/yeni")
os.environ.setdefault("KITAP", "/home/claude/kitap")
import foto
from PIL import Image
REPO = "/home/claude/lam-basinda"
RESMI = "/home/claude/resmi"
MAXK = 1400
KULLANILAN = {}   # yol -> kaynak türü (n, l, r)


def _kaydet(src_img, ders, ad, crop=None):
    im = src_img.convert("RGB")
    if crop:
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    if max(im.size) > MAXK:
        im.thumbnail((MAXK, MAXK), Image.LANCZOS)
    d = os.path.join(REPO, "canli", "img", ders); os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, ad), quality=86, optimize=True)
    return "img/%s/%s" % (ders, ad)


def N(ders, key, crop=None, ad=None):
    p = foto.F("n", key)
    ad = ad or "n%s%s.jpg" % (key.replace(".", "-"), "" if not crop else "c")
    y = _kaydet(Image.open(p), ders, ad, crop); KULLANILAN[y] = "n"; return y


def L(ders, key, crop=None, ad=None):
    p = foto.F("l", key)
    ad = ad or "l%s%s.jpg" % (key.replace(".", "-"), "" if not crop else "c")
    y = _kaydet(Image.open(p), ders, ad, crop); KULLANILAN[y] = "l"; return y


def X(ders, xref, ad, crop=None):
    import pymupdf
    d = pymupdf.open("/home/claude/kitap/neville5.pdf")
    pix = pymupdf.Pixmap(d, xref)
    if pix.n - pix.alpha >= 4: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha: pix = pymupdf.Pixmap(pix, 0)
    tmp = "/tmp/x%d.png" % xref; pix.save(tmp)
    y = _kaydet(Image.open(tmp), ders, ad, crop); KULLANILAN[y] = "n"; return y


def R(ders, dosya, ad, crop=None):
    y = _kaydet(Image.open(os.path.join(RESMI, dosya)), ders, ad, crop); KULLANILAN[y] = "r"; return y
