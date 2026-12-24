#!/usr/bin/env python3
"""Bilateral material plates. Adapted from fig3_v10.py, no ab initio runs."""
from pathlib import Path
import json
import os
import sys
import tempfile
import numpy as np
import pandas as pd
from scipy.spatial import Voronoi
from scipy.interpolate import RegularGridInterpolator
from PIL import Image

import hashlib,gzip,subprocess
OUT = Path(__file__).resolve().parent
os.environ.update(MPLCONFIGDIR=str(OUT),MPLBACKEND='Agg',SOURCE_DATE_EPOCH='1704067200')
sys.dont_write_bytecode=True
for line in (OUT/'sources.sha256').read_text().splitlines():
    h,f=line.split('  ',1)
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
BASE = Path("/mnt/e/vasp计算结果/altermagnetic/twist_odd_parity")
V7 = BASE / 'prl_artwork_v7'
SRC=BASE/'f-wave/previous_20261105/prl_draft'
COPS3_N96 = BASE / 'materials/CrPS3/results/n96/states.csv'
COPS3_OUTCAR = Path('/mnt/c/Users/admin/OneDrive/刘一辰文件/文章数据/twist_oddparity/spin_GST_Chinese_v2_project/archive/cops3_81p8/input/OUTCAR')
sys.path.insert(0, str(V7))
sys.path.insert(0, str(SRC))
import make_materials_v3 as paw
import lattice
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon, FancyArrowPatch
from matplotlib import colors, font_manager, patheffects

for f in ('times.ttf', 'timesi.ttf', 'timesbd.ttf', 'timesbi.ttf'):
    path = Path('/mnt/c/Windows/Fonts') / f
    if path.is_file():
        font_manager.fontManager.addfont(str(path))

plt.rcParams.update({
    'font.family': 'Times New Roman', 'font.size': 8, 'mathtext.fontset': 'stix',
    'axes.labelsize': 8.3, 'axes.labelpad': 1.2, 'axes.linewidth': 0.62,
    'xtick.labelsize': 7.3, 'ytick.labelsize': 7.3, 'legend.fontsize': 7.3,
    'xtick.direction': 'in', 'ytick.direction': 'in', 'xtick.major.pad': 1.8,
    'ytick.major.pad': 1.8, 'xtick.major.width': 0.55, 'ytick.major.width': 0.55,
    'xtick.major.size': 2.4, 'ytick.major.size': 2.4, 'lines.solid_capstyle': 'round',
    'pdf.fonttype': 42, 'svg.fonttype': 'none', 'svg.hashsalt': 'odd-spin-v10',
    'image.composite_image': False, 'path.simplify': False, 'savefig.dpi': 420,
})

R, B, G = '#db2334', '#1c4fd1', '#108655'
RED_ARROW = '#d81526'
RED_ARROW_LOW = '#e23a48'
INK, SOFT = '#15191e', '#69747e'
SPIN = colors.LinearSegmentedColormap.from_list(
    'spin', ['#0b279d', '#1255ea', '#639ffe', '#c7cbd1', '#ff8482', '#ea2530', '#a30626'], N=1025
)
SINGLE = 244


def axes(fig, x, y, w, h):
    return fig.add_axes(np.array([x, y, w, h]) / np.tile(72 * fig.get_size_inches(), 2))


def plate(w, h):
    fig = plt.figure(figsize=(w / 72, h / 72), dpi=144)
    art = axes(fig, 0, 0, w, h)
    art.set(xlim=(0, w), ylim=(0, h), aspect='equal')
    art.axis('off')
    return fig, art


def text(ax, x, y, s, size=8, col=INK, ha='center', **kw):
    return ax.text(x, y, s, color=col, ha=ha, va='center', fontsize=size, zorder=60, **kw)


def panel(ax, x, y, letter):
    return text(ax, x, y, '(' + letter + ')', 10.0, ha='left')


