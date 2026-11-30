"""Regenera la fuente y el HTML autocontenido PER con leccion-a-deck."""
import argparse, json, subprocess, sys
from html import escape
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--skill', type=Path, required=True, help='Carpeta descomprimida de leccion-a-deck')
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
d=root/'fuentes/per'
data=json.loads((d/'cronograma.json').read_text())
(root/'docs/programa/per-cronograma.json').write_bytes((d/'cronograma.json').read_bytes())
e=escape
slides=[]
def slide(section,title,body):
    slides.append(f'<section class="diapositiva" data-seccion="{e(section)}"><p class="ceja">Fundamentación en Física · PER</p><h2 class="titulo">{e(title)}</h2>{body}</section>')
def lst(items): return '<ul>'+''.join(f'<li>{e(x)}</li>' for x in items)+'</ul>'
weeks=data['semanas']
refs={r['id']:r for r in data['bibliografia_inicial']+data['bibliografia_complementaria']}
def ref(r):
    return f'<a href="{e(r["url"])}">{e(r["cita"])}</a>'+ (f' · <a href="{e(r["pdf"])}">PDF</a>' if r.get('pdf') else '')
def ref_list(rs):
    return '<ul>'+''.join('<li>'+ref(r)+'</li>' for r in rs)+'</ul>'
def reading(r):
    return '<p><strong>'+e(r['prioridad'])+':</strong> '+ref(refs[r['id']])+'</p><p>'+e(r['enfoque'])+'</p>'

done=sum(w['estado']=='Completada' for w in weeks)
slide('Inicio','Programa de revisión e investigación educativa',f'<div class="metricas"><div><b>8</b> semanas</div><div><b>3 h</b> por semana</div><div><b>{done}/8</b> completadas</div></div><p>Objetivo: mejorar la resolución cuantitativa de problemas mediante investigación en educación en física.</p><p>Inicio: {e(data["fecha_inicio"] or "por definir")}. Estado: {e(data["estado"])}.</p><dl class="siglas-def" hidden><dt>PER</dt><dd>Physics Education Research: investigación en educación en física.</dd></dl>')
slide('Inicio','Método semanal',lst(data['metodologia'])+'<p>Dedicar aproximadamente 24 horas en total. Registrar evidencia antes de cambiar el estado de una semana.</p>')
for chunk in (weeks[:4],weeks[4:]):
    slide('Cronograma',f'Semanas {chunk[0]["id"]}–{chunk[-1]["id"]}', '<div class="cronograma">'+''.join(f'<div><b>{w["id"]}</b><span>{e(w["tema"])}</span><small>{e(w["estado"])}</small></div>' for w in chunk)+'</div>')
for w in weeks:
    slide('Semanas',f'Semana {w["id"]} · {w["tema"]}',f'<div class="fichas"><div><h3>Aplicación al curso</h3><p>{e(w["aplicacion"])}</p></div><div><h3>Producto propuesto</h3><p>{e(w["producto"])}</p></div><div><h3>Seguimiento</h3><p>{e(w["estado"])}</p><p>Evidencias: {e("; ".join(w["evidencias"]) or "sin registrar")}</p></div></div>')
slide('Semanas','Semana 1 · Pregunta de investigación','<p>'+e(weeks[0]['pregunta_investigacion'])+'</p>')
slide('Semanas','Semana 1 · Plan de trabajo',lst([f"{r['actividad']} — {r['minutos']} min" for r in weeks[0]['plan_trabajo']])+'<p>Total: 180 minutos.</p>')
slide('Casos','Dos casos transversales',lst(data['casos_transversales'])+'<p>En ambos casos: elegir unidades coherentes, simplificar simbólicamente, anticipar las unidades del resultado, convertir solo si hace falta y comprobar plausibilidad.</p>')
for reading_item in weeks[0]['lecturas']:
    slide('Lecturas','Semana 1 · Lectura '+reading_item['prioridad'].lower(),reading(reading_item))
for i in range(0,len(data['bibliografia_inicial']),2):
    slide('Lecturas',f'Bibliografía inicial · {i//2+1}/4',ref_list(data['bibliografia_inicial'][i:i+2]))
slide('Lecturas','Bibliografía complementaria',ref_list(data['bibliografia_complementaria'])+'<p>Semanas 2–8: asignación de lecturas por definir.</p>')
slide('Seguimiento','Estado y próximo paso','<p>Material de apoyo existente: apuntes interactivos del capítulo 4; validación parcial. No constituye evidencia de una intervención PER.</p><p><b>Próximo paso:</b> iniciar la semana 1 y documentar lecturas, diagnóstico y decisiones.</p><p>'+e(data['notas'])+'</p>')
slide('Seguimiento','Checkpoint · '+data['checkpoint']['id'],'<p>'+e(data['checkpoint']['estado'])+'</p><p><b>Continuar:</b> '+e(data['checkpoint']['proximo_paso'])+'</p><p><b>Criterio de cierre:</b> '+e(data['checkpoint']['criterio_cierre'])+'</p>')
css=''' :root{--t-rotulo:26px;--t-peq:32px;--t-cuerpo:46px;--t-titulo:70px;--t-portada:110px} section.diapositiva{padding:105px 150px 110px;font-size:46px;line-height:1.28;box-sizing:border-box} .titulo{font-size:70px;line-height:1.12;margin:20px 0 48px} .ceja{font-size:28px;text-transform:uppercase} li{margin:24px 0} .metricas,.fichas{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin:30px 0 45px} .metricas>div,.fichas>div,.cronograma>div{background:var(--color-surface);padding:32px;border:2px solid var(--color-divider);border-radius:6px} .metricas b{display:block;font-size:105px;color:var(--color-accent)} .fichas h3{font-size:38px;color:var(--color-accent);margin:0 0 24px} .cronograma{display:grid;gap:20px}.cronograma>div{display:grid;grid-template-columns:100px 1fr 300px;align-items:center;padding:22px 32px}.cronograma b{color:var(--color-accent);font-size:58px}.cronograma small{font-size:34px;color:var(--color-neutral-700)}'''
source=d/'leccion-fuente.html'
source.write_text('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Seguimiento PER · Fundamentación en Física</title><style>'+css+'</style></head><body><div id="escenario"><span class="marca">PER · Fundamentación en Física</span>'+''.join(slides)+'</div><script></script></body></html>')
subprocess.run([sys.executable,str(a.skill.resolve()/'scripts/build_html.py'),str(source),'--ds',str(d/'_ds/fundamentacion'),'--out',str(root/'docs/programa/per.html'),'--sin-posters','--sin-cierre','--credito','Seguimiento PER · Fundamentación en Física'],check=True)
