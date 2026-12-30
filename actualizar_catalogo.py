#!/usr/bin/env python3
"""Descarga el catálogo público de lcdesigns.com.mx (API WooCommerce Store) a CSV.
Uso: python3 actualizar_catalogo.py   (requiere internet; solo librería estándar)"""
import json,re,csv,urllib.request
rows=[];page=1
while True:
    u=f'https://lcdesigns.com.mx/wp-json/wc/store/v1/products?per_page=100&page={page}'
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
    except Exception as e: print('fin/ error en página',page,e);break
    if not d:break
    for p in d:
        m=re.match(r'\((\d+) PIEZAS\)\s+(.*?)\s+POR:?$',p['name']);pcs=int(m.group(1)) if m else 0
        price=int(p['prices']['price'])/100
        rows.append([p['id'],p['name'],pcs,price,round(price/pcs,2) if pcs else '',', '.join(c['name'] for c in p.get('categories',[])),p['images'][0]['src'] if p.get('images') else '',p.get('permalink','')])
    page+=1
with open('catalogo_actualizado.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['id','nombre','piezas_paquete','precio_paquete_mxn','precio_pieza_calc','categoria','imagen_url','url']);w.writerows(rows)
print(len(rows),'productos guardados')