def red_arrow(ax, p, q, col=RED_ARROW, lw=1.05, scale=4.6, z=22, alpha=1.0, halo=True):
    if halo:
        bg = FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=scale + 0.5,
                             color='white', lw=lw + 0.85, shrinkA=0, shrinkB=0,
                             zorder=z - 1, alpha=0.82 * alpha)
        ax.add_patch(bg)
    a = FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=scale, color=col, lw=lw,
                        shrinkA=0, shrinkB=0, zorder=z, alpha=alpha)
    ax.add_patch(a)
    return a


def line_bands(ax, x, E, S, lim, width, points=False):
    good = np.diff(x) > 1e-10
    norm = colors.Normalize(-lim, lim)
    for e, s in zip(E.T, S.T):
        p = np.c_[x, e]
        seg = np.stack([p[:-1], p[1:]], axis=1)[good]
        ink = LineCollection(seg, cmap=SPIN, norm=norm, linewidths=width, capstyle='round')
        ink.set_array(((s[:-1] + s[1:]) * 0.5)[good])
        ax.add_collection(ink)
        if points:
            ax.scatter(x, e, c=s, s=1.25 if len(x) > 20 else 1.9, lw=0, cmap=SPIN, norm=norm, zorder=3)
    ax.set_xlim(x[0], x[-1])
    ax.tick_params(axis='y', right=True)


def parse_cops3_moments(n=56):
    out = COPS3_OUTCAR.read_text(errors='ignore')
    res = []
    for tag in ('magnetization (x)', 'magnetization (y)', 'magnetization (z)'):
        idx = out.rfind(tag)
        vals = []
        for line in out[idx:].splitlines()[4:]:
            parts = line.split()
            if len(parts) == 5 and parts[0].isdigit():
                vals.append(float(parts[4]))
                if len(vals) == n:
                    break
        res.append(vals)
    return np.array(res).T  # shape (56, 3)


def extract_cops3_60_contours(E_target, band_list):
    df = pd.read_csv(COPS3_N96)
    A = np.loadtxt(COPS3_N96.parents[2]/'source_vasp/POSCAR',skiprows=2,max_rows=2)[:,:2]
    assert abs(np.linalg.det(A)-120.6400475406)<1.e-6
    t=df.groupby('band').energy_eV.agg(['min','max','count'])
    cut=t[(t['min']<E_target)&(t['max']>E_target)]
    assert list(cut.index)==list(band_list) and (cut['count']==96**2).all()
    print(cut, 'VBM', t.loc[384,'max'], 'CBM',t.loc[385,'min'])
    Brec = 2 * np.pi * np.linalg.inv(A).T
    pts = np.array([i * Brec[0] + j * Brec[1] for i in range(-2, 3) for j in range(-2, 3)])
    vor = Voronoi(pts)
    verts = vor.vertices[vor.regions[vor.point_region[12]]]
    verts = verts[np.argsort(np.arctan2(verts[:, 1], verts[:, 0]))]

    u = np.sort(df['kx_frac'].unique())
    v = np.sort(df['ky_frac'].unique())
    u_ext = np.append(u, u[0] + 1.0)
    v_ext = np.append(v, v[0] + 1.0)

    segs_all, sz_all = [], []
    for b in band_list:
        sub = df[df['band'] == b]
        if len(sub) != 96 * 96:
            continue
        if sub['energy_eV'].min() > E_target or sub['energy_eV'].max() < E_target:
            continue
        iu = np.searchsorted(u, sub['kx_frac'].values)
        iv = np.searchsorted(v, sub['ky_frac'].values)
        assert len(set(zip(iu,iv)))==96**2
        Eg = np.empty((97, 97))
        Sg = np.empty((97, 97))
        Eg[iu, iv] = sub['energy_eV'].values
        Sg[iu, iv] = sub['sz'].values
        Eg[-1, :-1] = Eg[0, :-1]; Eg[:-1, -1] = Eg[:-1, 0]; Eg[-1, -1] = Eg[0, 0]
        Sg[-1, :-1] = Sg[0, :-1]; Sg[:-1, -1] = Sg[:-1, 0]; Sg[-1, -1] = Sg[0, 0]
        interp_s = RegularGridInterpolator((u_ext, v_ext), Sg, bounds_error=False, fill_value=np.nan)
        fig_tmp, ax_tmp = plt.subplots()
        cs = ax_tmp.contour(u_ext, v_ext, Eg.T, levels=[E_target])
        plt.close(fig_tmp)
        for col in cs.collections:
            for path in col.get_paths():
                uv = path.vertices
                if len(uv) < 2:
                    continue
                # Clamp only floating-point roundoff at periodic boundaries.
                bounded = np.clip(uv, [u_ext[0], v_ext[0]], [u_ext[-1], v_ext[-1]])
                assert np.max(np.abs(uv - bounded)) < 1e-12
                sz_pts = interp_s(bounded)
                assert np.isfinite(sz_pts).all()
                for su in (-1, 0, 1):
                    for sv in (-1, 0, 1):
                        kc = (uv + [su, sv]) @ Brec
                        segs_all.append(np.stack([kc[:-1], kc[1:]], axis=1))
                        sz_all.append(0.5 * (sz_pts[:-1] + sz_pts[1:]))
    return verts, np.concatenate(segs_all), np.concatenate(sz_all)


