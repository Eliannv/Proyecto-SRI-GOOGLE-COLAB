"""Genera las figuras 1 a 10 del articulo. Ejecutar desde la raiz del repositorio: python herramientas/figuras_articulo.py"""
import os;os.makedirs("docs/img/articulo",exist_ok=True)
import re,json,ast,warnings,types;warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import PathPatch,FancyBboxPatch
from matplotlib.path import Path
from matplotlib.colors import LogNorm,TwoSlopeNorm,LinearSegmentedColormap,Normalize
from matplotlib.ticker import FuncFormatter
import matplotlib.dates as md
B,O,INK,SEC,GR='#257de0','#f47230','#191919','#555555','#8a8a8a';NAVY='#1f4e79'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':8.5,'axes.titlesize':9,'axes.titleweight':'bold','axes.titlelocation':'left','axes.labelsize':8.5,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#aaaaaa','xtick.color':SEC,'ytick.color':SEC,'axes.labelcolor':SEC,'text.color':INK,'axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':.6,'axes.axisbelow':True,'legend.frameon':False,'savefig.dpi':300,'mathtext.default':'regular'})
W=6.69;D='datos/'
es=lambda v,d=1:f'{v:,.{d}f}'.replace(',','X').replace('.',',').replace('X','.').replace('-','−')
F=lambda d=0:FuncFormatter(lambda v,_:es(v,d))
def save(n): plt.savefig(f'docs/img/articulo/figura_{n}.png');plt.close()
d=pd.read_csv(D+'procesados/guayas_g_limpio.csv',parse_dates=['FECHA']);V,C='TOTAL_VENTAS','TOTAL_COMPRAS';d['Y']=d.FECHA.dt.year
s=d.groupby('FECHA')[[V,C,'EXPORTACIONES','IMPORTACIONES']].sum()/1e6
MES=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']
# 1
fig,ax=plt.subplots(figsize=(W,1.95));ax.axis('off');ax.set(xlim=(-.1,60.2),ylim=(0,17.5))
P=[('1. Comprensión\ndel negocio','15 preguntas,\nindicadores y\ncriterios de éxito'),('2. Comprensión\nde los datos','3 CSV del SRI,\n145.632 filas,\nhuella SHA-256'),('3. Preparación\nde los datos','filtro Guayas-G,\n900 registros,\nescala log10'),('4. Modelado','regresión, series\nde tiempo, Random\nForest, Apriori'),('5. Evaluación','prueba con 2025,\naño no usado\nal entrenar'),('6. Despliegue','dashboard, panel\nde pronósticos\ny repositorio')]
for i,(a,b) in enumerate(P):
    x=i*10.2;ax.add_patch(plt.Rectangle((x,11.6),9,5.5,fc=NAVY));ax.add_patch(plt.Rectangle((x,4.6),9,7,fc='#eef3f8',ec=NAVY,lw=.7))
    ax.text(x+4.5,14.35,a,ha='center',va='center',color='w',weight='bold',fontsize=8);ax.text(x+4.5,8.1,b,ha='center',va='center',fontsize=7.6,linespacing=1.25)
    if i<5: ax.annotate('',(x+10.25,11.6),(x+9,11.6),arrowprops=dict(arrowstyle='-|>',color=NAVY,lw=1.1,mutation_scale=8,shrinkA=0,shrinkB=0))
