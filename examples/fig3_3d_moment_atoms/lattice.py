"""Orthographic ball-and-stick artwork. Positions are in Å. Atom sizes are visual only.
The P1 CIFs are the complete source cells, not the periodic display cutouts.
"""
from pathlib import Path
from functools import lru_cache
import numpy as np
from ase import Atoms
from ase.io import read
from ase.neighborlist import neighbor_list
from matplotlib.colors import to_rgb
from PIL import Image

OUT=Path(__file__).resolve().parent
INK={'Co':'#2462eb','P':'#ef5331','S':'#ffdd13','Cr':'#9745d4','Cl':'#34c744'}
RAD={'Co':.57,'P':.43,'S':.40,'Cr':.69,'Cl':.53}
CUTOFF={('Co','S'):2.7,('P','S'):2.3,('P','P'):2.4,('Cr','Cl'):2.7}


def crystal(geom,name):
    a=Atoms(geom['species'].tolist(),cell=geom['lat'],scaled_positions=geom['frac'],pbc=True)
    # Older ASE defaults to six significant digits for the cell; keep the full precision.
    cf=OUT/(name+'.cif')
    tags='length_a length_b length_c angle_alpha angle_beta angle_gamma'.split()
    with cf.open('w') as f:
        print('data_'+name, file=f)
        for key,value in zip(tags,a.cell.cellpar()): print('_cell_'+key,format(value,'.13f'),file=f)
        print("_symmetry_space_group_name_H-M 'P 1'\n_symmetry_Int_Tables_number 1",file=f)
        print("loop_\n_symmetry_equiv_pos_as_xyz\n'x, y, z'",file=f)
        print('loop_\n_atom_site_label\n_atom_site_type_symbol\n_atom_site_fract_x\n_atom_site_fract_y\n_atom_site_fract_z\n_atom_site_occupancy',file=f)
        for k,(el,r) in enumerate(zip(geom['species'],geom['frac']),1):
            print(el+str(k),el,*[format(x,'.13f') for x in r],1,file=f)
    check=read(str(cf));assert a.get_chemical_symbols()==check.get_chemical_symbols()
    np.testing.assert_allclose(a.cell.cellpar(),check.cell.cellpar(),atol=1e-7)
    df=a.get_scaled_positions()-check.get_scaled_positions()
    assert abs(df-df.round()).max()<1e-7
    i,j,shift=neighbor_list('ijS',a,CUTOFF)
    # No link between different sheets or across the vacuum.
    assert not shift[:,2].any() and (geom['layers'][i]==geom['layers'][j]).all()
    counts=np.bincount(i,minlength=len(a))
    for element,coord in [('P',4),('S',3),('Co',6),('Cr',6),('Cl',2)]:
        assert (counts[geom['species']==element]==coord).all()
    print(name,len(a),'atoms;',len(i)//2,'intralayer bonds/cell including periodic images')
    return i,j,shift


def display(g,neighbors,co,top):
    i,j,shift=neighbors
    if co:
        # The two sheets of the complete moiré cell + boundary ligands.
        sites={(k,0,0) for k in range(len(g['cart']))}
        along=[0,-1,0]
    else:
        # Cr sheets are crystallographically coincident in plan view. Repeat in plane
        # to show complete CrCl6 environments. No supercell is written into the CIF.
        sites=set();along=[1,0,0]
        for m in range(-2,3):
            for n in range(-2,3):
                xyz=g['cart']+np.array([m,n,0])@g['lat']
                ok=(g['species']=='Cr') & (abs(xyz[:,0])<=6.1) & (abs(xyz[:,1])<3.6)
                if top:ok &= g['layers']==0
                sites.update((int(k),m,n) for k in np.where(ok)[0])
    bonds=set()
    for k,m,n in sorted(sites):
        for t in np.where(i==k)[0]:
            nxt=(int(j[t]),m+shift[t,0],n+shift[t,1])
            bonds.add(tuple(sorted(((k,m,n),nxt))))
    sites.update(pt for pair in bonds for pt in pair)
    up=([1,0,0] if co else [0,1,0]) if top else [0,0,1]
    camera=np.array([along,up,np.cross(along,up)]).T
    points={p:(g['cart'][p[0]]+[p[1],p[2],0]@g['lat'])@camera for p in sorted(sites)}
    return points,sorted(bonds),camera


def shade(nx,ny,nz):
    diffuse=np.maximum(0,-.45*nx+.54*ny+.71*nz)
    spec=np.maximum(0,-.245*nx+.293*ny+.924*nz)
    intensity=.24+.73*diffuse+.14*nz
    return intensity,.67*spec**42+.12*spec**8


@lru_cache(None)
def pearl(color):
    y,x=np.mgrid[1:-1:160j,-1:1:160j];r2=x*x+y*y
    tone,shine=shade(x,y,np.sqrt(np.maximum(0,1-r2)))
    rgb=np.array(to_rgb(color))*tone[:,:,None]+shine[:,:,None]
    return np.uint8(255*np.dstack((rgb.clip(0,1),(r2<=1))))


def ball(ax,x,y,d,color,order=6):
    ax.imshow(pearl(color),extent=[x-d/2,x+d/2,y-d/2,y+d/2],interpolation='none',zorder=order)


def render(g,neigh,co,top,tilt=0):
    pts,bonds,camera=display(g,neigh,co,top)
    if tilt:
        a,b=np.deg2rad([18,tilt]);c,s=np.cos(a),np.sin(a);u,v=np.cos(b),np.sin(b)
        turn=np.array([[c,0,s],[0,1,0],[-s,0,c]])@np.array([[1,0,0],[0,u,v],[0,-v,u]])
        camera=camera@turn
        pts={k:xyz@turn for k,xyz in pts.items()}
    xy=np.array(list(pts.values()));species=g['species']
    # Include the projected unit cell and its periodic partners in the bounding box.
    lo=xy[:,:2].min(0)-.8;hi=xy[:,:2].max(0)+.8
    origin=(lo+hi)/2
    if not top and not tilt:origin[1]=np.mean(g['centers'])
    span=2*np.maximum(hi-origin,origin-lo)
    scale=1700/span[0];w,h=np.ceil(span*scale).astype(int)
    # Supersampled analytic depth buffer: front surface of each sphere or cylinder.
    depth=np.full((h,w),-np.inf,np.float32)
    pix=np.zeros((h,w,4),np.uint8)
    def primitive(p,r,colour,q=None):
        m=p if q is None else q
        a,b=np.floor((np.minimum(p,m)[:2]-r)*scale).astype(int)
        c,d=np.ceil((np.maximum(p,m)[:2]+r)*scale).astype(int)
        y,x=np.ogrid[b:d,a:c];x=(x+.5)/scale-p[0];y=(y+.5)/scale-p[1]
        if q is None:
            nx,ny=x/r,y/r;u=1-nx*nx-ny*ny
            nz=np.sqrt(np.maximum(0,u));z=p[2]+r*nz;inside=u>=0
        else:
            dx,dy,dz=q-p;length=np.hypot(dx,dy)
            if length<1.e-7:return  # hidden inside the end atoms
            ux,uy=dx/length,dy/length
            along=x*ux+y*uy;across=(y*ux-x*uy)/r
            sn=dz/np.linalg.norm(q-p);cs=length/np.linalg.norm(q-p)
            out=np.sqrt(np.maximum(0,1-across*across))
            nx=-across*uy-sn*out*ux;ny=across*ux-sn*out*uy;nz=cs*out
            t=(along+sn*r*out)/length;z=p[2]+dz*t+r*nz
            inside=(np.abs(across)<=1)&(t>=0)&(t<=1)
        old=depth[b:d,a:c];front=inside&(z>old)
        if not front.any():return
        old[front]=z[front]
        tone,shine=shade(nx,ny,nz)
        rgb=tone[front,None]*colour+shine[front,None]
        if co and top and p[2]<np.mean(g['centers']):rgb=.74*rgb+.26
        tile=pix[b:d,a:c];tile[front,:3]=np.uint8(np.clip(rgb*255,0,255));tile[front,3]=255
    center=np.r_[origin-span/2,0];p={k:v-center for k,v in pts.items()}
    for s,t in bonds:
        mid=(p[s]+p[t])/2
        for k in (s,t):
            color=.38*np.array(to_rgb(INK[species[k[0]]]))+.62*np.array([.70,.71,.75])
            primitive(p[k],.105 if co else .136,color,mid)
    for k,pos in p.items():
        elem=species[k[0]];primitive(pos,RAD[elem],np.array(to_rgb(INK[elem])))
    name=('CoPS3_81p8' if co else 'CrCl3_120spin')+('_oblique' if tilt else ('_top' if top else '_side'))
    layer=Image.fromarray(pix[::-1]);layer.save(OUT/(name+'.png'))
    layer=layer.resize((w//2,h//2),Image.LANCZOS)
    return layer,span,origin,camera


def place(ax,g,neigh,co,top,x,y,width,height):
    layer,span,origin,camera=render(g,neigh,co,top)
    scale=min(width/span[0],height/span[1]);dx,dy=span*scale/2
    ax.imshow(np.asarray(layer),extent=(x-dx,x+dx,y-dy,y+dy),interpolation='none',zorder=4)
    if top:
        # Show the original (not repeated) unit cell in the basal plane.
        cell=(g['lat']@camera)[:2,:2]
        corner=np.array([[0,0],cell[0],cell.sum(0),cell[1],[0,0]])
        offset=origin if co else np.zeros(2)
        ax.plot(*((corner-offset)*scale+[x,y]).T,color='#34373a',lw=.48,ls=(0,(3,1.7)),zorder=3)
    else:
        return y+(g['centers']-origin[1])*scale