def save(fig,name):
    fig.canvas.draw()
    for ax in fig.axes:
        b=ax.get_tightbbox(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
        assert b.x0>=-0.001 and b.y0>=-0.001 and b.x1<=1.001 and b.y1<=1.001, b
    fig.savefig(OUT/(name+'.pdf'))
    plt.close(fig)
    subprocess.run(['pdftoppm','-singlefile','-r','240','-png',str(OUT/(name+'.pdf')),str(OUT/name)],check=True)

def bar(fig,x,y,w,h,lim,fs=7.5):
    cax=axes(fig,x,y,w,h)
    cb=fig.colorbar(plt.cm.ScalarMappable(norm=colors.Normalize(-lim,lim),cmap=SPIN),cax=cax,orientation='horizontal',ticks=[-lim,0,lim])
    cb.solids.set_rasterized(False); cb.solids.set_edgecolor('face'); cb.outline.set_linewidth(.42)
    cb.ax.tick_params(length=1.6,pad=1.6,labelsize=fs)
    cb.ax.set_xticklabels([f'−{lim:g}','0',f'{lim:g}'])

def sm():
    fig,a=plate(480,151)
    v,seg,sz=extract_cops3_60_contours(-1.25,range(365,369))
    print('W contours',sz.min(),sz.max())
    text(a,3,143,'(a)',10.5,ha='left'); text(a,80,143,r'CoPS$_3$ ($60^\circ$, $\mu=-1.25$ eV)',10)
    ax=axes(fig,6,31,134,103);ax.axis('off');ax.set_aspect('equal')
    poly=Polygon(v,fc='none',ec=INK,lw=.8,zorder=5,clip_on=False);ax.add_patch(poly)
    r=np.linalg.norm(v,axis=1).max();inside=(np.linalg.norm(seg,axis=2).min(1)<r*1.04)
    lc=LineCollection(seg[inside],cmap=SPIN,norm=colors.Normalize(-.2,.2),linewidths=1.45,capstyle='round')
    lc.set_array(sz[inside]);lc.set_clip_path(poly);ax.add_collection(lc)
    ax.set(xlim=(-1.1*r,1.1*r),ylim=(-.9*r,.9*r));ax.plot(0,0,'o',ms=2,color=INK)
    text(ax,.06*r,-.08*r,r'$\Gamma$',9,ha='left');bar(fig,43,18,77,5,.2,9)
    text(a,22,20,r'$s_z^{\rm W}$',10.5)
    for x0,tag,edge,lim,yl in [(190,'b','valence',(-1.2,-.75),(-10,15)),(354,'c','conduction',(1.45,2),(-2.7,15.8))]:
        ax=axes(fig,x0,32,120,99)
        text(a,x0-22,143,'('+tag+')',10.5,ha='left'); text(a,x0+60,143,r'CoPS$_3$: '+edge+' edge',10)
        ax.axvspan(-.835369061,1.547618875,color='#ebf0f5',lw=0);ax.axhline(0,color='#777f86',lw=.45)
        for mesh in (96,48):
            df=pd.read_csv(COPS3_N96.parents[1]/('n'+str(mesh))/'scan.csv').sort_values('mu_eV')
            assert len(df)==154 and np.isfinite(df[['mu_eV','chi_zx_perA','chi_zy_perA']].values).all()
            for j,c,ls,m in [('x',B,'--','s'),('y',R,'-','o')]:
                kw=dict(ls=ls,lw=1.05,label='$C_{z'+j+'}$') if mesh==96 else dict(ls='none',marker=m,ms=2.8,mfc='white',mew=.65)
                ax.plot(df.mu_eV,df['chi_z'+j+'_perA']*1e5,color=c,**kw)
        ax.set(xlim=lim,ylim=yl,xticks=[-1.2,-1,-.8] if tag=='b' else [1.5,1.7,1.9])
        ax.set_xlabel(r'$\mu$ (eV)',size=10);ax.set_ylabel(r'$10^5\,C_{zj}$ (Å$^{-1}$)',size=10)
        ax.tick_params(right=True,top=True,labelsize=9);ax.legend(loc='upper right',frameon=False,ncol=2,fontsize=8.5,handlelength=1.55,handletextpad=.5,columnspacing=1)
    save(fig,'S5_bilayers')

MN=BASE/'materials/MnPSe3/twist/21.79'

def co_data():
    for row in json.loads((paw.DATA/'source_manifest.json').read_text())['sources']:
        if row['snapshot'] in ['cops3_POSCAR','cops3_xg.tsv.gz','cops3_gx.tsv.gz']:
            p=paw.DATA/row['snapshot']; raw=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()
            assert hashlib.sha256(raw).hexdigest()==row.get('sha256_uncompressed',row.get('sha256_snapshot'))
    co=paw.poscar('cops3_POSCAR');l,r=[paw.totals(f'cops3_{k}.tsv.gz') for k in ['xg','gx']]
    assert np.allclose(l[-1,:2128,5],r[0,:2128,5],atol=1.01e-8,rtol=0)
    assert np.array_equal(l[-1,:2128,10],r[0,:2128,10])
    data=paw.band_data(np.concatenate([l,r[1:]]),co);print(data['info'])
    assert data['info']['path_endpoints_fractional']==[[-.5,0.,0.],[.5,0.,0.]]
    return co,parse_cops3_moments(),(data['x'],data['E'][:,:2128],data['S'][:,:2128],['−X',r'$\Gamma$','X'])

def mn_cell():
    g=paw.poscar(MN/'POSCAR');g['layers']=(g['cart'][:,2]>12.5).astype(int);g['centers']=g['centers'].reshape(2,2).mean(1)
    m=np.loadtxt(MN/'magmom_report.txt',skiprows=4,max_rows=28,usecols=(5,6,7))
    assert np.allclose(np.linalg.norm(m,axis=1),4.5) and np.array_equal(g['layers'][:28],np.repeat([0,1],14))
    return g,m

def mn_data(tsv,endpoint,labels):
    g,m=mn_cell()
    assert tsv.open().readline().strip().split()== '# ik band u v path_A^-1 E-EF_eV Sz_hbar absSz_hbar'.split()
    d=np.loadtxt(tsv); assert np.isfinite(d).all() and np.allclose(abs(d[:,6]),d[:,7])
    nk,nb=d[:,:2].max(0).astype(int);d=d[np.lexsort((d[:,1],d[:,0]))].reshape(nk,nb,8)
    assert np.all(d[:,:,0]==np.arange(1,nk+1)[:,None]) and np.all(d[:,:,1]==np.arange(1,nb+1))
    assert np.all(d[:,:,2:5]==d[:,:1,2:5]);q=d[:,0,2:4];x=d[:,0,4]
    assert np.allclose(q[[0,-1]],[endpoint,-np.array(endpoint)],atol=1e-7)
    assert np.allclose(np.diff(x),np.linalg.norm(np.diff(q,axis=0)@(2*np.pi*np.linalg.inv(g['lat'][:2,:2]).T),axis=1),atol=1e-7)
    e=d[:,:,5];s=d[:,:,6];v=e[:,:1008].max();assert e[:,1008:].min()>v
    print('Mn VBM relative to file zero',v, 'path length',x[-1], 'endpoints',q[[0,-1]])
    i,j=np.where(np.linalg.norm(q,axis=1)<1e-7)[0];assert j==i+1 and x[i]==x[j]
    print('Mn Gamma seam all, valence window',abs(e[i]-e[j]).max(),abs(e[i,976:1008]-e[j,976:1008]).max())
    return g,m,(x,e[:,:1008]-v,s[:,:1008],labels)

def mn_k():
    p=MN/'band/verified_635516';g,m=mn_cell()
    assert (p/'POSCAR').read_bytes()==(MN/'POSCAR').read_bytes()
    for manifest in ('source.sha256','derived.sha'):
        for line in (p/manifest).read_text().splitlines():
            h,f=line.split()
            if f in ('PROCAR','PROCAR.gz'):continue  # raw projection audit by the receiving agent
            assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h
    file=p/'bands_signed.tsv'
    assert hashlib.sha256(file.read_bytes()).hexdigest()=='f28394b9f72a5b2cea5bb4376194d96b2c21a948936fb773f905aff28248e5ed'
    assert file.open().readline().split()=='# path band E-EF_eV Sz_hbar'.split()
    d=np.loadtxt(file).reshape(20,1216,4);x=d[:,0,0];e=d[:,:,2];s=d[:,:,3]
    assert np.isfinite(d).all() and np.all(d[:,:,1]==np.arange(1,1217)) and np.all(d[:,:,0]==x[:,None])
    assert np.array_equal(s.ravel(),np.loadtxt(p/'Sz.dat'))
    ef=float((p/'OUTCAR').read_text().split('E-fermi :')[-1].split()[0]);v=e[:,:1008].max()
    eig=iter(line.split() for line in (p/'EIGENVAL').read_text().splitlines()[6:] if line.strip())
    tot=iter(line.split() for line in (p/'totals.dat').read_text().splitlines()[2:] if line.strip())
    q=[]
    for i in range(20):
        q.append(list(map(float,next(eig)[:3])));assert int(next(tot)[1])==i+1
        for j in range(1216):
            er=next(eig);pr=next(tot);assert int(er[0])==int(pr[1])==j+1 and (float(er[2])>.5)==(j<1008)
            assert abs(float(er[1])-ef-e[i,j])<1e-8 and abs(float(pr[4])-float(er[1]))<1.1e-6
            for _ in range(4):
                row=next(tot);assert row[0]=='tot'
            assert float(row[-1])/2==s[i,j]
    q=np.array(q);assert np.allclose(q,(1-x[:,None])*np.array([1/3,1/3,0]),atol=1e-7,rtol=0)
    assert np.allclose(x,np.r_[np.linspace(0,1,10),np.linspace(1,2,10)]) and x[9]==x[10]
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0)@(2*np.pi*np.linalg.inv(g['lat']).T),axis=1))]
    print('K EF, relative VBM, absolute VBM, path length',ef,v,v+ef,dist[-1]);print('K Gamma seam all, plotted',abs(e[9]-e[10]).max(),abs(e[9,979:1008]-e[10,979:1008]).max())
    return g,m,(dist,e[:,:1008]-v,s[:,:1008],['K',r'$\Gamma$','K′'])