ax.plot([45.3,45.3,24.9],[4.6,2.3,2.3],color='#c0500f',lw=1.1,ls='--');ax.annotate('',(24.9,4.7),(24.9,2.2),arrowprops=dict(arrowstyle='-|>',color='#c0500f',lw=1.1,mutation_scale=9,shrinkA=0,shrinkB=0))
ax.text(35.1,.6,'ajustes según el error de la evaluación',ha='center',va='center',color='#a3430c',fontsize=8);fig.subplots_adjust(0.005,0.01,.995,.99);save(1)
# 2
k=(s[V].pct_change(12)*100).dropna();fig,ax=plt.subplots(figsize=(W,2.35),layout='constrained')
b=ax.bar(range(24),k,color=[B if v>=0 else O for v in k],width=.74);ax.axhline(0,color=INK,lw=.7)
for i,v in enumerate(k): ax.text(i,v+(.4 if v>=0 else -.5),es(v),ha='center',va='bottom' if v>=0 else 'top',fontsize=7.5)
ax.set_xticks(range(24),[MES[t.month-1] for t in k.index]);ax.grid(axis='x',visible=False);ax.set(ylabel='Variación (%)',ylim=(-7,23),xlim=(-.6,23.6));ax.yaxis.set_major_formatter(F())
ax.axvline(11.5,color='#bbbbbb',lw=.8);[ax.text(x,-.19,y,transform=ax.get_xaxis_transform(),ha='center',weight='bold',fontsize=8.5) for x,y in((5.5,'2024'),(17.5,'2025'))]
ax.tick_params(length=0);save(2)
# mapas
G=json.load(open(D+'geo/guayas_cantones.geojson'))['features']
def polys(g): return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
def area(r): r=np.array(r)[:,:2];x,y=r.T;return .5*abs(np.dot(x,np.roll(y,1))-np.dot(y,np.roll(x,1)))
def pt(ps):
    r=np.array(max(ps,key=lambda p:area(p[0]))[0])[:,:2];x,y=r.T;c=x*np.roll(y,-1)-np.roll(x,-1)*y;A=c.sum()/2
    return ((x+np.roll(x,-1))*c).sum()/6/A,((y+np.roll(y,-1))*c).sum()/6/A
def mapa(ax,val,cmap,norm):
    pos={}
    for f in G:
        n=f['properties']['CANTON'];ps=polys(f['geometry']);v=val.get(n);pos[n]=pt(ps)
        col='#c9c9c9' if v is None else cmap(norm(v))
        for p in ps:
            vs,cs=[],[]
            for r in p:
                r=[q[:2] for q in r];vs+=r;cs+=[Path.MOVETO]+[Path.LINETO]*(len(r)-2)+[Path.CLOSEPOLY]
            ax.add_patch(PathPatch(Path(vs,cs),fc=col,ec='#5b6672',lw=.35))
    ax.autoscale_view();ax.set_aspect('equal');ax.axis('off');return pos
def lab(ax,pos,n,t,xy,ha='left'):
    ax.annotate(t,pos[n],xy,fontsize=7.8,ha=ha,va='center',linespacing=1.1,arrowprops=dict(arrowstyle='-',color='#444444',lw=.6,shrinkA=1,shrinkB=0),annotation_clip=False);ax.plot(*pos[n],'o',ms=2,color='#222222')
nm=d.drop_duplicates('CANTON').set_index('CANTON').CANTON_N
p=d.pivot_table(index='CANTON',columns='Y',values=V,aggfunc='sum')/1e6;v25=p[2025];k1=(p[2025]/p[2024]-1)*100
blu=LinearSegmentedColormap.from_list('b',['#e8f1fb','#8fbdf0','#257de0','#123f73'])
dv=LinearSegmentedColormap.from_list('d',['#c24a0d','#f47230','#f0efec','#6fabea','#1a5fb0'])
fig,ax=plt.subplots(1,2,figsize=(W,4.05));fig.subplots_adjust(.0,.10,1,.94,wspace=.02)
no=LogNorm(v25.min(),v25.max());po=mapa(ax[0],v25.to_dict(),blu,no)
print({a:tuple(np.round(b,2)) for a,b in po.items()},ax[0].get_xlim(),ax[0].get_ylim())
X0,X1=-81.05,-78.65
for a in ax:a.set_xlim(X0,X1);a.set_ylim(-3.1,-0.7)
T=lambda n,q:f'{nm[n]}\n{q}'
for n,xy,ha in(('GUAYAQUIL',(-80.62,-2.95),'center'),('DAULE',(-80.62,-1.62),'right'),('SAMBORONDON',(-79.5,-1.45),'left'),('MILAGRO',(-79.2,-1.72),'left'),('DURAN',(-79.22,-2.78),'left')): lab(ax[0],po,n,T(n,es(v25[n],0)),xy,ha)
m=max(abs(k1));n2=Normalize(-m,m);mapa(ax[1],k1.to_dict(),dv,n2)
for n,xy,ha in(('BALZAR',(-80.35,-1.15),'right'),('SANTA LUCIA',(-80.5,-1.5),'right'),('ISIDRO AYORA',(-80.62,-1.98),'right'),('MILAGRO',(-79.25,-1.62),'left'),('DURAN',(-79.3,-2.86),'left'),('GUAYAQUIL',(-80.62,-2.95),'center')): lab(ax[1],po,n,T(n,('+' if k1[n]>0 else '')+es(k1[n])+' %'),xy,ha)
lab(ax[1],po,'EL PIEDRERO','El Piedrero\nsin datos',(-79.12,-2.5))
ax[0].set_title('Ventas de 2025 (millones de UP)',loc='center');ax[1].set_title('Variación frente a 2024 (%)',loc='center')
for a,c,o,x,t in((ax[0],blu,no,.12,None),(ax[1],dv,n2,.62,None)):
    cb=fig.colorbar(matplotlib.cm.ScalarMappable(o,c),cax=fig.add_axes([x,.065,.28,.022]),orientation='horizontal');cb.outline.set_visible(False);cb.ax.xaxis.set_major_formatter(F());cb.ax.minorticks_off();cb.ax.tick_params(length=2,labelsize=7.8)
