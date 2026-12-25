import numpy as np,cv2
r=np.random.default_rng(3)
def fbm(w,h):
    o=np.zeros((h,w),np.float32);a=1
    for k in (4,8,16,32,64,128): o+=a*cv2.resize(r.random((k*h//w+2,k+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);a*=.55
    return (o-o.min())/(o.max()-o.min())
for i in (1,2):
    n=fbm(1300,700); y,x=np.mgrid[0:700,0:1300]; m=np.clip(1.0-np.hypot((x-650)/650,(y-350)/350),0,1)**.8
    a=np.clip((n-.38)*2.3,0,1)*m; g=np.clip(140+110*fbm(1300,700),0,255); im=np.dstack([g,g,g,a*255]).astype(np.uint8); cv2.imwrite(f'smoke{i}.png',im)
d=np.zeros((1920,1080,4),np.uint8); d[...,:3]=255
for _ in range(260):
    c=(int(r.integers(1080)),int(r.integers(1920))); cv2.circle(d,c,int(r.integers(1,4)),(230,240,255,int(r.integers(60,190))),-1,cv2.LINE_AA)
for _ in range(12):
    c=np.array([r.integers(1080),r.integers(1920)]); p=[c]; v=r.normal(size=2)*8
    for k in range(9): v+=r.normal(size=2)*4; p.append(p[-1]+v)
    cv2.polylines(d,[np.array(p).astype(np.int32)],False,(235,240,250,110),1,cv2.LINE_AA)
cv2.imwrite('dust.png',d)