def mn_comparison(cuts):
    lim=max(abs(s[e>=-.25]).max() for k,e,s,labels in cuts)
    fig,a=plate(402,166)
    for ix,(k,e,s,labels) in enumerate(cuts):
        gaps=np.diff(e,axis=1)*1000;gap=np.minimum(np.c_[np.full(len(k),np.inf),gaps],np.c_[gaps,np.full(len(k),np.inf)])
        for threshold in (0,1,5):
            mask=(e>=-.25)&(gap>=threshold);peak=abs(s[mask]).max();ij=np.argwhere(mask&(abs(s)==peak))
            print(labels[0],'>= meV',threshold,'peak',peak,'ik band E-rel sz gap(meV)',[(i+1,j+1,e[i,j],s[i,j],gap[i,j]) for i,j in ij])
        panel(a,4+195*ix,157,'ab'[ix]);text(a,118+182*ix,157,[r'$K=(1/3,1/3)$',r'$Q=(1/3,2/3)$'][ix],10)
        ax=axes(fig,35+182*ix,40,168,107);ids=e.max(0)>=-.25
        line_bands(ax,k,e[:,ids],s[:,ids],lim,.83,points=True)
        ax.set_xlim(-.012*k[-1],1.012*k[-1]);ax.axvline(k[9],color='#999da3',lw=.48,zorder=0)
        ax.set_xticks(k[[0,9,-1]],labels);ax.set(ylim=(-.25,.011),yticks=[-.25,-.2,-.15,-.1,-.05,0]);ax.tick_params(labelsize=8.6)
        if not ix:ax.set_ylabel(r'$E-E_{\rm VBM}$ (eV)',size=9.5)
        else:ax.tick_params(labelleft=False)
    bar(fig,137,15,150,5,lim,8.6);text(a,115,18,r'$s_z^{\rm PAW}$',9.5)
    save(fig,'S5_MnPSe3')


