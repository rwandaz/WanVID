// raster.c — rasterizer kecil untuk skill fyp5 (turunan mesin build).
// argv: W H LEVELS DITHER  (fyp5: LEVELS 4, DITHER 0 -> bayangan kartun pita bersih, tanpa pixel-art)
// Baca dari stdin per frame:  int32 ntri, float32 vp[16] (row-major), float32 light[3], float32 campos[3]
// lalu ntri x 29 float: 3 x (px py pz nx ny nz), r g b (0..1), id, spec, 3 x (u v)
// spec < -0.5 = mode data (air): keluaran rgb = (u, v, hadap) tanpa bayangan, untuk shader air di Python
// Tulis ke stdout: W*H*3 rgb (uint8), W*H id (uint16, 0 = kosong), W*H depth (float32), W*H*3 normal (int8)
// Bayangan berpita (toon 5 tingkat) + dither Bayer 4x4 -> tampilan pixel-art.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#ifdef _WIN32
#include <io.h>
#include <fcntl.h>
#endif

static int W, H;
static const float BAYER[16] = {0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};

static inline float clampf(float v, float a, float b){ return v<a?a:(v>b?b:v); }

int main(int argc, char **argv){
#ifdef _WIN32
  _setmode(_fileno(stdin), _O_BINARY);
  _setmode(_fileno(stdout), _O_BINARY);
#endif
  W = argc>1 ? atoi(argv[1]) : 360;
  H = argc>2 ? atoi(argv[2]) : 640;
  int LEVELS = argc>3 ? atoi(argv[3]) : 4;
  float DITH = argc>4 ? (float)atof(argv[4]) : 0.0f;
  int SW = W * 2, SH = H * 2;
  uint8_t *rgb = malloc(W*H*3);
  uint16_t *ids = malloc(W*H*2);
  float *zb = malloc(W*H*4);
  int8_t *nb = malloc(W*H*3);
  uint8_t *srgb = malloc((size_t)SW*SH*3);
  uint16_t *sids = malloc((size_t)SW*SH*2);
  float *szb = malloc((size_t)SW*SH*4);
  int8_t *snb = malloc((size_t)SW*SH*3);
  uint8_t *sdata = malloc((size_t)SW*SH);
  float *tri = NULL; int cap = 0;
  for(;;){
    int32_t n; float vp[16], L[3], C[3];
    if(fread(&n,4,1,stdin)!=1) break;
    if(fread(vp,4,16,stdin)!=16) break;
    if(fread(L,4,3,stdin)!=3) break;
    if(fread(C,4,3,stdin)!=3) break;
    if(n>cap){ cap=n; tri=realloc(tri,(size_t)cap*29*4); }
    if(n>0 && fread(tri,4,(size_t)n*29,stdin)!=(size_t)n*29) break;
    memset(srgb,0,(size_t)SW*SH*3); memset(sids,0,(size_t)SW*SH*2);
    memset(snb,0,(size_t)SW*SH*3); memset(sdata,0,(size_t)SW*SH);
    for(int i=0;i<SW*SH;i++) szb[i]=1e30f;
    float ll = sqrtf(L[0]*L[0]+L[1]*L[1]+L[2]*L[2]); L[0]/=ll; L[1]/=ll; L[2]/=ll;
    for(int t=0;t<n;t++){
      float *T = tri + (size_t)t*29;
      float sx[3], sy[3], sz[3], wv[3]; int bad=0;
      for(int k=0;k<3;k++){
        float *p=T+k*6;
        float x=vp[0]*p[0]+vp[1]*p[1]+vp[2]*p[2]+vp[3];
        float y=vp[4]*p[0]+vp[5]*p[1]+vp[6]*p[2]+vp[7];
        float w=vp[12]*p[0]+vp[13]*p[1]+vp[14]*p[2]+vp[15];
        if(w<0.05f){bad=1;break;}
        sx[k]=(x/w*0.5f+0.5f)*SW; sy[k]=(0.5f-y/w*0.5f)*SH; sz[k]=w; wv[k]=1.0f/w;
      }
      if(bad) continue;
      float area=(sx[1]-sx[0])*(sy[2]-sy[0])-(sx[2]-sx[0])*(sy[1]-sy[0]);
      if(fabsf(area)<1e-6f) continue;
      int x0=(int)floorf(fminf(sx[0],fminf(sx[1],sx[2]))), x1=(int)ceilf(fmaxf(sx[0],fmaxf(sx[1],sx[2])));
      int y0=(int)floorf(fminf(sy[0],fminf(sy[1],sy[2]))), y1=(int)ceilf(fmaxf(sy[0],fmaxf(sy[1],sy[2])));
      if(x0<0)x0=0; if(y0<0)y0=0; if(x1>SW-1)x1=SW-1; if(y1>SH-1)y1=SH-1;
      float cr=T[18], cg=T[19], cb=T[20]; uint16_t id=(uint16_t)T[21]; float spec=T[22];
      for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
        float px=x+0.5f, py=y+0.5f;
        float b0=((sx[1]-px)*(sy[2]-py)-(sx[2]-px)*(sy[1]-py))/area;
        float b1=((sx[2]-px)*(sy[0]-py)-(sx[0]-px)*(sy[2]-py))/area;
        float b2=1.0f-b0-b1;
        if(b0<0||b1<0||b2<0) continue;
        float iw=b0*wv[0]+b1*wv[1]+b2*wv[2];
        float z=1.0f/iw;
        int idx=y*SW+x;
        if(z>=szb[idx]) continue;
        szb[idx]=z;
        float q0=b0*wv[0]*z, q1=b1*wv[1]*z, q2=b2*wv[2]*z;
        float nx=q0*T[3]+q1*T[9]+q2*T[15], ny=q0*T[4]+q1*T[10]+q2*T[16], nz=q0*T[5]+q1*T[11]+q2*T[17];
        float wx=q0*T[0]+q1*T[6]+q2*T[12], wy=q0*T[1]+q1*T[7]+q2*T[13], wz=q0*T[2]+q1*T[8]+q2*T[14];
        float nl=sqrtf(nx*nx+ny*ny+nz*nz)+1e-9f; nx/=nl; ny/=nl; nz/=nl;
        float vx=C[0]-wx, vy=C[1]-wy, vz=C[2]-wz; float vl=sqrtf(vx*vx+vy*vy+vz*vz)+1e-9f; vx/=vl; vy/=vl; vz/=vl;
        if(nx*vx+ny*vy+nz*vz<0){ nx=-nx; ny=-ny; nz=-nz; }
        if(spec < -0.5f){   // mode data air
          float u=q0*T[23]+q1*T[25]+q2*T[27], vv=q0*T[24]+q1*T[26]+q2*T[28];
          float fc=fabsf(nx*vx+ny*vy+nz*vz);
          u=u-floorf(u); vv=vv-floorf(vv);
          srgb[idx*3]=(uint8_t)(u*255.0f); srgb[idx*3+1]=(uint8_t)(vv*255.0f); srgb[idx*3+2]=(uint8_t)(clampf(fc,0,1)*255.0f);
          sids[idx]=id; snb[idx*3]=(int8_t)(nx*127); snb[idx*3+1]=(int8_t)(ny*127); snb[idx*3+2]=(int8_t)(nz*127);
          sdata[idx]=1;
          continue;
        }
        sdata[idx]=0;
        float d=nx*L[0]+ny*L[1]+nz*L[2]; if(d<0)d=0;
        float sky=0.5f+0.5f*ny;               // cahaya langit dari atas
        float rim=powf(1.0f-clampf(nx*vx+ny*vy+nz*vz,0,1),3.0f);
        float I=0.18f+0.62f*d+0.16f*sky+0.18f*rim;
        // spekular (logam): pita terang tajam
        float hx=L[0]+vx, hy=L[1]+vy, hz=L[2]+vz; float hl=sqrtf(hx*hx+hy*hy+hz*hz)+1e-9f;
        float sp=powf(clampf((nx*hx+ny*hy+nz*hz)/hl,0,1),24.0f)*spec;
        float lv=clampf(I,0,1.15f)*(LEVELS-1) + (BAYER[((y>>1)&3)*4+((x>>1)&3)]/16.0f-0.47f)*0.9f*DITH;
        int li=(int)floorf(lv); if(li<0)li=0; if(li>LEVELS-1)li=LEVELS-1;
        float f=(float)li/(LEVELS-1);
        float r,g,b;
        // gelap -> condong biru tua, terang -> warna dasar, puncak -> lebih muda
        if(f<0.75f){ float k=f/0.75f; float s=0.40f;
          r=cr*(s+(1-s)*k)*0.92f+0.03f*(1-k); g=cg*(s+(1-s)*k)*0.95f+0.05f*(1-k); b=cb*(s+(1-s)*k)+0.10f*(1-k);
        } else { float k=(f-0.75f)/0.25f; r=cr+(1-cr)*0.22f*k; g=cg+(1-cg)*0.22f*k; b=cb+(1-cb)*0.22f*k; }
        if(sp + (BAYER[((y>>1)&3)*4+((x>>1)&3)]/16.0f-0.5f)*0.3f*DITH > 0.45f){ r=r+(1-r)*0.7f; g=g+(1-g)*0.7f; b=b+(1-b)*0.7f; }
        srgb[idx*3]=(uint8_t)(clampf(r,0,1)*255); srgb[idx*3+1]=(uint8_t)(clampf(g,0,1)*255); srgb[idx*3+2]=(uint8_t)(clampf(b,0,1)*255);
        sids[idx]=id; snb[idx*3]=(int8_t)(nx*127); snb[idx*3+1]=(int8_t)(ny*127); snb[idx*3+2]=(int8_t)(nz*127);
      }
    }
    // Downsample 2x2 SSAA -> WxH tanpa black fringe di siluet
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){
      int out=y*W+x;
      int i00=(2*y)*SW+(2*x), i01=i00+1, i10=i00+SW, i11=i10+1;
      int sub[4]={i00,i01,i10,i11};
      int best=-1; float bz=1e30f;
      int hits=0, sr=0, sg=0, sb=0;
      for(int k=0;k<4;k++){
        int si=sub[k];
        if(sids[si]>0){
          hits++;
          if(szb[si]<bz){ bz=szb[si]; best=si; }
          sr+=srgb[si*3]; sg+=srgb[si*3+1]; sb+=srgb[si*3+2];
        }
      }
      if(best<0){
        rgb[out*3]=0; rgb[out*3+1]=0; rgb[out*3+2]=0;
        ids[out]=0; zb[out]=1e30f;
        nb[out*3]=0; nb[out*3+1]=0; nb[out*3+2]=0;
      } else {
        ids[out]=sids[best]; zb[out]=szb[best];
        nb[out*3]=snb[best*3]; nb[out*3+1]=snb[best*3+1]; nb[out*3+2]=snb[best*3+2];
        if(sdata[best]){
          rgb[out*3]=srgb[best*3]; rgb[out*3+1]=srgb[best*3+1]; rgb[out*3+2]=srgb[best*3+2];
        } else {
          rgb[out*3]=(uint8_t)(sr/hits); rgb[out*3+1]=(uint8_t)(sg/hits); rgb[out*3+2]=(uint8_t)(sb/hits);
        }
      }
    }
    fwrite(rgb,1,W*H*3,stdout); fwrite(ids,2,W*H,stdout); fwrite(zb,4,W*H,stdout); fwrite(nb,1,W*H*3,stdout); fflush(stdout);
  }
  return 0;
}