save(3)
# 4
fig,ax=plt.subplots(1,2,figsize=(W,2.45),width_ratios=[1,1.75],layout='constrained');E,I='EXPORTACIONES','IMPORTACIONES'
m=s.groupby(s.index.year)[[E,I]].mean();x=np.arange(3)
for j,(c,q,n) in enumerate(((E,B,'Exportaciones'),(I,O,'Importaciones'))):
    bb=ax[0].bar(x+(j-.5)*.41,m[c],.38,color=q,label=n);ax[0].bar_label(bb,[es(z,0) for z in m[c]],padding=1.5,fontsize=8);ax[1].plot(s[c],color=q,lw=1.7);ax[1].axhline(s[c].mean(),color=q,lw=.9,ls=(0,(4,3)))
ax[0].set_xticks(x,['2023','2024','2025']);ax[0].grid(axis='x',visible=False);ax[0].set(title='Promedio mensual por año',ylabel='Millones de UP',ylim=(0,690));ax[1].set_title('Mes a mes (línea discontinua: promedio)')
ax[1].xaxis.set_major_locator(md.MonthLocator((1,7)));ax[1].xaxis.set_major_formatter(FuncFormatter(lambda v,_:(lambda t:f'{MES[t.month-1]} {t.year}')(md.num2date(v))));ax[1].tick_params(axis='x',labelsize=7.6)
fig.legend(*ax[0].get_legend_handles_labels(),loc='outside lower center',ncols=2);save(4)
# 5
c=d.groupby('CANTON_N')[[E,I]].sum()/36e6;c['t']=c.sum(axis=1);c=c.sort_values('t',ascending=False).head(11)
fig,ax=plt.subplots(2,1,figsize=(W,3.35),height_ratios=[1,8.3],layout='constrained')
for a,q,l in((ax[0],c.iloc[:1],530),(ax[1],c.iloc[1:],106)):
    y=np.arange(len(q));a.barh(y,-q[E],color=B,height=.7,label='Exportaciones');a.barh(y,q[I],color=O,height=.7,label='Importaciones');a.set_yticks(y,q.index,color=INK);a.invert_yaxis();a.set_xlim(-l,l);a.axvline(0,color=INK,lw=.7);a.grid(axis='y',visible=False);a.tick_params(length=0);a.spines['left'].set_visible(False)
    a.xaxis.set_major_formatter(FuncFormatter(lambda v,_:es(abs(v),0)))
    for i,(e1,i1) in enumerate(zip(q[E],q[I])): a.text(-e1-l*.008,i,es(e1),ha='right',va='center',fontsize=8);a.text(i1+l*.008,i,es(i1),ha='left',va='center',fontsize=8)