def render_with_arrows(g, neigh, co, top, arrows=(), tilt=0):
    """Orthographic ball-and-stick renderer with depth-buffered 3D moment arrows.

    The atoms, bonds and arrow shafts/cones share one analytic depth buffer, so
    arrows are occluded by atoms and bonds where they are behind them, instead
    of being a flat Matplotlib overlay.
    """
    pts, bonds, camera = lattice.display(g, neigh, co, top)
    if tilt:
        a, b = np.deg2rad([18, tilt])
        c, s = np.cos(a), np.sin(a)
        u, v = np.cos(b), np.sin(b)
        turn = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]) @ np.array(
            [[1, 0, 0], [0, u, v], [0, -v, u]]
        )
        camera = camera @ turn
        pts = {k: xyz @ turn for k, xyz in pts.items()}
    xy = np.array(list(pts.values()))
    species = g['species']
    lo = xy[:, :2].min(0) - .8
    hi = xy[:, :2].max(0) + .8
    origin = (lo + hi) / 2
    if not top and not tilt:
        origin[1] = np.mean(g['centers'])
    span = 2 * np.maximum(hi - origin, origin - lo)
    scale = 1700 / span[0]
    w, h = np.ceil(span * scale).astype(int)
    depth = np.full((h, w), -np.inf, np.float32)
    pix = np.zeros((h, w, 4), np.uint8)

    def primitive(p, r, colour, q=None, dim=True):
        m = p if q is None else q
        a, b = np.floor((np.minimum(p, m)[:2] - r) * scale).astype(int)
        c, d = np.ceil((np.maximum(p, m)[:2] + r) * scale).astype(int)
        y, x = np.ogrid[b:d, a:c]
        x = (x + .5) / scale - p[0]
        y = (y + .5) / scale - p[1]
        if q is None:
            nx, ny = x / r, y / r
            u = 1 - nx * nx - ny * ny
            nz = np.sqrt(np.maximum(0, u))
            z = p[2] + r * nz
            inside = u >= 0
        else:
            dx, dy, dz = q - p
            length = np.hypot(dx, dy)
            if length < 1.e-7:
                return
            ux, uy = dx / length, dy / length
            along = x * ux + y * uy
            across = (y * ux - x * uy) / r
            sn = dz / np.linalg.norm(q - p)
            cs = length / np.linalg.norm(q - p)
            out = np.sqrt(np.maximum(0, 1 - across * across))
            nx = -across * uy - sn * out * ux
            ny = across * ux - sn * out * uy
            nz = cs * out
            t = (along + sn * r * out) / length
            z = p[2] + dz * t + r * nz
            inside = (np.abs(across) <= 1) & (t >= 0) & (t <= 1)
        old = depth[b:d, a:c]
        front = inside & (z > old)
        if not front.any():
            return
        old[front] = z[front]
        tone, shine = lattice.shade(nx, ny, nz)
        rgb = tone[front, None] * colour + shine[front, None]
        if dim and co and top and p[2] < np.mean(g['centers']):
            rgb = .74 * rgb + .26
        tile = pix[b:d, a:c]
        tile[front, :3] = np.uint8(np.clip(rgb * 255, 0, 255))
        tile[front, 3] = 255

    center = np.r_[origin - span / 2, 0]
    p = {k: v - center for k, v in pts.items()}
    for s, t in bonds:
        mid = (p[s] + p[t]) / 2
        for k in (s, t):
            color = .38 * np.array(colors.to_rgb(lattice.INK[species[k[0]]])) + .62 * np.array(
                [.70, .71, .75]
            )
            primitive(p[k], .105 if co else .136, color, mid)
    for k, pos in p.items():
        elem = species[k[0]]
        primitive(pos, lattice.RAD[elem], np.array(colors.to_rgb(lattice.INK[elem])))

    # 3D moment arrows: shaft + tapered cone, with the same depth buffer as atoms.
    for pos, moment, color, length, upper in arrows:
        pos = np.asarray(pos, dtype=float) - center
        moment = np.asarray(moment, dtype=float)
        norm = np.linalg.norm(moment)
        if norm < 1.e-8 or length <= 0:
            continue
        d = moment / norm
        head_len = .30 * length
        shaft_len = length - head_len
        # The shaft (cylinder), excluding the cone, is exactly bisected by
        # the atom center: -shaft_len/2 ... +shaft_len/2 along the moment.
        back = pos - .5 * shaft_len * d
        front = pos + .5 * shaft_len * d
        tip = front + head_len * d
        # Arrows are deliberately thicker than atom bonds; lower moments get
        # an extra 15% core width so they stay legible below the top layer.
        width = 1.0 if upper else 1.15
        shaft_r = .140 * width
        head_r = .360 * width
        primitive(back, shaft_r, color, front, dim=False)
        nseg = 32
        for k in range(nseg):
            t0, t1 = k / nseg, (k + 1) / nseg
            r = head_r * (1. - t0)
            primitive(front + head_len * t0 * d, r, color, front + head_len * t1 * d, dim=False)

    layer = Image.fromarray(pix[::-1])
    layer = layer.resize((w // 2, h // 2), Image.LANCZOS)
    return layer, span, origin, camera

def structure(a,x,geom,m,co):
    lattice.OUT=OUT/('Co' if co else 'Mn');lattice.OUT.mkdir(exist_ok=True)
    lattice.CUTOFF.update({('Mn','Se'):2.95,('P','Se'):2.6});lattice.INK.update(Co='#1B9E4F',P='#7D647E',Mn='#9554d2',Se='#47ba83');lattice.RAD.update(Mn=.60,Se=.45)
    nb=lattice.crystal(geom,'CoPS3_81p8' if co else 'MnPSe3_21p79');counts=np.bincount(nb[0]);assert np.all(counts[:len(m)]==6) and np.all(counts[2*len(m):]==3)
    if not co:
        # Rotate the projected long diagonal onto the horizontal axis.
        ang=np.deg2rad(-60);c,s=np.cos(ang),np.sin(ang);turn=np.array([[c,s,0],[-s,c,0],[0,0,1]])
        geom=dict(geom,lat=geom['lat']@turn,cart=geom['cart']@turn);m=m@turn
    # Integrated 3D arrows: positions and moments are passed in camera coordinates.
    # Lengths were chosen to match the previous 2D arrow footprints at this scale.
    # Long enough that both shaft ends protrude clearly beyond the atom sphere;
    # the shaft (without the cone) remains exactly bisected at the atom centre.
    arrow_len = 4.0 if co else 4.2
    arrows=[]
    _,_,camera0=lattice.display(geom,nb,True,True)
    for k,moment in enumerate(m):
        pos=geom['cart'][k]
        upper=bool(geom['layers'][k])
        arrows.append((pos@camera0, moment@camera0, np.array(colors.to_rgb(RED_ARROW if upper else '#0000FF')), arrow_len, upper))
    layer,span,origin,camera=render_with_arrows(geom,nb,True,True,arrows=arrows)
    scale=min(115/span[0],79/span[1]);dx,dy=span*scale/2;y=149
    a.imshow(np.asarray(layer),extent=(x-dx,x+dx,y-dy,y+dy),interpolation='none',zorder=4)
    cell=(geom['lat']@camera)[:2,:2];corner=np.array([[0,0],cell[0],cell.sum(0),cell[1],[0,0]])
    a.plot(*((corner-origin)*scale+[x,y]).T,color='#3e4046',lw=.6,ls=(0,(3,1.7)),zorder=5)

    # Atom-species key sits immediately to the right of the panel letter,
    # on the same line, so it does not create a separate blank row.
    for j,atom in enumerate(('Co','P','S') if co else ('Mn','P','Se')):
        xx=x-40+j*25
        lattice.ball(a,xx,191.0,6,lattice.INK[atom])
        text(a,xx+4.7,191.0,atom,10.0,ha='left')

def mainplate(mn,name):
    fig,a=plate(244,213)
    for ix,(g,m,(k,e,s,labels)) in enumerate((co_data(),mn)):
        mid=61+122*ix;panel(a,2+122*ix,191.0,'ac'[ix])
        structure(a,mid,g,m,ix==0)
        ids=e.max(0)>=-.25;peak=abs(s[e>=-.25]).max();print('Ranks, peak',np.where(ids)[0][[0,-1]]+1,peak)
        x=32+106*ix;panel(a,2+129*ix,89,'bd'[ix]);ax=axes(fig,x,14,73,65)
        line_bands(ax,k,e[:,ids],s[:,ids],peak,.65,points=True)
        if name=='fig3_K':ax.set_xlim(-.015*k[-1],1.015*k[-1])
        ax.axvline(k[len(k)//2],color='#999da3',lw=.48,zorder=0)
        ax.set_xticks([0,k[len(k)//2],k[-1]],labels)
        ax.set(ylim=(-.25,.011),yticks=[-.25,-.2,-.15,-.1,-.05,0])
        if not ix:ax.set_yticklabels(['−0.25','−0.20','−0.15','−0.10','−0.05','0']);ax.set_ylabel(r'$E-E_f$ (eV)')
        else:ax.tick_params(labelleft=False)
        cax=axes(fig,x+76,23.5,4,46)
        cb=fig.colorbar(plt.cm.ScalarMappable(norm=colors.Normalize(-peak,peak),cmap=SPIN),
                        cax=cax,orientation='vertical',ticks=[-peak,peak])
        cb.solids.set_rasterized(False);cb.solids.set_edgecolor('face');cb.outline.set_linewidth(.42)
        cb.ax.tick_params(length=0,pad=1.8,labelsize=10)
        cb.ax.set_yticklabels([r'$-$',r'$+$'])
        text(a,x+78,77,r'$s_z$',9)
    save(fig,name)

if __name__=='__main__':
    if 'sm' in sys.argv:sm()
    if 'archive' in sys.argv or 'K' in sys.argv:
        old=OUT/'archive/bands.tsv';assert hashlib.sha256(old.read_bytes()).hexdigest()==(OUT/'archive.sha256').read_text().splitlines()[6].split()[0]
        qcut=mn_data(old,[1/3,2/3],['Q',r'$\Gamma$','−Q'])
        if 'archive' in sys.argv:mainplate(qcut,'fig3_ARCHIVE_Q')
        if 'K' in sys.argv:
            kcut=mn_k();mn_comparison((kcut[2],qcut[2]));mainplate(kcut,'fig3_K')
