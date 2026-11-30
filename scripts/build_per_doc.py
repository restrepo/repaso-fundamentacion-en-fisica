"""Regenera el documento de lectura vertical PER desde el mismo registro del deck."""
import argparse,json,subprocess,sys
from pathlib import Path
from html import escape as e
p=argparse.ArgumentParser()
p.add_argument('--skill',required=True,type=Path,help='Carpeta de leccion-to-doc')
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
d=root/'fuentes/per'
data=json.loads((d/'cronograma.json').read_text())
weeks=data['semanas']
refs={r['id']:r for r in data['bibliografia_inicial']+data['bibliografia_complementaria']}
def ref(r):
    return f'<a href="{e(r["url"])}">{e(r["cita"])}</a>'+ (f' · <a href="{e(r["pdf"])}">PDF</a>' if r.get('pdf') else '')
def ref_list(rs):
    return '<ul>'+''.join('<li>'+ref(r)+'</li>' for r in rs)+'</ul>'
def reading(r):
    return '<p><strong>'+e(r['prioridad'])+':</strong> '+ref(refs[r['id']])+'</p><p>'+e(r['enfoque'])+'</p>'

done=sum(w['estado']=='Completada' for w in weeks)
topics=[]; inventory=[]
def topic(id,title,main,details=()):
    inventory.append({'id':id,'origen':'fuentes/per/cronograma.json'})
    topics.append({'id':id,'titulo':title,'principal':main,'fuentes':[id],'detalles':list(details)})
def detail(kind,title,body):
    return {'tipo':kind,'titulo':title,'contenido':body,'fuentes':[]}
def lst(xs):return '<ul>'+''.join('<li>'+e(x)+'</li>' for x in xs)+'</ul>'
def para(s):return '<p>'+e(s)+'</p>'
topic('metodo','Metodología semanal',lst(data['metodologia'])+para('Dedicar aproximadamente 24 horas en total. Registrar evidencia antes de cambiar el estado de una semana.'))
rows=''.join(f'<tr><td>{w["id"]}</td><td><a href="#semana-{w["id"]}">{e(w["tema"])}</a></td><td>{e(w["estado"])}</td></tr>' for w in weeks)
topic('cronograma','Cronograma completo',f'<table><thead><tr><th>Semana</th><th>Tema</th><th>Estado</th></tr></thead><tbody>{rows}</tbody></table>')
for w in weeks:
    topic(f'semana-{w["id"]}',f'Semana {w["id"]} · {w["tema"]}',
          '<p><strong>Aplicación al curso:</strong> '+e(w['aplicacion'])+'</p><p><strong>Estado:</strong> '+e(w['estado'])+'</p>'+('<p><a href="#lecturas-semana-1">Lecturas de esta semana</a> · <a href="#pregunta-semana-1">Pregunta de investigación y plan</a></p>' if w['id']==1 else ''),
          [detail('Producto','Entregable propuesto',para(w['producto'])),detail('Seguimiento','Evidencias registradas',lst(w['evidencias']) if w['evidencias'] else para('Sin registrar.'))])
topic('pregunta-semana-1','Semana 1 · Pregunta de investigación y plan',para(weeks[0]['pregunta_investigacion'])+'<table><thead><tr><th>Actividad</th><th>Minutos</th></tr></thead><tbody>'+''.join(f'<tr><td>{e(r["actividad"])}</td><td>{r["minutos"]}</td></tr>' for r in weeks[0]['plan_trabajo'])+'</tbody></table>'+para('Total: 180 minutos.'))
topic('casos','Dos casos transversales',lst(data['casos_transversales'])+para('Elegir unidades coherentes, simplificar simbólicamente, anticipar las unidades del resultado, convertir solo si hace falta y comprobar plausibilidad.'))
topic('lecturas-semana-1','Lecturas de la semana 1', ''.join(reading(r) for r in weeks[0]['lecturas'])+para('Selección propuesta: dos lecturas principales y una complementaria.'))
topic('lecturas','Bibliografía inicial recuperada',ref_list(data['bibliografia_inicial'])+para('Las lecturas de las semanas 2–8 quedan por definir.'))
topic('lecturas-complementarias','Bibliografía complementaria',ref_list(data['bibliografia_complementaria']))
topic('seguimiento','Estado y próximo paso',para(data['estado'])+para('Material de apoyo existente: apuntes interactivos del capítulo 4; validación parcial. No constituye evidencia de una intervención PER.')+para('Próximo paso: iniciar la semana 1 y documentar lecturas, diagnóstico y decisiones.')+para(data['notas']))
topic('checkpoint','Checkpoint y continuidad',para(data['checkpoint']['id'])+para(data['checkpoint']['estado'])+para(data['checkpoint']['proximo_paso'])+para(data['checkpoint']['criterio_cierre']))
doc={'titulo':data['titulo'],'introduccion':f'<p>{e(data["curso"])} · Physics Education Research (PER).</p><p>Objetivo: mejorar la resolución cuantitativa de problemas mediante investigación en educación en física.</p><p><strong>{data["duracion_semanas"]} semanas · {data["horas_por_semana"]} h/semana · {done}/{len(weeks)} completadas.</strong> Inicio: {e(data["fecha_inicio"] or "por definir")}.</p><p><a href="https://restrepo.github.io/repaso-fundamentacion-en-fisica/programa/per.html">Versión en diapositivas</a> · <a href="https://github.com/restrepo/repaso-fundamentacion-en-fisica/blob/main/fuentes/per/cronograma.json">Registro maestro editable</a></p>',
     'credito':'Seguimiento PER · Fundamentación en Física','referencia':'Registro maestro fuentes/per/cronograma.json · plan recuperado el '+data['fecha_recuperacion'],'temas':topics,'omisiones':[]}
for f,obj in [('contenido-doc.json',doc),('inventario-doc.json',inventory)]:
    (d/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
subprocess.run([sys.executable,str(a.skill.resolve()/'scripts/build_doc.py'),str(d/'contenido-doc.json'),'--base',str(d),'--inventory',str(d/'inventario-doc.json'),'--out',str(root/'docs/programa/per-documento.html')],check=True)