ax[1].legend(loc='lower right');ax[1].set_xlabel('Millones de UP por mes (Guayaquil usa una escala propia)');save(5)
# 6
co=['VENTAS_NETAS_TARIFA_GRAVADA','VENTAS_NETAS_TARIFA_0',E,'COMPRAS_NETAS_TARIFA_GRAVADA','COMPRAS_NETAS_TARIFA_0',I,'COMPRAS_RISE',C,V];na=['Ventas gravadas','Ventas tarifa 0 %','Exportaciones','Compras gravadas','Compras tarifa 0 %','Importaciones','Compras RISE','Total compras','Total ventas']
fig,ax=plt.subplots(1,2,figsize=(W,3.85));fig.subplots_adjust(.185,.285,.915,.94,wspace=.03)
for a,me,t in((ax[0],'pearson','Pearson'),(ax[1],'spearman','Spearman')):
    r=d[co].corr(me).values;im=a.imshow(np.where(np.triu(np.ones((9,9)),1),np.nan,r),cmap=blu,vmin=.4,vmax=1);a.grid(False);a.set_title(t)
    for i in range(9):
        for j in range(i+1): a.text(j,i,es(r[i,j],2),ha='center',va='center',fontsize=7,color='w' if r[i,j]>.75 else INK)
    a.set_xticks(range(9),na,rotation=90);a.tick_params(length=0,labelsize=7.8);[z.set_visible(False) for z in a.spines.values()]
ax[0].set_yticks(range(9),na);ax[1].set_yticks([]);cb=fig.colorbar(im,cax=fig.add_axes([.935,.4,.016,.4]));cb.outline.set_visible(False);cb.ax.yaxis.set_major_formatter(F(1));save(6)
# 7
fig,ax=plt.subplots(1,2,figsize=(W,2.6),layout='constrained');x,y=d[C]/1e6,d[V]/1e6
for a in ax:a.scatter(x,y,s=9,color=B,alpha=.45,lw=0,label='Un cantón en un mes')
q=np.linspace(0,3700,50);ax[0].plot(q,.327939+1.139*q,color=O,lw=1.6);q=np.geomspace(.7,3700,50);ax[1].plot(q,10**(.0609+.9986*np.log10(q*1e6))/1e6,color=O,lw=1.6,label='Recta de regresión')
ax[1].set(xscale='log',yscale='log',title='Escala logarítmica (modelo 2)',xlabel='Compras (millones de UP)');ax[0].set(title='Escala original (modelo 1)',xlabel='Compras (millones de UP)',ylabel='Ventas (millones de UP)')
for a in ax:a.xaxis.set_major_formatter(F());a.yaxis.set_major_formatter(F())
g=d[(d.CANTON_N=='Yaguachi')&(d.FECHA=='2025-07-01')].iloc[0];ax[1].annotate('Yaguachi,\njulio de 2025',(g[C]/1e6,g[V]/1e6),(230,3.2),fontsize=8,arrowprops=dict(arrowstyle='-',color=SEC,lw=.7),va='center');ax[1].legend(loc='upper left');save(7)
# 8 y 9: codigo del cuaderno 08
n=json.load(open('notebooks/08_Series_de_Tiempo_SRI.ipynb'));ns={'np':np,'pd':pd,'SEED':42};
for c0 in n['cells']:
    t=''.join(c0['source'])
    if c0['cell_type']=='code' and (t.startswith('def fechas_futuras') or t.startswith('REZAGOS') or t.startswith('ORDENES')):
        exec('from sklearn.ensemble import RandomForestRegressor\nfrom statsmodels.tsa.arima.model import ARIMA\nfrom statsmodels.tsa.holtwinters import ExponentialSmoothing',ns);y0=s[V].asfreq('MS');ns.setdefault('entreno',y0[:'2024-12']);exec(t.replace('display(','print('),ns)
y0=s[V].asfreq('MS');te=y0['2025':];PR={}
for a,f in ns['MODELOS'].items():
    z=np.asarray(f(y0[:'2024-12'],12));PR[a]=z;print(a,round(abs(te-z).mean(),2),round((abs(te-z)/te).mean()*100,2))
sa=next(a for a in PR if a.startswith('SARIMA'));SN=r'SARIMA(0,1,1)(0,1,0)$_{12}$'
def eje(a): a.xaxis.set_major_locator(md.MonthLocator((1,7)));a.xaxis.set_major_formatter(FuncFormatter(lambda v,_:(lambda t:f'{MES[t.month-1]} {t.year}')(md.num2date(v))));a.yaxis.set_major_formatter(F());a.set_ylabel('Ventas (millones de UP)')
fig,ax=plt.subplots(figsize=(W,2.65),layout='constrained');ax.axvspan(te.index[0],te.index[-1],color='#f0f3f7',zorder=0)
ax.plot(y0,color=INK,lw=1.8,marker='o',ms=2.8,label='Ventas reales')
for a,q,l,ls,mk in((sa,B,SN+': error de 5,62 %','-','s'),('Random Forest',O,'Random Forest: 6,46 %','-','^'),('Ingenuo estacional (referencia)',GR,'Repetir el año anterior: 9,61 %',':',None)): ax.plot(te.index,PR[a],color=q,lw=1.6,ls=ls,marker=mk,ms=3,label=l)
eje(ax);ax.set_ylim(2200,5150);ax.text(te.index[6],5010,'Prueba: 2025',ha='center',weight='bold',fontsize=8.5);fig.legend(*ax.get_legend_handles_labels(),loc='outside lower center',ncols=2);save(8)
ps=pd.read_csv(D+'procesados/pronostico_series_2026.csv',parse_dates=['FECHA']);q=ps[(ps.CANTON_N=='Todos (Guayas)')&(ps.VARIABLE==V)].set_index('FECHA')
fig,ax=plt.subplots(figsize=(W,2.55),layout='constrained');ax.plot(y0,color=INK,lw=1.8,marker='o',ms=2.8,label='Ventas reales');ax.fill_between(q.index,q.INF_95,q.SUP_95,color=B,alpha=.16,lw=0,label='Franja aproximada del 95 %')
ax.plot([y0.index[-1],*q.index],[y0.iloc[-1],*q.PRONOSTICO],color=B,lw=1.7,ls=(0,(4,2)),marker='o',ms=2.8,label='Pronóstico de 2026 con SARIMA')
for t,dy in(('2026-02-01',-9),('2026-06-01',9),('2026-12-01',7)):
    t=pd.Timestamp(t);z=q.PRONOSTICO[t];ax.annotate(f'{MES[t.month-1]}: {es(z,0)}',(t,z),(0 if t.month!=12 else -6,dy),textcoords='offset points',ha='center' if t.month!=12 else 'right',va='center',fontsize=8,weight='bold')
eje(ax);fig.legend(*ax.get_legend_handles_labels(),loc='outside lower center',ncols=3);save(9)
# 10
r=pd.read_csv(D+'procesados/riesgo_caida_enero_2026.csv').set_index('CANTON');PB=r.PROB_CAIDA
fig=plt.figure(figsize=(W,4.1));a=fig.add_axes([0,.08,.47,.86]);b=fig.add_axes([.655,.085,.32,.865])
ora=LinearSegmentedColormap.from_list('o',['#fdf0e8','#f9b48f','#f47230','#9c3808']);no=Normalize(0,.6);po=mapa(a,PB.to_dict(),ora,no);a.set_xlim(-81.0,-78.75);a.set_ylim(-3.1,-.7)
for n,xy,ha in(('SIMON BOLIVAR',(-79.45,-1.55),'left'),('NARANJAL',(-79.3,-2.88),'left'),('EL TRIUNFO',(-79.1,-2.6),'left'),('ISIDRO AYORA',(-80.5,-1.62),'right'),('SANTA LUCIA',(-80.35,-1.3),'right')): lab(a,po,n,nm[n],xy,ha)
a.set_title('Probabilidad por cantón',loc='center')
cb=fig.colorbar(matplotlib.cm.ScalarMappable(no,ora),cax=fig.add_axes([.10,.06,.27,.02]),orientation='horizontal');cb.outline.set_visible(False);cb.ax.xaxis.set_major_formatter(F(1));cb.ax.tick_params(length=2)
r=r.sort_values('PROB_CAIDA');b.barh(range(25),r.PROB_CAIDA,color=[ora(no(z)) for z in r.PROB_CAIDA],ec='#b9683d',lw=.3,height=.74);b.set_yticks(range(25),r.CANTON_N,color=INK,fontsize=7.8);b.set_ylim(-.6,24.6)
for i,z in enumerate(r.PROB_CAIDA): b.text(z+.006,i,es(z,2),va='center',fontsize=7.6,bbox=dict(fc='w',ec='none',pad=.6))
b.axvline(.5,color=SEC,lw=.8,ls='--',zorder=.5);b.set_xlim(0,.6);b.grid(axis='y',visible=False);b.tick_params(length=0);b.xaxis.set_major_formatter(F(1));b.set_title('Cantones ordenados por riesgo',loc='center');save(10)
